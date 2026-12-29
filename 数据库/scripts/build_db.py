# -*- coding: utf-8 -*-
"""
根据 schema.sql、网页架构树（index.html 的 TOPICS）与已核验数据构建 SQLite 数据库 al.db。
- 一手（tier='primary'）数据点：usable=1，进图表与结论
- 二手（tier='secondary'）数据点：仅留痕 usable=0，触发器强制拦截未追溯的 usable=1
"""
import csv
import glob
import json
import os
import sqlite3
import subprocess
import sys
import hashlib
import re as _re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import os_rule_helpers as H
import os_rule_views as RV
import phase1_migration as P1M
DB_PATH = os.path.join(ROOT, 'al.db')
SCHEMA_PATH = os.path.join(ROOT, 'schema.sql')
WEB_DIR = os.path.join(ROOT, 'web')
RAW_DIR = os.path.join(ROOT, 'data', 'raw')
TODAY = '2026-12-23'

# 1. 用 Node 读取 index.html 的 TOPICS 与 cn.js 的 CN_DATA（保持网页与 SQLite 同源）
node_script = r"""
const fs = require('fs');
const html = fs.readFileSync(process.argv[2], 'utf8');
const s = html.indexOf('const TOPICS = [');
const e = html.indexOf('\n];', s);
const arr = html.slice(html.indexOf('[', s), e + 2).trim();
const TOPICS = eval('(' + arr + ')');
const window = {};
eval(fs.readFileSync(process.argv[3], 'utf8'));
eval(fs.readFileSync(process.argv[4], 'utf8'));
eval(fs.readFileSync(process.argv[5], 'utf8'));
console.log(JSON.stringify({TOPICS, CN: window.CN_DATA, OS: window.OS_DATA, REGIONS: window.OS_REGIONS}));
"""
import shutil, tempfile
node_bin = shutil.which('node.cmd') or shutil.which('node') or 'node'
with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False, encoding='utf-8', dir=RAW_DIR) as tf:
    tf.write(node_script)
    tmp_js = tf.name
try:
    out = subprocess.run(['cmd.exe', '/c', node_bin, tmp_js, os.path.join(WEB_DIR, 'index.html'), os.path.join(WEB_DIR, 'data', 'cn.js'), os.path.join(WEB_DIR, 'data', 'os.js'), os.path.join(WEB_DIR, 'os', 'data', 'regions.js')],
                         capture_output=True, text=True, encoding='utf-8', check=True)
finally:
    os.unlink(tmp_js)
data = json.loads(out.stdout)
TOPICS, CN, OS, REGIONS = data['TOPICS'], data['CN'], data['OS'], data['REGIONS']

if os.path.exists(DB_PATH):
    os.remove(DB_PATH)
conn = sqlite3.connect(DB_PATH)
conn.execute('PRAGMA foreign_keys = ON')
conn.executescript(open(SCHEMA_PATH, encoding='utf-8').read())
RV.apply_to(conn)

# 2. node & metric
SIDE_NAME = {'supply': '供给端', 'demand': '需求端', 'summary': '汇总'}
REGION_NAME = {'cn': '国内', 'os': '海外', 'gl': '全球汇总层'}
nodes = [('global', None, 0, None, None, '全球 · 铝产业链')]
seen_l1, seen_l2 = set(), set()
for t in TOPICS:
    r = t['region']
    if r not in seen_l1:
        seen_l1.add(r)
        nodes.append((r, 'global', 1, r, None, REGION_NAME.get(r, r)))
    l2_id = r + '.' + t['side']
    if l2_id not in seen_l2:
        seen_l2.add(l2_id)
        nodes.append((l2_id, r, 2, r, t['side'], SIDE_NAME.get(t['side'], t['side'])))
    chain = t.get('chain') or ('price' if t['id'] == 'gl.price' else 'aluminum')
    nodes.append((t['id'], l2_id, 3, r, t['side'], t['name'], t.get('note'), t.get('ref'), t.get('gap'), chain))

for n in nodes:
    if len(n) == 6:
        nid, pid, lv, rg, sd, nm = n
        conn.execute('INSERT INTO node (id,parent_id,level,region,side,name) VALUES (?,?,?,?,?,?)',
                     (nid, pid, lv, rg, sd, nm))
    elif len(n) == 10:
        nid, pid, lv, rg, sd, nm, note, ref, gap, chain = n
        conn.execute('INSERT INTO node (id,parent_id,level,region,side,name,note,report_ref,gap,chain) VALUES (?,?,?,?,?,?,?,?,?,?)',
                     (nid, pid, lv, rg, sd, nm, note, ref, gap, chain))
    else:
        nid, pid, lv, rg, sd, nm, note, ref, gap = n
        conn.execute('INSERT INTO node (id,parent_id,level,region,side,name,note,report_ref,gap) VALUES (?,?,?,?,?,?,?,?,?)',
                     (nid, pid, lv, rg, sd, nm, note, ref, gap))

for t in TOPICS:
    for i, m in enumerate(t['metrics']):
        conn.execute(
            'INSERT INTO metric (id,node_id,name,unit,definition,why,caliber_risk,common_source,freq,report_ref,sort) '
            'VALUES (?,?,?,?,?,?,?,?,?,?,?)',
            (m['id'], t['id'], m['name'], m.get('unit'), m['def'], m.get('why'), m.get('risk'), m.get('src'), m.get('freq'), t.get('ref'), i)
        )

# 3. source 表（每个 URL 都来自 cn.js / 华创 README / 官方实测，不虚构链接）
sources = {}
def add_src(key, org, title, url, access_way, source_type, tier, pub_date=None, upstream=None, upstream_url=None, note=None, traced_on=None):
    traced = traced_on or (TODAY if (tier == 'primary' and upstream is None) else None)
    cur = conn.execute(
        'INSERT INTO source (org,title,pub_date,url,access_way,source_type,tier,upstream,upstream_url,traced_on,note,added_on) '
        'VALUES (?,?,?,?,?,?,?,?,?,?,?,?)',
        (org, title, pub_date, url, access_way, source_type, tier, upstream, upstream_url, traced, note, TODAY)
    )
    sources[key] = cur.lastrowid

add_src('nbs_mon', '国家统计局', '国家数据·月度数据：原铝（电解铝）产量（新版官方接口）',
        'https://data.stats.gov.cn/dg/website/page.html#/pc/national/monthData', '国家数据新版 API（POST /dg/website/publicrelease/web/external/stream/esData）',
        '官方统计', 'primary', pub_date='2026-12-15', note='旧版 easyquery.htm 已下线（403 reason:UrlACL）；新版接口 Python 直连 200，复现脚本 scripts/fetch_nbs_monthly.py')

add_src('nbs_2025_12', CN['output']['source']['org'], CN['output']['source']['title'], CN['output']['source']['url'],
        CN['output']['source']['access'], '官方统计', 'primary', pub_date=CN['output']['source']['pub'])

# 年鉴表 13-12 各版 URL → 对应年份映射（只使用 cn.js 中已核验的 URL）
yb13_urls = {u['label']: u['url'] for u in CN['yearbookOutput']['urls']}
yb12_map = {
    2019: '《中国统计年鉴 2021》', 2020: '《中国统计年鉴 2021》', 2021: '《中国统计年鉴 2022》',
    2022: '《中国统计年鉴 2024》', 2023: '《中国统计年鉴 2025》', 2024: '《中国统计年鉴 2026》',
    2025: '《中国统计年鉴 2026》',
}
src_yb12 = {}
for y, book in yb12_map.items():
    url = next(u for lbl, u in yb13_urls.items() if lbl.startswith(book))
    k = f'yb12_{y}'
    add_src(k, '国家统计局', book + ' 表 13-12 主要工业产品产量', url, '官网免费 JPG 原图核读', '官方统计', 'primary', pub_date=None, note='年鉴表 13-12 年度核实口径（两位小数）')

cap15_urls = [u['url'] for u in CN['officialCapacity']['urls']]
cap_map = {
    2016: 'https://www.stats.gov.cn/sj/ndsj/2018/html/CH1315.jpg',
    2017: 'https://www.stats.gov.cn/sj/ndsj/2018/html/CH1315.jpg',
    2018: 'https://www.stats.gov.cn/sj/ndsj/2019/html/C1315.jpg',
    2019: 'https://www.stats.gov.cn/sj/ndsj/2020/html/C1315.jpg',
    2020: 'https://www.stats.gov.cn/sj/ndsj/2021/html/C13-15.jpg',
    2021: 'https://www.stats.gov.cn/sj/ndsj/2022/html/C13-15.jpg',
    2022: 'https://www.stats.gov.cn/sj/ndsj/2023/html/C13-15.jpg',
    2023: 'https://www.stats.gov.cn/sj/ndsj/2024/html/C13-15.jpg',
    2024: 'https://www.stats.gov.cn/sj/ndsj/2025/html/C13-15.jpg',
    2025: 'https://www.stats.gov.cn/sj/ndsj/2026/html/C13-15.jpg',
}
for url in sorted(set(cap_map.values())):
    yr_in_label = url.split('/ndsj/')[1].split('/')[0]
    add_src(f'cap15_{yr_in_label}', '国家统计局', f'《中国统计年鉴 {yr_in_label}》表 13-15 全国规模以上工业主要产品生产能力',
            url, '官网免费 JPG 原图逐张核读', '官方统计', 'primary', note='产品：原铝(电解铝)，目录代码 3130710，年末生产能力')

add_src('ald_wind', '北京阿拉丁中营商务咨询有限公司（ALD）', '中国:在产产能:电解铝（月度序列，Wind EDB 代码 S5809465）',
        'https://www.aladdiny.com/', 'Wind EDB（wind_query_economic_indicator_data，code=S5809465）', '第三方数据商原始序列', 'primary',
        pub_date='2026-12-07', upstream_url=None, note='数据商原始序列经 Wind EDB 提取，按本库纪律 tier=primary；本地原始 CSV 存 data/raw/wind_ald_running_cap.csv')

# 二手来源（只能留痕 usable=0）
add_src('hc_hc', '华创证券', '《有色金属行业 2027 年度投资策略》铝章节 p10 / p13（公开预览）',
        'https://www.sdyanbao.com/detail/1008716', '第三方研报平台公开预览页', '研报', 'secondary', pub_date='2026-11-23',
        upstream='SMM / ALD', note='券商研报属二手来源，必须追溯至数据商原始序列')
add_src('sec_zj', '中信建投（转引，上海金属网转载）', '电解铝运行产能转引报道',
        'https://www.shmet.com/news/newsDetail-2-929351.html', '媒体网页', '媒体', 'secondary', upstream='ALD')
add_src('sec_ht1', '华泰期货周报（转引）', '电解铝产能周报（2026-10-18）',
        'https://www.sgpjbg.com/searchtag/27472978.html', '第三方研报库', '期货周报', 'secondary', upstream='SMM / 钢联')
add_src('sec_ht2', '华泰期货周报（转引）', '电解铝产能周报（2026-12-18）',
        'http://m.hibor.net/wap_detail.aspx?id=4dc38f95b501ef694701e588f1c6c67b', '第三方研报库', '期货周报', 'secondary', upstream='SMM / 钢联')
add_src('sec_xh', '新湖期货（转引，世铝网转载）', '新湖期货 2027 铝年报',
        'https://market.cnal.com/analysis/2026/12-21/1797841781674125.shtml', '行业网站转载', '期货年报', 'secondary', upstream='未标明')

# 4. datapoint 表
DIM_COLS = [
    'region_code', 'country_code', 'entity_level', 'scope_basis', 'product_form',
    'time_kind', 'is_partial', 'period_start', 'period_end', 'display_period',
    'measure_kind', 'ratio_kind', 'additivity_group', 'record_type', 'in_current_cap',
    'value_high', 'fact_key', 'color_seg_json', 'extra_json',
]

def add_dp(mid, sid, period, value=None, unit='万吨', ptype='月度', caliber='', origin='official',
           usable=1, unverified=None, vtext=None, added_on=None, **dims):
    bad = set(dims) - set(DIM_COLS)
    if bad:
        raise ValueError(f'未知 datapoint 维度列: {bad}')
    cols = ['metric_id', 'source_id', 'value', 'value_text', 'unit', 'period', 'period_type',
            'caliber', 'origin', 'usable', 'unverified', 'added_on']
    vals = [mid, sid, value, vtext, unit, period, ptype, caliber, origin, usable, unverified, added_on or TODAY]
    for k in DIM_COLS:
        v = dims.get(k)
        if v is not None:
            cols.append(k)
            vals.append(v)
    sql = 'INSERT INTO datapoint (' + ','.join(cols) + ') VALUES (' + ','.join('?' * len(cols)) + ')'
    cur = conn.execute(sql, vals)
    return cur.lastrowid

# 4a. 月度官方产量 / 同比 / 累计
with open(os.path.join(RAW_DIR, 'nbs_al_monthly_official.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        per = r['period']
        if r['value']:
            add_dp('cn.supply.output.y', sources['nbs_mon'], per, float(r['value']), ptype='月度', caliber='国家统计局月度库·原铝当期值（一位小数；1、2 月官方为空）')
        if r['cum']:
            add_dp('cn.supply.output.y', sources['nbs_mon'], per, float(r['cum']), ptype='累计', caliber='国家统计局月度库·原铝累计值（一位小数）')
        if r['yoy']:
            add_dp('cn.supply.output.yoy', sources['nbs_mon'], per, float(r['yoy']), unit='%', ptype='月度', caliber='国家统计局月度库·当月同比（可比口径）')
        if r['cumYoy']:
            add_dp('cn.supply.output.yoy', sources['nbs_mon'], per, float(r['cumYoy']), unit='%', ptype='累计', caliber='国家统计局月度库·累计同比（可比口径）')

# 4b. 年度快报累计（period 用年份，便于与年鉴口径并排进 v_caliber_conflict）
for r in CN['output']['points']:
    y = r['period']
    if y in ('2023', '2024', '2025'):
        add_dp('cn.supply.output.y', sources['nbs_mon'], y, r['value'], ptype='年度', caliber='月度库 12 月累计值（快报初步口径，一位小数）')
        add_dp('cn.supply.output.yoy', sources['nbs_mon'], y, r['yoy'], unit='%', ptype='年度', caliber='月度库公布累计同比（可比口径）')

# 2025 月报正文整数 4502（官方第三套数值）
add_dp('cn.supply.output.y', sources['nbs_2025_12'], '2025', 4502.0, ptype='年度', caliber='2025 年 12 月统计月报正文表/公报整数口径')

# 4c. 年鉴表 13-12 产量
for r in CN['yearbookOutput']['rows']:
    if r['yb'] is not None:
        add_dp('cn.supply.output.y', sources[f"yb12_{r['year']}"], r['year'], r['yb'], ptype='年度', caliber='中国统计年鉴表 13-12（年度核实口径，两位小数）')

# 4d. 官方年末生产能力 2016—2025
for r in CN['officialCapacity']['points']:
    url = cap_map[r['year']]
    yb_year = url.split('/ndsj/')[1].split('/')[0]
    add_dp('cn.supply.ceiling.officialCap', sources[f'cap15_{yb_year}'], str(r['year']), r['v'],
           ptype='年末时点', caliber='统计年鉴表 13-15 原铝年末生产能力（设备能力调查，非运行产能）')

# 4e. ALD 在产产能（Wind EDB 一手数据商序列）
with open(os.path.join(RAW_DIR, 'wind_ald_running_cap.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        d = r['date']
        add_dp('cn.supply.operating.cap', sources['ald_wind'], f'{d[:4]}-{d[4:6]}', float(r['value']),
               ptype='月末时点', caliber='ALD 在产产能（Wind EDB S5809465 原始序列）', origin='tool', usable=1)

# 4f. 二手留痕（usable=0，绝不进图表）
unv_smm = '研报/期货转引 SMM 或 ALD 运行产能，未追溯到对应原始序列；本库已有 ALD 在产产能一手序列（口径名称不同）'
add_src('hc_4552', '华创证券（转引 ALD）', '《有色金属行业 2027 年度投资策略》p10 运行产能 4,552.1（单条已完成追溯）',
        'https://www.sdyanbao.com/detail/1008716', '第三方研报平台公开预览', '研报', 'secondary', pub_date='2026-11-23',
        upstream='ALD（已追溯至 ALD 官网 2026-10 产能分析文章）',
        upstream_url=CN['tracedCapacity']['source']['url'], traced_on=TODAY,
        note='追溯后可用值由 ALD 官方 primary 数据点承载，本条二手转引仅归档（usable=0）')
add_dp('cn.supply.operating.cap', sources['hc_4552'], '2026-10', 4552.1, ptype='月度',
       caliber='华创转引运行产能（已追溯至 ALD 官网一手原文，可用值见同指标 ALD primary 行）',
       origin='report', usable=0, unverified='已追溯到 ALD 官网一手原文（upstream_url 已填），归档留痕；可用值请引用 ALD primary 行')
add_dp('cn.supply.operating.util', sources['hc_hc'], '2026-10', 99.77, unit='%', ptype='月度', caliber='华创转引：产能利用率（实物量口径）', origin='report', usable=0, unverified='华创图表 12 转引 SMM/ALD 利用率，未追溯原始序列；与统计局行业大类价值量利用率 73.5% 不同口径')
add_dp('cn.supply.operating.cap', sources['sec_zj'], '2026-09', 4548.0, ptype='月度', caliber='中信建投转引：ALD 运行产能', origin='report', usable=0, unverified='转引 ALD 值 4548 与 Wind ALD 在产产能序列同月 4540.6 相差 7.4 万吨，指标细分或修订时点差异未明')
add_dp('cn.supply.operating.cap', sources['sec_ht1'], '2026-10-18', 4551.1, ptype='时点', caliber='华泰期货周报转引：运行产能', origin='report', usable=0, unverified=unv_smm)
add_dp('cn.supply.operating.util', sources['sec_ht1'], '2026-10-18', 98.03, unit='%', ptype='时点', caliber='华泰期货周报转引：开工率', origin='report', usable=0, unverified=unv_smm)
add_dp('cn.supply.operating.cap', sources['sec_ht2'], '2026-12-18', 4545.6, ptype='时点', caliber='华泰期货周报转引：运行产能', origin='report', usable=0, unverified=unv_smm)
add_dp('cn.supply.operating.cap', sources['sec_xh'], '2026年末', 4550.0, ptype='预测/时点', caliber='新湖期货铝年报：运行产能', origin='report', usable=0, unverified='新湖期货 2027 年报值，未标明上游数据商原始序列')

# 4a2. ALD 官网月度文章免费预览「运行产能 / 建成产能」（一手官网数据，可用）
for r in CN['aldOfficialMonthly']['rows']:
    sk = 'aldweb_' + r['period']
    add_src(sk, '北京阿拉丁中营商务咨询有限公司（ALD）', f"阿拉丁 {r['period']} 中国电解铝产能分析",
            r['url'], 'ALD 官网公开免费预览段落直接读取（HTTP 200 核实）', '第三方数据商官网统计', 'primary',
            pub_date=r['pub'], note='免费预览给运行产能与建成产能；后续开工率/分省表在付费段（¥19/篇或会员）。指标为运行产能，区别于 Wind S5809465 在产产能')
    add_dp('cn.supply.operating.cap', sources[sk], r['period'], r['running'],
           caliber='ALD 官网月度文章免费预览·运行产能（区别于 Wind 在产产能口径，差约 8 万吨）', origin='official', usable=1)
    add_dp('cn.supply.operating.built', sources[sk], r['period'], r['built'],
           caliber='ALD 官网月度文章免费预览·建成产能', origin='official', usable=1)

# 4h. IAI 海外一手月度统计与公司公告
add_src('iai_official', '国际铝业协会（IAI）', 'Primary Aluminium Production · 官方月度全量导出',
        OS['source']['url'], 'IAI 官方图表 Export All Data 接口导出 CSV（alvis.international-aluminium.org/api）',
        '行业协会原始统计', 'primary', pub_date=None,
        note='单位 kt（千吨，官方元数据 suffix=kt），入库除以 10 换算万吨；最新月份 2026-11；原始 CSV/XLSX 存 data/raw/iai/；复现脚本 scripts/fetch_iai.py')
add_src('s32_pdf', 'South32', 'Mozal Aluminium placed on care and maintenance（交易所公告）',
        OS['events'][0]['url'], '公司官网交易所公告 PDF 原文下载核读', '公司公告', 'primary', pub_date='2026-03-16')
add_src('ega_h1', 'Emirates Global Aluminium（EGA）', OS['events'][1]['title'],
        OS['events'][1]['url'], '公司官网新闻稿原文核读', '公司官方新闻稿', 'primary', pub_date='2026-08-12')
add_src('ega_oct', 'Emirates Global Aluminium（EGA）', OS['events'][2]['title'],
        OS['events'][2]['url'], '公司官网新闻稿原文核读', '公司官方新闻稿', 'primary', pub_date='2026-10-21')
add_src('ega_nov12', 'Emirates Global Aluminium（EGA）', 'EGA lifts margin to 30 per cent（9M 2026 业绩与 Al Taweelah 进度）',
        OS['resumeSeries'][2]['url'], '公司官网新闻稿原文核读', '公司官方新闻稿', 'primary', pub_date='2026-11-12')
add_src('ega_dec', 'Emirates Global Aluminium（EGA）', OS['events'][3]['title'],
        OS['events'][3]['url'], '公司官网新闻稿原文核读', '公司官方新闻稿', 'primary', pub_date='2026-12-01')

# =====================================================================
# 4i. IAI 官方月度序列唯一落库（第二步规则层改造）
#  - 纯原铝产量（unit='万吨'）与同比（unit='%'，入 os.supply.output.iaiRegionYoy / output.yoy）分开；
#  - 每个 IAI 序列只挂在一个 metric_id 下，region_code 显式标注，跨指标唯一 fact_key 杜绝双轨重复；
#  - 所有年度/区间产量均可由 v_os_iai_monthly / v_os_iai_period 实时复算（自检断言误差 < 0.051）。
# =====================================================================
conn.execute(
    'INSERT INTO metric (id,node_id,name,unit,definition,why,caliber_risk,common_source,freq,report_ref,sort) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
    ('os.supply.output.iaiRegionYoy', 'os.supply.output', 'IAI 分地区区间产量同比（本库同长度区间计算）', '%',
     '7 个 IAI 地理区域列、Estimated Unreported 列及 IAI China (Estimated) 列的区间同比（完整年对完整年；2026 年 1—11 月对 2025 年 1—11 月），由 fact_key=iai_yoy:<region_code>:<period_key> 唯一标识。',
     '把同比百分比从「万吨」产量指标中剥离，避免同一指标混装产量与百分比两种量纲。',
     '同比为本库按当年实际月数与上年同月数区间计算（origin=tool），region_code 区分区域。',
     'IAI 官方月度 CSV（本库自算同比）', '月/年', None, 99)
)
conn.execute(
    "UPDATE metric SET definition=?, caliber_risk=? WHERE id IN "
    "('os.supply.output.europe','os.supply.output.gcc','os.supply.output.asiaExCn','os.supply.output.northAmerica',"
    "'os.supply.output.southAmerica','os.supply.output.africa','os.supply.output.oceania','os.supply.output.unrep','os.supply.output.cnEst')",
    ('IAI 对应区域/列的原铝月度（95 个月）与区间产量（8 个区间，2026 为 1—11 月累计），单位统一为万吨、纯产量值；区间同比见 os.supply.output.iaiRegionYoy。',
     '所有数值均为纯液态原铝区域报告口径（unrep 为 IAI 未报告国估算、cnEst 为中国估计列，均不得与七区重复相加）；区间值可用 v_os_iai_period 实时核对。')
)

IAI_SERIES = [
    ('europe', 'os.supply.output.europe', 'europe', '欧洲（含俄罗斯，可比拼接）', 'ia_reported'),
    ('gcc', 'os.supply.output.gcc', 'gcc', 'GCC 海湾六国', 'ia_reported'),
    ('asiaExCn', 'os.supply.output.asiaExCn', 'asiaExCn', '亚洲（除中国，不含 GCC）', 'ia_reported'),
    ('northAmerica', 'os.supply.output.northAmerica', 'northAmerica', '北美洲', 'ia_reported'),
    ('southAmerica', 'os.supply.output.southAmerica', 'southAmerica', '南美洲', 'ia_reported'),
    ('africa', 'os.supply.output.africa', 'africa', '非洲', 'ia_reported'),
    ('oceania', 'os.supply.output.oceania', 'oceania', '大洋洲', 'ia_reported'),
    ('unrep', 'os.supply.output.unrep', 'unrep', '未报告产量估计（非地理区域）', 'ia_unreported_est'),
    ('cn_iai', 'os.supply.output.cnEst', 'cnIai', 'China (Estimated) 中国估计列', 'ia_china_est'),
    ('overseas', 'os.supply.output.y', 'ovr', '海外合计（含未报告估计）', 'ia_derived_sum'),
]

for rc, mid, jkey, label, scope in IAI_SERIES:
    for r in OS['monthlyLong']:
        per = r['period']
        add_dp(mid, sources['iai_official'], per, float(r[jkey]), unit='万吨', ptype='月度',
               caliber=f'IAI {label} 月度官方值（kt÷10 换算万吨；region_code={rc} 唯一落库点）',
               origin='tool', usable=1,
               region_code=rc, entity_level='region', scope_basis=scope,
               product_form='primary_aluminium', time_kind='month', is_partial=0,
               period_start=per, period_end=per, display_period=per,
               measure_kind='output', record_type='iai_monthly', fact_key=f'iai_m:{rc}:{per}')

for ra in OS['regionalAnnual']['rows']:
    y = ra['year']
    upto = int(ra['upto'])
    complete = bool(ra['complete'])
    period_key = y if complete else f'{y}-01/{y}-{upto:02d}'
    time_kind = 'calendar_year' if complete else 'ytd'
    period_type = '年度' if complete else '累计'
    ptype_yoy = '年度同比' if complete else '累计同比'
    is_partial = 0 if complete else 1
    disp = y if complete else f'{y} 年 1—{upto} 月'
    p_end = f'{y}-12' if complete else f'{y}-{upto:02d}'
    tail = '' if complete else f'（仅 1—{upto} 月，与上年同期同长度区间比较）'
    vals_map = {rr['key']: (float(rr['v']), (float(rr['yoy']) if rr.get('yoy') is not None else None))
                for rr in ra['regions']}
    vals_map['cn_iai'] = (float(ra['china']['v']), float(ra['china']['yoy']) if ra['china'].get('yoy') is not None else None)
    ann_pt = next(a for a in OS['annual']['points'] if a['year'] == y)
    vals_map['overseas'] = (float(ann_pt['v']), float(ann_pt['yoy']) if ann_pt.get('yoy') is not None else None)

    for rc, mid, jkey, label, scope in IAI_SERIES:
        v, yoy = vals_map[rc]
        cal_v = (f'IAI {label} 区间产量：本库按当年 {upto} 个月官方值加总（kt÷10）{tail}；'
                 f'与 SQL 视图 v_os_iai_period 实时结果一致')
        add_dp(mid, sources['iai_official'], period_key, v, unit='万吨', ptype=period_type,
               caliber=cal_v, origin='tool', usable=1,
               region_code=rc, entity_level='region', scope_basis=scope,
               product_form='primary_aluminium', time_kind=time_kind, is_partial=is_partial,
               period_start=f'{y}-01', period_end=p_end, display_period=disp,
               measure_kind='output', record_type='iai_period', fact_key=f'iai_p:{rc}:{period_key}')
        if yoy is not None:
            ymid = 'os.supply.output.yoy' if rc == 'overseas' else 'os.supply.output.iaiRegionYoy'
            cal_y = (f'本库按同长度区间计算（当年 1—{upto} 月对上年 1—{upto} 月）' if not complete
                     else f'本库按自然年（{y} 年 1—12 月对 {int(y)-1} 年 1—12 月）计算')
            add_dp(ymid, sources['iai_official'], period_key, yoy, unit='%', ptype=ptype_yoy,
                   caliber=f'{cal_y}｜{label}（region_code={rc}）', origin='tool', usable=1,
                   region_code=rc, entity_level='region', scope_basis=scope,
                   product_form='primary_aluminium', time_kind=time_kind, is_partial=is_partial,
                   period_start=f'{y}-01', period_end=p_end, display_period=disp,
                   measure_kind='output_yoy', record_type='iai_period_yoy',
                   fact_key=f'iai_yoy:{rc}:{period_key}')

# EGA 复产比例序列（保持原有字段不变，作为 viewpoint 论据）
url_to_src = {OS['events'][1]['url']: 'ega_h1', OS['events'][2]['url']: 'ega_oct', OS['resumeSeries'][2]['url']: 'ega_nov12', OS['events'][3]['url']: 'ega_dec'}
for rs in OS['resumeSeries']:
    add_dp('os.supply.curtailment.resume', sources[url_to_src[rs['url']]], rs['period'], rs['value'], unit='%', ptype='公告时点',
           caliber=f"EGA Al Taweelah 项目电解槽台数重启比例（{rs['label']} 台），非行业产量恢复率", origin='official', usable=1)

vp_cur = conn.execute(
    'INSERT INTO viewpoint (source_id,node_id,target,claim,support_dp,my_comment,added_on) VALUES (?,?,?,?,?,?,?)',
    (sources['ega_dec'], 'os.supply.curtailment', 'EGA Al Taweelah 复产时间指引',
     'EGA 预计全部 1,262 台电解槽于 2027Q1 完成重启，并恢复至事故前产量水平（2026-12-01 公告已重启 987 台 / 75%，Potline 1 全部完成）。',
     json.dumps([]), '公司官方一手展望（非本库估算）。注意槽数重启比例 ≠ 产量恢复比例：截至 2026-11 IAI GCC 月产量 36.8 万吨仍约为 1 月的 73.7%。', TODAY)
)
viewpoint_id = vp_cur.lastrowid

# =====================================================================
# 4j. 海外分地区子页（web/os/data/regions.js）同源落库（第二步规则层改造）
# =====================================================================
TODAY_REGION = '2026-12-25'
REG_NODE_ID = 'os.supply.region'
conn.execute(
    'INSERT OR IGNORE INTO node (id,parent_id,level,region,side,name,note,report_ref,gap,sort) VALUES (?,?,?,?,?,?,?,?,?,?)',
    (REG_NODE_ID, 'os.supply', 3, 'os', 'supply', '分地区子页产能与产量明细',
     '来自 web/os/data/regions.js 的各海外分地区子页数据同源落库（build_db.py 4j 段），对应网页 os/<region>.html', None, None, 99)
)
REGION_METRICS = [
    ('os.supply.region.builtCap', '海外分厂/项目建成（或批复）产能', '万吨/年',
     '子页现有产能表中披露精确数值的建成/批复产能（万吨/年，record_type=curCap），以及 USGS MCS 2026 对照国家年末产能（record_type=usgsCompare）；具体口径见 scope_basis 与 caliber。',
     '与在产产能分开看，观察存量闲置与复产空间。', '批复/名义/设计产能口径差异在 scope_basis 与 caliber 注明；USGS 年末产能用 record_type 区分，不可与 curCap 行混加。', 'SEC 10-K/10-Q、公司年报与官网产能页、USGS MCS', '不定期', 0),
    ('os.supply.region.operatingCap', '海外分厂/项目在产产能', '万吨/年',
     '子页现有产能表中披露精确在产产能（或 Capacity−Curtailed、明确算式推算在产值）的产能数值（万吨/年，record_type=curCap）。',
     '直接衡量当前有效供给能力，区别于名义产能与年产量。', '年报未单列在产产能或只给定性恢复表述的不填数值，避免以产量冒充产能。', 'SEC 10-Q（Capacity−Curtailed）、BVB 半年报等', '不定期', 1),
    ('os.supply.region.output', '海外子页原铝产量（非 IAI 国家/主体口径）', '万吨',
     '非 IAI 的原铝产量（product_form=primary_aluminium 且 scope_basis<>\'equity\'）：含 USGS MCS 2025e 国家估计（每国唯一一行）、USGS 矿产年鉴产量、公司/集团/单厂液态原铝产量。IAI 区域序列统一见 os.supply.output.*，不在本指标重复。',
     '提供 IAI 区域总量之外的国家统计与公司/工厂交叉核对锚点。', '本指标为多主体目录表，公司/厂级与国家统计覆盖范围不同（如 Century 两厂与美国全国），严禁跨行盲目 SUM；请按 entity_level/country_code/scope_basis 筛选可比集合。非液态原铝形态见 outputOtherForm、权益口径见 outputEquity。', 'USGS MCS/MYB、公司年报/季报、交易所披露', '月 / 季 / 半年 / 年', 2),
    ('os.supply.region.planCap', '海外子页规划/复产项目产能（计划口径）', '万吨/年',
     '地区子页计划产能表（planCap）收录的规划新建或存量复产规模（万吨/年），与已实现产能分指标存储。',
     '跟踪未来供给弹性来源。', '条件性规划未投产、未核准动工，绝不可提前计入在产或已实现供给；in_current_cap=1 表示装机内爬坡（已含于现有产能），加总时须排除。', '公司官网复产/项目公告、公司年报项目章节', '不定期', 3),
    ('os.supply.region.qualitative', '海外子页产能/事件定性记录', '定性',
     '地区子页中不宜转为精确数值的产能行说明与动态事件（新闻、并购审批、法规与制裁节点）及文本型产量展望，以 value_text 存原文要点，extra_json 保留原展示行字段。',
     '保留无精确吨数但有官方出处的重要信息，并保存事件时间线。', '定性记录不参与数值加总或图表计算；政策提案类须看 caliber 标明是否已生效。', 'EUR-Lex、公司官网公告、交易所披露', '不定期', 4),
    ('os.supply.region.powerPrice', '欧洲非居民工业电价（Eurostat IG 档位含税）', '欧元/兆瓦时',
     'Eurostat 数据集 nrg_pc_205（非居民用户电价）band IG（年用电量 ≥150,000 MWh 档位）含税电价 I_TAX，由官方原始单位 EUR/kWh ×1000 换算为 EUR/MWh。',
     '为欧洲冶炼产能的成本与复产谈判（电力合同、ICC 补偿）提供官方成本背景。', '标准消费档位电价，不等于电解铝厂专属长期 PPA 或自备水电实际结算价。', 'Eurostat nrg_pc_205 JSON API', '半年', 5),
    ('os.supply.region.capImpact', '规划建设/减少产能新闻与政策影响规模（带正负号）', '万吨/年',
     '地区子页 capPolicy 数据行：value 存带正负号的产能影响数值（万吨/年），additivity_group 存互斥加总分组名（不再占用 period_type）；未披露精确吨数的行 value 为 NULL。',
     '用 SQL 视图 v_os_cap_impact_summary 按 region_code + additivity_group 直接求组内小计。', '只能同组内加总（GROUP BY region_code, additivity_group），不提供跨组混合净合计；存量闲置基数与条件性规划不是当期净减产/净增。', '公司公告、交易所披露、欧盟法规官方文件', '不定期', 6),
    ('os.supply.region.recoveryProgress', '海外重点冶炼项目官方披露恢复/运行进度', '%',
     '地区子页 progressBars 图收录的比例指标（ratio_kind 区分 pots_restart 槽重启 / capacity_load 产能负荷 / output_to_cap 产量装机比 / guidance_achievement 指引达成率 / unlimited_share 未限产占比 / yoy_retention 同比保留率）。',
     '与产量走势、事件时间线交叉验证海湾等区域的恢复进度。', 'ratio_kind 不同的比例物理含义不同（槽台数比例 ≠ 产量恢复率），不可跨行平均。', '公司官网复产公告、股东方季报与投资者日披露', '不定期', 7),
    ('os.supply.region.outputOtherForm', '海外子页非原铝形态产量（铸金属/净成品/成品铝/出货）', '万吨',
     'curOut 中产品形态非液态原铝的产量行（product_form=cast_metal / net_finished / finished_aluminium / shipments），与主产量指标物理隔离。',
     '保留公司披露的铸金属、净成品与出货数据作参考，同时防止混入原铝供给加总。', '铸金属含合金/重熔环节、出货量不等于产量、净成品含下游加工品，均不得与 IAI 液态原铝相加。', '公司公告、季报、年报', '不定期', 8),
    ('os.supply.region.outputEquity', '海外子页权益口径原铝产量', '万吨',
     'curOut 中按股东权益比例（如 Hydro 50% Qatalum、South32 40% Brazil Aluminium、63.7% Mozal）披露的权益产量（scope_basis=equity），与 100% 口径原铝隔离。',
     '研究股东方报表口径时调用，防止与 100% 厂级产量重复计算。', '权益产量不能与同厂 100% 产量相加；unit 保留原文（如 万吨（50%权益））。', '股东方季报（Hydro / South32 等）', '不定期', 9),
    ('os.supply.region.guidanceOutput', '海外公司计划产量/产量指引数值', '万吨',
     'planOut 中纯原铝年产量指引数值（measure_kind=guidance）：value 为单值或区间下限、value_high 为区间上限（如 Ma’aden 95—102 万吨）。',
     '把公司未来产量指引从定性文字中结构化，与已实现产量分开跟踪。', 'guidance 是前瞻指引而非已实现产量，不可计入历史/当前供给；value_high 非空表示区间。', '公司业绩预告/指引公告', '不定期', 10),
]
for mid, mname, munit, mdef, mwhy, mrisk, msrc, mfreq, msort in REGION_METRICS:
    conn.execute(
        'INSERT INTO metric (id,node_id,name,unit,definition,why,caliber_risk,common_source,freq,report_ref,sort) VALUES (?,?,?,?,?,?,?,?,?,?,?)',
        (mid, REG_NODE_ID, mname, munit, mdef, mwhy, mrisk, msrc, mfreq, None, msort)
    )

reg_by_url = {}
reg_reg_dirs = {}
for reg_register_path in sorted(glob.glob(os.path.join(RAW_DIR, '*', 'source_register.json'))):
    with open(reg_register_path, encoding='utf-8') as rf:
        for s in json.load(rf)['sources']:
            reg_by_url.setdefault(s['url'], s)
            reg_reg_dirs.setdefault(s['url'], os.path.basename(os.path.dirname(reg_register_path)))

src_id_by_url = {}
def region_source_id(row, fallback_org, fallback_title):
    url = row['url']
    if not url:
        raise SystemExit('严重错误：地区子页数据行缺少 url 链接：' + fallback_title)
    if url in src_id_by_url:
        return src_id_by_url[url]
    info = reg_by_url.get(url, {})
    tier = info.get('tier', 'primary')
    stype = ('官方统计' if tier == 'primary' and any(k in url for k in ('international-aluminium.org', 'usgs.gov', 'ec.europa.eu/eurostat')) else
             '交易所/法定披露' if any(k in url for k in ('sec.gov', 'hkexnews.hk', 'bvb.ro')) else
             '法规/官方政策文件' if any(k in url for k in ('eur-lex.europa.eu', 'europa.eu')) else
             '公司/审核报告公开披露')
    reg_dir = reg_reg_dirs.get(url, '对应区域目录')
    note = f'在线原文链接核对（点击 url 直接打开官方/公司原文；本地不保留大体积原件，关键数值摘录见 data/raw/{reg_dir}/source_register.json）'
    add_src('reg_url_' + url, info.get('org', fallback_org), info.get('title', fallback_title), url,
            info.get('access_way', '官网公开原文核读'), stype, tier, pub_date=info.get('pub_date'),
            note=note + f'；2026-12-25 核对（随地区子页 regions.js 同源入库）', traced_on=(TODAY_REGION if tier == 'primary' else None))
    sid = sources['reg_url_' + url]
    src_id_by_url[url] = sid
    return sid

USGS_MCS_URL = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
fact_key_seen = {}

def fk_unique(key, ctx):
    if key in fact_key_seen:
        raise SystemExit(f'fact_key 生成冲突：{key}（{ctx} 与 {fact_key_seen[key]}）')
    fact_key_seen[key] = ctx
    return key

def seg_json_of(R, r):
    keys = [s['k'] for s in R['capSegments']] if R.get('capSegments') else ['capRun', 'capRestart', 'capIdle']
    d = {k: float(r[k]) for k in keys if isinstance(r.get(k), (int, float)) and r.get(k)}
    return json.dumps(d, ensure_ascii=False) if d else None

ega_pb_dp_id = None
usgs_mcs_rows = {}
for reg_key, R in REGIONS.items():
    for ui, u in enumerate(R.get('usgsCompare', [])):
        cc = H.country_code_of(u)
        if not cc:
            raise SystemExit('usgsCompare 国家无法映射 ISO 代码：' + u['country'])
        u_fixed = dict(u)
        if not u_fixed.get('url'):
            u_fixed['url'] = USGS_MCS_URL
        usgs_mcs_rows.setdefault(cc, {'region_code': reg_key, 'u': u_fixed, 'u_orig_idx': ui, 'source_row': u_fixed, 'cur_row': None, 'cur_orig_idx': None})
    for ci, r in enumerate(R.get('curOut', [])):
        if H.is_usgs_mcs(r):
            cc = H.country_code_of(r)
            if cc in usgs_mcs_rows:
                if abs(float(usgs_mcs_rows[cc]['u']['out']) - float(r['num'])) > 1e-6:
                    raise SystemExit(f'USGS MCS 2025e 产量在 curOut 与 usgsCompare 不一致：{cc}')
                usgs_mcs_rows[cc]['cur_row'] = dict(r)
                usgs_mcs_rows[cc]['cur_orig_idx'] = ci

for reg_key, R in REGIONS.items():
    rname = R.get('name', reg_key)
    rtag = f'[reg:{reg_key}] '

    for g in R.get('sourceGroups', []):
        for it in g.get('items', []):
            region_source_id({'url': it['url']}, g.get('group', '地区子页来源'), it.get('label', ''))

    # curCap：产能存量（record_type=curCap）
    for ci, r in enumerate(R.get('curCap', [])):
        sid = region_source_id(r, r.get('company', ''), r.get('company', '') + ' 现有产能')
        label = f"{r['company']}（{r.get('country', '')}）"
        base_cal = f"地区子页：{rname}｜{label}｜在产说明：{r.get('operating', '')}｜状态：{r['status']}｜{r['caliber']}｜时点说明：{r['asof']}"
        cc = H.country_code_of(r)
        tp = H.parse_time_period(r.get('asof'), None, None, asof=r.get('asof'), default_date=TODAY_REGION, slug=reg_key, country_code=cc)
        c_start, c_end = tp['period_start'], tp['period_end']
        c_per = c_start if c_start else TODAY_REGION
        common_cap_dims = dict(
            region_code=reg_key, country_code=cc, entity_level='country', time_kind='as_of', is_partial=0,
            period_start=c_start, period_end=c_end, display_period=r['asof'],
            record_type='curCap', extra_json=json.dumps(dict(r, _orig_idx=ci), ensure_ascii=False),
        )
        has_num = False
        if r.get('builtNum') is not None:
            is_tool_cap = ('本库' in r['caliber'] and ('加总' in r['caliber'] or '合计' in r['caliber'])) or r.get('origin') == 'tool'
            add_dp('os.supply.region.builtCap', sid, c_per, float(r['builtNum']), unit='万吨/年',
                   ptype='时点产能', caliber=rtag + '建成/批复产能展示原文：' + str(r['built']) + '｜' + base_cal,
                   origin='tool' if is_tool_cap else 'official', usable=1, vtext=str(r['built']), added_on=TODAY_REGION,
                   measure_kind='cap_nameplate', scope_basis='company_or_official_cap', color_seg_json=seg_json_of(R, r),
                   fact_key=fk_unique(f'cap_built:{reg_key}:{hashlib.sha1((r["company"]+str(r.get("country",""))).encode("utf-8")).hexdigest()[:10]}', f'builtCap {r["company"]}'),
                   **common_cap_dims)
            has_num = True
        if r.get('opNum') is not None:
            add_dp('os.supply.region.operatingCap', sid, c_per, float(r['opNum']), unit='万吨/年',
                   ptype='时点产能(在产)', caliber=rtag + '在产产能展示原文：' + str(r['operating']) + '｜' + base_cal,
                   origin='official', usable=1, vtext=str(r.get('operating')), added_on=TODAY_REGION,
                   measure_kind='cap_operating', scope_basis='company_disclosed_operating',
                   fact_key=fk_unique(f'cap_op:{reg_key}:{hashlib.sha1((r["company"]+str(r.get("country",""))).encode("utf-8")).hexdigest()[:10]}', f'operatingCap {r["company"]}'),
                   **common_cap_dims)
            has_num = True
        if not has_num:
            add_dp('os.supply.region.qualitative', sid, c_per, unit='定性', ptype='时点产能',
                   caliber=rtag + base_cal, vtext=f"在产说明：{r['operating']}；建成说明：{r['built']}",
                   origin='official', usable=1, added_on=TODAY_REGION, measure_kind='qualitative',
                   extra_json=common_cap_dims['extra_json'], record_type='curCap_note',
                   region_code=reg_key, country_code=cc, entity_level='country', time_kind='as_of', is_partial=0,
                   period_start=c_start, period_end=c_end, display_period=r['asof'])

    # curOut：非 IAI、非 MCS2026 行
    for ci, r in enumerate(R.get('curOut', [])):
        if H.is_iai_row(r) or H.is_usgs_mcs(r):
            continue
        sid = region_source_id(r, '海外子页产量来源', r['metric'])
        if r.get('num') is None:
            raise SystemExit('curOut 行缺少精确 num：' + r['metric'])
        cls = H.classify_curout(reg_key, r)
        tp = H.parse_time_period(r['period'], r.get('pkey'), r.get('ptype'), default_date=TODAY_REGION, slug=reg_key, country_code=cls['country_code'])
        origin = 'tool' if '本库' in r['caliber'] else 'official'
        add_dp(cls['target_metric'], sid, tp['period'], float(r['num']), unit=r.get('unit', '万吨'), ptype=tp['period_type'],
               caliber=rtag + f"指标原文：{r['metric']}（页面期间：{r['period']}）｜{r['caliber']}",
               origin=origin, usable=1, added_on=TODAY_REGION,
               region_code=reg_key, country_code=cls['country_code'], entity_level=cls['entity_level'],
               scope_basis=cls['scope_basis'], product_form=cls['product_form'],
               time_kind=tp['time_kind'], is_partial=tp['is_partial'], period_start=tp['period_start'], period_end=tp['period_end'],
               display_period=r['period'], measure_kind='output', record_type='curOut',
               extra_json=json.dumps(dict(r, _orig_idx=ci), ensure_ascii=False),
               fact_key=fk_unique(f"curout:{reg_key}:{hashlib.sha1((r['metric']+r['period']+str(r['num'])).encode('utf-8')).hexdigest()[:12]}", f"curOut {r['metric']}"))

    # planCap
    for pi, r in enumerate(R.get('planCap', [])):
        sid = region_source_id(r, r.get('project', ''), r.get('project', '') + ' 计划产能')
        extra_cal = ('｜口径说明：' + r['caliber']) if r.get('caliber') else ''
        tp = H.parse_plan_time(r.get('pkey'), r['start'])
        status_txt = str(r.get('status', '')) + ' ' + str(r.get('caliber', ''))
        in_cur = 1 if any(k in status_txt for k in ('装机内', '已含于现有产能', '计入当前在产', '已含于现有装机')) else 0
        common_plan_dims = dict(
            region_code=reg_key, country_code=H.country_code_of(r), entity_level='company',
            time_kind=tp['time_kind'], is_partial=tp['is_partial'], period_start=tp['period_start'], period_end=tp['period_end'],
            display_period=r['start'], in_current_cap=in_cur,
            extra_json=json.dumps(dict(r, _orig_idx=pi), ensure_ascii=False),
        )
        fk = fk_unique(f"plancap:{reg_key}:{pi}", f'planCap {r["project"]}')
        if r.get('addNum') is not None:
            add_dp('os.supply.region.planCap', sid, tp['period'], float(r['addNum']), unit='万吨/年',
                   ptype=tp['period_type'], caliber=rtag + f"项目：{r['project']}（{r.get('country', '')}）｜规模原文：{r['addition']}｜开始/投产说明：{r['start']}｜状态：{r['status']}" + extra_cal,
                   origin='official', usable=1, added_on=TODAY_REGION, measure_kind='plan_cap', record_type='planCap',
                   fact_key=fk, **common_plan_dims)
        else:
            add_dp('os.supply.region.qualitative', sid, tp['period'], unit='定性', ptype=tp['period_type'],
                   vtext=f"{r['project']}：{r['addition']}", caliber=rtag + f"状态：{r['status']}｜开始：{r['start']}" + extra_cal,
                   origin='official', usable=1, added_on=TODAY_REGION, measure_kind='plan_cap', record_type='planCap_note',
                   fact_key=fk, **common_plan_dims)

    # planOut
    for pi, po in enumerate(R.get('planOut', [])):
        sid = region_source_id(po, po.get('org', ''), f"{po.get('org', '')} {po.get('horizon', '')} 产量指引")
        horizon = str(po.get('horizon', ''))
        tp = H.parse_time_period(horizon, po.get('pkey'), '计划指引期', default_date=TODAY_REGION, slug=reg_key, country_code=H.country_code_of(po))
        if horizon.count('20') >= 2 and tp['time_kind'] in ('quarter', 'month', 'calendar_year'):
            tp = {'period': horizon[:30], 'period_type': '事件期(多阶段)', 'time_kind': 'unspecified', 'is_partial': None, 'period_start': None, 'period_end': None}
        unit_txt = str(po.get('unit', ''))
        m_val = _re.fullmatch(r'\s*(\d+(?:\.\d+)?)\s*(?:[—–~-]\s*(\d+(?:\.\d+)?))?\s*', str(po['value']))
        common_po = dict(
            region_code=reg_key, country_code=H.country_code_of(po), entity_level='company',
            time_kind=tp['time_kind'], is_partial=tp['is_partial'], period_start=tp['period_start'], period_end=tp['period_end'],
            display_period=horizon, measure_kind='guidance', record_type='planOut',
            extra_json=json.dumps(dict(po, _orig_idx=pi), ensure_ascii=False),
        )
        if m_val and unit_txt.startswith('万吨') and '万吨/年' not in unit_txt:
            lo = float(m_val.group(1))
            hi = float(m_val.group(2)) if m_val.group(2) else None
            add_dp('os.supply.region.guidanceOutput', sid, tp['period'], lo, unit='万吨',
                   ptype=tp['period_type'], caliber=rtag + f"公司产量指引（非已实现产量）：{po['assumption']}｜原文值：{po['value']} {unit_txt}｜value_high 存上限",
                   origin='official', usable=1, vtext=str(po['value']), value_high=hi,
                   fact_key=fk_unique(f'guidout:{reg_key}:{pi}', f'guidanceOutput {po["org"]}'), **common_po)
        else:
            add_dp('os.supply.region.qualitative', sid, tp['period'], unit='定性',
                   ptype=tp['period_type'],
                   vtext=f"{po['org']}（{po['horizon']}）：{po['value']} {po.get('unit', '')}",
                   caliber=rtag + f"计划产量/公司指引口径（非已实现产量）：{po['assumption']}｜单位说明：{po.get('unit', '')}",
                   origin='official', usable=1, added_on=TODAY_REGION,
                   fact_key=fk_unique(f'plano_text:{reg_key}:{pi}', f'planOut text {po["org"]}'), **common_po)

    # progressBars
    for bi, pb in enumerate(R.get('progressBars', [])):
        sid = region_source_id(pb, pb.get('org', ''), pb.get('short', pb['label']))
        rk = H.ratio_kind_of(pb.get('short'), pb.get('tag'), pb.get('note'))
        is_tool = pb.get('origin') == 'tool' or rk == 'yoy_retention'
        tp = H.parse_time_period(pb['period'], None, '比例', default_date=TODAY_REGION, slug=reg_key, country_code=H.country_code_of(pb))
        dp_id = add_dp('os.supply.region.recoveryProgress', sid, tp['period'], float(pb['v']), unit='%',
                       ptype=tp['period_type'], caliber=rtag + f"{pb['short']}：{pb['v']}%（{pb['tag']}）｜{pb['note']}",
                       origin='tool' if is_tool else 'official', usable=1, vtext=f"{pb['v']}%（{pb['tag']}）", added_on=TODAY_REGION,
                       region_code=reg_key, country_code=H.country_code_of(pb), entity_level='company',
                       scope_basis='ratio_pct', time_kind=tp['time_kind'], is_partial=tp['is_partial'],
                       period_start=tp['period_start'], period_end=tp['period_end'], display_period=pb['period'],
                       measure_kind='ratio', ratio_kind=rk, record_type='progressBar',
                       extra_json=json.dumps(dict(pb, _orig_idx=bi), ensure_ascii=False),
                       fact_key=fk_unique(f'ratio:{reg_key}:{bi}', f'progressBar {pb["short"]}'))
        if reg_key == 'gcc' and rk == 'pots_restart':
            ega_pb_dp_id = dp_id

    # powerPrices
    for p in R.get('powerPrices', []):
        es_api_url = 'https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/nrg_pc_205?format=JSON&lang=en&currency=EUR&nrg_cons=MWH_GE150000&lastTimePeriod=4'
        es_sid = region_source_id({'url': es_api_url}, 'Eurostat（欧盟统计局）', 'nrg_pc_205 非居民电价（band IG）')
        vit, vxt = float(p['eurKwh']), float(p['xTaxKwh'])
        add_dp('os.supply.region.powerPrice', es_sid, '2026H1', round(vit * 1000, 2), unit='欧元/兆瓦时',
               ptype='半年度', caliber=rtag + f"{p['name']}（geo={p['geo']}）band IG（≥150,000 MWh）含税电价 I_TAX 原值 {vit} EUR/kWh ×1000；同档不含税 X_TAX = {vxt} EUR/kWh。标准档位电价非铝厂专属 PPA/自备水电实际结算价。",
               origin='tool', usable=1, vtext=f"含税 {vit} EUR/kWh", added_on=TODAY_REGION,
               region_code=reg_key, country_code=H.country_code_of(p), entity_level='country',
               scope_basis='eurostat_ig_itax', time_kind='half_year', is_partial=0,
               period_start='2026-01', period_end='2026-06', display_period='2026 H1',
               measure_kind='price', record_type='powerPrice',
               extra_json=json.dumps(p, ensure_ascii=False),
               fact_key=fk_unique(f"power:eurostat_ig:{p['geo']}:2026H1", f"powerPrice {p['geo']}"))

    # capPolicy
    for ci, r in enumerate(R.get('capPolicy', [])):
        sid = region_source_id(r, r.get('org', ''), r.get('item', ''))
        has_num = r.get('capNum') is not None
        tp = H.parse_plan_time(r.get('pkey'), r['date'])
        add_dp('os.supply.region.capImpact', sid, tp['period'],
               float(r['capNum']) if has_num else None, unit='万吨/年',
               ptype=tp['period_type'], caliber=rtag + f"【{r['group']}】{r['item']}｜{r['condition']}（原文链接即本条 source.url）",
               origin='official', usable=1, vtext=(str(r['capNum']) if has_num else (r.get('valueText') or '—')),
               added_on=TODAY_REGION,
               region_code=reg_key, country_code=H.country_code_of(r), entity_level='company',
               scope_basis='policy_or_project_impact', time_kind=tp['time_kind'], is_partial=tp['is_partial'],
               period_start=tp['period_start'], period_end=tp['period_end'], display_period=r['date'],
               measure_kind='impact_delta', additivity_group=r['group'], record_type='capPolicy',
               extra_json=json.dumps(dict(r, _orig_idx=ci), ensure_ascii=False),
               fact_key=fk_unique(f"cappol:{reg_key}:{ci}", f"capPolicy {r['item']}"))

    # events
    for ei, r in enumerate(R.get('events', [])):
        sid = region_source_id(r, r.get('org', ''), r.get('title', ''))
        dm = _re.search(r'(20\d{2}-\d{2}-\d{2})', str(r['date']))
        dt = dm.group(1) if dm else str(r['date'])[:20]
        add_dp('os.supply.region.qualitative', sid, dt, unit='定性', ptype='事件时点',
               vtext=f"[{r['type']}] {r['title']}", caliber=rtag + f"主体：{r['org']}｜影响方向：{r['impact']}｜日期说明：{r['date']}",
               origin='official', usable=1, added_on=TODAY_REGION,
               region_code=reg_key, country_code=H.country_code_of(r), entity_level='company',
               time_kind='as_of' if dm else 'unspecified', is_partial=0 if dm else None,
               period_start=dt if dm else None, period_end=dt if dm else None, display_period=r['date'],
               measure_kind='qualitative', record_type='event',
               extra_json=json.dumps(dict(r, _orig_idx=ei), ensure_ascii=False),
               fact_key=fk_unique(f"event:{reg_key}:{ei}", f"event {r['title']}"))

# 每国唯一 USGS MCS 2026 事实
for cc, info in sorted(usgs_mcs_rows.items()):
    reg_key = info['region_code']
    u = info['u']
    u_src = dict(info['source_row'])
    if not u_src.get('url'):
        u_src['url'] = USGS_MCS_URL
    sid = region_source_id(u_src, 'USGS', u['country'] + ' USGS MCS 2026 对照')
    rtag = f'[reg:{reg_key}] '
    extra_out = {'usgsCompare': u, 'u_orig_idx': info['u_orig_idx']}
    if info['cur_row'] is not None:
        extra_out['curOut'] = dict(info['cur_row'], _orig_idx=info['cur_orig_idx'])
    add_dp('os.supply.region.output', sid, '2025', float(u['out']), unit='万吨', ptype='年度(估计)',
           caliber=rtag + f"USGS MCS 2026 原表 2025e 原铝产量（估计值 e、三位有效数字舍入；fact_key=usgs_out:2025:{cc} 全库唯一）｜国家：{u['country']}｜{u.get('note', '')}",
           origin='official', usable=1, added_on=TODAY_REGION, vtext=f"产量 {u['out']}", display_period='2025e',
           region_code=reg_key, country_code=cc, entity_level='country', scope_basis='usgs_est',
           product_form='primary_aluminium', time_kind='calendar_year', is_partial=0,
           period_start='2025-01', period_end='2025-12', measure_kind='output', record_type='usgs_mcs2026',
           fact_key=fk_unique(f'usgs_out:2025:{cc}', f'usgs MCS out {cc}'), extra_json=json.dumps(extra_out, ensure_ascii=False))
    add_dp('os.supply.region.builtCap', sid, '2025-12-31', float(u['cap']), unit='万吨/年', ptype='时点产能',
           caliber=rtag + f"USGS MCS 2026 2025e 年末冶炼产能（估计值）｜国家：{u['country']}｜{u.get('note', '')}",
           origin='official', usable=1, added_on=TODAY_REGION, vtext=f"年末产能 {u['cap']}", display_period='2025e 年末',
           region_code=reg_key, country_code=cc, entity_level='country', scope_basis='usgs_est',
           time_kind='as_of', is_partial=0, period_start='2025-12-31', period_end='2025-12-31',
           measure_kind='cap_nameplate', record_type='usgsCompare',
           fact_key=fk_unique(f'usgs_cap:2025:{cc}', f'usgs MCS cap {cc}'), extra_json=json.dumps(u, ensure_ascii=False))

gcc_202611_dp_id = conn.execute("SELECT id FROM datapoint WHERE fact_key='iai_m:gcc:2026-11'").fetchone()[0]
support_ids = [x for x in (ega_pb_dp_id, gcc_202611_dp_id) if x is not None]
conn.execute('UPDATE viewpoint SET support_dp=? WHERE id=?', (json.dumps(support_ids), viewpoint_id))

# 4j3. 欧委会 COM(2025) 125 转引 European Aluminium 的 50% 停产比例（保持二手留痕 usable=0）
add_src('eu_com125_ea_secondary', 'European Aluminium（由欧委会 COM(2025) 125 文件转引）',
        '自 2021 年起约 50% 原铝产能仍停产比例（欧委会《欧洲钢铁与金属行动计划》p.9/p.3 援引协会数据）',
        'https://single-market-economy.ec.europa.eu/publications/european-steel-and-metals-action-plan_en',
        '欧委会官方行动计划 PDF 核读（原文脚注注明数据来源为 European Aluminium）',
        '官方政策文件转引协会统计', 'secondary', pub_date='2025-03-19',
        upstream='European Aluminium', upstream_url=None, traced_on=None,
        note='官方文件本身一手，但 50% 比例的底层统计来自行业协会 European Aluminium；未直接核到协会原始统计序列，故该数值点标 tier=secondary 且 usable=0 留痕待核')
add_dp('os.supply.region.qualitative', sources['eu_com125_ea_secondary'], '2025-03-19', 50.0, unit='%',
       ptype='时点比例(待核)', caliber='欧盟口径（非全欧洲含俄口径）：COM(2025) 125 p.9 写 around 50%、p.3 写 more than 50% of primary aluminium capacity remains idle since 2021，底层来源 European Aluminium',
       origin='official', usable=0, unverified='政策文件转引协会比例，未核到 European Aluminium 原始产能统计序列；按来源纪律仅留痕 usable=0，不进图表与结论',
       added_on=TODAY_REGION, region_code='europe', time_kind='as_of', is_partial=0,
       period_start='2025-03-19', period_end='2025-03-19', display_period='2025-03-19', measure_kind='ratio', record_type='secondary_trace')

# 4k. 雪球《铝产业链笔记---电解铝企业成本对比》逐项核查（同源消费 data/raw/xueqiuCost/audit_data.json）
#     雪球原帖与 5 张配图（水印 JM1184632）未标注出处与时点、未定位原始研报 → 全部 usable=0 留痕；
#     官方技术系数与 2022 年报法定披露 → usable=1；本库自算单吨营业成本入 estimate 表。
TODAY_AUDIT = '2026-12-28'
with open(os.path.join(RAW_DIR, 'xueqiuCost', 'audit_data.json'), encoding='utf-8') as f:
    AUDIT = json.load(f)
audit_sources = {}
for s in AUDIT['sources']['secondary'] + AUDIT['sources']['primary']:
    add_src('audit_' + s['key'], s['org'], s['title'], s['url'], s['access_way'], s['source_type'],
            s['tier'], pub_date=s.get('pub_date'), upstream=s.get('upstream'), note=s.get('note'),
            traced_on=(TODAY_AUDIT if s['tier'] == 'primary' else None))
    audit_sources[s['key']] = sources['audit_' + s['key']]
audit_dp_ids = {}
for dp in AUDIT['datapoints']:
    add_dp(dp['metric_id'], audit_sources[dp['source_key']], dp['period'], dp['value'],
           unit=dp['unit'], ptype=dp['period_type'], caliber=dp['caliber'],
           origin=dp['origin'], usable=dp['usable'], unverified=dp.get('unverified'),
           added_on=TODAY_AUDIT)
    if dp.get('key'):
        audit_dp_ids[dp['key']] = conn.execute('SELECT last_insert_rowid()').fetchone()[0]
for e in AUDIT['estimates']:
    conn.execute(
        'INSERT INTO estimate (metric_id,period,value,unit,formula,assumptions,inputs,answered_on) '
        'VALUES (?,?,?,?,?,?,?,?)',
        ('cn.supply.cost.companyOfficial', e['period'], e['value'], e['unit'],
         e['formula'], e['assumptions'], json.dumps([audit_dp_ids[k] for k in e['inputs']]), TODAY_AUDIT)
    )

conn.commit()

# 5. 验证触发器：尝试把一条未追溯二手数据点改为 usable=1，必须被拦截
blocked_ok = False
try:
    conn.execute('INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on) VALUES (?,?,?,?,?,?,1,?)',
                 ('cn.supply.operating.cap', sources['hc_hc'], 9999, '2099-01', '测试触发器', 'report', TODAY))
    conn.commit()
except sqlite3.IntegrityError as e:
    conn.rollback()
    blocked_ok = True
    print('触发器拦截测试通过，拦截信息：', e)
if not blocked_ok:
    raise SystemExit('严重错误：二手未追溯 usable=1 未被触发器拦截！')

# 5b. 全库纪律断言：任何 tier='secondary' 的数据点都不得标记 usable=1（本库纪律比触发器底线更严）
sec_usable = conn.execute(
    "SELECT COUNT(*) FROM datapoint d JOIN source s ON s.id = d.source_id WHERE s.tier = 'secondary' AND d.usable = 1"
).fetchone()[0]
if sec_usable != 0:
    raise SystemExit(f'严重错误：存在 {sec_usable} 条二手来源 usable=1 数据点，违反本库纪律！')
region_dp_cnt = conn.execute(
    "SELECT COUNT(*) FROM datapoint WHERE metric_id LIKE 'os.supply.region.%'"
).fetchone()[0]
print(f'分地区子页落库数据点合计: {region_dp_cnt} 条（全部 secondary 保持 usable=0 校验通过）')

# 5c. 第二步规则层自检：SQL 视图门禁 + 3 个新触发器 + fact_key 跨指标唯一索引实测
for vname in ('v_os_iai_vs_datapoint_check', 'v_os_iai_yoy_vs_datapoint_check', 'v_os_quality_gate'):
    rows_bad = conn.execute(f'SELECT * FROM {vname}').fetchall()
    if rows_bad:
        raise SystemExit(f'严重错误：规则门禁视图 {vname} 非空（{len(rows_bad)} 行），示例：{rows_bad[:5]}')
print('规则门禁视图自检通过：v_os_iai_vs_datapoint_check / v_os_iai_yoy_vs_datapoint_check / v_os_quality_gate 均为 0 行')
n_yoy_checked = conn.execute("SELECT COUNT(*) FROM datapoint WHERE fact_key LIKE 'iai\\_yoy:%' ESCAPE '\\' AND period <> '2019'").fetchone()[0]
assert n_yoy_checked == 70, f'预期 70 个库内可重算区间同比（63 分区 + 7 海外），实际 {n_yoy_checked}'
print(f'IAI 区间同比库内重算覆盖：{n_yoy_checked}/80 个与视图完全一致（另 10 个为 2019 年，基期 2018 月度不在 monthlyLong 窗口）')

fk_dup = conn.execute("SELECT fact_key, COUNT(*) c FROM datapoint WHERE fact_key IS NOT NULL GROUP BY fact_key HAVING c>1").fetchall()
if fk_dup:
    raise SystemExit(f'严重错误：fact_key 重复 {fk_dup[:5]}')

conn.commit()
conn.execute('BEGIN')
primary_sid = sources['nbs_mon']
rule_tests = [
    ('product_form_guard', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,product_form) VALUES ('os.supply.region.output',? ,1,'2099-01','规则测试-非原铝','official',1,?, 'shipments')", (primary_sid, TODAY), '仅允许液态原铝'),
    ('time_dims_guard', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,time_kind) VALUES ('os.supply.output.y',? ,1,'2099-01','规则测试-缺时间边界','official',1,?, 'month')", (primary_sid, TODAY), '必须同时填写 period_start'),
    ('ytd_guard', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,time_kind,is_partial,period_start,period_end) VALUES ('os.supply.output.y',? ,1,'2099-01/2099-06','规则测试-YTD伪年度','official',1,?, 'ytd',0,'2099-01','2099-06')", (primary_sid, TODAY), '必须 is_partial=1'),
]
rule_test_results = {}
for name, sql, params, expect_kw in rule_tests:
    try:
        conn.execute(sql, params)
        conn.rollback()
        raise SystemExit(f'严重错误：{name} 触发器未拦截违规写入！')
    except sqlite3.IntegrityError as e:
        if expect_kw not in str(e):
            conn.rollback()
            raise SystemExit(f'严重错误：{name} 抛出的异常不是预期约束：{e}')
        rule_test_results[name] = str(e)
conn.execute("INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,fact_key) VALUES ('os.supply.output.y',?,1,'2098-01','唯一键测试A','tool',1,?,'test_cross_metric_dup_key')", (primary_sid, TODAY))
try:
    conn.execute("INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,fact_key) VALUES ('os.supply.output.gcc',?,1,'2098-01','唯一键测试B','tool',1,?,'test_cross_metric_dup_key')", (primary_sid, TODAY))
    conn.rollback()
    raise SystemExit('严重错误：fact_key 跨指标唯一索引未拦截重复！')
except sqlite3.IntegrityError as e:
    rule_test_results['fact_key_cross_metric_unique'] = str(e)
conn.rollback()
assert conn.execute("SELECT COUNT(*) FROM datapoint WHERE caliber LIKE '规则测试-%' OR caliber LIKE '唯一键测试%'").fetchone()[0] == 0
print('4 项新规则约束实测拦截全部通过：', json.dumps(rule_test_results, ensure_ascii=False))
with open(os.path.join(RAW_DIR, 'os_rule_trigger_tests.json'), 'w', encoding='utf-8') as tf:
    json.dump(rule_test_results, tf, ensure_ascii=False, indent=2)

# 5d. Phase 1 结构补齐、确定性回填与成对触发器（在全部数据与自检回滚完成后执行，保证重建可重现）
p1_rep = P1M.apply_phase1(conn, write_report=True)
conn.commit()
print('Phase 1 回填与触发器门禁通过：country={country_rows} asset={asset_rows} supply_event={supply_event_rows} 28组等价锁={baseline_28groups_equivalent}'.format(**p1_rep))

# 6. 输出统计
for tbl in ['node', 'metric', 'source', 'datapoint', 'estimate', 'viewpoint']:
    print(f'{tbl}: {conn.execute(f"SELECT COUNT(*) FROM {tbl}").fetchone()[0]} 行')
print('usable=1 数据点:', conn.execute('SELECT COUNT(*) FROM datapoint WHERE usable=1').fetchone()[0])
print('v_untraced 待追溯留痕:', conn.execute('SELECT COUNT(*) FROM v_untraced').fetchone()[0])
print('\n--- v_caliber_conflict 口径冲突示例（2025 年产量 / 2026-09 产能） ---')
for row in conn.execute("SELECT metric, period, org, value, unit, caliber FROM v_caliber_conflict WHERE period IN ('2025','2026-09') ORDER BY period, metric"):
    print(' | '.join(str(x) for x in row))

# 7. 导出各指标在 al.db 中的数据点计数，供架构树右侧面板显示真实计数（静态 HTML 无需连库）
ms = {}
for mid, tot, use, mx in conn.execute(
    "SELECT metric_id, COUNT(*), SUM(CASE WHEN usable=1 THEN 1 ELSE 0 END), MAX(period) FROM datapoint GROUP BY metric_id"
).fetchall():
    ms[mid] = {'total': tot, 'usable': use, 'latest': mx}
tot_all = conn.execute('SELECT COUNT(*), SUM(usable) FROM datapoint').fetchone()
ms['_total'] = {'total': tot_all[0], 'usable': tot_all[1]}
ms_path = os.path.join(WEB_DIR, 'data', 'metric_stats.js')
with open(ms_path, 'w', encoding='utf-8') as f:
    f.write('// 由 scripts/build_db.py 自动生成，勿手改；记录 al.db 中各指标的数据点计数\n')
    f.write('window.METRIC_STATS = ' + json.dumps(ms, ensure_ascii=False, indent=2) + ';\n')

conn.close()
print('\nDB saved to:', DB_PATH)
print('metric_stats.js written:', ms_path)
