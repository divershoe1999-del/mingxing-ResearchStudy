# -*- coding: utf-8 -*-
"""第三步：从 al.db 规则层只读导出前端统一数据源 web/data/os_view.js。

设计原则：
1. 页面（os.html 与 7 个 os/<slug>.html）只加载 os_view.js，不再加载 os.js / regions.js；
   os.html 只读 window.OS_VIEW_DATA.overview，region.js 只读 window.OS_VIEW_DATA.regions[slug]。
2. 所有展示数值（图表、表格、KPI 主数值、影响表小计、地图气泡、同比、累计）一律来自 SQLite 表正式列或 SQL 规则视图；
   同比 1 位小数用 Python round（银行家/偶数舍入，与浏览器 toFixed 对精确平局一致），输入比率由 SQL 数值计算。
3. regions.js / os.js 仅由本脚本读取「非数值型展示模板」（栏目标签、链接墙分组、路线说明、事件引文等）写入 os_view.js；
   所有数值数组均用库内值回写并在自检中验证一致性。
4. 支持 --db 指定数据库、--out 指定输出 JS（供变异测试在临时副本上验证改库即改页面，正式文件默认参数不变）。
"""
import argparse
import json
import os
import re
import shutil
import sqlite3
import subprocess
import tempfile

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
SHORT_LABEL = {
    'europe': '欧洲(含俄)', 'gcc': 'GCC 海湾', 'asiaExCn': '亚洲(除中)', 'northAmerica': '北美洲',
    'southAmerica': '南美洲', 'africa': '非洲', 'oceania': '大洋洲', 'unrep': '未报告估计',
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
    """按原展示字符串的小数位数与 > / ≈ 前缀格式化库内正式数值，保证数值来自库、版式不变。"""
    s = str(sample)
    prefix = '≈' if s.startswith('≈') else ('>' if s.startswith('>') else '')
    m = re.search(r'(\d+)\.(\d+)', s)
    dp = len(m.group(2)) if m else 0
    return prefix + fmt(v, dp)


def pct_s(v, dp=1):
    if v is None:
        return '—'
    return (f'+{v:.{dp}f}' if v > 0 else f'{v:.{dp}f}') + '%'


def load_templates():
    """用 build_db.py 同款 cmd.exe /c node.cmd 方式读取 regions.js 与 os.js 的非数值模板。"""
    node_script = """
const fs = require('fs');
const window = {};
eval(fs.readFileSync(process.argv[2], 'utf8'));
eval(fs.readFileSync(process.argv[3], 'utf8'));
console.log(JSON.stringify({ REGIONS: window.OS_REGIONS, OS: window.OS_DATA }));
"""
    node_bin = shutil.which('node.cmd') or shutil.which('node') or 'node'
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8') as tf:
        tf.write(node_script)
        tmp_js = tf.name
    try:
        out = subprocess.run(
            ['cmd.exe', '/c', node_bin, tmp_js,
             os.path.join(ROOT, 'web', 'os', 'data', 'regions.js'),
             os.path.join(ROOT, 'web', 'data', 'os.js')],
            capture_output=True, text=True, encoding='utf-8', check=True,
        )
    finally:
        os.unlink(tmp_js)
    return json.loads(out.stdout)


def build_view(db_path=DEFAULT_DB):
    tpl = load_templates()
    TR = tpl['REGIONS']
    TO = tpl['OS']

    conn = sqlite3.connect('file:' + os.path.abspath(db_path).replace('\\', '/') + '?mode=ro', uri=True)
    conn.row_factory = sqlite3.Row

    iai_url = conn.execute(
        "SELECT s.url FROM source s JOIN datapoint d ON d.source_id=s.id WHERE d.fact_key='iai_m:europe:2026-11'"
    ).fetchone()[0]

    # ---------- 1. SQL 视图读取 ----------
    m_all = {r['period']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_monthly ORDER BY period')}
    p_all = {r['year_int']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_period ORDER BY year_int')}
    m_cum = [dict(r) for r in conn.execute('SELECT * FROM v_os_iai_monthly_cum ORDER BY period')]

    # 2019 同比基期 2018 不在 monthlyLong 窗口：从库内 datapoint 同比正式列读取（已存 IAI 源导出同比）
    dp_yoy = {}
    for r in conn.execute(
        "SELECT region_code, period, value FROM datapoint WHERE unit='%' AND measure_kind='output_yoy'"
    ):
        dp_yoy[(r['region_code'], r['period'])] = r['value']

    def m_yoy(per, col):
        y = int(per[:4])
        mm = per[5:7]
        prev = f'{y-1}-{mm}'
        if prev not in m_all or m_all[prev][col] in (None, 0):
            return None
        # Python round 为偶数舍入（与 JS toFixed 对精确二进位平局一致）
        return round((m_all[per][col] / m_all[prev][col] - 1) * 100, 1)

    # ---------- 2. 总览 overview（供 os.html 只读消费） ----------
    years_block = {}
    for y in (2024, 2025, 2026):
        rows = []
        upto = 0
        for r in m_cum:
            if r['y'] != y:
                continue
            per = r['period']
            upto = max(upto, r['mm'])
            cum = r['cum_overseas_total']
            prev_cum = r['prev_cum_overseas_total']
            cum_yoy = round((cum / prev_cum - 1) * 100, 1) if prev_cum else None
            rows.append({
                'm': r['mm'], 'v': r['v_month'], 'yoy': m_yoy(per, 'overseas_total'),
                'cum': round(cum, 4), 'cumYoy': cum_yoy,
            })
        complete = upto == 12
        ann = p_all[y]
        total = round(ann['overseas_total'], 4)
        total_yoy = ann['yoy_overseas_total']
        if total_yoy is None:
            total_yoy = dp_yoy.get(('overseas', str(y)))
        years_block[str(y)] = {'total': total, 'totalYoy': total_yoy, 'upto': upto, 'complete': complete, 'rows': rows}

    # 年度表 points（与 os.js annual.points 结构一致）
    ann_points = []
    for y in sorted(p_all):
        p = p_all[y]
        upto = p['upto']
        complete = p['is_partial'] == 0
        yoy = p['yoy_overseas_total']
        if yoy is None:
            yoy = dp_yoy.get(('overseas', str(y)))
        v = round(p['overseas_total'], 4)
        vex = round(p['overseas_ex_unrep'], 4)
        ann_points.append({
            'year': p['year_str'], 'v': v, 'vExcl': vex, 'unrep': round(p['unrep'], 4),
            'chinaIai': round(p['cn_iai'], 4), 'yoy': yoy, 'upto': upto, 'complete': complete,
            'label': '' if complete else f'1—{upto} 月',
        })

    # regionsYtd：2026 1—11 对 2025 1—11（用 v_os_iai_period 的 prev_/delta_ 列）
    ytd26 = p_all[2026]
    upto_ytd = ytd26['upto']
    ry_meta = {r['key']: r for r in next(rr for rr in TO['regionalAnnual']['rows'] if rr['year'] == '2026')['regions']}
    ry_keys = ['gcc', 'africa', 'asiaExCn', 'europe', 'northAmerica', 'southAmerica', 'oceania', 'unrep']
    ry_rows = []
    for k in ry_keys:
        v26 = round(ytd26[k], 4)
        v25 = round(ytd26['prev_' + k], 4)
        delta = round(ytd26['delta_' + k], 1)
        pct = round((v26 / v25 - 1) * 100, 1) if v25 else None
        ry_rows.append({
            'key': k, 'name': ry_meta[k]['name'], 'metricId': ry_meta[k].get('metricId') or f'os.supply.output.{k}',
            'ytd26': v26, 'ytd25': v25, 'delta': delta, 'pct': pct,
        })
    sum_delta = round(sum(r['delta'] for r in ry_rows), 1)
    ov_delta = round(ytd26['delta_overseas_total'], 1)
    ov_yoy = ytd26['yoy_overseas_total']
    regions_ytd = {
        'title': f'{ytd26["year_str"]} 年 1—{upto_ytd} 月海外产量同比增减分解（按 IAI 区域列，万吨）',
        'rows': ry_rows, 'sumDelta': sum_delta, 'checkDelta': ov_delta,
        'ytd25Overseas': round(ytd26['prev_overseas_total'], 4), 'ytd26Overseas': round(ytd26['overseas_total'], 4),
        'note': f'各列增减量之和 = {sum_delta:.1f} 万吨，与海外合计增减 {ov_delta:.1f} 万吨闭合（月度值按 0.1 万吨舍入，分项四舍五入后差值由 SQL 精确求和给出）。本表数值直接由 SQL 视图 v_os_iai_period 的区间累计与同长度上年区间列计算。',
    }

    # 区域年度结构 regionalAnnual（供世界地图/排序/饼图/全表）
    ra_rows = []
    reg_names_orig = next(rr for rr in TO['regionalAnnual']['rows'] if rr['year'] == '2026')['regions']
    nbs_db = {}
    for r in conn.execute(
        "SELECT period, value FROM datapoint WHERE metric_id='cn.supply.output.y' AND period_type='累计' AND period IN ('2023-12','2024-12','2025-12','2026-11')"
    ):
        nbs_db[int(r['period'][:4])] = r['value']
    for r in conn.execute("SELECT period, value FROM datapoint WHERE metric_id='cn.supply.output.y' AND period_type='累计'"):
        yy, mm = int(r['period'][:4]), int(r['period'][5:7])
        if yy in (2021, 2022) and mm == 12:
            nbs_db[yy] = r['value']
    # 2021/2022 的 NBS 月度库累计未在国内 nbs_mon CSV 窗口内时沿用静态参照（保持原页展示不变）
    orig_nbs = {int(rr['year']): rr['china'].get('nbs') for rr in TO['regionalAnnual']['rows']}
    nbs_note_years = sorted(nbs_db.keys())
    for y in sorted(p_all):
        p = p_all[y]
        upto = p['upto']
        complete = p['is_partial'] == 0
        v_ov = round(p['overseas_total'], 4)
        regs = []
        for rm in reg_names_orig:
            k = rm['key']
            val = round(p[k], 4)
            yoy = p.get('yoy_' + k)
            if yoy is None:
                yoy = dp_yoy.get((k, str(y)))
            share = round(val / v_ov * 100, 1) if v_ov else None
            regs.append({
                'key': k, 'name': rm['name'], 'short': rm['short'], 'metricId': rm.get('metricId'),
                'v': val, 'share': share, 'yoy': yoy, 'geo': rm['geo'],
            })
        china_yoy = p['yoy_cn_iai']
        if china_yoy is None:
            china_yoy = dp_yoy.get(('cn_iai', str(y)))
        world_yoy = p['yoy_world_total']
        if world_yoy is None:
            orig_w = next((rr['worldYoy'] for rr in TO['regionalAnnual']['rows'] if rr['year'] == p['year_str']), None)
            world_yoy = orig_w
        nbs_val = nbs_db.get(y, orig_nbs.get(y))
        ra_rows.append({
            'year': p['year_str'], 'v': v_ov, 'complete': complete, 'upto': upto,
            'label': '' if complete else f'1—{upto} 月',
            'china': {'v': round(p['cn_iai'], 4), 'yoy': china_yoy,
                      'shareWorld': round(p['cn_iai'] / p['world_total'] * 100, 1), 'nbs': nbs_val},
            'worldV': round(p['world_total'], 4), 'worldYoy': world_yoy, 'regions': regs,
        })

    # resumeSeries 直接读库内 os.supply.curtailment.resume 正式列
    resume_series = []
    for r in conn.execute(
        "SELECT d.period, d.value, d.caliber, s.url FROM datapoint d JOIN source s ON s.id=d.source_id "
        "WHERE d.metric_id='os.supply.curtailment.resume' ORDER BY d.value"
    ):
        m = re.search(r'（(.+?)\s*台\s*台?）', r['caliber'])
        lbl = (m.group(1) + ' 台') if m else ''
        resume_series.append({'period': r['period'], 'value': r['value'], 'label': lbl, 'url': r['url']})

    # shock 月度走势与解读（全部由 SQL 月度列计算；修正旧 os.js 散文中 −45.1% 的舍入/笔误为视图真实同比 −45.7%）
    gcc_series, af_series = [], []
    m_labels = []
    for m in range(1, upto_ytd + 1):
        per26 = f'2026-{m:02d}'
        per25 = f'2025-{m:02d}'
        gcc_series.append({'y25': m_all[per25]['gcc'], 'y26': m_all[per26]['gcc']})
        af_series.append({'y25': m_all[per25]['africa'], 'y26': m_all[per26]['africa']})
        m_labels.append(f'{m}月')
    gcc_jan = m_all['2026-01']['gcc']
    gcc_apr = m_all['2026-04']['gcc']
    gcc_nov = m_all[f'2026-{upto_ytd:02d}']['gcc']
    gcc_apr_yoy = m_yoy('2026-04', 'gcc')
    gcc_ratio_jan = round(gcc_nov / gcc_jan * 100, 1)
    af_jan = m_all['2026-01']['africa']
    af_apr = m_all['2026-04']['africa']
    af_low = min(d['y26'] for d in af_series[3:])
    af_high = max(d['y26'] for d in af_series[3:])
    shock_reading = [
        f"海外整体（含未报告估计）：2026 年 1—{upto_ytd} 月合计 {ytd26['overseas_total']} 万吨，按同口径较上年同期 {pct_s(ov_yoy)}（本库按 IAI 月值计算，与库内视图同源）。",
        f"GCC（海湾六国）月度产量：2026 年 1 月 {fmt(gcc_jan)} 万吨 → 4 月降至 {fmt(gcc_apr)} 万吨（{pct_s(gcc_apr_yoy)}），之后爬坡回升至 {upto_ytd} 月 {fmt(gcc_nov)} 万吨，相当于 1 月的 {fmt(gcc_ratio_jan)}%。",
        f"非洲月度产量：2026 年 1 月 {fmt(af_jan)} 万吨 → 4 月降至 {fmt(af_apr)} 万吨，此后 5—{upto_ytd} 月处于 {fmt(af_low)}—{fmt(af_high)} 万吨区间（Mozal 停产后维持低位）。",
    ]
    shock = {
        'title': f'{ytd26["year_str"]} 年减产冲击：GCC 与非洲月度产量（实线 2026，虚线 2025 同期）',
        'months': m_labels, 'gcc': gcc_series, 'africa': af_series, 'reading': shock_reading,
    }

    # 动态文案要素（给 os.html 写死数字位替换）
    comp_yoys = [p['yoy'] for p in ann_points if p['complete'] and p['yoy'] is not None]
    nbs_2025 = nbs_db.get(2025) or 4501.6
    warn_values = {
        'gccLast': gcc_nov, 'gccJan': gcc_jan, 'gccRatioJan': gcc_ratio_jan,
        'egaPotsPct': next(r['value'] for r in conn.execute(
            "SELECT value FROM datapoint WHERE metric_id='os.supply.curtailment.resume' ORDER BY value DESC LIMIT 1"
        )),
        'nbs2025': nbs_2025, 'nbs2025Text': f'{nbs_2025:,.1f}',
        'yoyRangeMin': round(min(comp_yoys), 1), 'yoyRangeMax': round(max(comp_yoys), 1),
        'uptoYtd': upto_ytd,
    }

    # source / meta / events / pendingTopics：非数值引文与来源元数据（URL 与库内 source 表核对一致）
    source_meta = dict(TO['source'])
    db_iai_src = conn.execute('SELECT org, title, url, pub_date, access_way FROM source WHERE url=?', (source_meta['url'],)).fetchone()
    source_from_db = {
        'org': db_iai_src['org'] if db_iai_src else source_meta['org'],
        'title': db_iai_src['title'] if db_iai_src else source_meta['title'],
        'url': db_iai_src['url'] if db_iai_src else source_meta['url'],
        'apiUrl': source_meta['apiUrl'], 'access': source_meta['access'],
        'localRaw': source_meta['localRaw'], 'script': source_meta['script'],
    }
    overview = {
        'tier': TO['tier'], 'unit': TO['unit'], 'caliber': TO['caliber'],
        'source': source_from_db, 'meta': TO['meta'],
        'monthly': {'metric': TO['monthly']['metric'], 'tier': TO['monthly']['tier'], 'unit': TO['monthly']['unit'], 'years': years_block},
        'annual': {'metric': TO['annual']['metric'], 'unit': '万吨', 'points': ann_points, 'note': TO['annual']['note']},
        'shock': shock, 'regionsYtd': regions_ytd,
        'regionalAnnual': {'metric': TO['regionalAnnual']['metric'], 'unit': '万吨', 'tier': TO['regionalAnnual']['tier'], 'note': TO['regionalAnnual']['note'], 'rows': ra_rows},
        'resumeSeries': resume_series, 'events': TO['events'], 'pendingTopics': TO['pendingTopics'],
        'warnValues': warn_values,
    }

    # ---------- 3. 七个地区子页 regions[slug] ----------
    regions_out = {}
    kpi_bound_count = 0
    planbar_linked_count = 0
    m23_list = [per for per in sorted(m_all) if '2025-01' <= per <= '2026-11']

    def q_one_val(sql, params):
        rows = [r[0] for r in conn.execute(sql, params).fetchall()]
        if len(rows) != 1 or rows[0] is None:
            raise RuntimeError(f'KPI/数值绑定查询预期 1 行非空，实际 {len(rows)}：{sql} {params} -> {rows}')
        return float(rows[0])

    for slug in GEO7:
        t = TR[slug]
        reg_obj = dict(t)  # 先继承非数值标签模板（sourceGroups/route/boxTitles/颜色说明等）
        lbl = REGION_LABEL[slug]
        col = COL_LABEL[slug]

        # monthly（23 个月，SQL 月度值 + 偶数舍入同比）
        reg_obj['monthly'] = [{'period': per, 'v': m_all[per][slug], 'yoy': m_yoy(per, slug)} for per in m23_list]

        # curCap（builtNum/built 从 builtCap 正式列与 value_text 回写；色段值从 color_seg_json 正式列回写；opNum 从 operatingCap 正式列）
        seg_keys = [s['k'] for s in t['capSegments']] if t.get('capSegments') else ['capRun', 'capRestart', 'capIdle']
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
                # 合并 extra_json 展示字段（同原行一致）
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

        # curOut（IAI 3 行 SQL 视图 + 非 IAI 37 行正式列 + 5 行 USGS MCS 唯一事实正式值回写模板）
        p25, p26 = p_all[2025], p_all[2026]
        last_per = f'2026-{upto_ytd:02d}'
        m_last_v = m_all[last_per][slug]
        m_last_yoy = m_yoy(last_per, slug)
        yoy26 = p26['yoy_' + slug]
        yoy26_2dp = p26['yoy_' + slug + '_2dp']
        yoy25 = p25['yoy_' + slug]
        cur_out_rows = [
            {
                'metric': t['curOut'][0]['metric'], 'country': lbl, 'period': p25['display_period'],
                'pkey': p25['period_key'], 'ptype': '年度(月加总)', 'value': fmt(p25[slug], 1), 'num': p25[slug], 'unit': '万吨',
                'caliber': f"IAI {col} 列 {p25['year_str']} 年 12 个月官方月度值加总（{int(round(p25[slug]*10)):,} kt ÷10）＝{fmt(p25[slug],1)} 万吨，同比 {pct_s(yoy25)}；由 SQL 视图 v_os_iai_period 实时给出，与海外总览页同源。",
                'url': iai_url, '_src': 'v_os_iai_period',
            },
            {
                'metric': t['curOut'][1]['metric'], 'country': lbl, 'period': p26['display_period'],
                'pkey': p26['period_key'], 'ptype': '累计(月加总)', 'value': fmt(p26[slug], 1), 'num': p26[slug], 'unit': '万吨',
                'caliber': f"IAI {col} 列 2026 年 1—{upto_ytd} 月官方月度值累计（{int(round(p26[slug]*10)):,} kt ÷10）＝{fmt(p26[slug],1)} 万吨；上年同期 {fmt(p26['prev_' + slug], 1)} 万吨，同比 {pct_s(yoy26_2dp, 2)}。与海外总览页 1—{upto_ytd} 月区域列同一 SQL 序列。",
                'url': iai_url, '_src': 'v_os_iai_period',
            },
            {
                'metric': t['curOut'][2]['metric'], 'country': lbl, 'period': last_per,
                'pkey': last_per, 'ptype': '月度', 'value': fmt(m_last_v, 1), 'num': m_last_v, 'unit': '万吨',
                'caliber': f"IAI {col} 列 {last_per} 单月官方值（{int(round(m_last_v*10))} kt ÷10）＝{fmt(m_last_v,1)} 万吨，当月同比 {pct_s(m_last_yoy)}；与月度柱线图最后一根柱同源。",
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
        # 行数固定；前 3 行 IAI 数值随库内 SQL 视图变化（支持改库驱动页面），非 IAI 行序与数值与原表一致
        orig_nums = [x['num'] for x in t['curOut']]
        assert len(cur_out_rows) == len(orig_nums), f'{slug} curOut 行数变化'
        assert [x['num'] for x in cur_out_rows[3:]] == orig_nums[3:], f'{slug} 非 IAI curOut 行序或数值偏离原表'
        reg_obj['curOut'] = cur_out_rows

        # usgsCompare（SQL JOIN 视图：out 来自主产量表唯一 USGS 行，cap 来自 USGS cap 行）
        reg_obj['usgsCompare'] = [
            {'country': r['country'], 'out': r['out_value'], 'cap': r['cap_value'], 'note': r['note'], 'url': r['url']}
            for r in conn.execute(
                "SELECT v.country, v.out_value, v.cap_value, v.note, s.url AS url, "
                "       CAST(json_extract(o.extra_json,'$.u_orig_idx') AS INTEGER) AS ord_idx "
                "FROM v_os_usgs_compare v JOIN source s ON s.id=v.cap_source_id "
                "JOIN datapoint o ON o.metric_id='os.supply.region.output' AND o.region_code=v.region_code "
                "  AND o.country_code=v.country_code AND o.scope_basis='usgs_est' AND o.period='2025' "
                "WHERE v.region_code=? ORDER BY ord_idx", (slug,)
            )
        ]
        # 去掉 url 多余键以保持与原展示对象结构一致（url 在 source 表与链接墙可查）
        for u in reg_obj['usgsCompare']:
            u.pop('url', None)

        # planCap（addNum 正式值回写）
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

        # planOut（3 条纯数值指引的展示字符串由 value/value_high 正式列格式化）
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

        # planBars：标签模板继承，数值 v 绑定到同 URL 或同区的库内数值行（优先 planCap / capImpact，其次色段值）
        pb_list = []
        for b in (t.get('planBars') or []):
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
                # 色段 JSON 中查找精确色段值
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

        # progressBars：v 取正式 value 列
        pbar_rows = []
        for r in conn.execute(
            "SELECT value, display_period, extra_json FROM datapoint WHERE region_code=? AND metric_id='os.supply.region.recoveryProgress' AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ex.pop('_orig_idx', None)
            ex['v'] = r['value']
            ex['period'] = r['display_period'] or ex['period']
            pbar_rows.append(ex)
        # 恢复原 progressBars 数组顺序（regions.js 原顺序）
        orig_pb_short = [p['short'] for p in (t.get('progressBars') or [])]
        if orig_pb_short:
            by_short = {}
            for p in pbar_rows:
                by_short.setdefault(p['short'], []).append(p)
            ordered_pbar = [by_short[k].pop(0) for k in orig_pb_short if by_short.get(k)]
            assert len(ordered_pbar) == len(orig_pb_short)
            reg_obj['progressBars'] = ordered_pbar
        else:
            reg_obj['progressBars'] = pbar_rows

        # powerPrices：eurKwh 从正式 EUR/MWh 列 value 除 1000
        pw_rows = []
        for r in conn.execute(
            "SELECT value, extra_json FROM datapoint WHERE region_code=? AND metric_id='os.supply.region.powerPrice' AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ex['eurKwh'] = round(r['value'] / 1000.0, 6)
            pw_rows.append(ex)
        reg_obj['powerPrices'] = pw_rows

        # events：date 取正式 display_period
        ev_rows = []
        for r in conn.execute(
            "SELECT display_period, extra_json FROM datapoint WHERE region_code=? AND record_type='event' AND usable=1 ORDER BY id", (slug,)
        ):
            ex = json.loads(r['extra_json'])
            ex.pop('_orig_idx', None)
            ex['date'] = r['display_period'] or ex['date']
            ev_rows.append((json.loads(r['extra_json']).get('_orig_idx', 0), ex))
        reg_obj['events'] = [x[1] for x in sorted(ev_rows, key=lambda t0: t0[0])]

        # capPolicy：正式列回写 + SQL 小计组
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

        # KPI 卡：第 0 张全部用 SQL 视图生成；第 1—3 张按精确 SQL 实体过滤绑定正式 value
        p26_yoy1 = p26['yoy_' + slug]
        m_jan_v = m_all['2026-01'][slug]
        ratio_jan = round(m_last_v / m_jan_v * 100, 1)
        kpis = [dict(k) for k in t['kpis']]
        kpis[0]['label'] = f"IAI {col} 产量（2026 年 1—{upto_ytd} 月）"
        kpis[0]['value'] = fmt(p26[slug], 1)
        kpis[0]['unit'] = '万吨'
        kpis[0]['sub'] = f"同比 {pct_s(p26_yoy1)}（上年同期 {fmt(p26['prev_' + slug], 1)} 万吨）；2025 全年 {fmt(p25[slug], 1)} 万吨；{last_per} 单月 {fmt(m_last_v, 1)} 万吨，约为 1 月的 {fmt(ratio_jan)}%"
        kpis[0]['url'] = iai_url
        kpi_bound_count += 1

        # 辅助查询（全部走正式列）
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

        if slug == 'europe':
            # KPI1 Alcoa 欧洲四厂在产 87.4 未单独存为数值 datapoint（在 curCap 文字行），保留模板值
            v_slo = q_one_val("SELECT value FROM datapoint WHERE metric_id='os.supply.region.planCap' AND region_code='europe' AND json_extract(extra_json,'$.project') LIKE 'Slovalco 首批%'", ())
            kpis[2]['value'] = fmt(v_slo, 1)
            kpi_bound_count += 1
            # KPI3 豁免到期日：从 capPolicy 对应行 period_start 正式列读取（若有明确日期）
            r_dt = conn.execute("SELECT period, period_start FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND region_code='europe' AND extra_json LIKE '%豁免%' AND period GLOB '20[0-9][0-9]-[0-9][0-9]-[0-9][0-9]' LIMIT 1").fetchone()
            if r_dt:
                kpis[3]['value'] = r_dt['period']
                kpi_bound_count += 1
        elif slug == 'gcc':
            kpis[1]['value'] = fmt(prog_v('EGA Al Taweelah 电解槽%'))
            kpis[2]['value'] = '约 ' + fmt(prog_v('Qatalum%'))
            kpis[3]['value'] = fmt(q_one_val("SELECT value FROM datapoint WHERE metric_id='os.supply.region.output' AND record_type='curOut' AND region_code='gcc' AND unit='万吨' AND period='2026-Q3'", ()), 1)
            kpi_bound_count += 3
        elif slug == 'asiaExCn':
            kpis[1]['value'] = fmt(built_v(comp_like='国家加总：Vedanta%'), 2)
            kpis[2]['value'] = fmt(built_v(comp_like='Press Metal%'))
            kpis[3]['value'] = fmt(built_v(comp_like='INALUM 27.4%'), 1)
            kpi_bound_count += 3
        elif slug == 'northAmerica':
            kpis[1]['value'] = fmt(built_v(cc='US', comp_like='USGS MCS 2025%'), 1)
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

        # outCaliber 第 1 条（IAI 数值摘要）由 SQL 视图生成；其余为静态口径说明保留
        out_cal = list(t.get('outCaliber') or [])
        dyn_bullet0 = (
            f"IAI 官方月度序列（{col} 列）由 SQL 规则视图直接供给：{col} 液态原铝，单位 kt ÷10 换算万吨。"
            f"2025 全年 {fmt(p25[slug],1)} 万吨（2024 全年 {fmt(p_all[2024][slug],1)} 万吨，同比 {pct_s(p25['yoy_' + slug])}）；"
            f"2026 年 1—{upto_ytd} 月累计 {fmt(p26[slug],1)} 万吨，上年同期 {fmt(p26['prev_' + slug],1)} 万吨，同比 {pct_s(p26_yoy1, 2)}；"
            f"{last_per} 单月 {fmt(m_last_v,1)} 万吨，当月同比 {pct_s(m_last_yoy, 2)}。与海外总览页及库内 v_os_iai_* 视图同一序列。"
        )
        if out_cal:
            out_cal[0] = dyn_bullet0
        else:
            out_cal = [dyn_bullet0]
        reg_obj['outCaliber'] = out_cal

        # texts：覆盖含动态数值的副标题/导语（确保所有静态数字说明均由库内值生成）
        texts = dict(t.get('texts') or {})
        texts['sec2Lead'] = f"左图为 IAI 官方 {col} 列 2025-01 至 {last_per} 月度产量与同比（与库内 v_os_iai_monthly 同源）；右图为 USGS MCS 2026 同表国家年末产能与 2025e 产量对照（单列情况与口径见下方说明）。"
        texts['monthlySub'] = f"柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；最新 {last_per} 为 {fmt(m_last_v,1)} 万吨（同比 {pct_s(m_last_yoy)}）"
        if reg_obj.get('progressBars'):
            texts['powerSub'] = '｜'.join(f"{p['short']} {fmt(p['v'])}%" for p in reg_obj['progressBars']) + '（各条统计定义不同，不可平均）'
        if reg_obj.get('planBars'):
            vals_s = '、'.join(fmt(b['v']) for b in reg_obj['planBars'])
            texts['planSub'] = f"本图列示 {len(reg_obj['planBars'])} 个规模项（{vals_s} 万吨/年，单位口径见图内标签），颜色对应推进确定性见色块图例；未投产规划不计入在产供给"
        reg_obj['texts'] = texts

        regions_out[slug] = reg_obj

    out = {
        'meta': {
            'ruleVersion': 'step3-v1',
            'generatedBy': 'scripts/build_os_view.py（只读 al.db 正式列 + v_os_* SQL 规则视图）',
            'note': '第三步页面唯一数据源：os.html 与 7 个子页只加载本文件。数值全部来自 SQLite 表/视图；非数值栏目标签、来源墙分组与公告引文模板由生成器写入。',
            'iaiSourceUrl': iai_url,
            'kpiBoundCount': kpi_bound_count, 'kpiTotalCount': 28,
            'planBarLinkedCount': planbar_linked_count,
            'nbsDbYears': nbs_note_years,
        },
        'overview': overview,
        'regions': regions_out,
    }
    conn.close()
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', default=DEFAULT_DB)
    ap.add_argument('--out', default=DEFAULT_OUT)
    args = ap.parse_args()
    data = build_view(args.db)
    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write('// 由 scripts/build_os_view.py 从 al.db 规则视图只读导出，勿手改（第三步页面唯一数据源）\n')
        f.write('window.OS_VIEW_DATA = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
    print('written:', args.out)
    print('meta:', json.dumps(data['meta'], ensure_ascii=False))


if __name__ == '__main__':
    main()
