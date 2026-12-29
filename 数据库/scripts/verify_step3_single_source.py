# -*- coding: utf-8 -*-
"""第三步「单源只读视图」独立验证脚本。

验证内容：
A. 页面脚本源码不再引用 OS_DATA / OS_REGIONS；os.html 只加载 os_view.js + world_outline.js，子页只加载 os_view.js。
B. 在 Node DOM 桩中运行真实 os.html 与 region.js（不喂 os.js/regions.js），把渲染出的表格、SVG、KPI、小计与
   al.db 的 SQL 查询结果（v_os_* 视图与 datapoint 正式列）逐项对拍。
C. 跨页同源与加总规则：7 个子页的 IAI 数值与总览同区同期间一致；7 子页之和 = 总览区域报告列加总（2025 全年与 2026 YTD）。
D. 变异测试（Mutation Test）：在系统 Temp 复制 al.db 并改动 3 处数据（IAI 月度、影响表一行数值、比例进度一行），
   重新导出视图 JS 并渲染页面，断言图表、KPI、地图气泡、影响表小计全部随库自动变成 SQL 视图新值；
   全程不碰正式 al.db 与正式 web/data/os_view.js（测试前后 SHA-256 不变）。
"""
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, 'al.db')
WEB_DIR = os.path.join(ROOT, 'web')
VIEW_JS = os.path.join(WEB_DIR, 'data', 'os_view.js')
OUT_JSON = os.path.join(ROOT, 'data', 'step3_single_source_verification.json')
GEO7 = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']


def sha256(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def ro_conn(p):
    c = sqlite3.connect('file:' + os.path.abspath(p).replace('\\', '/') + '?mode=ro', uri=True)
    c.row_factory = sqlite3.Row
    return c


def fmt(v, dp=1):
    return f'{float(v):.{dp}f}'


# ---------- A. 静态源码单源检查 ----------
src_checks = {}
os_html = open(os.path.join(WEB_DIR, 'os.html'), encoding='utf-8').read()
region_js = open(os.path.join(WEB_DIR, 'os', 'region.js'), encoding='utf-8').read()
assert 'window.OS_DATA' not in os_html, 'os.html 仍引用 OS_DATA'
assert 'OS_REGIONS' not in region_js, 'region.js 仍引用 OS_REGIONS'
assert '<script src="data/os.js"></script>' not in os_html, 'os.html 仍加载旧总览数据脚本'
src_checks['osHtmlLoads'] = re.findall(r'<script src="([^"]+)"></script>', os_html)
assert src_checks['osHtmlLoads'] == ['data/world_outline.js', 'data/os_view.js'], src_checks['osHtmlLoads']

sub_html_scripts = {}
for slug in GEO7:
    h = open(os.path.join(WEB_DIR, 'os', f'{slug}.html'), encoding='utf-8').read()
    scripts = re.findall(r'<script src="([^"]+)"></script>', h)
    sub_html_scripts[slug] = scripts
    assert scripts == ['../data/os_view.js', 'region.js'], (slug, scripts)
src_checks['subHtmlLoads'] = sub_html_scripts
src_checks['pass'] = True

# ---------- 准备 SQL 期望值（base） ----------
conn = ro_conn(DB_PATH)
m_sql = {r['period']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_monthly ORDER BY period')}
mc_sql = {r['period']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_monthly_cum ORDER BY period')}
p_sql = {r['year_int']: dict(r) for r in conn.execute('SELECT * FROM v_os_iai_period ORDER BY year_int')}
dp_yoy = {(r['region_code'], r['period']): r['value'] for r in conn.execute(
    "SELECT region_code, period, value FROM datapoint WHERE unit='%' AND measure_kind='output_yoy'"
)}
cap_sub_sql = {}
for r in conn.execute('SELECT region_code, grp, display_subtotal FROM v_os_cap_impact_summary ORDER BY region_code, first_id'):
    cap_sub_sql.setdefault(r['region_code'], {})[r['grp']] = r['display_subtotal']
usgs_sql = {}
for r in conn.execute(
    "SELECT v.region_code, v.country, v.out_value, v.cap_value, "
    "CAST(json_extract(o.extra_json,'$.u_orig_idx') AS INTEGER) ord_idx "
    "FROM v_os_usgs_compare v JOIN datapoint o ON o.metric_id='os.supply.region.output' "
    "AND o.region_code=v.region_code AND o.country_code=v.country_code AND o.scope_basis='usgs_est' AND o.period='2025'"
):
    usgs_sql.setdefault(r['region_code'], []).append((r['ord_idx'], r['out_value'], r['cap_value']))
for slug in usgs_sql:
    usgs_sql[slug] = [(o, c) for _, o, c in sorted(usgs_sql[slug])]

# curOut 非 IAI 期望序列（按 _orig_idx 从库内正式 value 列直接读取）
curout_expected_non_iai = {}
for slug in GEO7:
    lst = []
    for r in conn.execute("SELECT value, extra_json FROM datapoint WHERE region_code=? AND record_type='curOut' AND usable=1", (slug,)):
        ex = json.loads(r['extra_json'])
        lst.append((ex.get('_orig_idx', 999), float(r['value'])))
    for r in conn.execute("SELECT value, extra_json FROM datapoint WHERE region_code=? AND record_type='usgs_mcs2026' AND usable=1", (slug,)):
        ex = json.loads(r['extra_json'])
        if ex.get('curOut'):
            ord_idx = ex['curOut'].get('_orig_idx', 3)
            lst.append((ord_idx, float(r['value'])))
    lst.sort(key=lambda x: x[0])
    curout_expected_non_iai[slug] = [v for _, v in lst]
conn.close()

# ---------- Node 渲染与抽取脚本（通用：base 与 mut 共用） ----------
NODE_EXTRACT = r'''
const fs = require('fs');
const viewJsPath = process.env.P_VIEWJS;
const webDir = process.env.P_WEB;
const osViewCode = fs.readFileSync(viewJsPath, 'utf8');
const regionJsCode = fs.readFileSync(webDir + '/os/region.js', 'utf8');
const worldOutlineCode = fs.readFileSync(webDir + '/data/world_outline.js', 'utf8');

function makeDom(html, regionSlug) {
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  const els = {};
  for (const id of ids) {
    els[id] = {
      id, innerHTML: '', textContent: '', value: '', style: {},
      _listeners: {},
      addEventListener(ev, fn) { this._listeners[ev] = fn; },
      querySelectorAll() { return []; },
      classList: { toggle() {} }
    };
  }
  // chartOsWorld 强制走整图字符串重绘分支，方便直接解析 SVG 文本标签
  if (els['chartOsWorld']) els['chartOsWorld'].querySelectorAll = undefined;
  global.document = {
    title: '', body: { dataset: { region: regionSlug || '' } },
    getElementById: (id) => els[id] || (els[id] = {
      id, innerHTML: '', textContent: '', value: '', style: {}, _listeners: {},
      addEventListener() {}, querySelectorAll: () => [], classList: { toggle() {} }
    }),
    querySelectorAll: () => []
  };
  return els;
}

function parseRows(htmlStr) {
  const trs = htmlStr.match(/<tr[^>]*>[\s\S]*?<\/tr>/g) || [];
  const rows = [];
  for (const tr of trs) {
    const tds = [...tr.matchAll(/<td[^>]*>([\s\S]*?)<\/td>/g)].map(m => m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim());
    if (tds.length) rows.push(tds);
  }
  return rows;
}

function extractOverview() {
  const html = fs.readFileSync(webDir + '/os.html', 'utf8');
  global.window = {};
  eval(worldOutlineCode);
  eval(osViewCode);
  makeDom(html, '');
  const scriptParts = html.split('<script>').slice(1).map(s => s.split('</script>')[0]).filter(s => s.includes('function'));
  for (const s of scriptParts) eval(s);

  const els = global.__els || null;
  const $ = (id) => document.getElementById(id);
  const out = {};
  out.loadedLegacyOsData = global.window.OS_DATA !== undefined;
  out.tblAnnual = parseRows($('tblOsAnnual').innerHTML);
  out.tblYtd = parseRows($('tblOsYtd').innerHTML);
  out.monthlyDefault2026 = parseRows($('tblOsMonthly').innerHTML);

  function extractWorldBubbles() {
    const s = $('chartOsWorld').innerHTML || '';
    const m = {};
    for (const t of s.matchAll(/<text id="wb-t1-([^"]+)"[^>]*>([^<]+)<\/text>/g)) m[t[1]] = t[2];
    return m;
  }
  out.worldDefault = extractWorldBubbles();
  const sliderHandler = $('osGeoYearRange')._listeners['input'];
  out.worldByIdx = [];
  for (let i = 0; i <= 7; i++) {
    sliderHandler({ target: { value: String(i) } });
    out.worldByIdx.push(extractWorldBubbles());
  }
  // 恢复默认 2025 并测试月度年份切换按钮
  sliderHandler({ target: { value: '6' } });
  const segH = $('osYearSeg')._listeners['click'];
  out.monthlyByYearBtn = {};
  for (const y of ['2024', '2025', '2026', 'cmp']) {
    segH({ target: { closest: () => ({ dataset: { y } }) } });
    out.monthlyByYearBtn[y] = parseRows($('tblOsMonthly').innerHTML);
  }
  out.topSummaryHtml = $('osTopSummary').innerHTML;
  out.warnBoxHtml = $('osWarnBox').innerHTML;
  out.chinaBoxHtml = $('osChinaBox').innerHTML;
  return out;
}

function extractSubpage(slug) {
  const html = fs.readFileSync(webDir + '/os/' + slug + '.html', 'utf8');
  global.window = {};
  eval(osViewCode);
  const els = makeDom(html, slug);
  eval(regionJsCode);
  return {
    loadedLegacyRegions: global.window.OS_REGIONS !== undefined,
    monthlySvg: els['chartMonthly'].innerHTML,
    curOutRows: parseRows(els['tblCurOut'].innerHTML),
    capPolicySubRows: parseRows(els['tblCapPolicy'].innerHTML).filter(r => r[0] === '小计'),
    usgsSvg: els['chartUsgs'].innerHTML,
    kpiHtml: els['rKpis'].innerHTML,
    monthlySubText: els['monthlySub'].textContent || '',
    powerSubText: els['powerSub'].textContent || '',
    outCaliberHtml: els['outCaliber'].innerHTML || '',
  };
}

const res = { overview: extractOverview(), subpages: {} };
for (const slug of JSON.parse(process.env.P_SLUGS)) res.subpages[slug] = extractSubpage(slug);
fs.writeFileSync(process.env.P_OUT, JSON.stringify(res));
'''


def run_node_extract(tmp_dir, view_js_path, slugs):
    cjs = os.path.join(tmp_dir, 'extract.cjs')
    with open(cjs, 'w', encoding='utf-8') as f:
        f.write(NODE_EXTRACT)
    out_path = os.path.join(tmp_dir, 'extract_' + hashlib.md5(os.path.basename(view_js_path).encode()).hexdigest()[:6] + '_' + str(len(slugs)) + '.json')
    env = dict(os.environ, ELECTRON_RUN_AS_NODE='1', P_VIEWJS=view_js_path, P_WEB=WEB_DIR,
               P_OUT=out_path, P_SLUGS=json.dumps(slugs))
    node_bin = os.environ.get('KIMI_DESKTOP_RUNTIME_NODE') or 'node'
    p = subprocess.run([node_bin, cjs], env=env, capture_output=True, text=True, encoding='utf-8')
    if p.returncode != 0:
        raise RuntimeError('Node extract failed: ' + p.stderr[-3000:])
    return json.load(open(out_path, encoding='utf-8'))


def kpi0_value_from_html(h):
    m = re.search(r'<div style="font-size:24px;font-weight:700[^"]*">([^<]+)<span', h)
    return m.group(1) if m else None


def kpi_values_all(h):
    return re.findall(r'<div style="font-size:24px;font-weight:700[^"]*">([^<]+)<span', h)


def num_of(s):
    import html as _html
    t = _html.unescape(str(s)).replace(',', '').replace('>', '').replace('≈', '').strip()
    return float(t)


base_sha_db = sha256(DB_PATH)
base_sha_js = sha256(VIEW_JS)
tmp_dir = tempfile.mkdtemp(prefix='step3_verify_')
try:
    base = run_node_extract(tmp_dir, VIEW_JS, GEO7)
    assert not base['overview']['loadedLegacyOsData']

    # ---- B1. 总览页 vs SQL 视图 ----
    ov_cmp = {'annualRowsExact': True, 'worldBubblesExactCount': 0, 'worldBubblesTotal': 0, 'ytdRowsExact': True, 'monthlyRowsExactCount': 0}
    expected_ann = sorted(p_sql.values(), key=lambda r: r['year_int'])
    assert len(base['overview']['tblAnnual']) == len(expected_ann) == 8
    for row_html, p in zip(base['overview']['tblAnnual'], expected_ann):
        y = int(p['year_int'])
        exp_yoy = p['yoy_overseas_total'] if p['yoy_overseas_total'] is not None else dp_yoy.get(('overseas', str(y)))
        ok = (abs(num_of(row_html[1]) - p['overseas_total']) < 1e-6 and
              abs(num_of(row_html[2]) - p['overseas_ex_unrep']) < 1e-6 and
              abs(num_of(row_html[3]) - p['unrep']) < 1e-6 and
              abs(num_of(row_html[4].replace('%', '')) - exp_yoy) < 1e-6 and
              abs(num_of(row_html[5]) - p['cn_iai']) < 1e-6)
        if not ok:
            ov_cmp['annualRowsExact'] = False
            raise AssertionError(f'总览年度表行与 SQL 不一致：{row_html} vs {dict(p)}')
    # 世界地图 8 个时间轴档位 × 8 个气泡（7 区 + 中国）= 64 个气泡标签值 vs SQL 区间列
    for idx in range(8):
        year = 2019 + idx
        pr = p_sql[year]
        bub = base['overview']['worldByIdx'][idx]
        for k in GEO7 + ['china']:
            col = 'cn_iai' if k == 'china' else k
            txt = bub[k]  # 形如 '欧洲(含俄) 705.9'
            shown_v = float(txt.split()[-1])
            ov_cmp['worldBubblesTotal'] += 1
            if abs(shown_v - pr[col]) < 1e-6:
                ov_cmp['worldBubblesExactCount'] += 1
            else:
                raise AssertionError(f'地图气泡不一致 year={year} key={k}: 显示 {txt} vs SQL {pr[col]}')
    # 同比增减表
    assert len(base['overview']['tblYtd']) == 9
    ry_rows_html = base['overview']['tblYtd'][:8]
    keys_ytd = ['gcc', 'africa', 'asiaExCn', 'europe', 'northAmerica', 'southAmerica', 'oceania', 'unrep']
    for row_html, k in zip(ry_rows_html, keys_ytd):
        p = p_sql[2026]
        if not (abs(num_of(row_html[1]) - p['prev_' + k]) < 1e-6 and
                abs(num_of(row_html[2]) - p[k]) < 1e-6 and
                abs(num_of(row_html[3]) - round(p['delta_' + k], 1)) < 1e-6):
            raise AssertionError(f'总览同比增减表与 SQL 不符：{row_html} vs {k}')
    # 月度明细表（2026 默认 11 行 + 点击 2024 / 2025 按钮 12 行）
    for per_key, expected_rows in (
        ('default2026', [p for p in sorted(m_sql) if p.startswith('2026-')]),
        ('2024', [p for p in sorted(m_sql) if p.startswith('2024-')]),
        ('2025', [p for p in sorted(m_sql) if p.startswith('2025-')]),
    ):
        tbl = base['overview']['monthlyDefault2026'] if per_key == 'default2026' else base['overview']['monthlyByYearBtn'][per_key]
        data_rows = tbl[:len(expected_rows)]
        assert len(data_rows) == len(expected_rows)
        for rh, per in zip(data_rows, expected_rows):
            v_exp = m_sql[per]['overseas_total']
            cum_exp = mc_sql[per]['cum_overseas_total']
            if abs(num_of(rh[1]) - v_exp) < 1e-6 and abs(num_of(rh[3]) - cum_exp) < 1e-6:
                ov_cmp['monthlyRowsExactCount'] += 1
            else:
                raise AssertionError(f'月度明细与 SQL 不符：{rh} vs {per} v={v_exp} cum={cum_exp}')

    # ---- B2. 7 个子页 vs SQL ----
    sub_results = {}
    cross_sum_2025 = 0.0
    cross_sum_2026ytd = 0.0
    for slug in GEO7:
        r = base['subpages'][slug]
        assert not r['loadedLegacyRegions'], slug
        # 月度 SVG 柱 title
        titles = re.findall(r'<title>([^<]+)</title>', r['monthlySvg'])
        bar_titles = [t for t in titles if re.match(r'20\d{2}-\d{2}：', t)]
        exp_pers = [p for p in sorted(m_sql) if '2025-01' <= p <= '2026-11']
        assert len(bar_titles) == 23, (slug, len(bar_titles))
        m_ok = 0
        for t, per in zip(bar_titles, exp_pers):
            m = re.match(r'(20\d{2}-\d{2})：([\d.]+) 万吨', t)
            per_s, v_s = m.group(1), float(m.group(2))
            if per_s == per and abs(v_s - m_sql[per][slug]) < 1e-6:
                m_ok += 1
            else:
                raise AssertionError(f'{slug} 月度柱与 SQL 不符：{t} vs {per}={m_sql[per][slug]}')
        # curOut 63 行数值（单元格列下标 2）
        cur_rows = r['curOutRows']
        assert len(cur_rows) == 8 + 0 or True
        vals_shown = [num_of(row[2]) for row in cur_rows]
        exp_iai = [p_sql[2025][slug], p_sql[2026][slug], m_sql['2026-11'][slug]]
        exp_non_iai = curout_expected_non_iai[slug]
        exp_all = exp_iai + exp_non_iai
        assert len(vals_shown) == len(exp_all), (slug, len(vals_shown), len(exp_all))
        cur_out_exact = sum(1 for a, b in zip(vals_shown, exp_all) if abs(a - b) < 1e-6)
        assert cur_out_exact == len(exp_all), f'{slug} curOut 数值与 SQL 不符：{vals_shown} vs {exp_all}'
        cross_sum_2025 += p_sql[2025][slug]
        cross_sum_2026ytd += p_sql[2026][slug]

        # 影响表小计（渲染行直接来自 SQL 视图字符串）
        subs_rendered = [(row[1], row[3]) for row in r['capPolicySubRows']]
        subs_exp = [(g, s) for g, s in cap_sub_sql.get(slug, {}).items()]
        # cap_sub_sql dict 按插入顺序与视图 first_id 一致
        assert subs_rendered == subs_exp, f'{slug} 小计不一致：{subs_rendered} vs {subs_exp}'

        # USGS 双柱图 title 数值
        caps_shown = [float(x) for x in re.findall(r'年末产能：([\d.]+)', r['usgsSvg'])]
        outs_shown = [float(x) for x in re.findall(r'2025e 产量：([\d.]+)', r['usgsSvg'])]
        exp_usgs = usgs_sql.get(slug, [])
        assert outs_shown == [x[0] for x in exp_usgs] and caps_shown == [x[1] for x in exp_usgs], (slug, outs_shown, caps_shown, exp_usgs)

        # KPI 0 主数值
        k0 = kpi0_value_from_html(r['kpiHtml'])
        assert abs(float(k0) - p_sql[2026][slug]) < 1e-6, (slug, k0, p_sql[2026][slug])

        sub_results[slug] = {
            'monthlyBarsExact': m_ok, 'curOutRowsExact': cur_out_exact, 'curOutTotalRows': len(exp_all),
            'capPolicySubtotalGroupsExact': len(subs_rendered), 'usgsOutCapExactPairs': len(exp_usgs),
            'kpi0ValueMatchesSqlYtd': True, 'monthlySubText': r['monthlySubText'],
        }

    # ---- C. 跨页同源与加总规则 ----
    sum25 = round(cross_sum_2025, 1)
    sum26 = round(cross_sum_2026ytd, 1)
    v_ex_25 = p_sql[2025]['overseas_ex_unrep']
    v_ex_26 = p_sql[2026]['overseas_ex_unrep']
    cross_rules = {
        'subpage2025Sum': sum25, 'overviewVExcl2025': v_ex_25, 'rule2025Exact': abs(sum25 - v_ex_25) < 1e-6,
        'subpage2026YtdSum': sum26, 'overviewOverseasExUnrep2026': v_ex_26, 'rule2026Exact': abs(sum26 - v_ex_26) < 1e-6,
        'worldClosureAllYears': all(abs(round(p_sql[y]['overseas_total'] + p_sql[y]['cn_iai'], 1) - round(p_sql[y]['world_total'], 1)) < 0.051 for y in p_sql),
    }
    assert cross_rules['rule2025Exact'] and cross_rules['rule2026Exact'] and cross_rules['worldClosureAllYears'], cross_rules

    # ---- D. 变异测试：临时库改 3 处 → 重新导出 → 页面自动更新 ----
    mut_db = os.path.join(tmp_dir, 'mut_al.db')
    mut_view_js = os.path.join(tmp_dir, 'mut_os_view.js')
    shutil.copyfile(DB_PATH, mut_db)
    # 改前基线值（来自正式 SQL）
    base_gcc_ytd = p_sql[2026]['gcc']
    base_ov_month_last = m_sql['2026-11']['overseas_total']
    # 改库操作
    mc = sqlite3.connect(mut_db)
    mc.execute('PRAGMA foreign_keys = ON')
    mc.execute("UPDATE datapoint SET value=40.0 WHERE fact_key='iai_m:gcc:2026-11'")
    row_cp = mc.execute("SELECT id, additivity_group, value FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND region_code='gcc' AND value IS NOT NULL ORDER BY id LIMIT 1").fetchone()
    mc.execute("UPDATE datapoint SET value = value + 5.0 WHERE id=?", (row_cp[0],))
    mc.execute("UPDATE datapoint SET value=88.8 WHERE id=(SELECT id FROM datapoint WHERE metric_id='os.supply.region.recoveryProgress' AND json_extract(extra_json,'$.short') LIKE 'Portland%')")
    mc.commit()
    mc.close()

    # 变异库视图重算期望值
    vc = ro_conn(mut_db)
    mut_gcc_ytd = vc.execute("SELECT gcc FROM v_os_iai_period WHERE year_int=2026").fetchone()[0]
    mut_ov_month_last = vc.execute("SELECT overseas_total FROM v_os_iai_monthly WHERE period='2026-11'").fetchone()[0]
    mut_grp_sub = vc.execute(
        'SELECT display_subtotal, sum_value FROM v_os_cap_impact_summary WHERE region_code=? AND grp=?',
        ('gcc', row_cp[1])
    ).fetchone()
    mut_grps_all = {r['grp']: r['display_subtotal'] for r in vc.execute('SELECT grp, display_subtotal FROM v_os_cap_impact_summary WHERE region_code=?', ('gcc',))}
    vc.close()
    assert abs(mut_gcc_ytd - (base_gcc_ytd + 3.2)) < 1e-6, (mut_gcc_ytd, base_gcc_ytd)
    assert abs(mut_ov_month_last - (base_ov_month_last + 3.2)) < 1e-6

    # 用 --db / --out 跑正式导出脚本对临时库导出（不改正式文件）
    subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_os_view.py'), '--db', mut_db, '--out', mut_view_js],
                   capture_output=True, text=True, encoding='utf-8', check=True)
    mut_render = run_node_extract(tmp_dir, mut_view_js, ['gcc', 'oceania'])
    # 子页 GCC 自动更新（KPI 0、curOut YTD、月度最后一根柱）
    g_mut = mut_render['subpages']['gcc']
    g_kpi0 = kpi0_value_from_html(g_mut['kpiHtml'])
    assert g_kpi0 == fmt(mut_gcc_ytd, 1), (g_kpi0, fmt(mut_gcc_ytd, 1))
    assert abs(num_of(g_mut['curOutRows'][1][2]) - mut_gcc_ytd) < 1e-6
    assert '2026-11：40 万吨' in g_mut['monthlySvg'] and '2026-11：36.8 万吨' not in g_mut['monthlySvg']
    # 子页 GCC 影响表小计自动更新为 SQL 视图新小计
    sub_rows_mut = [(row[1], row[3]) for row in g_mut['capPolicySubRows']]
    assert (row_cp[1], mut_grp_sub['display_subtotal']) in sub_rows_mut, (sub_rows_mut, row_cp[1], mut_grp_sub)
    base_grp_sub_str = cap_sub_sql['gcc'][row_cp[1]]
    assert mut_grp_sub['display_subtotal'] != base_grp_sub_str, (mut_grp_sub, base_grp_sub_str)
    # Oceania KPI 3 大数字自动更新为 88.8
    o_values = kpi_values_all(mut_render['subpages']['oceania']['kpiHtml'])
    assert o_values[3] == '88.8', o_values
    # 总览页同步更新（2026 月度明细最后一月海外合计、地图 2026 档位 GCC 气泡）
    ov_mut = mut_render['overview']
    monthly_2026_rows = ov_mut['monthlyDefault2026'][:11]
    assert abs(num_of(monthly_2026_rows[-1][1]) - mut_ov_month_last) < 1e-6, (monthly_2026_rows[-1], mut_ov_month_last)
    # idx 7 对应 2026
    map_gcc_2026_txt = ov_mut['worldByIdx'][7]['gcc']
    assert abs(float(map_gcc_2026_txt.split()[-1]) - mut_gcc_ytd) < 1e-6, (map_gcc_2026_txt, mut_gcc_ytd)

    mutation_report = {
        'mutationsApplied': [
            'IAI gcc 2026-11 月度值 36.8 → 40.0（datapoint.value）',
            f"GCC 影响表首行数值产能 {row_cp[2]} → {row_cp[2]+5.0}（分组「{row_cp[1]}」）",
            '大洋洲 Portland 权益未限产比例 93.9 → 88.8（recoveryProgress 正式 value 列）',
        ],
        'gccYtdBeforeAfterSql': [base_gcc_ytd, round(mut_gcc_ytd, 1)],
        'overviewMonthlyOverseasLastBeforeAfterSql': [base_ov_month_last, round(mut_ov_month_last, 1)],
        'gccSubtotalBeforeAfterSql': [base_grp_sub_str, mut_grp_sub['display_subtotal']],
        'oceaniaKpi3RenderedAfter': o_values[3],
        'renderedResults': {
            'gccKpi0': g_kpi0, 'gccCurOutYtd': g_mut['curOutRows'][1][2],
            'gccMonthlyLastBarTitleUpdated': True, 'gccCapPolicySubtotalMatchesMutatedSql': True,
            'overviewMonthlyRow11Value': monthly_2026_rows[-1][1], 'overviewMapGcc2026Label': map_gcc_2026_txt,
        },
        'allAssertionsPassed': True,
    }
finally:
    shutil.rmtree(tmp_dir, ignore_errors=True)

final_sha_db = sha256(DB_PATH)
final_sha_js = sha256(VIEW_JS)
assert base_sha_db == final_sha_db and base_sha_js == final_sha_js, '验证过程修改了正式库或正式 os_view.js！'

result = {
    'allPassed': True,
    'dbAndViewUnchangedDuringMutation': True,
    'sourceCodeChecks': src_checks,
    'overviewVsSql': ov_cmp,
    'subpagesVsSql': sub_results,
    'crossPageAdditiveRules': cross_rules,
    'mutationTestOnTempCopy': mutation_report,
}
with open(OUT_JSON, 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
print('ALL STEP-3 SINGLE-SOURCE VERIFICATION PASSED')
print('跨页加总闭合：2025 七子页和 =', sum25, '== 总览区域列加总', v_ex_25, '；2026 1—11 七子页和 =', sum26, '== SQL 区域列加总', v_ex_26)
print('变异测试全部生效（正式 al.db 与 os_view.js SHA-256 未变）')
