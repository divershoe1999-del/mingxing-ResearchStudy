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
    assert scripts == ['../data/os_view.js', 'region_v2.js'], (slug, scripts)
    assert os.path.exists(os.path.join(WEB_DIR, 'os', 'region.js')), '回滚用 region.js 必须保留'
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
# Phase 3 期望：六类小计与国家产能矩阵直接查 SQL（独立核算）
TK6_ORDER = ['realized_delta', 'ongoing_nominal', 'stock_base', 'snapshot_shock', 'in_shell', 'conditional_future']
tk_sql = {}
for r in conn.execute('SELECT region_code, tonnage_kind, row_count, sum_value FROM v_os_event_impact_by_kind'):
    tk_sql[(r['region_code'], r['tonnage_kind'])] = (int(r['row_count']), r['sum_value'])
cap_anchor_sql = {}
for slug in GEO7:
    cap_anchor_sql[slug] = [tuple(r) for r in conn.execute(
        'SELECT country_code, value FROM v_os_country_cap WHERE region_code=? ORDER BY value DESC, country_code', (slug,)
    )]
# USGS 同年/年鉴期望（独立查 SQL）与非 IAI curOut 旁证期望
usgs_exp_svg = {}
usgs_noncmp_exp = {}
for slug in GEO7:
    cmp_rows = conn.execute(
        """SELECT u.out_value, u.cap_value FROM v_os_usgs_compare_year u
           JOIN country c ON c.code=u.country_code AND c.region_code=? WHERE u.out_value IS NOT NULL ORDER BY u.out_value DESC, u.country_code""",
        (slug,),
    ).fetchall()
    if cmp_rows:
        usgs_exp_svg[slug] = [(r[0], r[1]) for r in cmp_rows]
    else:
        myb = conn.execute(
            """SELECT b.value FROM v_os_usgs_year_best b JOIN country c ON c.code=b.country_code AND c.region_code=?
               WHERE b.series_kind='out' AND b.year_key NOT IN (SELECT DISTINCT comparison_year FROM v_os_usgs_compare_year)
               ORDER BY b.year_key DESC, b.value DESC""",
            (slug,),
        ).fetchall()
        usgs_exp_svg[slug] = [(r[0], None) for r in myb]
    non_iai = []
    for r in conn.execute("SELECT value, extra_json FROM datapoint WHERE region_code=? AND record_type='curOut' AND usable=1 ORDER BY id", (slug,)):
        ex = json.loads(r['extra_json'])
        non_iai.append((ex.get('_orig_idx', 999), float(r['value'])))
    for r in conn.execute("SELECT value, extra_json FROM datapoint WHERE record_type='usgs_mcs2026' AND region_code=? AND usable=1 ORDER BY id", (slug,)):
        ex = json.loads(r['extra_json'])
        if ex.get('curOut'):
            non_iai.append((ex['curOut'].get('_orig_idx', 3), float(r['value'])))
    non_iai.sort(key=lambda x: x[0])
    usgs_noncmp_exp[slug] = [v for _, v in non_iai]

conn.close()

# ---------- Node 渲染与抽取脚本（通用：base 与 mut 共用） ----------
NODE_EXTRACT = r'''
const fs = require('fs');
const viewJsPath = process.env.P_VIEWJS;
const webDir = process.env.P_WEB;
const osViewCode = fs.readFileSync(viewJsPath, 'utf8');
const regionJsCode = fs.readFileSync(webDir + '/os/region_v2.js', 'utf8');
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
    renderer: global.window.__REGION_RENDERER__ || 'region.js',
    monthlySvg: els['chartMonthly'].innerHTML,
    curOutRows: parseRows(els['tblCurOut'].innerHTML),
    capRows: parseRows(els['tblCurCap'].innerHTML),
    capImpactRows: parseRows(els['tblCapPolicy'].innerHTML),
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

    # ---- B2. 7 个子页 vs SQL（Phase 3 region_v2.js 契约） ----
    sub_results = {}
    cross_sum_full = 0.0
    cross_sum_ytd = 0.0
    y_max = max(p_sql)
    y_prev = y_max - 1
    last_per = max(m_sql)
    last_m_val_year_count = len([p for p in m_sql if p.startswith(str(y_max) + '-')])

    def fmt1(v):
        return f'{v:.1f}' if v is not None else '—'

    for slug in GEO7:
        r = base['subpages'][slug]
        assert not r['loadedLegacyRegions'], slug
        assert r['renderer'] == 'region_v2', (slug, r['renderer'])
        titles = re.findall(r'<title>([^<]+)</title>', r['monthlySvg'])
        bar_titles = [t for t in titles if re.match(r'20\d{2}-\d{2}：', t)]
        exp_pers = [p for p in sorted(m_sql) if f'{y_prev}-01' <= p <= last_per]
        assert len(bar_titles) == len(exp_pers), (slug, len(bar_titles), len(exp_pers))
        m_ok = 0
        for t, per in zip(bar_titles, exp_pers):
            m = re.match(r'(20\d{2}-\d{2})：([\d.]+) 万吨', t)
            per_s, v_s = m.group(1), float(m.group(2))
            assert per_s == per and abs(v_s - m_sql[per][slug]) < 1e-6, (slug, t, per)
            m_ok += 1

        # 国家产能矩阵（无嵌套 <tr>，每国 1 行）
        cap_sql_rows = cap_anchor_sql[slug]
        assert len(r['capRows']) == len(cap_sql_rows), (slug, len(r['capRows']), len(cap_sql_rows))
        for row_html, (_, val_sql) in zip(r['capRows'], cap_sql_rows):
            assert abs(num_of(row_html[1]) - val_sql) < 0.06, (slug, row_html, val_sql)

        # 六类影响账：tbody 恰好 6 行（无跨组总计行），每组行数与组内小计与 SQL 一致
        assert len(r['capImpactRows']) == 6, (slug, len(r['capImpactRows']))
        row_cnt_sum = 0
        for i, tk in enumerate(TK6_ORDER):
            row_html = r['capImpactRows'][i]
            cnt_exp, sum_exp = tk_sql.get((slug, tk), (0, None))
            assert int(row_html[1]) == cnt_exp, (slug, tk, row_html, cnt_exp)
            row_cnt_sum += int(row_html[1])
            if sum_exp is None:
                assert row_html[2] == '—', (slug, tk, row_html)
            else:
                assert abs(num_of(row_html[2]) - sum_exp) < 0.06, (slug, tk, row_html[2], sum_exp)

        # curOut 前三行为 IAI 上年区间 / 本年 YTD / 最新单月，列 2 为数值
        out_rows = r['curOutRows']
        assert abs(num_of(out_rows[0][2]) - p_sql[y_prev][slug]) < 1e-6, (slug, out_rows[0], p_sql[y_prev][slug])
        assert abs(num_of(out_rows[1][2]) - p_sql[y_max][slug]) < 1e-6, (slug, out_rows[1], p_sql[y_max][slug])
        assert abs(num_of(out_rows[2][2]) - m_sql[last_per][slug]) < 1e-6, (slug, out_rows[2])
        cross_sum_full += num_of(out_rows[0][2])
        cross_sum_ytd += num_of(out_rows[1][2])

        # KPI 卡 1 含 IAI 最新月与 YTD 值，卡 4 子集文案在
        assert fmt1(p_sql[y_max][slug]) in r['kpiHtml'] and fmt1(m_sql[last_per][slug]) in r['kpiHtml'], slug
        assert '时点冲击规模' in r['kpiHtml'], slug

        # USGS 图内 title 数值与 SQL 期望逐值精确比对（禁止“存在即过”兜底）
        exp_u = usgs_exp_svg[slug]
        out_vals_svg = [float(x) for x in re.findall(r'原铝产量：([\d.]+)', r['usgsSvg'])]
        if exp_u:
            assert len(out_vals_svg) == len(exp_u), (slug, out_vals_svg, exp_u)
            assert all(abs(a - b[0]) < 1e-6 for a, b in zip(out_vals_svg, exp_u)), (slug, out_vals_svg, exp_u)
            cap_vals_svg = [float(x) for x in re.findall(r'年末产能：([\d.]+)', r['usgsSvg'])]
            exp_caps = [b[1] for b in exp_u if b[1] is not None]
            assert len(cap_vals_svg) == len(exp_caps) and all(abs(a - b) < 1e-6 for a, b in zip(cap_vals_svg, exp_caps)), (slug, cap_vals_svg, exp_caps)
        else:
            assert not out_vals_svg and '暂无 USGS' in r['usgsSvg'], (slug, out_vals_svg)

        # 非 IAI curOut 旁证行精确核对（列 2 数值与 SQL 按 _orig_idx 对齐，条数守恒）
        out_rows_all = r['curOutRows']
        non_iai_rendered = [num_of(row[2]) for row in out_rows_all if row[0].startswith('旁证 ·')]
        exp_ni = usgs_noncmp_exp[slug]
        assert len(non_iai_rendered) == len(exp_ni), (slug, len(non_iai_rendered), len(exp_ni))
        for a_v, b_v in zip(non_iai_rendered, exp_ni):
            assert abs(a_v - b_v) < 0.06, (slug, a_v, b_v)

        sub_results[slug] = {
            'renderer': r['renderer'], 'monthlyBarsExact': m_ok, 'countryMatrixRowsExact': len(r['capRows']),
            'impactKindRowsExact': 6, 'impactKindRowCountSum': row_cnt_sum,
            'iaiYtdMatchesSql': True, 'iaiFullPrevMatchesSql': True, 'kpiHasSqlIaiValues': True, 'usgsSvgExactMatchesSql': len(out_vals_svg), 'nonIaiCurOutRowsExact': len(non_iai_rendered),
        }

    # ---- C. 跨页同源与加总规则（DOM 抽取的子页 IAI 值对 SQL） ----
    sum_prev = round(cross_sum_full, 1)
    sum_ytd = round(cross_sum_ytd, 1)
    v_prev_sql = p_sql[y_prev]['overseas_ex_unrep']
    v_cur_sql = p_sql[y_max]['overseas_ex_unrep']
    cross_rules = {
        'subpagePrevYearSum': sum_prev, 'overviewPrevExUnrep': v_prev_sql, 'rulePrevYearExact': abs(sum_prev - v_prev_sql) < 1e-6,
        'subpageCurYtdSum': sum_ytd, 'overviewCurExUnrep': v_cur_sql, 'ruleCurYtdExact': abs(sum_ytd - v_cur_sql) < 1e-6,
        'worldClosureAllYears': all(abs(round(p_sql[y]['overseas_total'] + p_sql[y]['cn_iai'], 1) - round(p_sql[y]['world_total'], 1)) < 0.051 for y in p_sql),
    }
    assert cross_rules['rulePrevYearExact'] and cross_rules['ruleCurYtdExact'] and cross_rules['worldClosureAllYears'], cross_rules

    # ---- D. 变异测试：临时库改 3 处 → 重新导出 → 页面自动更新 ----
    mut_db = os.path.join(tmp_dir, 'mut_al.db')
    mut_view_js = os.path.join(tmp_dir, 'mut_os_view.js')
    shutil.copyfile(DB_PATH, mut_db)
    # 改前基线值（来自正式 SQL）
    base_gcc_ytd = p_sql[y_max]['gcc']
    base_ov_month_last = m_sql[last_per]['overseas_total']
    # 改库操作（全部在临时库副本上）
    mc = sqlite3.connect(mut_db)
    mc.execute('PRAGMA foreign_keys = ON')
    mc.execute("UPDATE datapoint SET value=40.0 WHERE fact_key='iai_m:gcc:2026-11'")
    row_tk = mc.execute("SELECT id, tonnage_kind, value FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND region_code='gcc' AND value IS NOT NULL AND tonnage_kind IS NOT NULL ORDER BY id LIMIT 1").fetchone()
    mc.execute("UPDATE datapoint SET value = value + 5.0 WHERE id=?", (row_tk[0],))
    row_au = mc.execute("SELECT id, value FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND record_type='curCap' AND country_code='AU'").fetchone()
    mc.execute("UPDATE datapoint SET value = value + 5.0 WHERE id=?", (row_au[0],))
    mc.commit()
    mc.close()

    vc = ro_conn(mut_db)
    mut_gcc_ytd = vc.execute("SELECT gcc FROM v_os_iai_period WHERE year_int=?", (y_max,)).fetchone()[0]
    mut_ov_month_last = vc.execute("SELECT overseas_total FROM v_os_iai_monthly WHERE period=?", (last_per,)).fetchone()[0]
    mut_tk_sum = vc.execute(
        'SELECT sum_value FROM v_os_event_impact_by_kind WHERE region_code=? AND tonnage_kind=?', ('gcc', row_tk[1])
    ).fetchone()[0]
    mut_au_cap_sum = vc.execute('SELECT ROUND(SUM(value),4) FROM v_os_country_cap WHERE region_code=?', ('oceania',)).fetchone()[0]
    base_au_cap_sum = ro_conn(DB_PATH).execute('SELECT ROUND(SUM(value),4) FROM v_os_country_cap WHERE region_code=?', ('oceania',)).fetchone()[0]
    vc.close()
    assert abs(mut_gcc_ytd - (base_gcc_ytd + 3.2)) < 1e-6, (mut_gcc_ytd, base_gcc_ytd)
    assert abs(mut_ov_month_last - (base_ov_month_last + 3.2)) < 1e-6

    subprocess.run([sys.executable, os.path.join(ROOT, 'scripts', 'build_os_view.py'), '--db', mut_db, '--out', mut_view_js],
                   capture_output=True, text=True, encoding='utf-8', check=True)
    mut_render = run_node_extract(tmp_dir, mut_view_js, ['gcc', 'oceania'])
    g_mut = mut_render['subpages']['gcc']
    assert fmt1(mut_gcc_ytd) in g_mut['kpiHtml'], (fmt1(mut_gcc_ytd), g_mut['kpiHtml'][:300])
    assert abs(num_of(g_mut['curOutRows'][1][2]) - mut_gcc_ytd) < 1e-6
    assert (last_per + '：40 万吨') in g_mut['monthlySvg'], last_per
    # 六类影响账对应 tonnage_kind 行自动更新且行数仍为 6（无跨组总计）
    assert len(g_mut['capImpactRows']) == 6
    mut_idx = TK6_ORDER.index(row_tk[1])
    assert abs(num_of(g_mut['capImpactRows'][mut_idx][2]) - mut_tk_sum) < 0.06, (g_mut['capImpactRows'][mut_idx], mut_tk_sum)

    # 大洋洲卡 2 国家产能合计随 AU curCap 变化
    o_html = mut_render['subpages']['oceania']['kpiHtml']
    assert fmt(mut_au_cap_sum, 2) in o_html or f'{mut_au_cap_sum:.2f}' in o_html, (mut_au_cap_sum, base_au_cap_sum)
    assert abs(mut_au_cap_sum - (base_au_cap_sum + 5.0)) < 1e-6

    ov_mut = mut_render['overview']
    monthly_cur_rows = ov_mut['monthlyDefault2026'][:last_m_val_year_count]
    assert abs(num_of(monthly_cur_rows[-1][1]) - mut_ov_month_last) < 1e-6, (monthly_cur_rows[-1], mut_ov_month_last)
    map_gcc_cur_txt = ov_mut['worldByIdx'][7]['gcc']
    assert abs(float(map_gcc_cur_txt.split()[-1]) - mut_gcc_ytd) < 1e-6, (map_gcc_cur_txt, mut_gcc_ytd)

    mutation_report = {
        'allAssertionsPassed': True,
        'mutationsApplied': [
            'IAI gcc 最新月值改 40.0 → 子页卡1与同比分解图/表及总览同步更新',
            f'GCC capImpact（{row_tk[1]}）数值 +5 → 六类对应单组小计更新、页面仍恰好 6 行无跨组总计',
            '大洋洲 AU curCap 产能 +5 → 子页卡 2 国家产能合计从库更新',
        ],
        'renderedResults': {
            'gccYtdSqlAfter': round(mut_gcc_ytd, 1), 'gccTkSumAfter': round(mut_tk_sum, 4),
            'oceaniaCapSumBeforeAfter': [round(base_au_cap_sum, 2), round(mut_au_cap_sum, 2)],
            'overviewMonthlyLastAfter': monthly_cur_rows[-1][1],
        },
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
print('跨页加总闭合：2025 七子页和 =', sum_prev, '== 总览区域列加总', v_prev_sql, '；本年 YTD 七子页和 =', sum_ytd, '== SQL 区域列加总', v_cur_sql)
print('变异测试全部生效（正式 al.db 与 os_view.js SHA-256 未变）')
