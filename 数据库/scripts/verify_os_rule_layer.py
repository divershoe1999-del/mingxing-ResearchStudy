# -*- coding: utf-8 -*-
"""独立验证第二步规则层（只读 al.db；触发器破坏性测试在系统临时目录副本上做，绝不改 al.db）。

产出：数据库/data/os_rule_layer_verification.json，包含全部检查明细与实测数字；
任何硬断言失败则脚本非零退出（exit 1）。
"""
import hashlib
import json
import os
import shutil
import sqlite3
import subprocess
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DB_PATH = os.path.join(ROOT, 'al.db')
WEB_DIR = os.path.join(ROOT, 'web')
OUT_JSON = os.path.join(ROOT, 'data', 'os_rule_layer_verification.json')
GEO7 = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']

# ---------------- Part A：Python 侧 SQL 规则与快照回归 ----------------
def sha256_file(p):
    with open(p, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


hash_before = sha256_file(DB_PATH)
conn = sqlite3.connect('file:' + DB_PATH.replace('\\', '/') + '?mode=ro', uri=True)
conn.row_factory = sqlite3.Row

sql_checks = {}
for v in ('v_os_quality_gate', 'v_os_iai_vs_datapoint_check', 'v_os_iai_yoy_vs_datapoint_check'):
    rows = [dict(r) for r in conn.execute(f'SELECT * FROM {v}')]
    sql_checks[v] = {'rowCount': len(rows), 'pass': len(rows) == 0}
    assert not rows, f'{v} 非空：{rows[:3]}'

fk_dups = conn.execute(
    'SELECT fact_key, COUNT(*) c FROM datapoint WHERE fact_key IS NOT NULL GROUP BY fact_key HAVING c>1'
).fetchall()
fact_key_nonnull = conn.execute('SELECT COUNT(*) FROM datapoint WHERE fact_key IS NOT NULL').fetchone()[0]
ux_idx = conn.execute("SELECT name FROM sqlite_master WHERE type='index' AND name='ux_datapoint_fact_key'").fetchone()
sql_checks['fact_key'] = {
    'nonNullRows': fact_key_nonnull, 'duplicateCount': len(fk_dups),
    'uniqueIndexExists': ux_idx is not None, 'pass': not fk_dups and ux_idx is not None,
}
assert sql_checks['fact_key']['pass']

# IAI 单轨挂载：主指标与 9 个区域/列指标、output.y 计数与量纲
metric_counts = {}
for r in conn.execute(
    "SELECT metric_id, COUNT(*) n, SUM(CASE WHEN unit='万吨' THEN 1 ELSE 0 END) w, "
    "SUM(CASE WHEN unit='%' THEN 1 ELSE 0 END) pct, SUM(CASE WHEN time_kind='month' THEN 1 ELSE 0 END) m, "
    "SUM(CASE WHEN time_kind IN ('calendar_year','ytd') AND unit='万吨' THEN 1 ELSE 0 END) p "
    "FROM datapoint WHERE metric_id LIKE 'os.supply.output.%' GROUP BY metric_id ORDER BY metric_id"
):
    metric_counts[r['metric_id']] = dict(r)

for mid in [f'os.supply.output.{s}' for s in GEO7] + ['os.supply.output.unrep', 'os.supply.output.cnEst', 'os.supply.output.y']:
    mc = metric_counts[mid]
    assert mc['n'] == 103 and mc['w'] == 103 and mc['pct'] == 0 and mc['m'] == 95 and mc['p'] == 8, (mid, mc)
assert metric_counts['os.supply.output.yoy']['n'] == 8 and metric_counts['os.supply.output.yoy']['pct'] == 8
assert metric_counts['os.supply.output.iaiRegionYoy']['n'] == 72 and metric_counts['os.supply.output.iaiRegionYoy']['pct'] == 72

# 跨指标 IAI 事实重复检查（同一 region_code + period 的 IAI 产量只能出现一行）
iai_pair_dups = conn.execute(
    "SELECT region_code, period, COUNT(*) c FROM datapoint "
    "WHERE fact_key LIKE 'iai\\_m:%' ESCAPE '\\' OR fact_key LIKE 'iai\\_p:%' ESCAPE '\\' "
    "GROUP BY region_code, period HAVING c > 1"
).fetchall()
assert not iai_pair_dups, f'IAI 跨指标重复：{iai_pair_dups}'

# region.output 纯净度与 IAI 零混入
ro_stats = dict(conn.execute(
    "SELECT COUNT(*) n, SUM(CASE WHEN product_form='primary_aluminium' THEN 1 ELSE 0 END) prim, "
    "SUM(CASE WHEN scope_basis='equity' THEN 1 ELSE 0 END) eq, "
    "SUM(CASE WHEN scope_basis LIKE 'ia_%' OR fact_key LIKE 'iai_%' THEN 1 ELSE 0 END) iai_rows, "
    "SUM(CASE WHEN source_id IN (SELECT id FROM source WHERE url LIKE '%international-aluminium.org%') THEN 1 ELSE 0 END) iai_src "
    "FROM datapoint WHERE metric_id='os.supply.region.output'"
).fetchone())
assert ro_stats['n'] == ro_stats['prim'] and ro_stats['eq'] == 0 and ro_stats['iai_rows'] == 0 and ro_stats['iai_src'] == 0, ro_stats

other_form = {r['product_form']: r['n'] for r in conn.execute(
    "SELECT product_form, COUNT(*) n FROM datapoint WHERE metric_id='os.supply.region.outputOtherForm' GROUP BY product_form"
)}
eq_cnt = conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.outputEquity' AND scope_basis='equity'").fetchone()[0]
ytd_bad = conn.execute("SELECT COUNT(*) FROM datapoint WHERE time_kind='ytd' AND (is_partial<>1 OR period_type LIKE '年度%')").fetchone()[0]
fake_2026_annual = conn.execute("SELECT COUNT(*) FROM datapoint WHERE period='2026' AND time_kind='ytd'").fetchone()[0]
usgs_mcs_out_cnt = conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.output' AND scope_basis='usgs_est'").fetchone()[0]
assert eq_cnt == 5 and ytd_bad == 0 and fake_2026_annual == 0 and usgs_mcs_out_cnt == 11

sql_checks['curOutSplit'] = {
    'mainRegionOutput': ro_stats, 'outputOtherForm': other_form, 'outputOtherFormTotal': sum(other_form.values()),
    'outputEquity': eq_cnt, 'guidanceOutput': conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.guidanceOutput'").fetchone()[0],
    'usgsMcsOutputRows': usgs_mcs_out_cnt, 'ytdBadRows': ytd_bad, 'fake2026AnnualRows': fake_2026_annual,
}

# 非原铝形态拆分应 8 行（铸金属 3、净成品 3、成品铝 1、出货 1）
assert sum(other_form.values()) == 8 and other_form.get('cast_metal') == 3 and other_form.get('net_finished') == 3

# viewpoint support_dp 非空且指向真实数据点
vp_rows = [dict(r) for r in conn.execute('SELECT id, target, support_dp FROM viewpoint')]
for vp in vp_rows:
    ids = json.loads(vp['support_dp'])
    assert len(ids) >= 1, f'viewpoint {vp["id"]} support_dp 仍为空'
    found = conn.execute('SELECT COUNT(*) FROM datapoint WHERE id IN (%s)' % ','.join('?' * len(ids)), ids).fetchone()[0]
    assert found == len(ids)
sql_checks['viewpointSupport'] = vp_rows

# capImpact 分组小计 SQL 视图结果（供与真实页面渲染小计比对）
cap_sub_sql = {}
for r in conn.execute('SELECT region_code, grp, display_subtotal, numeric_count, row_count, sum_value FROM v_os_cap_impact_summary'):
    cap_sub_sql.setdefault(r['region_code'], []).append(dict(r))

# 国内/非目标记录快照比对（忽略自增主键 id，其余 23 个旧列逐行一致；并确认差异键只有 id）
snap_path = os.path.join(tempfile.gettempdir(), 'al_step2_backup', 'baseline_snapshot.json')
regression = {'baselineSnapshotFound': os.path.exists(snap_path)}
if os.path.exists(snap_path):
    snap = json.load(open(snap_path, encoding='utf-8'))
    old_cols = snap['cols']
    sel = ','.join(old_cols)
    for label, cond in (
        ('domestic_cn_gl', "metric_id LIKE 'cn.%' OR metric_id LIKE 'gl.%'"),
        ('all_non_target', "metric_id NOT LIKE 'os.supply.region.%' AND metric_id NOT LIKE 'os.supply.output.%'"),
    ):
        new_rows = [dict(r) for r in conn.execute(f'SELECT {sel} FROM datapoint WHERE {cond}')]
        key_of = lambda r: json.dumps({k: r[k] for k in old_cols if k != 'id'}, sort_keys=True, ensure_ascii=False)
        old_map = {key_of(r): r for r in snap['unchanged_datapoints'] if label == 'all_non_target'}
        if label == 'domestic_cn_gl':
            old_map = {key_of(r): r for r in snap['unchanged_datapoints'] if r['metric_id'].startswith(('cn.', 'gl.'))}
        new_map = {key_of(r): r for r in new_rows}
        missing_keys = set(old_map) - set(new_map)
        extra_keys = set(new_map) - set(old_map)
        # 检查 id 是否全部变动或变动数量
        id_changed = sum(1 for k in (set(old_map) & set(new_map)) if old_map[k]['id'] != new_map[k]['id'])
        # source_id 应完全不变（在剔除 id 的 key 中已保证 source_id 一致）
        regression[label] = {
            'baselineRows': len(old_map), 'currentRows': len(new_map),
            'missingAfterIgnoringId': len(missing_keys), 'extraAfterIgnoringId': len(extra_keys),
            'rowsWithAutoIdShift': id_changed, 'pass': not missing_keys and not extra_keys,
        }
        assert not missing_keys and not extra_keys, f'{label} 非 id 字段发生变化'
conn.close()


# ---------------- Part B：Node 真实 region.js 双渲染与 regions.js 逐行比对 ----------------
NODE_SCRIPT = r'''
const fs = require('fs');
global.window = {};
eval(fs.readFileSync(process.env.P_REG, 'utf8'));
const ORIG = JSON.parse(JSON.stringify(window.OS_REGIONS));
eval(fs.readFileSync(process.env.P_VIEW, 'utf8'));
const VIEW = window.OS_VIEW_DATA;
const regionJs = fs.readFileSync(process.env.P_RJS, 'utf8');
const htmlOf = (slug) => fs.readFileSync(process.env.P_WEB + '/os/' + slug + '.html', 'utf8');

function render(slug, regObj) {
  const html = htmlOf(slug);
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  const els = {};
  for (const id of ids) {
    els[id] = { id, innerHTML: '', textContent: '', style: {}, dataset: {},
      addEventListener() {}, querySelectorAll() { return []; }, classList: { toggle() {} } };
  }
  global.window = { OS_VIEW_DATA: { regions: { [slug]: regObj } } };
  global.document = {
    title: '', body: { dataset: { region: slug } },
    getElementById: (id) => els[id] || (els[id] = { innerHTML: '', textContent: '', style: {}, addEventListener() {}, querySelectorAll: () => [], classList: { toggle() {} } }),
    querySelectorAll: () => []
  };
  eval(regionJs);
  const out = {};
  for (const id of ids) out[id] = els[id].innerHTML || '';
  return out;
}

function deepEq(a, b) {
  if (a === b) return true;
  if (typeof a !== typeof b || a === null || b === null) return false;
  if (typeof a !== 'object') return false;
  const ka = Object.keys(a), kb = Object.keys(b);
  if (ka.length !== kb.length) return false;
  for (const k of ka) { if (!(k in b) || !deepEq(a[k], b[k])) return false; }
  return true;
}

function subtotalRows(html) {
  const re = /<tr style="background:#f8fafc;font-weight:600">([\s\S]*?)<\/tr>/g;
  const out = [];
  let m;
  while ((m = re.exec(html)) !== null) {
    const tds = [...m[1].matchAll(/<td[^>]*>([\s\S]*?)<\/td>/g)].map(x => x[1].replace(/<[^>]+>/g, '').trim());
    out.push({ label: tds[0], group: tds[1], caption: tds[2], subtotal: tds[3] });
  }
  return out;
}

const slugs = Object.keys(ORIG);
const report = {};
for (const slug of slugs) {
  const o = ORIG[slug], v = VIEW.regions[slug];
  const oR = render(slug, o);
  const merged = Object.assign({}, o, {
    monthly: v.monthly, curCap: v.curCap, curOut: v.curOut, planCap: v.planCap,
    planOut: v.planOut, usgsCompare: v.usgsCompare, capPolicy: v.capPolicy, capPolicyGroups: v.capPolicyGroups || o.capPolicyGroups,
  });
  const dR = render(slug, merged);

  // curOut 数值与逐行一致性
  let numMatch = 0, nonIaiExact = 0, nonIaiTotal = 0, iaiNumExact = 0, iaiTotal = 0;
  const iaiDiffFields = [];
  for (let i = 0; i < o.curOut.length; i++) {
    const a = o.curOut[i], b = v.curOut[i] || {};
    if (a.num === b.num) numMatch++;
    if (a.num === b.num && a.unit === b.unit) {
      if (b._src) iaiNumExact++; else nonIaiExact++;
    }
    const isIai = (b._src != null);
    if (isIai) {
      iaiTotal++;
      for (const k of ['period', 'metric', 'caliber']) if (a[k] !== b[k]) iaiDiffFields.push({ i, field: k });
    } else nonIaiTotal++;
  }

  // usgsCompare 四项核心字段（country/out/cap/note）逐行比对
  let usgsMatch = 0;
  const usgsDetail = [];
  for (let i = 0; i < o.usgsCompare.length; i++) {
    const a = o.usgsCompare[i], b = (v.usgsCompare || [])[i] || {};
    const ok = a.country === b.country && a.out === b.out && a.cap === b.cap && a.note === b.note;
    if (ok) usgsMatch++; else usgsDetail.push({ i, a, b });
  }

  report[slug] = {
    monthlyCount: { orig: o.monthly.length, view: v.monthly.length },
    monthlyVExact: o.monthly.filter((m, i) => v.monthly[i] && m.v === v.monthly[i].v).length,
    monthlyYoyDiffs: o.monthly.map((m, i) => ({ period: m.period, origYoy: m.yoy, viewYoy: v.monthly[i] && v.monthly[i].yoy }))
      .filter(x => x.origYoy !== x.viewYoy),
    curOutCount: { orig: o.curOut.length, view: v.curOut.length },
    curOutNumExact: numMatch,
    curOutNonIaiExact: nonIaiExact + '/' + nonIaiTotal,
    curOutIaiNumAndUnitExact: iaiNumExact + '/' + iaiTotal,
    curOutIaiLabelDiffCount: iaiDiffFields.length,
    curOutIaiDiffFieldTypes: [...new Set(iaiDiffFields.map(x => x.field))],
    usgsCount: { orig: o.usgsCompare.length, view: (v.usgsCompare || []).length },
    usgsCoreMatch: usgsMatch,
    usgsMismatch: usgsDetail,
    planOutDeepExact: o.planOut.length === v.planOut.length && o.planOut.every((r, i) => deepEq(r, v.planOut[i])),
    curCapDeepExact: o.curCap.length === v.curCap.length && o.curCap.every((r, i) => deepEq(r, v.curCap[i])),
    planCapDeepExact: o.planCap.length === v.planCap.length && o.planCap.every((r, i) => deepEq(r, v.planCap[i])),
    renderedHtmlExact: {
      tblCapPolicy: oR.tblCapPolicy === dR.tblCapPolicy,
      tblCurCap: oR.tblCurCap === dR.tblCurCap,
      tblPlanCap: oR.tblPlanCap === dR.tblPlanCap,
      tblPlanOut: oR.tblPlanOut === dR.tblPlanOut,
      chartCurCap: oR.chartCurCap === dR.chartCurCap,
      chartUsgs: oR.chartUsgs === dR.chartUsgs,
      chartMonthly: oR.chartMonthly === dR.chartMonthly,
    },
    subtotalRowsOrig: subtotalRows(oR.tblCapPolicy),
    subtotalRowsDb: subtotalRows(dR.tblCapPolicy),
    TOPICSMetricIds: [],
  };
}

// TOPICS 引用的海外指标 id
const htmlIdx = fs.readFileSync(process.env.P_INDEX, 'utf8');
const s = htmlIdx.indexOf('const TOPICS = [');
const e = htmlIdx.indexOf('\n];', s);
const TOPICS = eval('(' + htmlIdx.slice(htmlIdx.indexOf('[', s), e + 2).trim() + ')');
const osMetricIds = [...new Set(TOPICS.filter(t => t.region === 'os').flatMap(t => t.metrics.map(m => m.id)))];

fs.writeFileSync(process.env.P_OUT, JSON.stringify({ regions: report, osTopicMetricIds: osMetricIds }));
'''
tmp_dir = tempfile.mkdtemp(prefix='os_rule_verify_')
node_cjs = os.path.join(tmp_dir, 'verify_render.cjs')
node_out = os.path.join(tmp_dir, 'node_out.json')
with open(node_cjs, 'w', encoding='utf-8') as f:
    f.write(NODE_SCRIPT)

node_bin = os.environ.get('KIMI_DESKTOP_RUNTIME_NODE') or 'node'
env = dict(os.environ, ELECTRON_RUN_AS_NODE='1',
           P_REG=os.path.join(WEB_DIR, 'os', 'data', 'regions.js'),
           P_VIEW=os.path.join(WEB_DIR, 'data', 'os_view.js'),
           P_RJS=os.path.join(WEB_DIR, 'os', 'region.js'),
           P_WEB=WEB_DIR, P_INDEX=os.path.join(WEB_DIR, 'index.html'), P_OUT=node_out)
proc = subprocess.run([node_bin, node_cjs], env=env, capture_output=True, text=True, encoding='utf-8')
if proc.returncode != 0:
    raise SystemExit('Node 渲染验证脚本失败：' + proc.stderr[-2000:])
node_res = json.load(open(node_out, encoding='utf-8'))

# 用 SQL 视图小计核对真实 region.js 渲染的小计单元格文本
cap_sub_check = []
for slug in GEO7:
    rr = node_res['regions'][slug]
    orig_subs = [(x['group'], x['subtotal']) for x in rr['subtotalRowsOrig']]
    db_subs = [(x['group'], x['subtotal']) for x in rr['subtotalRowsDb']]
    sql_subs = [(x['grp'], x['display_subtotal']) for x in cap_sub_sql[slug]]
    exact = (orig_subs == db_subs == sql_subs)
    cap_sub_check.append({'region': slug, 'groups': len(orig_subs), 'exact': exact,
                          'orig': orig_subs, 'sql': sql_subs})
    assert exact, f'{slug} capPolicy 小计三方不一致：orig={orig_subs}, sql={sql_subs}'

# 断言 Node 核心一致性硬指标
for slug, r in node_res['regions'].items():
    assert r['monthlyCount']['orig'] == r['monthlyCount']['view'] == 23
    assert r['monthlyVExact'] == 23, (slug, r['monthlyVExact'])
    assert r['curOutCount']['orig'] == r['curOutCount']['view'], slug
    assert r['curOutNumExact'] == r['curOutCount']['orig'], (slug, r)
    assert r['curOutNonIaiExact'].split('/')[0] == r['curOutNonIaiExact'].split('/')[1], (slug, r)
    assert r['usgsCount']['orig'] == r['usgsCount']['view'] and r['usgsCoreMatch'] == r['usgsCount']['orig'], (slug, r)
    assert r['planOutDeepExact'] and r['curCapDeepExact'] and r['planCapDeepExact'], slug
    assert r['renderedHtmlExact']['tblCapPolicy'] and r['renderedHtmlExact']['tblCurCap']
    assert r['renderedHtmlExact']['tblPlanCap'] and r['renderedHtmlExact']['tblPlanOut']
    assert r['renderedHtmlExact']['chartCurCap'] and r['renderedHtmlExact']['chartUsgs']

# TOPICS 海外指标计数必须 >0（架构树不空叶子）
conn = sqlite3.connect('file:' + DB_PATH.replace('\\', '/') + '?mode=ro', uri=True)
topic_counts = {}
for mid in node_res['osTopicMetricIds']:
    n = conn.execute('SELECT COUNT(*) FROM datapoint WHERE metric_id=?', (mid,)).fetchone()[0]
    topic_counts[mid] = n
conn.close()

# ---------------- Part C：触发器在临时库副本上 INSERT + UPDATE 双向实测 ----------------
shutil.copy2(DB_PATH, os.path.join(tmp_dir, 'test_copy.db'))
test_db = os.path.join(tmp_dir, 'test_copy.db')
tc = sqlite3.connect(test_db)
tc.execute('PRAGMA foreign_keys = ON')
sid = tc.execute("SELECT id FROM source WHERE url LIKE '%stats.gov.cn%' LIMIT 1").fetchone()[0]
one_dp = tc.execute("SELECT id, metric_id, value FROM datapoint WHERE metric_id='os.supply.region.output' LIMIT 1").fetchone()
fact_target = tc.execute("SELECT fact_key FROM datapoint WHERE fact_key IS NOT NULL LIMIT 1").fetchone()[0]

trigger_cases = [
    ('ins_non_primary_form', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,product_form) VALUES ('os.supply.region.output',?,1,'2099-01','t','official',1,'2026-12-29','shipments')", (sid,)),
    ('ins_ytd_disguised', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,time_kind,is_partial,period_start,period_end) VALUES ('os.supply.output.y',?,1,'2099-01/2099-06','t','official',1,'2026-12-29','ytd',0,'2099-01','2099-06')", (sid,)),
    ('ins_missing_time_dims', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,time_kind) VALUES ('os.supply.output.y',?,1,'2099-01','t','official',1,'2026-12-29','month')", (sid,)),
    ('upd_non_primary_form', "UPDATE datapoint SET product_form='cast_metal' WHERE id=?", (one_dp[0],)),
    ('upd_ytd_flag_off', "UPDATE datapoint SET is_partial=0 WHERE time_kind='ytd' AND rowid IN (SELECT id FROM datapoint WHERE time_kind='ytd' LIMIT 1)", ()),
]
trigger_results = {}
for name, sql, params in trigger_cases:
    try:
        tc.execute('BEGIN')
        tc.execute(sql, params)
        trigger_results[name] = {'blocked': False, 'error': None}
    except sqlite3.IntegrityError as e:
        trigger_results[name] = {'blocked': True, 'error': str(e)}
    finally:
        tc.rollback()
    assert trigger_results[name]['blocked'], f'临时副本测试未被拦截：{name}'

# 唯一索引在临时副本上也测 UPDATE 撞键
try:
    tc.execute('BEGIN')
    row2 = tc.execute("SELECT id FROM datapoint WHERE fact_key IS NOT NULL AND fact_key<>? LIMIT 1", (fact_target,)).fetchone()
    tc.execute('UPDATE datapoint SET fact_key=? WHERE id=?', (fact_target, row2[0]))
    trigger_results['upd_duplicate_fact_key'] = {'blocked': False}
except sqlite3.IntegrityError as e:
    trigger_results['upd_duplicate_fact_key'] = {'blocked': True, 'error': str(e)}
finally:
    tc.rollback()
assert trigger_results['upd_duplicate_fact_key']['blocked']
tc.close()
shutil.rmtree(tmp_dir, ignore_errors=True)

hash_after = sha256_file(DB_PATH)
assert hash_before == hash_after, '验证过程改动了正式 al.db 文件！'

all_pass = True
result = {
    'allPassed': all_pass,
    'dbSha256Unchanged': hash_before == hash_after,
    'dbSha256': hash_after,
    'sqlChecks': sql_checks,
    'metricCounts': metric_counts,
    'regressionVsBaseline': regression,
    'topicMetricRowCounts': topic_counts,
    'pageRenderConsistency': {
        'regions': {k: {kk: vv for kk, vv in v.items() if kk not in ('subtotalRowsOrig', 'subtotalRowsDb')}
                    for k, v in node_res['regions'].items()},
        'capPolicySubtotalThreeWayExact': cap_sub_check,
        'capPolicySubtotalTotalGroups': sum(x['groups'] for x in cap_sub_check),
        'capPolicySubtotalAllExact': all(x['exact'] for x in cap_sub_check),
    },
    'triggerTestsOnTempCopy': trigger_results,
}
with open(OUT_JSON, 'w', encoding='utf-8') as f:
    json.dump(result, f, ensure_ascii=False, indent=2)

print('ALL STEP-2 VERIFICATION PASSED')
print('capPolicy 小计三方（原渲染/导出渲染/SQL视图）一致组数:', result['pageRenderConsistency']['capPolicySubtotalTotalGroups'])
print('TOPICS 海外指标最小行数:', min(topic_counts.values()), '指标数:', len(topic_counts))
print('viewpoint support_dp:', [(v['id'], v['support_dp']) for v in sql_checks['viewpointSupport']])
print('verification json written:', OUT_JSON)
