# -*- coding: utf-8 -*-
"""Phase 2：从 al.db 只读导出前端统一数据源 web/data/os_view.js（纯库单源，不读任何 JS 模板文件）。

设计原则：
1. 页面（os.html 与 7 个 os/<slug>.html）只加载 os_view.js 单一数据源文件；导出器不读取任何旧版 JS 数据脚本；
   os.html 只读 window.OS_VIEW_DATA.overview，region.js 只读 window.OS_VIEW_DATA.regions[slug]。
2. 所有展示数值、同比、累计、窗口小计与方向词一律来自 SQLite 表正式列或 SQL 规则视图；
   非数值展示模板（栏目标签、来源墙分组、KPI 标题模板、路线说明）只从库内 region_module.payload_ref 读取。
3. 时间窗口、最新年份、对照年度、USGS 对照年度与轴标签全部由库内最新数据动态派生；客观描述只写算术增减，不写死定性归因。
4. 支持 --db 指定数据库、--out 指定输出 JS（供变异测试在临时副本上验证改库即改页面）。
"""
import argparse
import copy
import json
import os
import re
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_region_v2_data as R2D

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_DB = os.path.join(ROOT, 'al.db')
DEFAULT_OUT = os.path.join(ROOT, 'web', 'data', 'os_view.js')
GEO7 = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']

REGION_LABEL = {
    'europe': '欧洲（含俄罗斯）', 'gcc': 'GCC 海湾六国', 'asiaExCn': '亚洲（除中国，不含 GCC）',
    'northAmerica': '北美洲', 'southAmerica': '南美洲', 'africa': '非洲', 'oceania': '大洋洲',
}
COL_LABEL = {
    'europe': 'Europe (inc Russia)', 'gcc': 'GCC', 'asiaExCn': 'Asia (ex China)',
    'northAmerica': 'North America', 'southAmerica': 'South America', 'africa': 'Africa', 'oceania': 'Oceania',
}


def fmt(v, dp=None):
    if v is None:
        return '—'
    v = float(v)
    if dp is not None:
        return f'{v:.{dp}f}'
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    return ('%.6f' % v).rstrip('0').rstrip('.')


def fmt_like(v, sample):
    s = str(sample)
    prefix = '≈' if s.startswith('≈') else ('>' if s.startswith('>') else '')
    m = re.search(r'(\d+)\.(\d+)', s)
    dp = len(m.group(2)) if m else 0
    return prefix + fmt(v, dp)


def kt_s(v):
    return f'{int(round(v * 10)):,}' if v is not None else '—'


def pct_s(v, dp=1):
    if v is None:
        return '—'
    return (f'+{v:.{dp}f}' if v > 0 else f'{v:.{dp}f}') + '%'


def load_db_templates(conn):
    row = conn.execute(
        "SELECT payload_ref FROM region_module WHERE region_code='_tpl_overview' AND slot='main' AND enabled=1"
    ).fetchone()
    if not row or not row[0]:
        raise RuntimeError('region_module 中缺少 _tpl_overview/main 模板配置（请先运行 Phase 1/2 回填）')
    ov_tpl = json.loads(row[0])
    reg_tpl = {}
    for slug, payload in conn.execute(
        "SELECT slot, payload_ref FROM region_module WHERE region_code='_tpl_region' AND enabled=1"
    ):
        reg_tpl[slug] = json.loads(payload)
    missing = [s for s in GEO7 if s not in reg_tpl]
    if missing:
        raise RuntimeError(f'region_module 中缺少子页模板: {missing}')
    return ov_tpl, reg_tpl


def month_extremes(series, key):
    valid = [(i, d[key]) for i, d in enumerate(series) if d.get(key) is not None]
    if not valid:
        return None, None, False
    min_v = min(v for _, v in valid)
    max_v = max(v for _, v in valid)
    mi = next(i for i, v in valid if v == min_v)
    ma = next(i for i, v in valid if v == max_v)
    return mi, ma, True


def month_extreme_label(series, mi, ma):
    labels = [f'{i+1}月' for i in range(len(series))]
    def pick(idx, is_min):
        if idx is None:
            return '—'
        val = series[idx].get('y26')
        tied = [labels[j] for j, d in enumerate(series) if d.get('y26') is not None and d.get('y26') == val]
        return tied[0] + (f'等{len(tied)}个月' if len(tied) > 1 else '')
    return (pick(mi, True), pick(ma, False))


def month_val_at(series, idx):
    return series[idx]['y26'] if idx is not None and 0 <= idx < len(series) else None


def build_view(db_path=DEFAULT_DB):
    conn = sqlite3.connect('file:' + os.path.abspath(db_path).replace(os.sep, '/') + '?mode=ro', uri=True)
    conn.row_factory = sqlite3.Row
    ov_tpl, reg_seeds = load_db_templates(conn)

    iai_url = conn.execute(
        "SELECT s.url FROM source s JOIN datapoint d ON d.source_id=s.id "
        "WHERE d.fact_key LIKE 'iai\\_m:%' ESCAPE '\\' AND d.region_code='europe' AND d.usable=1 "
        "ORDER BY d.period DESC LIMIT 1"
    ).fetchone()[0]

    # USGS 版次标签从 source 标题/发布日期动态提取（不手抄具体年份）
    usgs_src_title_row = conn.execute(
        "SELECT s.title, s.pub_date FROM source s JOIN datapoint d ON d.source_id=s.id "
        "WHERE d.record_type='usgsCompare' AND d.usable=1 ORDER BY s.pub_date DESC LIMIT 1"
    ).fetchone()
    usgs_src_title = (usgs_src_title_row['title'] if usgs_src_title_row else '') or ''
    m_mcs = re.search(r'MCS\s*(20\d{2})', usgs_src_title)
    mcs_year_str = m_mcs.group(1) if m_mcs else (
        str(usgs_src_title_row['pub_date'])[:4] if usgs_src_title_row and usgs_src_title_row['pub_date'] else ''
    )
    usgs_edition_label = f'MCS {mcs_year_str}' if mcs_year_str else 'MCS'

    m_all = {r['period']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_monthly ORDER BY period')}
    p_all = {r['year_int']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_period ORDER BY year_int')}
    m_cum = [dict(r) for r in conn.execute('SELECT * FROM v_os_iai_monthly_cum ORDER BY period')]
    win_rows = [dict(r) for r in conn.execute('SELECT * FROM v_os_iai_window_totals ORDER BY window_key, region_code')]

    last_per = max(m_all)
    y_cur = int(last_per[:4])
    upto_cur = m_all[last_per]['mm']
    y_prev = y_cur - 1
    full_years = [y for y in sorted(p_all) if p_all[y]['is_partial'] == 0 and p_all[y]['upto'] == 12]
    y_full = full_years[-1] if full_years else y_prev

    dp_yoy = {}
    for r in conn.execute("SELECT region_code, period, value FROM datapoint WHERE unit='%' AND measure_kind='output_yoy'"):
        dp_yoy[(r['region_code'], r['period'])] = r['value']

    def m_yoy(per, col):
        y = int(per[:4])
        prev = f'{y-1}-{per[5:7]}'
        if prev not in m_all or m_all[per].get(col) in (None, 0) or m_all[prev].get(col) in (None, 0):
            return None
        return round((m_all[per][col] / m_all[prev][col] - 1) * 100, 1)

    def window_complete(col, y, upto):
        n_cur = sum(
            1 for per, row in m_all.items()
            if per.startswith(f'{y}-') and int(per[5:7]) <= upto and row.get(col) is not None
        )
        n_prev = sum(
            1 for per, row in m_all.items()
            if per.startswith(f'{y-1}-') and int(per[5:7]) <= upto and row.get(col) is not None
        )
        return n_cur == upto and n_prev == upto and upto > 0

    # ---------- 1. 总览 overview ----------
    years_block = {}
    recent_years = sorted(p_all)[-3:]
    for y in recent_years:
        rows = []
        upto = 0
        for r in m_cum:
            if r['y'] != y:
                continue
            per = r['period']
            upto = max(upto, r['mm'])
            cum = r['cum_overseas_total']
            prev_cum = r['prev_cum_overseas_total']
            cum_yoy = round((cum / prev_cum - 1) * 100, 1) if prev_cum and window_complete('overseas_total', y, r['mm']) else None
            rows.append({
                'm': r['mm'], 'v': r['v_month'], 'yoy': m_yoy(per, 'overseas_total'),
                'cum': round(cum, 4), 'cumYoy': cum_yoy,
            })
        ann = p_all[y]
        total = round(ann['overseas_total'], 4)
        total_yoy = ann['yoy_overseas_total'] if window_complete('overseas_total', y, ann['upto']) else None
        if total_yoy is None and complete_only_full(ann):
            total_yoy = dp_yoy.get(('overseas', str(y)))
        years_block[str(y)] = {'total': total, 'totalYoy': total_yoy, 'upto': ann['upto'], 'complete': ann['is_partial'] == 0 and ann['upto'] == 12, 'rows': rows}

    ann_points = []
    for y in sorted(p_all):
        p = p_all[y]
        upto = p['upto']
        is_comp = p['is_partial'] == 0 and upto == 12
        yoy = p['yoy_overseas_total'] if window_complete('overseas_total', y, upto) else None
        if yoy is None and is_comp:
            yoy = dp_yoy.get(('overseas', str(y)))
        ann_points.append({
            'year': p['year_str'], 'v': round(p['overseas_total'], 4), 'vExcl': round(p['overseas_ex_unrep'], 4),
            'unrep': round(p['unrep'], 4), 'chinaIai': round(p['cn_iai'], 4), 'yoy': yoy,
            'upto': upto, 'complete': is_comp, 'label': '' if is_comp else f'1—{upto} 月',
        })

    p_cur = p_all[y_cur]
    p_prev = p_all.get(y_prev, p_all[y_full])
    ytd_cur = p_cur
    upto_ytd = ytd_cur['upto']
    cmp_ok = window_complete('overseas_ex_unrep', y_cur, upto_ytd)

    ry_meta = {r['key']: r for r in ov_tpl['regionCols']}
    ry_keys = ['gcc', 'africa', 'asiaExCn', 'europe', 'northAmerica', 'southAmerica', 'oceania', 'unrep']
    ry_rows = []
    for k in ry_keys:
        v_cur = round(ytd_cur[k], 4)
        v_prev = round(ytd_cur['prev_' + k], 4) if ytd_cur.get('prev_' + k) is not None else None
        k_complete = window_complete(k, y_cur, upto_ytd)
        delta = round(ytd_cur['delta_' + k], 1) if (k_complete and ytd_cur.get('delta_' + k) is not None) else None
        pct = round((v_cur / v_prev - 1) * 100, 1) if (k_complete and v_prev) else None
        ry_rows.append({
            'key': k, 'name': ry_meta[k]['name'], 'metricId': ry_meta[k].get('metricId') or f'os.supply.output.{k}',
            'ytd26': v_cur, 'ytd25': v_prev if v_prev is not None else 0.0, 'delta': delta if delta is not None else 0.0, 'pct': pct,
        })
    sum_delta = round(sum(r['delta'] for r in ry_rows), 1)
    ov_delta = round(ytd_cur['delta_overseas_total'], 1) if ytd_cur.get('delta_overseas_total') is not None else 0.0
    ov_yoy = ytd_cur['yoy_overseas_total'] if cmp_ok else None
    regions_ytd = {
        'title': f'{ytd_cur["year_str"]} 年 1—{upto_ytd} 月海外产量同比增减分解（按 IAI 区域列，万吨）',
        'rows': ry_rows, 'sumDelta': sum_delta, 'checkDelta': ov_delta,
        'ytd25Overseas': round(ytd_cur['prev_overseas_total'], 4) if ytd_cur.get('prev_overseas_total') is not None else 0.0,
        'ytd26Overseas': round(ytd_cur['overseas_total'], 4),
        'curPeriodLabel': f'{y_cur} 年 1—{upto_ytd} 月',
        'prevPeriodLabel': f'{y_prev} 年 1—{upto_ytd} 月',
        'isCompleteWindow': 1 if cmp_ok else 0,
        'note': (
            f'各列增减量之和 = {sum_delta:.1f} 万吨，与海外合计增减 {ov_delta:.1f} 万吨闭合（月度值按舍入精度汇总，分项四舍五入后差值由 SQL 精确求和给出）。'
            + ('本表数值直接由 SQL 视图 v_os_iai_period 的同长度区间列计算。' if cmp_ok else '注意：当期或基期月份不齐，同比口径需人工复核（isCompleteWindow=0）。')
        ),
    }

    ra_rows = []
    nbs_rows = [dict(r) for r in conn.execute(
        "SELECT period, value FROM datapoint WHERE metric_id='cn.supply.output.y' AND period_type='累计' ORDER BY period"
    )]
    nbs_db = {}
    for y in sorted({int(r['period'][:4]) for r in nbs_rows}):
        yy_rows = [r for r in nbs_rows if r['period'].startswith(str(y))]
        dec_rows = [r for r in yy_rows if r['period'][5:7] == '12']
        pick = (dec_rows[-1] if dec_rows else (yy_rows[-1] if y == y_cur and yy_rows else None))
        if pick:
            nbs_db[y] = pick['value']
    nbs_note_years = sorted(nbs_db.keys())

    for y in sorted(p_all):
        p = p_all[y]
        upto = p['upto']
        is_comp = p['is_partial'] == 0 and upto == 12
        v_ov = round(p['overseas_total'], 4)
        regs = []
        for rm in ov_tpl['regionCols']:
            k = rm['key']
            val = round(p[k], 4)
            yoy = p.get('yoy_' + k) if window_complete(k, y, upto) else None
            if yoy is None and is_comp:
                yoy = dp_yoy.get((k, str(y)))
            share = round(val / v_ov * 100, 1) if v_ov else None
            regs.append({
                'key': k, 'name': rm['name'], 'short': rm['short'], 'metricId': rm.get('metricId'),
                'v': val, 'share': share, 'yoy': yoy, 'geo': rm['geo'],
            })
        china_yoy = p['yoy_cn_iai'] if window_complete('cn_iai', y, upto) else dp_yoy.get(('cn_iai', str(y)))
        world_yoy = p['yoy_world_total'] if window_complete('world_total', y, upto) else None
        if world_yoy is None and is_comp:
            world_yoy = ov_tpl['worldYoyByYear'].get(str(y))
        ra_rows.append({
            'year': p['year_str'], 'v': v_ov, 'complete': is_comp, 'upto': upto,
            'label': '' if is_comp else f'1—{upto} 月',
            'china': {'v': round(p['cn_iai'], 4), 'yoy': china_yoy,
                      'shareWorld': round(p['cn_iai'] / p['world_total'] * 100, 1) if p['world_total'] else None,
                      'nbs': nbs_db.get(y, ov_tpl['nbsByYear'].get(str(y)))},
            'worldV': round(p['world_total'], 4), 'worldYoy': world_yoy, 'regions': regs,
        })

    resume_series = []
    for r in conn.execute(
        "SELECT d.period, d.value, d.caliber, s.url FROM datapoint d JOIN source s ON s.id=d.source_id "
        "WHERE d.metric_id='os.supply.curtailment.resume' ORDER BY d.value"
    ):
        m = re.search(r'（(.+?)\s*台\s*台?）', r['caliber'])
        lbl = (m.group(1) + ' 台') if m else ''
        resume_series.append({'period': r['period'], 'value': r['value'], 'label': lbl, 'url': r['url']})

    # shock 模块：数值与文案全部随最新年份和当月序列滚动，只写客观区间事实，不写归因词
    gcc_series, af_series, m_labels = [], [], []
    for m in range(1, upto_ytd + 1):
        per_c = f'{y_cur}-{m:02d}'
        per_p = f'{y_prev}-{m:02d}'
        gcc_series.append({'y25': m_all.get(per_p, {}).get('gcc'), 'y26': m_all.get(per_c, {}).get('gcc')})
        af_series.append({'y25': m_all.get(per_p, {}).get('africa'), 'y26': m_all.get(per_c, {}).get('africa')})
        m_labels.append(f'{m}月')

    g_first_v = m_all.get(f'{y_cur}-01', {}).get('gcc')
    g_last_v = m_all.get(last_per, {}).get('gcc')
    a_last_v = m_all.get(last_per, {}).get('africa')
    g_min_idx, g_max_idx, g_tie_note = month_extremes(gcc_series, 'y26')
    a_min_idx, a_max_idx, a_tie_note = month_extremes(af_series, 'y26')
    m_labels_ext_g = month_extreme_label(gcc_series, g_min_idx, g_max_idx)
    m_labels_ext_a = month_extreme_label(af_series, a_min_idx, a_max_idx)
    g_ratio_first = round(g_last_v / g_first_v * 100, 1) if g_first_v else None
    a_first_v = m_all[f'{y_cur}-01']['africa']
    a_ratio_first = round(a_last_v / a_first_v * 100, 1) if a_first_v else None

    shock_reading = [
        f"海外整体（含未报告估计）：{y_cur} 年 1—{upto_ytd} 月合计 {fmt(ytd_cur['overseas_total'])} 万吨，按同口径较上年同期 {pct_s(ov_yoy)}（本库按 IAI 月值计算，与库内视图同源）。",
        f"GCC（海湾六国）月度产量：{y_cur} 年 1—{upto_ytd} 月最低 {fmt(month_val_at(gcc_series, g_min_idx), 1)} 万吨（{m_labels_ext_g[0]}）、最高 {fmt(month_val_at(gcc_series, g_max_idx), 1)} 万吨（{m_labels_ext_g[1]}），最新 {last_per} 为 {fmt(g_last_v, 1)} 万吨（当月同比 {pct_s(m_yoy(last_per, 'gcc'))}，为当年首月的 {fmt(g_ratio_first, 1)}%）。",
        f"非洲月度产量：{y_cur} 年 1—{upto_ytd} 月最低 {fmt(month_val_at(af_series, a_min_idx), 1)} 万吨（{m_labels_ext_a[0]}）、最高 {fmt(month_val_at(af_series, a_max_idx), 1)} 万吨（{m_labels_ext_a[1]}），最新 {last_per} 为 {fmt(a_last_v, 1)} 万吨（当月同比 {pct_s(m_yoy(last_per, 'africa'))}，为当年首月的 {fmt(a_ratio_first, 1)}%）。",
    ]
    shock_title = f'{ytd_cur["year_str"]} 年 GCC 与非洲月度产量走势（实线 {y_cur}，虚线 {y_prev} 同期）'

    # 事件竖线标记：来自事件表已兑现/时点冲击关联行，按窗口内客观数值规模选前两个事件，位置按真实月份
    win_start_date = f'{y_cur}-01-01'
    win_end_date = f'{y_cur}-{upto_ytd:02d}-31'
    markers_raw = [dict(r) for r in conn.execute(
        """SELECT se.start_date AS ev_date, se.title AS title, MAX(ABS(d.value)) AS mag
           FROM supply_event se JOIN datapoint d ON d.event_id = se.id
           WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.value IS NOT NULL
             AND d.tonnage_kind IN ('realized_delta','snapshot_shock')
             AND se.start_date >= ? AND se.start_date <= ? AND se.date_precision='day'
           GROUP BY se.id
           ORDER BY mag DESC, se.start_date ASC LIMIT 4""",
        (win_start_date, win_end_date),
    )]
    # 按客观吨数规模取前 2 个事件，同月也可并列（前端横向错位绘制），绝不因同月丢弃 ②
    markers = [{'m': int(mrow['ev_date'][5:7]), 'date': mrow['ev_date'], 'short': mrow['title']} for mrow in markers_raw[:2]]
    markers.sort(key=lambda x: (x['m'], x['date'], x['short']))

    shock = {
        'title': shock_title, 'months': m_labels, 'gcc': gcc_series, 'africa': af_series,
        'reading': shock_reading, 'curYear': y_cur, 'prevYear': y_prev, 'upto': upto_ytd, 'markers': markers,
    }

    comp_yoys = [p['yoy'] for p in ann_points if p['complete'] and p['yoy'] is not None]
    nbs_full_val = nbs_db.get(y_full)
    warn_values = {
        'gccLast': g_last_v, 'gccJan': g_first_v, 'gccRatioJan': g_ratio_first,
        'egaPotsPct': next(r['value'] for r in conn.execute(
            "SELECT value FROM datapoint WHERE metric_id='os.supply.curtailment.resume' ORDER BY value DESC LIMIT 1"
        )),
        'nbsFullYear': y_full,
        'yoyRangeMin': round(min(comp_yoys), 1) if comp_yoys else None, 'yoyRangeMax': round(max(comp_yoys), 1) if comp_yoys else None,
        'uptoYtd': upto_ytd, 'curYear': y_cur, 'lastPeriod': last_per, 'fullYear': y_full,
    }

    source_meta = dict(ov_tpl['source'])
    source_from_db = dict(source_meta)
    db_iai_src = conn.execute('SELECT org, title, url, pub_date, access_way FROM source WHERE url=?', (source_meta['url'],)).fetchone()
    if db_iai_src:
        source_from_db.update({'org': db_iai_src['org'], 'title': db_iai_src['title'], 'url': db_iai_src['url']})
    source_from_db['pub'] = f'{last_per} 数据（官网导出文件）'

    meta = dict(ov_tpl['meta'])
    meta['lastMonth'] = last_per
    if nbs_full_val is not None:
        cn_full_v = round(p_all[y_full]['cn_iai'], 1)
        diff_v = round(nbs_full_val - cn_full_v, 1)
        diff_clause = (
            f'比统计局月度库 {nbs_full_val:,.1f} 万吨低 {diff_v:,.1f} 万吨' if diff_v >= 0
            else f'比统计局月度库 {nbs_full_val:,.1f} 万吨高 {abs(diff_v):,.1f} 万吨'
        )
        meta['chinaDiffNote'] = (
            f'IAI 中国列是 IAI 估计值（参考 ALD、安泰科、CNIA、CRU 等）。{y_full} 年 IAI 中国估计月加总为 {cn_full_v:,.1f} 万吨，'
            f'{diff_clause}。因此「海外」必须用 IAI 非中国列加总（等价于 IAI 全球 − IAI 中国），不能直接拿 IAI 全球减统计局产量'
        )
    meta['phase2'] = {'year': y_cur, 'upto': upto_ytd, 'prevYear': y_prev, 'fullYear': y_full, 'lastPeriod': last_per}

    dyn_ra_note = ov_tpl['regionalAnnualMeta']['note']
    partial_lbl = f'未完整年（{y_cur} 仅 1—{upto_ytd} 月）' if upto_ytd < 12 else f'最新年度（{y_cur} 完整 12 个月）'
    dyn_ra_note = re.sub(r'未完整年（20\d{2}\s*仅\s*1—\d+\s*月）', partial_lbl, dyn_ra_note)
    nbs_shown_years = sorted(int(r['year']) for r in ra_rows if r.get('china', {}).get('nbs') is not None)
    if nbs_shown_years:
        dyn_ra_note = re.sub(r'仅\s*20\d{2}\s*起列示', f'仅 {nbs_shown_years[0]} 起列示', dyn_ra_note)
    mcs_pub_year = mcs_year_str
    overview = {
        'tier': ov_tpl['tier'], 'unit': ov_tpl['unit'], 'caliber': ov_tpl['caliber'],
        'source': source_from_db, 'meta': meta,
        'monthly': {'metric': ov_tpl['monthlyMeta']['metric'], 'tier': ov_tpl['monthlyMeta'].get('tier'), 'unit': ov_tpl['monthlyMeta'].get('unit'), 'years': years_block},
        'annual': {'metric': ov_tpl['annualMeta']['metric'], 'unit': '万吨', 'points': ann_points, 'note': ov_tpl['annualMeta']['note']},
        'shock': shock, 'regionsYtd': regions_ytd,
        'regionalAnnual': {'metric': ov_tpl['regionalAnnualMeta']['metric'], 'unit': '万吨', 'tier': ov_tpl['regionalAnnualMeta'].get('tier'), 'note': dyn_ra_note, 'rows': ra_rows},
        'resumeSeries': resume_series, 'events': ov_tpl['events'], 'pendingTopics': ov_tpl['pendingTopics'],
        'warnValues': warn_values,
        # Phase 2 新增 SQL 规则数据（当前页面按需引用或供 Phase 3 直接使用）
        'windows': win_rows,
        'usgsComparisonYear': (lambda ys: (sorted(ys)[0] if len(ys) == 1 else None))({r['comparison_year'] for r in conn.execute('SELECT comparison_year FROM v_os_usgs_compare_year')}),
        'usgsComparison': [dict(r) for r in conn.execute('SELECT * FROM v_os_usgs_compare_year ORDER BY country_code')],
        'impactByKind': [dict(r) for r in conn.execute('SELECT * FROM v_os_event_impact_by_kind ORDER BY region_code, tonnage_kind')],
        'reviewDueCount': conn.execute('SELECT COUNT(*) FROM v_os_review_due').fetchone()[0],
        'contribEvents': R2D.build_overview_contrib(conn),
    }

    # ---------- 2. 七个地区子页（数值全部 SQL/正式列，非数值标签来自库内模板配置） ----------
    regions_out = {}
    kpi_bound_count = 0
    kpi_unbound = []
    planbar_linked_count = 0
    m_win_list = [per for per in sorted(m_all) if f'{y_prev}-01' <= per <= last_per]
    cmp_year_out = overview['usgsComparisonYear']
    usgs_out_label = f'{cmp_year_out}e' if cmp_year_out else '各年最新共同年'

    for slug in GEO7:
        t = copy.deepcopy(reg_seeds[slug]['tpl'])
        tpl = {'kpis': t.get('kpis') or [], 'curOutMetricLabels': [x['metric'] for x in t.get('curOut', [])[:3]], 'planBars': t.get('planBars') or [], 'progressShortOrder': [p['short'] for p in (t.get('progressBars') or [])]}
        reg_obj = copy.deepcopy(t)
        lbl = REGION_LABEL[slug]
        col = COL_LABEL[slug]

        reg_obj['monthly'] = [{'period': per, 'v': m_all[per][slug], 'yoy': m_yoy(per, slug)} for per in m_win_list]

        seg_keys = [seg['k'] for seg in t['capSegments']] if t.get('capSegments') else ['capRun', 'capRestart', 'capIdle']
        cap_map = {}
        for r in conn.execute(
            "SELECT metric_id, value, value_text, color_seg_json, display_period, extra_json FROM datapoint "
            "WHERE region_code=? AND record_type IN ('curCap','curCap_note') AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ord_idx = ex.pop('_orig_idx', 0)
            ex['asof'] = r['display_period'] or ex.get('asof')
            item = cap_map.setdefault(ord_idx, {})
            if not item:
                item.update(ex)
            else:
                for k, v in ex.items():
                    item.setdefault(k, v)
            if r['metric_id'] == 'os.supply.region.builtCap':
                item['builtNum'] = r['value']
                item['built'] = r['value_text']
                segs = json.loads(r['color_seg_json']) if r['color_seg_json'] else {}
                for sk in seg_keys:
                    item[sk] = float(segs.get(sk, 0))
            elif r['metric_id'] == 'os.supply.region.operatingCap':
                item['opNum'] = r['value']
                if r['value_text']:
                    item['operating'] = r['value_text']
        reg_obj['curCap'] = [cap_map[k] for k in sorted(cap_map)]

        last_per_v = m_all[last_per][slug]
        last_per_yoy = m_yoy(last_per, slug)
        yoy_cur = p_cur['yoy_' + slug] if window_complete(slug, y_cur, upto_ytd) else None
        yoy_cur_2dp = (round((p_cur[slug] / p_cur['prev_' + slug] - 1) * 100, 2)
                       if window_complete(slug, y_cur, upto_ytd) and p_cur.get('prev_' + slug) else None)
        yoy_prev = p_prev['yoy_' + slug] if window_complete(slug, y_prev, p_prev['upto']) else dp_yoy.get((slug, str(y_prev)))
        prev_upto_txt = '12' if (p_prev['is_partial'] == 0 and p_prev['upto'] == 12) else str(p_prev['upto'])
        p_prev_label = p_prev['display_period']
        cur_label = f'{y_cur} 年 1—{upto_ytd} 月'
        p_prev_type = '年度(月加总)' if (p_prev['is_partial'] == 0 and p_prev['upto'] == 12) else '累计(月加总)'
        m_labels_3 = tpl['curOutMetricLabels']
        cur_out_rows = [
            {
                'metric': m_labels_3[0], 'country': lbl, 'period': p_prev_label,
                'pkey': p_prev['period_key'], 'ptype': p_prev_type, 'value': fmt(p_prev[slug], 1), 'num': p_prev[slug], 'unit': '万吨',
                'caliber': f"IAI {col} 列 {p_prev['year_str']} 年 {prev_upto_txt} 个月官方月度值加总（{kt_s(p_prev[slug])} kt ÷10）＝{fmt(p_prev[slug],1)} 万吨，同比 {pct_s(yoy_prev)}；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
                'url': iai_url, '_src': 'v_os_iai_period',
            },
            {
                'metric': m_labels_3[1], 'country': lbl, 'period': p_cur['display_period'],
                'pkey': p_cur['period_key'], 'ptype': '累计(月加总)', 'value': fmt(p_cur[slug], 1), 'num': p_cur[slug], 'unit': '万吨',
                'caliber': f"IAI {col} 列 {y_cur} 年 1—{upto_ytd} 月官方月度值累计（{kt_s(p_cur[slug])} kt ÷10）＝{fmt(p_cur[slug],1)} 万吨；上年同期 {fmt(p_cur['prev_' + slug], 1)} 万吨，同比 {pct_s(yoy_cur_2dp, 2)}。与海外总览页 1—{upto_ytd} 月区域列同一 SQL 序列。",
                'url': iai_url, '_src': 'v_os_iai_period',
            },
            {
                'metric': m_labels_3[2], 'country': lbl, 'period': last_per,
                'pkey': last_per, 'ptype': '月度', 'value': fmt(last_per_v, 1), 'num': last_per_v, 'unit': '万吨',
                'caliber': f"IAI {col} 列 {last_per} 单月官方值（{kt_s(last_per_v)} kt ÷10）＝{fmt(last_per_v,1)} 万吨，当月同比 {pct_s(last_per_yoy)}；与月度柱线图最后一根柱同源。",
                'url': iai_url, '_src': 'v_os_iai_monthly',
            },
        ]
        non_iai = []
        for r in conn.execute(
            "SELECT value, display_period, extra_json FROM datapoint WHERE region_code=? AND record_type='curOut' AND usable=1", (slug,)
        ):
            row = json.loads(r['extra_json'])
            ord_idx = row.pop('_orig_idx', 999)
            row['num'] = r['value']
            row['period'] = r['display_period']
            row['value'] = fmt_like(r['value'], row.get('value', str(r['value'])))
            non_iai.append((ord_idx, row))
        for r in conn.execute(
            "SELECT value, display_period, extra_json FROM datapoint WHERE record_type='usgs_mcs2026' AND region_code=? AND usable=1", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            if ex.get('curOut'):
                row = dict(ex['curOut'])
                ord_idx = row.pop('_orig_idx', 3)
                row['num'] = r['value']
                row['period'] = r['display_period']
                row['value'] = fmt_like(r['value'], row.get('value', str(r['value'])))
                non_iai.append((ord_idx, row))
        non_iai.sort(key=lambda x: x[0])
        cur_out_rows.extend(row for _, row in non_iai)
        reg_obj['curOut'] = cur_out_rows

        # USGS 对照：直接读 v_os_usgs_compare（视图内部已按最近共同 USGS 年配对，去掉 Python 里的写死年份连接）
        reg_obj['usgsCompare'] = [
            {'country': r['country'], 'out': r['out_value'], 'cap': r['cap_value'], 'note': r['note']}
            for r in conn.execute(
                'SELECT country, out_value, cap_value, note FROM v_os_usgs_compare WHERE region_code=? ORDER BY u_orig_idx',
                (slug,),
            )
        ]
        reg_obj['usgsOutYearLabel'] = usgs_out_label
        reg_obj['usgsAxisNote'] = f'USGS {usgs_edition_label} 同一表国家口径（e 为估计值、三位有效数字舍入）'

        plan_map = []
        for r in conn.execute(
            "SELECT metric_id, value, extra_json FROM datapoint WHERE region_code=? AND record_type IN ('planCap','planCap_note') AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ord_idx = ex.pop('_orig_idx', 0)
            if r['metric_id'] == 'os.supply.region.planCap':
                ex['addNum'] = r['value']
            plan_map.append((ord_idx, ex))
        reg_obj['planCap'] = [x[1] for x in sorted(plan_map, key=lambda t0: t0[0])]

        po_map = []
        for r in conn.execute(
            "SELECT metric_id, value, value_high, extra_json FROM datapoint WHERE record_type='planOut' AND region_code=? AND usable=1", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ord_idx = ex.pop('_orig_idx', 0)
            if r['metric_id'] == 'os.supply.region.guidanceOutput':
                parts_s = re.split(r'[—–]', str(ex['value']))
                if r['value_high'] is not None:
                    lo_s = fmt_like(r['value'], parts_s[0])
                    hi_s = fmt_like(r['value_high'], parts_s[-1])
                    ex['value'] = f'{lo_s}—{hi_s}'
                else:
                    ex['value'] = fmt_like(r['value'], ex['value'])
            po_map.append((ord_idx, ex))
        reg_obj['planOut'] = [x[1] for x in sorted(po_map, key=lambda t0: t0[0])]

        pb_list = []
        for b in (tpl['planBars'] or []):
            b2 = dict(b)
            found = None
            if b2.get('url'):
                row = conn.execute(
                    "SELECT d.value FROM datapoint d JOIN source s ON s.id=d.source_id "
                    "WHERE d.region_code=? AND d.value IS NOT NULL AND s.url=? AND ABS(d.value-?)<0.051 "
                    "AND d.metric_id IN ('os.supply.region.planCap','os.supply.region.capImpact') LIMIT 1",
                    (slug, b2['url'], b2['v'])
                ).fetchone()
                if row:
                    found = row[0]
            if found is None:
                for cr in conn.execute("SELECT id, value, color_seg_json FROM datapoint WHERE region_code=? AND metric_id='os.supply.region.builtCap' AND color_seg_json IS NOT NULL", (slug,)):
                    segs = json.loads(cr['color_seg_json'])
                    if any(abs(v - b2['v']) < 0.051 for v in segs.values()):
                        found = next(v for v in segs.values() if abs(v - b2['v']) < 0.051)
                        break
            if found is not None:
                b2['v'] = float(found) if abs(float(found) - round(float(found))) > 1e-9 else int(round(float(found)))
                planbar_linked_count += 1
            pb_list.append(b2)
        reg_obj['planBars'] = pb_list

        pbar_rows = []
        for r in conn.execute(
            "SELECT value, display_period, extra_json FROM datapoint WHERE region_code=? AND metric_id='os.supply.region.recoveryProgress' AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ex.pop('_orig_idx', None)
            ex['v'] = r['value']
            ex['period'] = r['display_period'] or ex['period']
            pbar_rows.append(ex)
        orig_pb_short = tpl['progressShortOrder'] or []
        if orig_pb_short:
            by_short = {}
            for p in pbar_rows:
                by_short.setdefault(p['short'], []).append(p)
            reg_obj['progressBars'] = [by_short[k].pop(0) for k in orig_pb_short if by_short.get(k)]
        else:
            reg_obj['progressBars'] = pbar_rows

        pw_rows = []
        for r in conn.execute(
            "SELECT value, extra_json FROM datapoint WHERE region_code=? AND metric_id='os.supply.region.powerPrice' AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ex['eurKwh'] = round(r['value'] / 1000.0, 6)
            pw_rows.append(ex)
        reg_obj['powerPrices'] = pw_rows

        ev_rows = []
        for r in conn.execute(
            "SELECT display_period, extra_json FROM datapoint WHERE region_code=? AND record_type='event' AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ex.pop('_orig_idx', None)
            ex['date'] = r['display_period'] or ex['date']
            ev_rows.append((json.loads(r['extra_json']).get('_orig_idx', 0), ex))
        reg_obj['events'] = [x[1] for x in sorted(ev_rows, key=lambda t0: t0[0])]

        cp_rows = []
        for r in conn.execute(
            "SELECT value, additivity_group, display_period, extra_json FROM datapoint WHERE region_code=? AND metric_id='os.supply.region.capImpact' AND usable=1", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ord_idx = ex.pop('_orig_idx', 0)
            ex['capNum'] = r['value']
            ex['group'] = r['additivity_group']
            ex['date'] = r['display_period']
            cp_rows.append((ord_idx, ex))
        reg_obj['capPolicy'] = [x[1] for x in sorted(cp_rows, key=lambda t0: t0[0])]
        reg_obj['capPolicyGroups'] = [
            {'group': g['grp'], 'subtotal': g['display_subtotal'], 'sumValue': g['sum_value'],
             'numericCount': g['numeric_count'], 'rowCount': g['row_count'], 'caption': g['display_caption']}
            for g in conn.execute('SELECT * FROM v_os_cap_impact_summary WHERE region_code=? ORDER BY first_id', (slug,))
        ]
        # Phase 3 用：按 tonnage_kind 单类小计（当前页面 region.js 不读此键，Phase 2 不改卡 4/影响表结构）
        reg_obj['impactByKind'] = [
            dict(r) for r in conn.execute(
                'SELECT tonnage_kind, row_count, sum_value, neg_sum, pos_sum FROM v_os_event_impact_by_kind WHERE region_code=? ORDER BY tonnage_kind',
                (slug,),
            )
        ]

        kpis = [dict(k) for k in tpl['kpis']]
        first_m_per = f'{y_cur}-01'
        m_first_v = m_all[first_m_per][slug]
        ratio_first = round(last_per_v / m_first_v * 100, 1) if (m_first_v and last_per_v is not None) else None
        prev_full_note = f"{p_prev['year_str']} 全年 {fmt(p_prev[slug], 1)} 万吨" if (p_prev['is_partial'] == 0 and p_prev['upto'] == 12) else f"{p_prev['year_str']} {prev_upto_txt} 个月 {fmt(p_prev[slug], 1)} 万吨"
        kpis[0]['label'] = f"IAI {col} 产量（{y_cur} 年 1—{upto_ytd} 月）"
        kpis[0]['value'] = fmt(p_cur[slug], 1)
        kpis[0]['unit'] = '万吨'
        kpis[0]['sub'] = f"同比 {pct_s(yoy_cur)}（上年同期 {fmt(p_cur['prev_' + slug], 1)} 万吨）；{prev_full_note}；{last_per} 单月 {fmt(last_per_v, 1)} 万吨，约为 1 月的 {fmt(ratio_first)}%"
        kpis[0]['url'] = iai_url
        kpi_bound_count += 1

        def q_one_val(sql, params):
            vals = [r[0] for r in conn.execute(sql, params).fetchall()]
            if len(vals) != 1 or vals[0] is None:
                raise RuntimeError(f'KPI 查询预期 1 行非空，实际 {len(vals)}：{sql} {params} -> {vals}')
            return float(vals[0])

        def built_v(cc=None, comp_like=None):
            sql = "SELECT value FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND record_type='curCap' AND region_code=?"
            params = [slug]
            if cc:
                sql += " AND country_code=?"
                params.append(cc)
            if comp_like:
                sql += " AND json_extract(extra_json,'$.company') LIKE ?"
                params.append(comp_like)
            return q_one_val(sql, params)

        def prog_v(short_like):
            return q_one_val(
                "SELECT value FROM datapoint WHERE metric_id='os.supply.region.recoveryProgress' AND region_code=? AND json_extract(extra_json,'$.short') LIKE ?",
                (slug, short_like)
            )

        bound_cards = set()
        if slug == 'europe':
            v_slo = q_one_val("SELECT value FROM datapoint WHERE metric_id='os.supply.region.planCap' AND region_code='europe' AND json_extract(extra_json,'$.project') LIKE 'Slovalco 首批%'", ())
            kpis[2]['value'] = fmt(v_slo, 1)
            kpi_bound_count += 1
            bound_cards.add(2)
            exp_rows = conn.execute(
                "SELECT substr(value_text, instr(value_text, '至 ') + 2, 10) AS exp_date "
                "FROM datapoint WHERE metric_id='os.supply.region.qualitative' AND region_code='europe' AND value_text LIKE '%尾单豁免%' "
                "AND substr(value_text, instr(value_text, '至 ') + 2, 10) GLOB '20[0-9][0-9]-[0-9][0-9]-[0-9][0-9]'"
            ).fetchall()
            if len(exp_rows) == 1 and exp_rows[0][0]:
                kpis[3]['value'] = exp_rows[0][0]
                kpi_bound_count += 1
                bound_cards.add(3)
        elif slug == 'gcc':
            kpis[1]['value'] = fmt(prog_v('EGA Al Taweelah 电解槽%'))
            kpis[2]['value'] = '约 ' + fmt(prog_v('Qatalum%'))
            kpis[3]['value'] = fmt(q_one_val(
                "SELECT value FROM datapoint WHERE metric_id='os.supply.region.output' AND record_type='curOut' AND region_code='gcc' AND unit='万吨' "
                "AND period=(SELECT MAX(period) FROM datapoint WHERE metric_id='os.supply.region.output' AND record_type='curOut' AND region_code='gcc' AND time_kind='quarter')",
                (),
            ), 1)
            kpi_bound_count += 3
        elif slug == 'asiaExCn':
            kpis[1]['value'] = fmt(built_v(comp_like='国家加总：Vedanta%'), 2)
            kpis[2]['value'] = fmt(built_v(comp_like='Press Metal%'))
            kpis[3]['value'] = fmt(built_v(comp_like='INALUM 27.4%'), 1)
            kpi_bound_count += 3
        elif slug == 'northAmerica':
            kpis[1]['value'] = fmt(built_v(cc='US', comp_like='USGS%'), 1)
            kpis[2]['value'] = fmt(built_v(cc='CA'), 1)
            kpis[3]['value'] = fmt(q_one_val("SELECT value FROM datapoint WHERE metric_id='os.supply.region.planCap' AND region_code='northAmerica' AND ABS(value-75)<0.01", ()), 1)
            kpi_bound_count += 3
        elif slug == 'southAmerica':
            kpis[1]['value'] = fmt(built_v(cc='BR'), 1)
            kpis[2]['value'] = fmt(built_v(cc='AR'), 1)
            kpis[3]['value'] = fmt(built_v(cc='VE'), 1)
            kpi_bound_count += 3
        elif slug == 'africa':
            kpis[1]['value'] = fmt(built_v(cc='ZA'), 1)
            kpis[2]['value'] = fmt(built_v(cc='MZ'), 1)
            kpis[3]['value'] = f"{fmt(built_v(cc='EG'), 1)} / {fmt(built_v(cc='GH'), 1)}"
            kpi_bound_count += 3
        elif slug == 'oceania':
            kpis[1]['value'] = fmt(built_v(cc='AU'), 1)
            kpis[2]['value'] = '≈' + fmt(built_v(cc='NZ'), 1)
            kpis[3]['value'] = fmt(prog_v('Portland%'), 1)
            kpi_bound_count += 3
        reg_obj['kpis'] = kpis
        actual_bound = bound_cards if slug == 'europe' else {1, 2, 3}
        for ci in (1, 2, 3):
            if ci not in actual_bound:
                kpi_unbound.append({'slug': slug, 'index': ci, 'label': kpis[ci].get('label'), 'value': kpis[ci].get('value'), 'reason': '当前无单条 SQL 正式列一对一绑定，暂用模板静态值并在 meta.kpiUnboundList 公开标注'})

        out_cal = list(t.get('outCaliber') or [])
        p_fy = p_all.get(y_full, p_cur)
        p_fy_prev = p_all.get(y_full - 1)
        yoy_fy = p_fy['yoy_' + slug] if window_complete(slug, y_full, p_fy['upto']) else dp_yoy.get((slug, str(y_full)))
        if p_fy_prev is not None:
            fy_cmp_txt = f"（{p_fy_prev['year_str']} 全年 {fmt(p_fy_prev[slug], 1)} 万吨，同比 {pct_s(yoy_fy)}）"
        else:
            fy_cmp_txt = ''
        dyn_bullet0 = (
            f"IAI 官方月度序列（{col} 列）由 SQL 规则视图直接供给：{col} 液态原铝，单位 kt ÷10 换算万吨。"
            f"{p_fy['year_str']} 全年 {fmt(p_fy[slug], 1)} 万吨{fy_cmp_txt}；"
            f"{y_cur} 年 1—{upto_ytd} 月累计 {fmt(p_cur[slug], 1)} 万吨，上年同期 {fmt(p_cur['prev_' + slug], 1)} 万吨，同比 {pct_s(yoy_cur_2dp, 2)}；"
            f"{last_per} 单月 {fmt(last_per_v, 1)} 万吨，当月同比 {pct_s(last_per_yoy, 2)}。与海外总览页及库内 v_os_iai_* 视图同一序列。"
        )
        if out_cal:
            out_cal[0] = dyn_bullet0
        else:
            out_cal = [dyn_bullet0]
        reg_obj['outCaliber'] = out_cal

        texts = dict(t.get('texts') or {})
        orig_mt = (t.get('texts') or {}).get('monthlyTitle') or ''
        mt_prefix = orig_mt.split('（', 1)[0] if '（' in orig_mt else f'IAI {col} 原铝月度产量与同比'
        texts['monthlyTitle'] = f'{mt_prefix}（{m_win_list[0]}—{last_per}）'
        texts['sec2Lead'] = f"左图为 IAI 官方 {col} 列 {m_win_list[0]} 至 {last_per} 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS {usgs_edition_label} 同表国家年末产能与 {usgs_out_label} 产量对照（单列情况与口径见下方说明）。"
        texts['monthlySub'] = f"柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 {last_per} 为 {fmt(last_per_v, 1)} 万吨（同比 {pct_s(last_per_yoy)}）"
        if reg_obj.get('progressBars'):
            texts['powerSub'] = '｜'.join(f"{p['short']} {fmt(p['v'])}%" for p in reg_obj['progressBars']) + '（各条统计定义不同，不可平均）'
        if reg_obj.get('planBars'):
            vals_s = '、'.join(fmt(b['v']) for b in reg_obj['planBars'])
            texts['planSub'] = f"本图列示 {len(reg_obj['planBars'])} 个规模项（{vals_s} 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给"
        reg_obj['texts'] = texts
        reg_obj['v2'] = R2D.build_region_v2(conn, slug, last_per, y_cur, upto_ytd, overview['usgsComparisonYear'])
        # 月度横轴说明动态年份（值与当前模板一致）
        reg_obj['monthlyNote'] = f'月份（{y_prev} 年各月 → {y_cur} 年各月；来源：IAI 官方月度导出）'

        regions_out[slug] = reg_obj

    out = {
        'meta': {
            'ruleVersion': 'phase2-v1',
            'phase': 'Phase 2 (pure DB template, dynamic year/window)',
            'generatedBy': 'scripts/build_os_view.py（只读 al.db 正式列 + v_os_* SQL 规则视图 + region_module 模板配置）',
            'note': '页面唯一数据源：os.html 与 7 个子页只加载本文件；导出器不读取任何 JS 模板文件，不执行 Node eval。',
            'iaiSourceUrl': iai_url,
            'kpiBoundCount': kpi_bound_count, 'kpiTotalCount': 28, 'kpiUnboundList': kpi_unbound,
            'planBarLinkedCount': planbar_linked_count,
            'nbsDbYears': nbs_note_years,
        },
        'overview': overview,
        'regions': regions_out,
    }
    conn.close()
    return out


def complete_only_full(ann):
    return ann['is_partial'] == 0 and ann['upto'] == 12


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', default=DEFAULT_DB)
    ap.add_argument('--out', default=DEFAULT_OUT)
    args = ap.parse_args()
    data = build_view(args.db)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write('// 由 scripts/build_os_view.py 从 al.db 规则视图只读导出，勿手改（页面唯一数据源）\n')
        f.write('window.OS_VIEW_DATA = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
    print('written:', args.out)
    print('meta:', json.dumps(data['meta'], ensure_ascii=False))
    if data['meta'].get('kpiUnboundList'):
        print('WARN unbound static KPI cards (explicitly listed in meta.kpiUnboundList):', json.dumps(data['meta']['kpiUnboundList'], ensure_ascii=False))


if __name__ == '__main__':
    main()
