# -*- coding: utf-8 -*-
"""海外供给跨页同源与口径审计（第一步只读审计）。

只读保证：
- 数据库用 SQLite URI `mode=ro` 打开，绝不执行写操作；
- 不修改任何 JS 数据源、HTML 页面或已有脚本；
- 仅新增/覆盖本脚本的两个审计输出文件：
    数据库/data/overseas_audit_result.json
复现：python 数据库/scripts/audit_overseas_consistency.py
"""
import ast
import csv
import json
import os
import re
import sqlite3
import subprocess
import tempfile
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(ROOT, 'web')
DB = os.path.join(ROOT, 'al.db')
RAW = os.path.join(ROOT, 'data', 'raw')
OUT_JSON = os.path.join(ROOT, 'data', 'overseas_audit_result.json')
REGIONS_SLUGS = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']

# ---------- 0. Node 求值加载真实 JS 数据源（临时 .cjs，用完即删） ----------
LOADER_JS = r'''
const fs = require('fs');
global.window = {};
eval(fs.readFileSync(process.env.AUDIT_CN_PATH, 'utf8'));
eval(fs.readFileSync(process.env.AUDIT_OS_PATH, 'utf8'));
eval(fs.readFileSync(process.env.AUDIT_REG_PATH, 'utf8'));
fs.writeFileSync(process.env.AUDIT_TMP_JSON, JSON.stringify({
  CN: window.CN_DATA, OS: window.OS_DATA, REGIONS: window.OS_REGIONS
}), 'utf8');
'''
tmp_cjs = os.path.join(tempfile.gettempdir(), 'overseas_audit_loader_tmp.cjs')
tmp_json = os.path.join(tempfile.gettempdir(), 'overseas_audit_load_tmp.json')
open(tmp_cjs, 'w', encoding='utf-8').write(LOADER_JS)
try:
    env = dict(os.environ, ELECTRON_RUN_AS_NODE='1', AUDIT_TMP_JSON=tmp_json,
               AUDIT_CN_PATH=os.path.join(WEB, 'data', 'cn.js'),
               AUDIT_OS_PATH=os.path.join(WEB, 'data', 'os.js'),
               AUDIT_REG_PATH=os.path.join(WEB, 'os', 'data', 'regions.js'))
    exe = os.environ.get('KIMI_DESKTOP_RUNTIME_NODE')
    cmd = [exe, tmp_cjs] if exe else ['node', tmp_cjs]
    out = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', env=env)
    if out.returncode != 0:
        raise RuntimeError('Node loader failed: ' + out.stderr[-800:])
    data = json.loads(open(tmp_json, encoding='utf-8').read())
finally:
    for f in (tmp_cjs, tmp_json):
        if os.path.exists(f):
            os.unlink(f)

CN, OS, REG = data['CN'], data['OS'], data['REGIONS']

# ---------- 1. 只读连接数据库 ----------
conn = sqlite3.connect('file:' + DB.replace('\\', '/') + '?mode=ro', uri=True)
conn.row_factory = sqlite3.Row
q = lambda sql, args=(): [dict(r) for r in conn.execute(sql, args).fetchall()]

# ---------- 2. IAI 官方 CSV 真值 ----------
iaicsv = os.path.join(RAW, 'iai', 'IAI_primary_aluminium_all_data.csv')
NON_CN_FIXED = ['Africa', 'North America', 'South America', 'Asia (ex China)', 'Oceania', 'Gulf Cooperation Council']
csv_m = {}
with open(iaicsv, encoding='utf-8-sig') as f:
    for r in csv.DictReader(f, delimiter=';'):
        if r['Row'] != 'Data':
            continue
        d = r['Period from'][:7]
        num = lambda k: float(r[k]) if r.get(k) not in (None, '', '-') else 0.0
        eu = num('Europe (inc Russia)') if d >= '2025-01' else num('Western & Central Europe') + num('Russia & Eastern Europe')
        cn = num('China (Estimated)')
        unrep = num('Estimated Unreported to IAI')
        base = sum(num(c) for c in NON_CN_FIXED) + eu
        csv_m[d] = {
            'europe': eu, 'gcc': num('Gulf Cooperation Council'), 'asiaExCn': num('Asia (ex China)'),
            'northAmerica': num('North America'), 'southAmerica': num('South America'),
            'africa': num('Africa'), 'oceania': num('Oceania'), 'unrep': unrep, 'cnIai': cn,
            'ovr': base + unrep,
        }

R = {}

# ===== A. 端到端数值一致性（当前是否对得上） =====
ml_checked = ml_bad = 0
for row in OS['monthlyLong']:
    c = csv_m.get(row['period'])
    for k in ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania', 'unrep', 'ovr', 'cnIai']:
        ml_checked += 1
        if c is None or abs(round(c[k] / 10, 1) - row[k]) > 1e-6:
            ml_bad += 1

ml_by_p = {r['period']: r for r in OS['monthlyLong']}
sub_mv = sub_dcsv = sub_dos = sub_yv = sub_yd = 0
for slug in REGIONS_SLUGS:
    for m in REG[slug]['monthly']:
        p = m['period']
        c = csv_m.get(p)
        sub_mv += 1
        if c is None or abs(round(c[slug] / 10, 1) - m['v']) > 1e-6:
            sub_dcsv += 1
        if p in ml_by_p and abs(ml_by_p[p][slug] - m['v']) > 1e-6:
            sub_dos += 1
        yy, mm = int(p[:4]), int(p[5:7])
        pp = f'{yy-1}-{mm:02d}'
        if pp in csv_m and c and m.get('yoy') is not None:
            sub_yv += 1
            calc_yoy = round((round(c[slug] / 10, 1) / round(csv_m[pp][slug] / 10, 1) - 1) * 100, 1)
            if abs(calc_yoy - m['yoy']) > 0.15:
                sub_yd += 1

ann_closure = []
ann_pt = {p['year']: p for p in OS['annual']['points']}
ann_mismatch = 0
for row in OS['regionalAnnual']['rows']:
    s8 = round(sum(r['v'] for r in row['regions']), 1)
    if abs(s8 - row['v']) > 0.15:
        ann_closure.append((row['year'], 'ovr', row['v'], s8))
    if abs(round(row['china']['v'] + row['v'], 1) - row['worldV']) > 0.15:
        ann_closure.append((row['year'], 'world', row['worldV'], round(row['china']['v'] + row['v'], 1)))
    ap = ann_pt.get(row['year'])
    if ap and (abs(ap['v'] - row['v']) > 1e-6 or abs(ap['chinaIai'] - row['china']['v']) > 1e-6):
        ann_mismatch += 1

R['A_consistency'] = {
    'monthlyLong_vs_csv': {'checked': ml_checked, 'mismatch': ml_bad},
    'subpage_monthly_vs_csv': {'checked': sub_mv, 'mismatch': sub_dcsv},
    'subpage_monthly_vs_osjs': {'checked': sub_mv, 'mismatch': sub_dos},
    'subpage_yoy_vs_csv_recalc': {'checked': sub_yv, 'mismatch_gt_0_15pct': sub_yd},
    'regionalAnnual_closure_diffs': ann_closure,
    'regionalAnnual_vs_annualPoints_mismatch': ann_mismatch,
    'db_reg_tagged_total': q("SELECT COUNT(*) c FROM datapoint WHERE caliber LIKE '[reg:%'")[0]['c'],
    'db_reg_tagged_primary_usable': q("SELECT COUNT(*) c FROM datapoint d JOIN source s ON s.id=d.source_id WHERE d.caliber LIKE '[reg:%' AND d.usable=1 AND s.tier='primary'")[0]['c'],
    'db_secondary_usable_total': q("SELECT COUNT(*) c FROM datapoint d JOIN source s ON s.id=d.source_id WHERE s.tier='secondary' AND d.usable=1")[0]['c'],
    'db_null_url_sources_for_reg': q("SELECT COUNT(*) c FROM datapoint d JOIN source s ON s.id=d.source_id WHERE d.caliber LIKE '[reg:%' AND (s.url IS NULL OR s.url='')")[0]['c'],
}

# ===== B. 库内覆盖缺口、双轨冗余与不完整年伪装 =====
cov = []
for slug in REGIONS_SLUGS:
    n_sub_m = len(REG[slug]['monthly'])
    n_db_m = q("SELECT COUNT(*) c FROM datapoint WHERE metric_id=? AND period_type='月度'", (f'os.supply.output.{slug}',))[0]['c']
    cov.append({
        'slug': slug, 'subpage_month_points': n_sub_m,
        'db_month_rows_in_os_supply_output': n_db_m,
        'missing_month_rows_vs_subpage': max(0, n_sub_m - (n_sub_m if n_db_m else 0)) if n_db_m == 0 else 0,
        'db_month_rows_actual': n_db_m,
    })
# count exact monthly points shown on subpages that are missing from the canonical os.supply.output.<slug> monthly series
missing_month_points_total = sum(c['subpage_month_points'] for c in cov if c['db_month_rows_actual'] == 0)
# plus unrep on overview
unrep_db_m = q("SELECT COUNT(*) c FROM datapoint WHERE metric_id='os.supply.output.unrep' AND period_type='月度'")[0]['c']

partial_2026_annual = q("SELECT metric_id, period, value, period_type, substr(caliber,1,90) cal FROM datapoint WHERE metric_id LIKE 'os.supply.output.%' AND period='2026' AND period_type LIKE '年度%'")

# dual storage of same IAI values under two metric namespaces (all 7 regions)
dual_ns_examples = []
for slug in REGIONS_SLUGS:
    for row in OS['regionalAnnual']['rows']:
        rv = [r['v'] for r in row['regions'] if r['key'] == slug][0]
        rows = q("SELECT metric_id, period, value, period_type FROM datapoint WHERE value=? AND (metric_id=? OR (metric_id='os.supply.region.output' AND caliber LIKE ?))",
                 (rv, f'os.supply.output.{slug}', f'[reg:{slug}]%'))
        if len(rows) > 1:
            dual_ns_examples.append({'slug': slug, 'year': row['year'], 'value': rv, 'rows': rows})

exp_out = sum(len([r for r in REG[s]['curOut'] if r.get('num') is not None]) + len([u for u in REG[s]['usgsCompare'] if u.get('url')]) for s in REGIONS_SLUGS)
act_out = q("SELECT COUNT(*) c FROM datapoint WHERE metric_id='os.supply.region.output' AND caliber LIKE '[reg:%'")[0]['c']
exp_built = sum(len([r for r in REG[s]['curCap'] if r.get('builtNum') is not None]) for s in REGIONS_SLUGS)
act_built = q("SELECT COUNT(*) c FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND caliber LIKE '[reg:%'")[0]['c']
dup_key_groups = q("SELECT metric_id, period, value, COUNT(*) c FROM datapoint WHERE caliber LIKE '[reg:%' AND value IS NOT NULL GROUP BY metric_id, period, value HAVING c>1")

R['B_db_coverage'] = {
    'by_region_monthly': cov,
    'missing_subpage_month_points_in_canonical_db_series': missing_month_points_total,
    'unrep_monthly_rows_in_db': unrep_db_m,
    'partial_2026_labeled_as_annual_rows': partial_2026_annual,
    'partial_2026_annual_count': len(partial_2026_annual),
    'dual_metric_namespace_annual_duplicates': dual_ns_examples,
    'expected_region_output_rows_from_js': exp_out, 'actual_region_output_tagged_rows': act_out,
    'expected_builtCap_from_curCap': exp_built, 'actual_builtCap_tagged_rows': act_built,
    'duplicate_same_metric_period_value_groups': dup_key_groups,
}

# ===== C. 指标口径混杂与字段超载 =====
# exact source buckets from JS url domain
src_buckets = Counter()
curout_2025_mix = []
for slug, r in REG.items():
    for x in r['curOut']:
        u = x.get('url', '')
        b = 'IAI区域列' if 'international-aluminium.org' in u else ('USGS国家' if 'usgs.gov' in u else '公司/单厂/其他')
        src_buckets[b] += 1
        if str(x.get('pkey') or '') == '2025':
            curout_2025_mix.append({'slug': slug, 'bucket': b, 'num': x['num'], 'metric': x['metric'], 'ptype': x.get('ptype')})
    for u in r['usgsCompare']:
        if u.get('url'):
            src_buckets['USGS国家(usgsCompare)'] += 1

# product/shipments/equity items inside output
product_anomalies = []
for slug, r in REG.items():
    for x in r['curOut']:
        t = (x.get('metric', '') + ' ' + x.get('ptype', '') + ' ' + x.get('caliber', ''))
        for kw in ('出货', '铸金属', '净成品', '铸造金属', '50%权益'):
            if kw in t:
                product_anomalies.append({'slug': slug, 'keyword': kw, 'num': x['num'], 'ptype': x.get('ptype'), 'metric': x['metric']})
                break

# IAI YTD period variants
ytd_variants = q("""
SELECT period, period_type, COUNT(*) n FROM datapoint
WHERE metric_id='os.supply.region.output' AND caliber LIKE '%IAI%'
  AND value IN (683.1, 393.2, 455.5, 358.2, 142.2, 107.8, 175.8)
GROUP BY period, period_type ORDER BY period_type
""")
period_2025_naive = q("SELECT value, substr(caliber, instr(caliber,'指标原文：')+5, 30) item FROM datapoint WHERE metric_id='os.supply.region.output' AND period='2025'")
naive_2025_sum = round(sum(r['value'] for r in period_2025_naive), 1)
true_iai_2025_7geo = round(sum(r['v'] for row in OS['regionalAnnual']['rows'] if row['year'] == '2025' for r in row['regions'] if r['geo']), 1)

iso_re = re.compile(r'^(\d{4}|\d{4}-\d{2}|\d{4}-\d{2}-\d{2})$')
non_iso_cnt = sum(r['c'] for r in q("SELECT period, COUNT(*) c FROM datapoint WHERE caliber LIKE '[reg:%' GROUP BY period") if not iso_re.match(str(r['period'])))
non_iso_samples = [r['period'] for r in q("SELECT DISTINCT period FROM datapoint WHERE caliber LIKE '[reg:%'") if not iso_re.match(str(r['period']))][:18]
built_iso = sum(r['c'] for r in q("SELECT period, COUNT(*) c FROM datapoint WHERE metric_id='os.supply.region.builtCap' GROUP BY period") if iso_re.match(str(r['period'])))

capimpact_ptypes = [r['period_type'] for r in q("SELECT DISTINCT period_type FROM datapoint WHERE metric_id='os.supply.region.capImpact' ORDER BY period_type")]
qual_ptypes = [r['period_type'] for r in q("SELECT DISTINCT period_type FROM datapoint WHERE metric_id='os.supply.region.qualitative' ORDER BY period_type")]
qual_units = q("SELECT unit, COUNT(*) c FROM datapoint WHERE metric_id='os.supply.region.qualitative' GROUP BY unit")

prog_all = []
for slug in REGIONS_SLUGS:
    for pb in REG[slug].get('progressBars', []):
        prog_all.append({'slug': slug, 'v': pb['v'], 'short': pb.get('short') or pb.get('label'), 'tag': pb.get('tag'), 'origin_in_js': pb.get('origin')})
prog_no_origin = [p for p in prog_all if not p['origin_in_js']]

planout_rows = q("SELECT period, value, value_text FROM datapoint WHERE metric_id='os.supply.region.qualitative' AND period_type='计划产量/指引说明'")
vps = q("SELECT id, target, claim, support_dp FROM viewpoint")

R['C_caliber_mixing'] = {
    'region_output_total_tagged': act_out,
    'region_output_source_buckets_from_js_urls': dict(src_buckets),
    'product_or_scope_anomalies_in_output': product_anomalies,
    'iai_2026ytd_period_string_variants_in_db': ytd_variants,
    'period_2025_naive_sql_example': {
        'sql': "SELECT SUM(value) FROM datapoint WHERE metric_id='os.supply.region.output' AND period='2025'",
        'rows': len(period_2025_naive), 'naive_sum': naive_2025_sum,
        'true_iai_7geo_sum': true_iai_2025_7geo,
        'overstatement_value': round(naive_2025_sum - true_iai_2025_7geo, 1),
        'overstatement_pct': round((naive_2025_sum / true_iai_2025_7geo - 1) * 100, 1),
        'rows_detail': period_2025_naive,
    },
    'non_iso_period_rows_in_reg_tagged': non_iso_cnt,
    'non_iso_period_samples': non_iso_samples,
    'builtCap_non_iso_period_rows': exp_built - built_iso, 'builtCap_total': exp_built,
    'capImpact_period_type_values': capimpact_ptypes,
    'qualitative_period_type_values': qual_ptypes, 'qualitative_unit_mix': qual_units,
    'progressBars_total': len(prog_all), 'progressBars_missing_origin_in_js': len(prog_no_origin),
    'progressBars_missing_origin_list': prog_no_origin,
    'progressBars_all': prog_all,
    'planOut_guidance_in_value_text': [{'period': r['period'], 'value': r['value'], 'value_text': r['value_text']} for r in planout_rows],
    'viewpoint_rows': vps,
    'added_on_distribution_for_reg': q("SELECT added_on, COUNT(*) c FROM datapoint WHERE caliber LIKE '[reg:%' GROUP BY added_on"),
}

# ===== D. 展示文本硬编码与跨脚本重复 =====
def all_strings(o):
    if isinstance(o, str):
        yield o
    elif isinstance(o, list):
        for x in o:
            yield from all_strings(x)
    elif isinstance(o, dict):
        for v in o.values():
            yield from all_strings(v)

PROSE_KEYS = ['lead', 'capChartNote', 'monthlyNote', 'usgsAxisNote', 'planAxisNote', 'progressAxisNote', 'capAxisNote',
              'capPolicyNoteText', 'planOutNote', 'usgsNa', 'usgsCaliber', 'capCaliber', 'outCaliber', 'planCaliber', 'powerCaliber']
dec_re = re.compile(r'\d+\.\d+')
prose_stat = {}
tot_pd = tot_ov = tot_kd = 0
for slug, r in REG.items():
    live = set()
    for arr, kk in [('curCap', ['builtNum', 'opNum']), ('curOut', ['num']), ('planCap', ['addNum']), ('capPolicy', ['capNum'])]:
        for x in r.get(arr, []):
            for k in kk:
                if isinstance(x.get(k), (int, float)):
                    live.add(round(float(x[k]), 2))
    for pb in r.get('progressBars', []):
        live.add(round(float(pb['v']), 2))
    n = 0
    ov = set()
    fc = {}
    for k in PROSE_KEYS:
        v = r.get(k)
        if v is None:
            continue
        cnt = sum(len(dec_re.findall(s)) for s in all_strings(v))
        if cnt:
            fc[k] = cnt
        for s in all_strings(v):
            for d in dec_re.findall(s):
                if round(float(d), 2) in live:
                    ov.add(round(float(d), 2))
        n += cnt
    kd = sum(len(dec_re.findall(s)) for it in r.get('kpis', []) for k in ('label', 'value', 'note', 'sub') for s in all_strings(it.get(k, '')))
    tot_pd += n
    tot_ov += len(ov)
    tot_kd += kd
    prose_stat[slug] = {'prose_decimal_literals': n, 'by_field': fc, 'kpi_string_decimal_literals': kd,
                        'overlap_with_live_values_count': len(ov), 'overlap_values': sorted(ov)}

# static HTML vs texts comparison
static_mismatch = []
static_nums = {}
for slug in REGIONS_SLUGS:
    h = open(os.path.join(WEB, 'os', f'{slug}.html'), encoding='utf-8').read()
    for sid in ('planSub', 'powerSub'):
        m = re.search(r'id="' + sid + r'"[^>]*>([^<]*)<', h)
        html_txt = m.group(1) if m else None
        js_txt = REG[slug].get('texts', {}).get(sid)
        if html_txt and js_txt and html_txt != js_txt:
            static_mismatch.append({'slug': slug, 'id': sid, 'html_static': html_txt, 'js_texts': js_txt})
    h2 = re.sub(r'<script[\s\S]*?</script>', '', h)
    h2 = re.sub(r'<style[\s\S]*?</style>', '', h2)
    txt = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h2))
    static_nums[f'os/{slug}.html'] = {'decimal_count': len(dec_re.findall(txt)), 'values': dec_re.findall(txt)}
h_os = open(os.path.join(WEB, 'os.html'), encoding='utf-8').read()
h_os2 = re.sub(r'<script[\s\S]*?</script>', '', h_os)
h_os2 = re.sub(r'<style[\s\S]*?</style>', '', h_os2)
static_nums['os.html'] = {'decimal_count': len(dec_re.findall(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h_os2)))),
                          'values': dec_re.findall(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h_os2)))}

# NBS reference hardcoded in fetch_iai.py
fetch_src = open(os.path.join(ROOT, 'scripts', 'fetch_iai.py'), encoding='utf-8').read()
m_nbs = re.search(r"nbs_ref\s*=\s*(\{[^}]+\})", fetch_src)
nbs_ref = ast.literal_eval(m_nbs.group(1)) if m_nbs else {}
cn_points = {str(p['period']): p['value'] for p in CN['output']['points']}
db_cn_y = q("SELECT period, value, period_type, substr(caliber,1,45) cal FROM datapoint WHERE metric_id='cn.supply.output.y'")
nbs_cmp = []
for y, val in nbs_ref.items():
    nbs_cmp.append({'year': y, 'fetch_iai_nbs_ref': val, 'cn_js': cn_points.get(y),
                    'db_annual_rows_for_period': [(r['value'], r['cal']) for r in db_cn_y if r['period'] == y and r['period_type'] == '年度'],
                    'db_cum_rows_for_year_11': [(r['period'], r['value']) for r in db_cn_y if str(r['period']).startswith(y + '-') and r['period_type'] == '累计'][-1:]})

R['D_hardcoding'] = {
    'prose_decimal_stats_by_region': prose_stat,
    'total_prose_decimal_literals': tot_pd,
    'total_kpi_string_decimal_literals': tot_kd,
    'sum_of_per_region_overlap_counts': tot_ov,
    'static_html_vs_texts_mismatches': static_mismatch,
    'static_html_visible_decimals': static_nums,
    'nbs_ref_hardcoded_comparison': nbs_cmp,
    'shock_reading_texts': OS['shock']['reading'],
    'ega_resume_series_in_osjs': OS.get('resumeSeries'),
}

R['E_metric_summary'] = q("""
SELECT m.id, m.name, m.unit, COUNT(d.id) n_rows,
       SUM(CASE WHEN d.caliber LIKE '[reg:%' THEN 1 ELSE 0 END) reg_tagged_rows,
       SUM(CASE WHEN d.value IS NULL THEN 1 ELSE 0 END) null_value_rows,
       SUM(CASE WHEN d.origin='official' THEN 1 ELSE 0 END) origin_official,
       SUM(CASE WHEN d.origin='tool' THEN 1 ELSE 0 END) origin_tool
FROM metric m LEFT JOIN datapoint d ON d.metric_id=m.id
WHERE m.id LIKE 'os.supply.region.%' GROUP BY m.id ORDER BY m.id
""")

with open(OUT_JSON, 'w', encoding='utf-8') as f:
    json.dump(R, f, ensure_ascii=False, indent=2)

print('AUDIT OK (read-only). Saved:', OUT_JSON)
print('A:', R['A_consistency'])
print('B missing subpage monthly in canonical db metrics:', missing_month_points_total, 'partial2026 annual rows:', len(partial_2026_annual),
      'dual ns example groups:', len(dual_ns_examples))
print('C buckets:', R['C_caliber_mixing']['region_output_source_buckets_from_js_urls'])
print('C naive 2025:', {k: v for k, v in R['C_caliber_mixing']['period_2025_naive_sql_example'].items() if k not in ('rows_detail', 'sql')})
print('C non-iso periods:', non_iso_cnt, 'builtCap non-iso:', exp_built - built_iso, 'product anomalies:', len(product_anomalies),
      'prog missing origin:', len(prog_no_origin))
print('D prose decimals:', tot_pd, 'kpi str decimals:', tot_kd, 'overlap sum:', tot_ov,
      'static vs texts mismatches:', len(static_mismatch))
