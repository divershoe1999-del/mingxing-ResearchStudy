# -*- coding: utf-8 -*-
"""Phase 3 子页与总览 v2 数据契约构建（由 build_os_view.py 调用；只接收只读连接，所有业务加总/计数用 SQL 完成）。"""

TK_ORDER = ('realized_delta', 'ongoing_nominal', 'stock_base', 'snapshot_shock', 'in_shell', 'conditional_future')


def _rows(conn, sql, params=()):
    cur = conn.execute(sql, params)
    cols = [d[0] for d in cur.description]
    return [dict(zip(cols, r)) for r in cur.fetchall()]


def _one(conn, sql, params=()):
    cur = conn.execute(sql, params)
    cols = [d[0] for d in cur.description]
    row = cur.fetchone()
    return dict(zip(cols, row)) if row else {}


TK_LABEL = {
    'realized_delta': '当期已兑现增减（子集）',
    'ongoing_nominal': '进行中 / 在建名义规模',
    'stock_base': '存量闲置基数及闲置退出',
    'snapshot_shock': '时点冲击规模（单列跟踪）',
    'in_shell': '装机内爬坡与项目内置换',
    'conditional_future': '远期 / 条件性规划',
}
TK_NOTE = {
    'realized_delta': '已核子集小计（万吨/年），非全量净平衡',
    'ongoing_nominal': '进行中名义规模，未全部兑现；不与已兑现混加',
    'stock_base': '存量基数或永久退出闲置，不是当期流量',
    'snapshot_shock': '时点冲击名义规模，跟踪恢复、不叠加进子集',
    'in_shell': '已含现有装机或项目内净置换，不外推为新增长',
    'conditional_future': '远期条件性规划，未满足前提不计供给增量',
}


def build_region_v2(conn, slug, last_per, y_cur, upto_cur, usgs_cmp_year):
    # 到期复核提醒（本区域 + 欧盟通用提醒显示区域相关行）
    due_total = _one(conn, 'SELECT COUNT(*) AS n FROM v_os_review_due WHERE region_code=?', (slug,))['n']
    due_items = _rows(
        conn,
        """SELECT due_type, item_key, title, due_date, date_precision, days_delta, status
           FROM v_os_review_due WHERE region_code=?
           ORDER BY CASE WHEN days_delta IS NULL THEN 3 WHEN days_delta BETWEEN 0 AND 30 THEN 0 WHEN days_delta < 0 THEN 1 ELSE 2 END,
                    ABS(COALESCE(days_delta, 0)), due_date
           LIMIT 6""",
        (slug,),
    )

    # KPI SQL 汇总
    cap_sum = _one(conn, 'SELECT COUNT(*) AS n, ROUND(SUM(value),4) AS s, MIN(period) AS pmin, MAX(period) AS pmax FROM v_os_country_cap WHERE region_code=?', (slug,))
    usgs_cap_ref = _one(conn, 'SELECT COUNT(*) AS n, ROUND(SUM(cap_value),4) AS s FROM v_os_usgs_compare WHERE region_code=?', (slug,))
    same_cov = _one(conn, '''SELECT COUNT(*) AS n, ROUND(SUM(c.value),4) AS cur_s, ROUND(SUM(u.cap_value),4) AS usgs_s FROM v_os_country_cap c JOIN v_os_usgs_compare u ON u.country_code=c.country_code AND u.region_code=c.region_code WHERE c.region_code=?''', (slug,))
    idle_q = _one(
        conn,
        """SELECT
             ROUND(SUM(CASE WHEN se.title LIKE '%数据中心%' THEN -d.value ELSE 0 END), 4) AS perm_exit_abs,
             ROUND(SUM(CASE WHEN se.title LIKE '%数据中心%' THEN 0 ELSE -d.value END), 4) AS rebootable_idle_abs
           FROM datapoint d LEFT JOIN supply_event se ON se.id=d.event_id
           WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.region_code=? AND d.tonnage_kind='stock_base' AND d.value IS NOT NULL""",
        (slug,),
    )
    ongoing_sum = _one(conn, "SELECT ROUND(SUM(value),4) AS s FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND usable=1 AND region_code=? AND tonnage_kind='ongoing_nominal'", (slug,))['s']
    in_shell_sum = _one(conn, "SELECT ROUND(SUM(value),4) AS s FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND usable=1 AND region_code=? AND tonnage_kind='in_shell'", (slug,))['s']

    tk_sums = {}
    for r in _rows(conn, 'SELECT tonnage_kind, row_count, sum_value FROM v_os_event_impact_by_kind WHERE region_code=?', (slug,)):
        tk_sums[r['tonnage_kind']] = r

    # 国家产能基准与色段（数值全部 SQL / 正式列）
    country_cap = _rows(
        conn,
        """SELECT c.country_code, COALESCE(c.country_name_zh, c.country_code) AS name, c.value, c.unit, c.period, c.display_period,
                  d.caliber, json_extract(d.extra_json,'$.company') AS source_label,
                  CAST(json_extract(d.color_seg_json,'$.capRun') AS REAL) AS seg_run,
                  CAST(json_extract(d.color_seg_json,'$.capRestart') AS REAL) AS seg_restart,
                  CAST(json_extract(d.color_seg_json,'$.capIdle') AS REAL) AS seg_idle,
                  st.seg_sum, st.unsplit_residual,
                  (SELECT b.cap_value FROM v_os_usgs_compare b WHERE b.region_code=c.region_code AND b.country_code=c.country_code) AS usgs_cap,
                  (SELECT b.cap_period FROM v_os_usgs_compare_year b WHERE b.country_code=c.country_code AND b.cap_value IS NOT NULL) AS usgs_cap_period,
                  (SELECT b.out_value FROM v_os_usgs_compare b WHERE b.region_code=c.region_code AND b.country_code=c.country_code) AS usgs_out,
                  s.url AS url
           FROM v_os_country_cap c
           JOIN datapoint d ON d.id=c.dp_id
           LEFT JOIN v_os_cap_stack st ON st.dp_id=d.id
           JOIN source s ON s.id=d.source_id
           WHERE c.region_code=?
           ORDER BY c.value DESC, c.country_code""",
        (slug,),
    )
    # 为每国附上库内已建资产档案明细（SQL 逐条取值，前端不自行算加总）
    for row in country_cap:
        assets = _rows(
            conn,
            """SELECT a.code, a.name_zh, a.name_en, a.operator_label, a.power_type, a.status, a.brief_zh,
                      (SELECT d2.value FROM datapoint d2 WHERE d2.asset_id=a.id AND d2.value IS NOT NULL ORDER BY d2.period DESC, d2.id DESC LIMIT 1) AS ref_cap,
                      (SELECT d2.period FROM datapoint d2 WHERE d2.asset_id=a.id AND d2.value IS NOT NULL ORDER BY d2.period DESC, d2.id DESC LIMIT 1) AS ref_period,
                      (SELECT s2.url FROM datapoint d2 JOIN source s2 ON s2.id=d2.source_id WHERE d2.asset_id=a.id ORDER BY d2.id DESC LIMIT 1) AS url
               FROM asset a WHERE a.country_code=? ORDER BY a.id""",
            (row['country_code'],),
        )
        row['assets'] = assets

    # USGS 同年对照（comparison_year 各国自有值）与 MYB 其他年份补充
    usgs_annual = _rows(
        conn,
        """SELECT u.comparison_year, u.country_code, COALESCE(c.name_zh, u.country_code) AS name,
                  u.out_value, u.out_is_estimate, u.out_period, u.cap_value, u.cap_period, s.url
           FROM v_os_usgs_compare_year u
           JOIN country c ON c.code=u.country_code AND c.region_code=?
           JOIN source s ON s.id=(SELECT source_id FROM datapoint WHERE id=u.out_dp_id)
           WHERE u.out_value IS NOT NULL
           ORDER BY u.out_value DESC, u.country_code""",
        (slug,),
    )
    usgs_my_extra = _rows(
        conn,
        """SELECT b.year_key, b.country_code, COALESCE(c.name_zh, b.country_code) AS name, b.value, b.is_estimate, b.period, b.scope_basis, s.url
           FROM v_os_usgs_year_best b
           JOIN country c ON c.code=b.country_code AND c.region_code=?
           JOIN source s ON s.id=b.source_id
           WHERE b.series_kind='out' AND b.year_key NOT IN (SELECT DISTINCT comparison_year FROM v_os_usgs_compare_year)
           ORDER BY b.year_key DESC, b.value DESC""",
        (slug,),
    )
    for r in usgs_my_extra:
        r['comparison_year'] = r['year_key']
        r['out_value'] = r['value']
        r['out_is_estimate'] = r['is_estimate']
        r['out_period'] = r['period']
    if usgs_annual:
        usgs_chart_mode = 'comparison'
        usgs_chart_rows = usgs_annual
    elif usgs_my_extra:
        usgs_chart_mode = 'myb_supplement'
        usgs_chart_rows = usgs_my_extra
    else:
        usgs_chart_mode = 'empty_note'
        usgs_chart_rows = []

    # 规划与在建弹性（ongoing_nominal 与 conditional_future 按国家 × 单类小计，SQL 求和；不跨类合计）
    plan_country = _rows(
        conn,
        """SELECT d.country_code, COALESCE(c.name_zh, d.country_code, '跨区/未定') AS name, d.tonnage_kind,
                  COUNT(*) AS n, ROUND(SUM(d.value),4) AS sum_value
           FROM datapoint d LEFT JOIN country c ON c.code=d.country_code
           WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.region_code=?
             AND d.value IS NOT NULL AND d.tonnage_kind IN ('ongoing_nominal','conditional_future')
           GROUP BY d.country_code, d.tonnage_kind
           ORDER BY d.tonnage_kind, sum_value DESC""",
        (slug,),
    )
    plan_items = _rows(
        conn,
        """SELECT d.id, d.tonnage_kind, d.value, d.unit, d.display_period, d.period,
                  COALESCE(json_extract(d.extra_json,'$.item'), json_extract(d.extra_json,'$.project'), '项目') AS item,
                  COALESCE(c.name_zh, d.country_code, '—') AS country_name, s.url
           FROM datapoint d LEFT JOIN country c ON c.code=d.country_code JOIN source s ON s.id=d.source_id
           WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.region_code=?
             AND d.value IS NOT NULL AND d.tonnage_kind IN ('ongoing_nominal','conditional_future')
           ORDER BY d.tonnage_kind, d.value DESC""",
        (slug,),
    )

    # 六类影响账（每组独立行数/合计 + 组内明细列表，全部 SQL 值；不给跨组总计）
    impact_by_kind = []
    for tk in TK_ORDER:
        agg = tk_sums.get(tk, {})
        items = _rows(
            conn,
            """SELECT d.id, COALESCE(c.name_zh, d.country_code, '—') AS country_name, d.value, d.unit, d.display_period, d.period,
                      COALESCE(json_extract(d.extra_json,'$.item'), '') AS item, s.url
               FROM datapoint d LEFT JOIN country c ON c.code=d.country_code JOIN source s ON s.id=d.source_id
               WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.region_code=? AND d.tonnage_kind=? AND d.value IS NOT NULL
               ORDER BY ABS(d.value) DESC, d.id""",
            (slug, tk),
        )
        impact_by_kind.append({
            'tonnage_kind': tk, 'label': TK_LABEL[tk], 'note': TK_NOTE[tk],
            'row_count': agg.get('row_count', len(items)), 'sum_value': agg.get('sum_value'),
            'items': items,
        })

    # 三泳道时间轴（supply_event；数值标签只用 SQL 标量子查询算的 realized_delta 小计，绝不含 planCap）
    events = _rows(
        conn,
        """SELECT se.id, se.event_key, se.category, se.direction, se.start_date, se.end_date, se.date_precision, se.status,
                  se.origin_country_code, se.affected_country_code, se.jurisdiction_scope, se.title, s.url, s.org,
                  COALESCE(co.name_zh, se.origin_country_code) AS origin_name,
                  COALESCE(ca.name_zh, se.affected_country_code) AS affected_name,
                  (SELECT ROUND(SUM(d.value),4) FROM datapoint d WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.event_id=se.id AND d.tonnage_kind='realized_delta') AS realized_sum,
                  (SELECT ROUND(SUM(d.value),4) FROM datapoint d WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.event_id=se.id AND d.tonnage_kind='snapshot_shock') AS shock_sum
           FROM supply_event se JOIN source s ON s.id=se.source_id
           LEFT JOIN country co ON co.code=se.origin_country_code
           LEFT JOIN country ca ON ca.code=se.affected_country_code
           WHERE se.region_code=? AND se.category <> 'ownership_business'
           ORDER BY se.start_date, se.end_date, se.id""",
        (slug,),
    )
    lanes = [
        {'key': 'policy_regulation', 'label': '泳道 1 · 政策法规与关税', 'items': []},
        {'key': 'physical_supply', 'label': '泳道 2 · 物理产能增减与项目', 'items': []},
        {'key': 'power_cost', 'label': '泳道 3 · 电力与成本事件', 'items': []},
    ]
    for ev in events:
        for ln in lanes:
            if ln['key'] == ev['category']:
                ln['items'].append(ev)
                break
    ownership = _rows(
        conn,
        """SELECT se.id, se.start_date, se.end_date, se.date_precision, se.title, se.origin_country_code, s.url
           FROM supply_event se JOIN source s ON s.id=se.source_id
           WHERE se.region_code=? AND se.category='ownership_business' ORDER BY se.start_date DESC""",
        (slug,),
    )
    span_all = _one(conn, "SELECT MIN(start_date) AS mn, MAX(end_date) AS mx FROM supply_event WHERE region_code=? AND category <> 'ownership_business'", (slug,))
    span_scale = _one(conn, "SELECT MIN(start_date) AS mn, MAX(end_date) AS mx FROM supply_event WHERE region_code=? AND category <> 'ownership_business' AND julianday(end_date) - julianday((SELECT MIN(start_date) FROM supply_event WHERE region_code=? AND category<>'ownership_business')) <= 1100", (slug, slug))

    # 电力三形态：欧洲区内 Eurostat IG 横柱；其他地区电源结构/合同锚点 + 电力约束事件（SVG 内信息卡，不跨国比电价）
    power_prices = _rows(
        conn,
        """SELECT d.id, COALESCE(c.name_zh, '欧盟 EU27 均值') AS label, d.country_code, d.value, d.unit, d.period, d.display_period, s.url
           FROM datapoint d LEFT JOIN country c ON c.code=d.country_code JOIN source s ON s.id=d.source_id
           WHERE d.metric_id='os.supply.region.powerPrice' AND d.usable=1 AND d.region_code=? ORDER BY d.value DESC""",
        (slug,),
    )
    power_mix = _rows(
        conn,
        """SELECT a.power_type, COUNT(*) AS n FROM asset a JOIN country c ON c.code=a.country_code
           WHERE c.region_code=? AND a.power_type IS NOT NULL GROUP BY a.power_type ORDER BY n DESC""",
        (slug,),
    )

    # 就近来源卡（source 去重 + SQL 支撑数据点数 + source_locator 真实已核摘录）
    src_rows = _rows(
        conn,
        """SELECT s.id, s.org, s.title, s.pub_date, s.url, s.tier, s.last_checked_on, COUNT(DISTINCT d.id) AS dp_count
           FROM source s JOIN datapoint d ON d.source_id=s.id
           WHERE d.region_code=? AND d.metric_id LIKE 'os.supply.region.%'
           GROUP BY s.id ORDER BY dp_count DESC, s.id""",
        (slug,),
    )
    src_cards = []
    for sr in src_rows:
        locs = _rows(conn, 'SELECT locator, quote FROM source_locator WHERE source_id=? ORDER BY id', (sr['id'],))
        region_tag = f'（{slug}）'
        preferred = [l for l in locs if l['locator'].endswith(region_tag)]
        generic = [l for l in locs if '信源台账已核要点（' not in l['locator']]
        sr['excerpts'] = preferred if preferred else generic
        src_cards.append(sr)

    m_latest_row = _one(conn, f'SELECT period, {slug} AS v FROM v_os_iai_monthly ORDER BY period DESC LIMIT 1')
    m_yoy_row = _one(conn, f'SELECT period, yoy_{slug} AS yoy FROM v_os_iai_monthly_yoy ORDER BY period DESC LIMIT 1')
    p_cur_row = _one(conn, f'SELECT year_str, display_period, upto, {slug} AS v, prev_{slug} AS pv, delta_{slug} AS dv, yoy_{slug} AS yoy FROM v_os_iai_period ORDER BY year_int DESC LIMIT 1')

    kpi = {
        'iai_url': _one(conn, "SELECT s.url AS u FROM source s JOIN datapoint d ON d.source_id=s.id WHERE d.metric_id LIKE 'os.supply.output.%' AND d.time_kind='month' AND d.region_code=? ORDER BY d.period DESC LIMIT 1", (slug,)).get('u'),
        'm_period': m_latest_row.get('period'), 'm_val': m_latest_row.get('v'), 'm_yoy': m_yoy_row.get('yoy'),
        'ytd_label': p_cur_row.get('display_period'), 'ytd_val': p_cur_row.get('v'), 'ytd_yoy': p_cur_row.get('yoy'),
        'cap_n': cap_sum.get('n') or 0, 'cap_sum': cap_sum.get('s'), 'cap_pmin': cap_sum.get('pmin'), 'cap_pmax': cap_sum.get('pmax'),
        'usgs_cap_n': usgs_cap_ref.get('n') or 0, 'usgs_cap_sum': usgs_cap_ref.get('s'),
        'same_cov_n': same_cov.get('n') or 0, 'same_cov_cur': same_cov.get('cur_s'), 'same_cov_usgs': same_cov.get('usgs_s'),
        'same_cov_ratio': (round(same_cov['cur_s'] / same_cov['usgs_s'] * 100, 1) if same_cov.get('usgs_s') else None),
        'reboot_idle': idle_q.get('rebootable_idle_abs'), 'perm_idle_exit': idle_q.get('perm_exit_abs'), 'ongoing_sum': ongoing_sum,
        'realized_sum': (tk_sums.get('realized_delta') or {}).get('sum_value'),
        'shock_sum': (tk_sums.get('snapshot_shock') or {}).get('sum_value'),
    }

    return {
        'dataAsOf': last_per, 'curYear': y_cur, 'upto': upto_cur, 'comparisonYear': usgs_cmp_year,
        'reviewDue': due_items, 'reviewDueTotal': due_total,
        'kpi': kpi,
        'countryCap': country_cap, 'coveredCountryCount': len(country_cap),
        'usgsAnnual': usgs_annual, 'usgsMybExtra': usgs_my_extra, 'usgsChartMode': usgs_chart_mode, 'usgsChartRows': usgs_chart_rows,
        'planCountry': plan_country, 'planItems': plan_items, 'inShellRefSum': in_shell_sum,
        'impactByKind': impact_by_kind,
        'lanes': lanes, 'ownershipItems': ownership,
        'timelineSpan': {'min': span_scale.get('mn') or span_all.get('mn'), 'max': span_scale.get('mx') or span_all.get('mx')}, 'fullSpanMax': span_all.get('mx'),
        'powerPrices': power_prices, 'powerMix': power_mix,
        'sourceCards': src_cards,
    }


def build_overview_contrib(conn):
    """总览 03 区域贡献事件台账：按带吨数 capImpact 行的规模排序并显式标吨数性质，避免全是单一公司进度卡。"""
    items = _rows(
        conn,
        """SELECT d.id, d.region_code, COALESCE(c.name_zh, CASE d.region_code WHEN 'europe' THEN '欧洲' WHEN 'gcc' THEN '海湾 GCC' WHEN 'asiaExCn' THEN '亚洲除中' WHEN 'northAmerica' THEN '北美洲' WHEN 'southAmerica' THEN '南美洲' WHEN 'africa' THEN '非洲' WHEN 'oceania' THEN '大洋洲' ELSE '区域' END) AS place,
                  d.tonnage_kind, d.value, d.unit, d.display_period,
                  COALESCE(json_extract(d.extra_json,'$.item'), '供给事件') AS item, s.org, s.url
           FROM datapoint d
           LEFT JOIN country c ON c.code=d.country_code
           JOIN source s ON s.id=d.source_id
           WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.value IS NOT NULL AND d.tonnage_kind IS NOT NULL
           ORDER BY ABS(d.value) DESC, d.id LIMIT 14"""
    )
    for it in items:
        it['tonnage_label'] = TK_LABEL.get(it['tonnage_kind'], it['tonnage_kind'])
        it['tonnage_note'] = TK_NOTE.get(it['tonnage_kind'], '')
    return items
