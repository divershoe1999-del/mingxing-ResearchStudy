# -*- coding: utf-8 -*-
"""两位独立审核员（A SQL 口径 / B 基线与硬编码）发现问题的固定回归测试。所有写测试仅在 Temp 副本上进行。"""
import json
import os
import shutil
import sqlite3
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPORTER = os.path.join(BASE, 'scripts', 'build_os_view.py')
PIVOTS = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania', 'unrep', 'cn_iai']


def _parse_view(path):
    s = open(path, encoding='utf-8').read()
    return json.loads(s[s.index('{'):s.rindex('}') + 1])


def _run_export(db_path, td):
    out = os.path.join(td, 'view_' + os.path.basename(db_path) + '.js')
    r = subprocess.run([sys.executable, EXPORTER, '--db', db_path, '--out', out], cwd=td, capture_output=True, text=True, encoding='utf-8')
    assert r.returncode == 0, f'exporter failed for {os.path.basename(db_path)}: {r.stderr[-1200:]}'
    return _parse_view(out), out


def _insert_row_copy(conn, src_id, new_period, value):
    cur = conn.execute('SELECT * FROM datapoint WHERE id=?', (src_id,))
    cols_all = [d[0] for d in cur.description]
    rd = dict(zip(cols_all, cur.fetchone()))
    rd.pop('id', None)
    rd['period'] = new_period
    if len(new_period) == 4:
        rd['period_start'] = new_period + '-01'
        rd['period_end'] = new_period + '-12-31'
    else:
        rd['period_start'] = new_period
        rd['period_end'] = new_period
    rd['value'] = value
    rd['fact_key'] = str(rd['fact_key']) + ':rev_' + new_period + '_' + str(value)
    cols = list(rd.keys())
    placeholders = ','.join('?' * len(cols))
    conn.execute(f"INSERT INTO datapoint ({','.join(cols)}) VALUES ({placeholders})", [rd[k] for k in cols])


NODE_TEST = r'''
const fs = require('fs');
const osHtml = fs.readFileSync(process.argv[2], 'utf8');
const viewJs = fs.readFileSync(process.argv[3], 'utf8');
const regJs = fs.readFileSync(process.argv[4], 'utf8');
const subHtml = fs.readFileSync(process.argv[5], 'utf8');

function makeEl(id) {
  const e = { id, _cls: '', innerHTML: '', textContent: '', value: '', max: '', min: '', step: '', style: {}, dataset: {}, _listeners: {} };
  e.classList = {
    toggle(name, force) {
      const parts = e._cls.split(' ').filter(Boolean);
      const has = parts.includes('on');
      const want = (typeof force === 'boolean') ? force : !has;
      const next = parts.filter(x => x !== name);
      if (want) next.push(name);
      e._cls = next.join(' ');
    }
  };
  e.addEventListener = (t, fn) => { e._listeners[t] = fn; };
  e.setAttribute = (k, v) => { e[k] = v; };
  e.querySelectorAll = (sel) => {
    if (sel !== 'button') return [];
    const out = [];
    for (const m of e.innerHTML.matchAll(/<button([^>]*)>([\s\S]*?)<\/button>/g)) {
      const b = makeEl(id + '_btn_' + out.length);
      const dy = m[1].match(/data-y="([^"]+)"/);
      if (dy) b.dataset.y = dy[1];
      const cl = m[1].match(/class="([^"]+)"/);
      b._cls = cl ? cl[1] : '';
      b.textContent = m[2];
      out.push(b);
    }
    return out;
  };
  return e;
}

function runOs(html, viewCode) {
  const els = {};
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  for (const id of ids) els[id] = makeEl(id);
  global.window = {};
  global.document = {
    title: '', body: { dataset: {} },
    getElementById: (id) => els[id] || (els[id] = makeEl(id)),
    querySelectorAll: () => [],
  };
  global.setInterval = () => ({ unref() {} });
  global.clearInterval = () => {};
  eval(viewCode);
  const parts = html.split('<script>').slice(1).map(s => s.split('</script>')[0]).filter(s => s.includes('function'));
  for (const s of parts) eval(s);
  return els;
}

const els = runOs(osHtml, viewJs);
const yNext = String(global.window.OS_VIEW_DATA.overview.meta.phase2.year);
const segHtml = els['osYearSeg'].innerHTML;
if (!segHtml.includes('data-y="' + yNext + '"')) throw new Error('osYearSeg missing next year button: ' + segHtml);
const btnM = segHtml.match(new RegExp('<button[^>]*data-y="' + yNext + '"[^>]*>'));
if (!btnM || !btnM[0].includes('class="on"')) throw new Error('next year button not active: ' + segHtml);
if (!els['chartOsMonthly'].innerHTML.includes(yNext + ' 年')) throw new Error('monthly svg not rolled: ' + els['chartOsMonthly'].innerHTML.slice(0, 200));

// 切换回上一年按钮：必须仍能渲染
const prevY = String(global.window.OS_VIEW_DATA.overview.meta.phase2.prevYear);
els['osYearSeg']._listeners['click']({ target: { closest: () => ({ dataset: { y: prevY } }) } });
if (!els['tblOsMonthly'].innerHTML.includes('<tr>')) throw new Error('switch back monthly table empty');
if (els['chartOsMonthly'].innerHTML.includes('data-period="' + yNext)) throw new Error('unexpected marker');

// 子页 monthlyLegend 动态测试
{
  const els2 = {};
  const ids = [...subHtml.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  for (const id of ids) els2[id] = makeEl(id);
  global.window = {};
  global.document = {
    title: '', body: { dataset: { region: 'europe' } },
    getElementById: (id) => els2[id] || (els2[id] = makeEl(id)),
    querySelectorAll: () => [],
  };
  eval(viewJs);
  eval(regJs);
  const leg = els2['monthlyLegend'].innerHTML || '';
  if (!leg.includes(yNext)) throw new Error('monthlyLegend missing current dynamic year ' + yNext + ': ' + leg);
  console.log(JSON.stringify({ segHtml: segHtml.slice(0, 220), monthlyLegend: leg }));
}
'''


def run_all(db_path):
    out = {}
    td = tempfile.mkdtemp(prefix='p2rev_reg_')
    try:
        # 1. A-HIGH-1 场景 C：US 产能产量都到 2026，其余 10 国仍 2025
        c_db = os.path.join(td, 'usgs_c.db')
        shutil.copy2(db_path, c_db)
        conn = sqlite3.connect(c_db)
        try:
            us_out_25 = conn.execute("SELECT id FROM datapoint WHERE metric_id='os.supply.region.output' AND country_code='US' AND scope_basis='usgs_est' AND period='2025'").fetchone()[0]
            us_cap_25 = conn.execute("SELECT id FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND record_type='usgsCompare' AND country_code='US' AND period LIKE '2025%'").fetchone()[0]
            _insert_row_copy(conn, us_out_25, '2026', 77.0)
            _insert_row_copy(conn, us_cap_25, '2026-12-31', 140.0)
            conn.commit()
        finally:
            conn.close()
        conn = sqlite3.connect(c_db)
        rows = conn.execute('SELECT country_code, out_value, cap_value FROM v_os_usgs_compare ORDER BY country_code').fetchall()
        conn.close()
        assert len(rows) == 11, f'场景C行数异常: {len(rows)}'
        us_row = [r for r in rows if r[0] == 'US'][0]
        assert us_row[1] == 77.0 and us_row[2] == 140.0, f'场景C US 未取 2026 共同年: {us_row}'
        others = [r for r in rows if r[0] != 'US']
        assert len(others) == 10 and all(r[1] is not None and r[2] is not None for r in others)
        out['usgs_partial_roll_us_2026_keeps_11_rows'] = {'us_pair_2026': list(us_row[1:]), 'total_rows': len(rows)}

        # 2. A-HIGH-1 场景 B：US 2025 产量被 2026 替换而产能仍 2025 → US 行保留且 out_value=NULL
        b_db = os.path.join(td, 'usgs_b.db')
        shutil.copy2(db_path, b_db)
        conn = sqlite3.connect(b_db)
        try:
            urow = conn.execute("SELECT id FROM datapoint WHERE metric_id='os.supply.region.output' AND country_code='US' AND scope_basis='usgs_est' AND period='2025'").fetchone()[0]
            _insert_row_copy(conn, urow, '2026', 78.0)
            conn.execute('DELETE FROM datapoint WHERE id=?', (urow,))
            conn.commit()
        finally:
            conn.close()
        conn = sqlite3.connect(b_db)
        rows_b = conn.execute('SELECT country_code, out_value, cap_value FROM v_os_usgs_compare ORDER BY country_code').fetchall()
        conn.close()
        assert len(rows_b) == 11, f'场景B丢国: {len(rows_b)}'
        us_b = [r for r in rows_b if r[0] == 'US'][0]
        assert us_b[1] is None and us_b[2] is not None, f'场景B US 应显式 out NULL: {us_b}'
        v_b, _ = _run_export(b_db, td)
        assert len(v_b['overview']['usgsComparison']) == 11, f'Scenario B v_usgs_compare_year 不一致: {len(v_b["overview"]["usgsComparison"])}'
        conn = sqlite3.connect('file:' + b_db.replace(os.sep, '/') + '?mode=ro', uri=True)
        n_vu2 = conn.execute('SELECT COUNT(*) FROM v_os_usgs_compare_year').fetchone()[0]
        conn.close()
        assert n_vu2 == 11, n_vu2
        out['usgs_no_common_year_keeps_row_null_out'] = True

        # 3. A-MEDIUM-1 当月某列 NULL 时 shock 不崩溃且 reading[0] 无 4 位小数回归
        n_db = os.path.join(td, 'null_m.db')
        shutil.copy2(db_path, n_db)
        conn = sqlite3.connect(n_db)
        try:
            last_per = conn.execute("SELECT MAX(period) FROM datapoint WHERE fact_key LIKE 'iai_m:%'").fetchone()[0]
            mid_p = last_per[:4] + '-06'
            conn.execute("UPDATE datapoint SET value=NULL WHERE period=? AND region_code='gcc' AND metric_id LIKE 'os.supply.output.%' AND time_kind='month'", (mid_p,))
            conn.commit()
        finally:
            conn.close()
        v_n, _ = _run_export(n_db, td)
        assert '.000' not in v_n['overview']['shock']['reading'][0]
        out['null_current_month_shock_no_crash_and_clean_decimal'] = v_n['overview']['shock']['reading'][1]

        # 4. B-H2 markers 数量 = 2
        v0, _ = _run_export(db_path, td)
        assert len(v0['overview']['shock']['markers']) == 2, v0['overview']['shock']['markers']
        out['shock_markers_count_two'] = v0['overview']['shock']['markers']

        # 5. guidance 桶
        conn = sqlite3.connect('file:' + db_path.replace(os.sep, '/') + '?mode=ro', uri=True)
        g_bad = conn.execute("SELECT COUNT(*) FROM v_os_fact_candidate WHERE (metric_id='os.supply.region.guidanceOutput' OR measure_kind='guidance') AND white_list_bucket <> 'guidance_output'").fetchone()[0]
        conn.close()
        assert g_bad == 0
        out['guidance_bucket_fixed'] = True

        # 6. B-H1 + B-M5 DOM 级跨年测试
        next_db = os.path.join(td, 'nextyr.db')
        shutil.copy2(db_path, next_db)
        conn = sqlite3.connect(next_db)
        try:
            last_per = conn.execute("SELECT MAX(period) FROM datapoint WHERE metric_id LIKE 'os.supply.output.%' AND time_kind='month'").fetchone()[0]
            y = int(last_per[:4])
            for target_p in (f'{y}-12', f'{y+1}-01'):
                in_list = ','.join("'" + p + "'" for p in PIVOTS)
                cur = conn.execute(
                    f"SELECT * FROM datapoint WHERE metric_id LIKE 'os.supply.output.%' AND time_kind='month' AND period=? AND region_code IN ({in_list})",
                    (last_per,),
                )
                cols_all = [d[0] for d in cur.description]
                for r in cur.fetchall():
                    rd = dict(zip(cols_all, r))
                    rd.pop('id', None)
                    rd['period'] = target_p
                    rd['period_start'] = target_p
                    rd['period_end'] = target_p
                    rd['display_period'] = target_p
                    rd['fact_key'] = f"iai_m:{rd['region_code']}:{target_p}"
                    c2 = list(rd.keys())
                    conn.execute('INSERT INTO datapoint (' + ','.join(c2) + ') VALUES (' + ','.join('?' * len(c2)) + ')', [rd[k] for k in c2])
            conn.commit()
        finally:
            conn.close()
        v_next, js_next_path = _run_export(next_db, td)
        js_file = os.path.join(td, 'dom_test.js')
        open(js_file, 'w', encoding='utf-8').write(NODE_TEST)
        nd = subprocess.run(['node', js_file, os.path.join(BASE, 'web', 'os.html'), js_next_path,
                             os.path.join(BASE, 'web', 'os', 'region.js'), os.path.join(BASE, 'web', 'os', 'europe.html')],
                            cwd=td, capture_output=True, text=True, encoding='utf-8')
        assert nd.returncode == 0, nd.stderr + '\n' + nd.stdout
        out['dom_year_buttons_and_legend_on_next_year'] = nd.stdout.strip()
        out['next_year_period'] = v_next['overview']['meta']['phase2']['lastPeriod']
        return out
    finally:
        shutil.rmtree(td, ignore_errors=True)
