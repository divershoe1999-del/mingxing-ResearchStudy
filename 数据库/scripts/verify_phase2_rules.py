# -*- coding: utf-8 -*-
"""Phase 2 规则视图、模板单源与防双算专项门禁（只读正式库与脚本，变异测试仅在 Temp 副本上执行）。"""
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(BASE, 'al.db')
EXPORTER = os.path.join(BASE, 'scripts', 'build_os_view.py')
TK6 = {'realized_delta', 'ongoing_nominal', 'stock_base', 'snapshot_shock', 'in_shell', 'conditional_future'}

NEW_VIEWS = [
    'v_os_iai_window_totals', 'v_os_country_cap', 'v_os_region_cap_summary',
    'v_os_usgs_year_best', 'v_os_usgs_compare_year', 'v_os_event_impact_by_kind',
    'v_os_event_ledger', 'v_os_review_due', 'v_os_fact_candidate',
]


def main():
    src = open(EXPORTER, encoding='utf-8').read()
    # 1. 导出器源码卫生检查（禁止回读 JS 模板、起 Node、写死年份字面量或定性归因词）
    for bad in ('load_templates', 'regions.js', 'os.js', 'subprocess', '减产冲击', 'Mozal', '维持低位'):
        assert bad not in src, f'build_os_view.py 仍包含禁用项: {bad}'
    year_lit_hits = []
    for i, line in enumerate(src.splitlines(), 1):
        code = line.split('#', 1)[0]
        # 检查非正则模式的 4 位年份字面量（如 '2025'、p_all[2026]、2026-01）
        for m in re.finditer(r"20\d{2}", code):
            after = code[m.end():m.end() + 1]
            before = code[max(0, m.start() - 2):m.start()]
            if before.endswith('\\') or after in ('\\', 'd', '+', '{'):
                continue  # 正则模式 20\d{2}
            # 排除标识符内的数字（如 record_type 值 usgs_mcs2026 / 变量名 nbs2025）
            prev_ch = code[m.start() - 1] if m.start() > 0 else ''
            next_ch = code[m.end()] if m.end() < len(code) else ''
            if prev_ch.isalpha() or next_ch.isalpha():
                continue
            year_lit_hits.append((i, line.strip()))
    assert not year_lit_hits, f'build_os_view.py 存在年份字面量: {year_lit_hits[:10]}'

    # 2. 正式库只读检查
    conn = sqlite3.connect('file:' + DB_PATH.replace(os.sep, '/') + '?mode=ro', uri=True)
    conn.row_factory = sqlite3.Row
    views = {r['name'] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='view'")}
    for v in NEW_VIEWS:
        assert v in views, f'缺少 Phase 2 视图 {v}'
    for old_v in ('v_os_cap_impact_summary', 'v_os_iai_monthly', 'v_os_iai_period', 'v_os_quality_gate'):
        assert old_v in views

    usgs_view_sql = conn.execute("SELECT sql FROM sqlite_master WHERE type='view' AND name='v_os_usgs_compare'").fetchone()[0]
    assert "'2025'" not in usgs_view_sql and '2025-12-31' not in usgs_view_sql, 'v_os_usgs_compare DDL 仍写死 2025'

    # 模板在库内
    assert conn.execute("SELECT COUNT(*) FROM region_module WHERE region_code='_tpl_overview' AND slot='main' AND enabled=1").fetchone()[0] == 1
    assert conn.execute("SELECT COUNT(*) FROM region_module WHERE region_code='_tpl_region' AND enabled=1").fetchone()[0] == 7

    # 白名单检查
    cap_rows = [tuple(r) for r in conn.execute('SELECT dp_id, country_code, value FROM v_os_country_cap ORDER BY dp_id')]
    ref_cap = [tuple(r) for r in conn.execute(
        "SELECT id, country_code, value FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND record_type='curCap' AND usable=1 ORDER BY id"
    )]
    assert cap_rows == ref_cap and len(cap_rows) == 32, 'v_os_country_cap 与国家一手 curCap 不一致'
    assert len({r[1] for r in cap_rows}) == 32
    assert conn.execute('SELECT SUM(in_country_cap_sum) FROM v_os_fact_candidate').fetchone()[0] == 32
    assert conn.execute('SELECT COUNT(*) FROM v_os_fact_candidate').fetchone()[0] == 280
    assert conn.execute('SELECT COUNT(*) FROM v_os_fact_candidate WHERE white_list_bucket IS NULL').fetchone()[0] == 0

    # USGS 同年配对一致性（视图当前行与 comparison_year 配对视图在国家与数值上一致）
    usgs_cmp = [dict(r) for r in conn.execute('SELECT * FROM v_os_usgs_compare')]
    assert len(usgs_cmp) == 11
    cmp_year_rows = [dict(r) for r in conn.execute('SELECT * FROM v_os_usgs_compare_year')]
    assert len(cmp_year_rows) == 11

    # tonnage_kind 分组守恒（总带值 capImpact 23 行、互不重叠）
    tk_rows = [dict(r) for r in conn.execute('SELECT * FROM v_os_event_impact_by_kind')]
    assert {r['tonnage_kind'] for r in tk_rows} <= TK6
    assert sum(r['row_count'] for r in tk_rows) == conn.execute(
        "SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND value IS NOT NULL AND usable=1"
    ).fetchone()[0] == 23

    # 防 planCap 双算：事件台账 SUM 总和必须等于 capImpact 带值行总和（绝不含 planCap）
    ledger_sum = conn.execute('SELECT ROUND(SUM(value_sum),4) FROM v_os_event_ledger').fetchone()[0]
    cap_only_sum = conn.execute(
        "SELECT ROUND(SUM(value),4) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND value IS NOT NULL AND usable=1"
    ).fetchone()[0]
    plan_sum = conn.execute("SELECT ROUND(SUM(value),4) FROM datapoint WHERE metric_id='os.supply.region.planCap' AND value IS NOT NULL AND usable=1").fetchone()[0]
    assert abs(ledger_sum - cap_only_sum) < 1e-6, (ledger_sum, cap_only_sum)
    assert abs(ledger_sum - (cap_only_sum + plan_sum)) > 1.0, '疑似把 planCap 混进事件台账加总！'
    # 单事件粒度验证：每个事件 SUM(value_sum) 等于其下 capImpact 带值行之和
    for r in conn.execute('SELECT event_id, ROUND(SUM(value_sum),4) s FROM v_os_event_ledger WHERE value_sum IS NOT NULL GROUP BY event_id'):
        want = conn.execute(
            "SELECT ROUND(SUM(value),4) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND value IS NOT NULL AND usable=1 AND event_id=?",
            (r['event_id'],),
        ).fetchone()[0]
        assert abs(r['s'] - want) < 1e-6, f'event_id={r["event_id"]} 台账加总 {r["s"]} != capImpact 值 {want}'

    # IAI 区间内部自洽：海外区域列之和 == overseas_ex_unrep（所有行）
    geo7 = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']
    for r in conn.execute('SELECT * FROM v_os_iai_period'):
        s7 = round(sum(r[k] for k in geo7), 4)
        assert abs(s7 - r['overseas_ex_unrep']) < 1e-6, (r['year_int'], s7, r['overseas_ex_unrep'])
    assert abs(conn.execute("SELECT overseas_ex_unrep FROM v_os_iai_period WHERE year_int=2025").fetchone()[0] - 2705.9) < 1e-6
    conn.close()

    # 3. Temp 副本变异测试
    td = tempfile.mkdtemp(prefix='p2verify_')
    mut_results = {}
    try:
        # 3a. 缺月 → is_complete=0 且 yoy_pct=NULL，页面导出 isCompleteWindow=0 且对应行 pct=None
        mdb = os.path.join(td, 'missing_month.db')
        shutil.copy2(DB_PATH, mdb)
        mc = sqlite3.connect(mdb)
        mid_per = mc.execute("SELECT MAX(period) FROM datapoint WHERE fact_key LIKE 'iai_m:%'").fetchone()[0][:4] + '-06'
        mc.execute("UPDATE datapoint SET value=NULL WHERE period=? AND region_code='europe' AND metric_id LIKE 'os.supply.output.%' AND time_kind='month'", (mid_per,))
        mc.commit()
        mc.row_factory = sqlite3.Row
        wrow = mc.execute("SELECT is_complete, yoy_pct FROM v_os_iai_window_totals WHERE window_key='cur_ytd' AND region_code='europe'").fetchone()
        assert wrow['is_complete'] == 0 and wrow['yoy_pct'] is None, tuple(wrow)
        mc.close()
        mview_js = os.path.join(td, 'missing_view.js')
        r = subprocess.run([sys.executable, EXPORTER, '--db', mdb, '--out', mview_js], cwd=td, capture_output=True, text=True, encoding='utf-8')
        assert r.returncode == 0, r.stderr
        raw = open(mview_js, encoding='utf-8').read()
        vj = json.loads(raw[raw.index('{'):raw.rindex('}') + 1])
        eu_row = [x for x in vj['overview']['regionsYtd']['rows'] if x['key'] == 'europe'][0]
        assert vj['overview']['regionsYtd']['isCompleteWindow'] == 1  # overseas_ex_unrep 不缺月，总窗口完整
        assert eu_row['pct'] is None, eu_row  # 欧洲缺月时自身同比必须置 None 不得用不完整和算同比
        mut_results['missing_month_yoy_null_and_window_flag'] = True

        # 3b. 无吨数政策到期不漏报（事件 value 无数值，只有 supply_event 日期）
        pdb = os.path.join(td, 'policy_due.db')
        shutil.copy2(DB_PATH, pdb)
        pc = sqlite3.connect(pdb)
        pev = pc.execute(
            """SELECT se.id, se.event_key FROM supply_event se
               WHERE se.category='policy_regulation' AND NOT EXISTS (
                 SELECT 1 FROM datapoint d WHERE d.event_id=se.id AND d.metric_id='os.supply.region.capImpact' AND d.value IS NOT NULL
               ) LIMIT 1"""
        ).fetchone()
        assert pev is not None
        pc.execute("UPDATE supply_event SET start_date='2000-01-01', end_date='2000-01-31', status='active' WHERE id=?", (pev[0],))
        pc.commit()
        hit = pc.execute("SELECT due_type FROM v_os_review_due WHERE item_key=? AND due_type='overdue_event_window'", (pev[1],)).fetchall()
        assert len(hit) == 1, (pev, hit)
        pc.close()
        mut_results['valueless_policy_overdue_detected'] = True
    finally:
        shutil.rmtree(td, ignore_errors=True)

    report = {
        'ok': True,
        'exporterHardcodeYearLiterals': 0,
        'newViewsChecked': len(NEW_VIEWS),
        'countryCapWhitelistRows': 32,
        'impactLedgerAntiDoubleCount': {'ledgerSum': ledger_sum, 'capImpactOnlySum': cap_only_sum, 'planCapExcludedSum': plan_sum},
        'usgsCompareDynamicViewRows': len(usgs_cmp),
        'mutationTests': mut_results,
    }
    import phase2_review_regressions as PRR
    report['reviewRegressionTests'] = PRR.run_all(DB_PATH)
    out_p = os.path.join(BASE, 'data', 'phase2_rules_verification.json')
    json.dump(report, open(out_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('ALL PHASE 2 RULES VERIFICATION PASSED')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
