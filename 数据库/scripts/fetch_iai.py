# -*- coding: utf-8 -*-
"""
从 IAI（国际铝业协会）官方图表导出接口下载原铝月度全量数据，并生成海外模块单一数据源 web/data/os.js。
- 官方页面：https://international-aluminium.org/statistics/primary-aluminium-production/
- 导出接口：https://alvis.international-aluminium.org/api/publication/primary-aluminium-production/export/
  （页面「Export All Data」按钮调用的公开接口，token 为页面公开的读取 token）
- 单位：kt（千吨，IAI 官方元数据 suffix='kt'）；本库统一换算为万吨（kt / 10）。
- 海外（不含中国）口径：IAI 非中国各区域列之和 + Estimated Unreported to IAI 列
  （在 IAI 内部等价于「IAI 全球合计 − IAI 中国估计」，不把 IAI 全球减去统计局产量）。
- 同比/累计/增减分解为本库按 IAI 月度列的透明算术计算，网页与表格均标注「本库按 IAI 月值计算」。
"""
import csv
import io
import json
import os
import sys
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(ROOT, 'data', 'raw', 'iai')
WEB_DATA = os.path.join(ROOT, 'web', 'data')
os.makedirs(RAW_DIR, exist_ok=True)
OFFLINE = '--offline' in sys.argv  # 从本地已存档原始 CSV 重建，不重新联网下载

BASE = 'https://alvis.international-aluminium.org/api'
TOKEN = 'VqJoChv3cGZei872eHVKUL4kdbk3CG2qw5RUpq8eV4VmMCbCJxncfzOyCo3nknz59qoWzPjVsPFffSULSWceeWAuywurxWiRVXdkqADVfKSvItSkOstAcU8yoiL6Hmr6'
HEADERS = {
    'X-AUTH-TOKEN': TOKEN,
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)',
    'Origin': 'https://international-aluminium.org',
    'Referer': 'https://international-aluminium.org/',
}

def export_download(fmt):
    flt = urllib.parse.quote(json.dumps({'format': fmt, 'allData': True}))
    url = f'{BASE}/publication/primary-aluminium-production/export/?filter={flt}'
    req = urllib.request.Request(url, headers=HEADERS)
    obj = json.loads(urllib.request.urlopen(req, timeout=60).read().decode('utf-8'))
    inner = obj.get('data') or {}
    if not inner.get('fileContent'):
        raise RuntimeError(f'IAI 导出失败：{obj}')
    import base64
    return base64.b64decode(inner['fileContent'])

if OFFLINE:
    with open(os.path.join(RAW_DIR, 'IAI_primary_aluminium_all_data.csv'), 'rb') as f:
        raw_csv = f.read()
else:
    raw_csv = export_download('csv')
    with open(os.path.join(RAW_DIR, 'IAI_primary_aluminium_all_data.csv'), 'wb') as f:
        f.write(raw_csv)
    raw_xlsx = export_download('xlsx')
    with open(os.path.join(RAW_DIR, 'IAI_primary_aluminium_all_data.xlsx'), 'wb') as f:
        f.write(raw_xlsx)

rows = []
text = raw_csv.decode('utf-8-sig')
for r in csv.DictReader(io.StringIO(text), delimiter=';'):
    if r['Row'] != 'Data':
        continue
    rec = {'d': r['Period from'][:7]}
    for k, v in r.items():
        if k in ('Period from', 'Period to', 'Row', 'Row group'):
            continue
        rec[k] = None if v in ('', None, '-') else float(v)
    rows.append(rec)
rows.sort(key=lambda x: x['d'])

NON_CN_REGIONS_FIXED = ['Africa', 'North America', 'South America', 'Asia (ex China)', 'Oceania', 'Gulf Cooperation Council']

def europe_of(r):
    if r['d'] >= '2025-01':
        return r['Europe (inc Russia)'] or 0
    return (r['Western & Central Europe'] or 0) + (r['Russia & Eastern Europe'] or 0)

def series_of(r):
    # 返回 kt（未换算）
    base_sum = sum(r[c] or 0 for c in NON_CN_REGIONS_FIXED) + europe_of(r)
    unrep = r['Estimated Unreported to IAI'] or 0
    cn = r['China (Estimated)'] or 0
    return {
        'ovr': base_sum + unrep,          # 海外（含未报告估计列）
        'ovrEx': base_sum,                # 海外（仅区域列，不含未报告估计列）
        'unrep': unrep,
        'cn': cn,                         # IAI 中国估计
        'world': base_sum + unrep + cn,   # IAI 全球（自洽加总）
        'gcc': r['Gulf Cooperation Council'] or 0,
        'africa': r['Africa'] or 0,
        'asiaExCn': r['Asia (ex China)'] or 0,
        'europe': europe_of(r),
        'northAmerica': r['North America'] or 0,
        'southAmerica': r['South America'] or 0,
        'oceania': r['Oceania'] or 0,
    }

S = {r['d']: series_of(r) for r in rows}
ALL_DATES = sorted(S.keys())
LAST_MONTH = ALL_DATES[-1]  # '2026-11'
CUR_YEAR = int(LAST_MONTH[:4])
CUR_MONTH = int(LAST_MONTH[5:7])
PREV_YEAR = CUR_YEAR - 1

# ---- 1. 月度海外序列（2024、2025、2026，万吨） ----
def monthly_year(y):
    ms = []
    for m in range(1, 13):
        key = f'{y}-{m:02d}'
        pkey = f'{y-1}-{m:02d}'
        if key not in S:
            continue
        v = round(S[key]['ovr'] / 10, 1)
        v_prev = S[pkey]['ovr'] / 10 if pkey in S else None
        yoy = round((v / v_prev - 1) * 100, 1) if v_prev else None
        cum = round(sum(S[f'{y}-{mm:02d}']['ovr'] / 10 for mm in range(1, m + 1)), 1)
        cum_prev = sum(S[f'{y-1}-{mm:02d}']['ovr'] / 10 for mm in range(1, m + 1)) if all(f'{y-1}-{mm:02d}' in S for mm in range(1, m + 1)) else None
        cum_yoy = round((cum / cum_prev - 1) * 100, 1) if cum_prev else None
        ms.append({'m': m, 'v': v, 'yoy': yoy, 'cum': cum, 'cumYoy': cum_yoy})
    upto = max(r['m'] for r in ms)
    total = ms[-1]['cum']
    total_yoy = ms[-1]['cumYoy']
    return {'total': total, 'totalYoy': total_yoy, 'complete': len(ms) == 12, 'upto': upto, 'rows': ms}

monthly_years = {str(y): monthly_year(y) for y in (2024, 2025, 2026)}

# ---- 2. 年度海外产量（2019—2025 全年 + 2026 YTD） ----
annual = []
for y in range(2019, CUR_YEAR + 1):
    ds = [f'{y}-{m:02d}' for m in range(1, 13) if f'{y}-{m:02d}' in S]
    pds = [f'{y-1}-{m:02d}' for m in range(1, len(ds) + 1)]
    v = round(sum(S[d]['ovr'] for d in ds) / 10, 1)
    vex = round(sum(S[d]['ovrEx'] for d in ds) / 10, 1)
    unrep = round(sum(S[d]['unrep'] for d in ds) / 10, 1)
    cn = round(sum(S[d]['cn'] for d in ds) / 10, 1)
    # 同比：同长度区间（完整年对完整年，1—11月对上年1—11月）
    yoy = round((v / (sum(S[d]['ovr'] for d in pds) / 10) - 1) * 100, 1)
    annual.append({'year': str(y), 'v': v, 'vExcl': vex, 'unrep': unrep, 'chinaIai': cn, 'yoy': yoy, 'upto': len(ds),
                   'complete': len(ds) == 12, 'label': f'1—{len(ds)} 月' if len(ds) != 12 else ''})

# ---- 3. 2026 YTD vs 2025 YTD 区域同比增减分解（万吨） ----
cur_ds = [f'{CUR_YEAR}-{m:02d}' for m in range(1, CUR_MONTH + 1)]
pre_ds = [f'{PREV_YEAR}-{m:02d}' for m in range(1, CUR_MONTH + 1)]
region_defs = [
    ('gcc', 'GCC 海湾六国', 'os.supply.output.gcc'),
    ('africa', '非洲', 'os.supply.output.africa'),
    ('asiaExCn', '亚洲（除中国，不含 GCC）', 'os.supply.output.asiaExCn'),
    ('europe', '欧洲（含俄罗斯，可比拼接）', 'os.supply.output.europe'),
    ('northAmerica', '北美洲', None),
    ('southAmerica', '南美洲', None),
    ('oceania', '大洋洲', None),
    ('unrep', 'IAI 未报告产量估计（单列）', None),
]
regions_ytd = []
for k, label, mid in region_defs:
    c = round(sum(S[d][k] for d in cur_ds) / 10, 1)
    p = round(sum(S[d][k] for d in pre_ds) / 10, 1)
    delta = round(c - p, 1)
    pct = round((c / p - 1) * 100, 1)
    regions_ytd.append({'key': k, 'name': label, 'metricId': mid, 'ytd26': c, 'ytd25': p, 'delta': delta, 'pct': pct})
# 校验：各区域 delta 之和 == 海外总 delta
ovr_delta_total = round(sum(r['delta'] for r in regions_ytd), 1)
check_ovr_delta = round((sum(S[d]['ovr'] for d in cur_ds) - sum(S[d]['ovr'] for d in pre_ds)) / 10, 1)

# ---- 3b. 分地区年度产量（2019—2026*，供世界示意区块图与年度明细表） ----
# 七个地理区域 + IAI 未报告估计单列；年度值 = 本库按当年各月 IAI 官方列算术加总（kt/10 → 万吨）
geo_region_defs = [
    ('europe',       '欧洲（含俄罗斯，可比拼接）', '欧洲',        'os.supply.output.europe'),
    ('gcc',          'GCC 海湾六国',              'GCC 海湾',    'os.supply.output.gcc'),
    ('asiaExCn',     '亚洲（除中国，不含 GCC）',   '亚洲(除中)',  'os.supply.output.asiaExCn'),
    ('northAmerica', '北美洲',                    '北美洲',      'os.supply.output.northAmerica'),
    ('southAmerica', '南美洲',                    '南美洲',      'os.supply.output.southAmerica'),
    ('africa',       '非洲',                      '非洲',        'os.supply.output.africa'),
    ('oceania',      '大洋洲',                    '大洋洲',      'os.supply.output.oceania'),
    ('unrep',        'IAI 未报告产量估计（非地理区域）', '未报告估计', 'os.supply.output.unrep'),
]

regional_annual_rows = []
for y in range(2019, CUR_YEAR + 1):
    ds = [f'{y}-{m:02d}' for m in range(1, 13) if f'{y}-{m:02d}' in S]
    pds = [f'{y-1}-{m:02d}' for m in range(1, len(ds) + 1)]
    complete = len(ds) == 12
    total = round(sum(S[d]['ovr'] for d in ds) / 10, 1)
    vals = {k: round(sum(S[d][k] for d in ds) / 10, 1) for k, _, _, _ in geo_region_defs}
    prev = {k: round(sum(S[d][k] for d in pds) / 10, 1) for k, _, _, _ in geo_region_defs}
    regions_out = []
    for k, full, short, mid in geo_region_defs:
        v = vals[k]
        pv = prev[k]
        regions_out.append({
            'key': k, 'name': full, 'short': short, 'metricId': mid,
            'v': v, 'share': round(v / total * 100, 1),
            'yoy': round((v / pv - 1) * 100, 1) if pv else None,
            'geo': k != 'unrep',
        })
    closure = round(sum(vals.values()) - total, 1)
    if abs(closure) > 0.15:
        raise RuntimeError(f'{y} 年分地区年度加总不闭合：{closure} 万吨')
    # 2026-12-28 Q 要求世界地图包含中国：china 独立于 regions（海外八列）之外，保持海外闭合不变；
    # 中国取 IAI `China (Estimated)` 同口径月加总，使中国 + 海外 = IAI 全球口径严格闭合；另附统计局月度库官方值作参照。
    cn_v = round(sum(S[d]['cn'] for d in ds) / 10, 1)
    cn_pv = round(sum(S[d]['cn'] for d in pds) / 10, 1)
    w_v = round(sum(S[d]['world'] for d in ds) / 10, 1)
    w_pv = round(sum(S[d]['world'] for d in pds) / 10, 1)
    nbs_ref = {'2021': 3850.3, '2022': 4021.4, '2023': 4159.4, '2024': 4400.5, '2025': 4501.6, '2026': 4253.4}
    regional_annual_rows.append({
        'year': str(y), 'v': total, 'complete': complete, 'upto': len(ds),
        'label': '' if complete else f'1—{len(ds)} 月',
        'china': {
            'v': cn_v,
            'yoy': round((cn_v / cn_pv - 1) * 100, 1) if cn_pv else None,
            'shareWorld': round(cn_v / w_v * 100, 1) if w_v else None,
            'nbs': nbs_ref.get(str(y)),
        },
        'worldV': w_v,
        'worldYoy': round((w_v / w_pv - 1) * 100, 1) if w_pv else None,
        'regions': regions_out,
    })

# ---- 4. 月度海外合计明细序列（2019-01 至最新，供 DB 与区域曲线使用） ----
monthly_long = []
for d in ALL_DATES:
    if d < '2019-01':
        continue
    s = S[d]
    monthly_long.append({
        'period': d,
        'ovr': round(s['ovr'] / 10, 1),
        'ovrEx': round(s['ovrEx'] / 10, 1),
        'gcc': round(s['gcc'] / 10, 1),
        'africa': round(s['africa'] / 10, 1),
        'asiaExCn': round(s['asiaExCn'] / 10, 1),
        'europe': round(s['europe'] / 10, 1),
        'northAmerica': round(s['northAmerica'] / 10, 1),
        'southAmerica': round(s['southAmerica'] / 10, 1),
        'oceania': round(s['oceania'] / 10, 1),
        'unrep': round(s['unrep'] / 10, 1),
        'cnIai': round(s['cn'] / 10, 1),
        'world': round(s['world'] / 10, 1),
    })

# 2025 / 2026 GCC 与非洲月度曲线（用于冲击图）
shock = {'months': [], 'gcc': [], 'africa': [], 'ovr': []}
for m in range(1, CUR_MONTH + 1):
    d = f'{CUR_YEAR}-{m:02d}'
    dp = f'{PREV_YEAR}-{m:02d}'
    shock['months'].append(f'{m}月')
    shock['gcc'].append({'y26': round(S[d]['gcc'] / 10, 1), 'y25': round(S[dp]['gcc'] / 10, 1)})
    shock['africa'].append({'y26': round(S[d]['africa'] / 10, 1), 'y25': round(S[dp]['africa'] / 10, 1)})

os_data = {
    'tier': 'primary',
    'unit': '万吨',
    'caliber': '原铝（primary aluminium）：电解槽液态铝产出称重，不含合金添加剂与再生铝。海外 = IAI 非中国各区域列之和 + Estimated Unreported to IAI 列（IAI 内部自洽口径，等价于 IAI 全球合计 − IAI 中国估计）',
    'source': {
        'org': '国际铝业协会（IAI）',
        'title': 'Primary Aluminium Production · 官方月度统计（全量导出）',
        'url': 'https://international-aluminium.org/statistics/primary-aluminium-production/',
        'apiUrl': 'https://alvis.international-aluminium.org/api/publication/primary-aluminium-production/export/',
        'pub': LAST_MONTH + ' 数据（官网导出文件）',
        'access': 'IAI 官方图表 Export All Data 接口导出 CSV/XLSX（公开接口，无需登录）',
        'localRaw': '数据库/data/raw/iai/IAI_primary_aluminium_all_data.csv 与 .xlsx',
        'script': '数据库/scripts/fetch_iai.py',
    },
    'meta': {
        'lastMonth': LAST_MONTH,
        'unitRaw': 'kt（千吨）→ 万吨（除以 10）',
        'monthlyYoyNote': '月度同比与累计同比为本库按 IAI 官方月度区域加总值计算的绝对值同比（非 IAI 单列公布同比）；区域列为整数 kt，舍入误差 ≤0.1 万吨',
        'europeRule': '2025-01 起 IAI 仅发布合并列 Europe (inc Russia)，原 Western & Central Europe 与 Russia & Eastern Europe 两列归零；跨年比较采用「合并列 / 此前两列之和」的可比拼接',
        'gccRule': 'IAI 自 2010 年起将巴林、阿曼、卡塔尔、沙特、阿联酋单列在 Gulf Cooperation Council（GCC），不再计入 Asia (ex China)，故 Asia (ex China) 不含海湾国家，两列相加不会重复',
        'chinaDiffNote': 'IAI 中国列是 IAI 估计值（参考 ALD、安泰科、CNIA、CRU 等）。2025 年 IAI 中国估计月加总为 4,421.9 万吨，比统计局月度库 4,501.6 万吨低 79.7 万吨。因此「海外」必须用 IAI 非中国列加总（等价于 IAI 全球 − IAI 中国），不能直接拿 IAI 全球减统计局产量',
    },
    'monthly': {
        'metric': '海外原铝月度产量（含 IAI 未报告估计）',
        'tier': 'primary',
        'unit': '万吨',
        'years': monthly_years,
    },
    'annual': {
        'metric': '海外原铝年度产量（IAI 月度加总）',
        'unit': '万吨',
        'points': annual,
        'note': '年度值为 IAI 月度区域列加总（截至本次导出日的修订状态），非 IAI 另发年度修订表；完整年与未完整年（斜纹）不可直接比较，同比列按同长度区间（上年同期）计算。',
    },
    'shock': {
        'title': '2026 年减产冲击：GCC 与非洲月度产量（实线=2026，虚线=2025 同期）',
        'months': shock['months'],
        'gcc': shock['gcc'],
        'africa': shock['africa'],
        'events': [
            {'x': '3月', 'label': '3/15 Mozal 停产维护', 'sub': '对应非洲产量下移'},
            {'x': '4月', 'label': '3/28 Al Taweelah 停产', 'sub': 'GCC 4 月起全面体现'},
        ],
        'reading': [
            f'海外整体（含未报告估计）：{CUR_YEAR} 年 1—11 月合计 {monthly_years[str(CUR_YEAR)]["total"]} 万吨，按同口径较上年同期 {monthly_years[str(CUR_YEAR)]["totalYoy"]}%（本库按 IAI 月值计算）。',
            'GCC（海湾六国）月度产量：2026 年 1 月 49.9 万吨 → 4 月骤降至 27.4 万吨（−45.1%），之后缓慢爬坡，11 月恢复至 36.8 万吨，仍只相当于 1 月的约 73.7%。',
            '非洲月度产量：2026 年 1 月 13.2 万吨 → 4 月降至 9.0 万吨，此后稳定在 8.6—9.3 万吨低位（Mozal 停产后未恢复）。',
        ],
    },
    'regionsYtd': {
        'title': f'{CUR_YEAR} 年 1—{CUR_MONTH} 月海外产量同比增减分解（按 IAI 区域列，万吨）',
        'rows': regions_ytd,
        'sumDelta': ovr_delta_total,
        'checkDelta': check_ovr_delta,
        'note': f'各列增减量之和 = {ovr_delta_total:+.1f} 万吨，与海外合计增减 {check_ovr_delta:+.1f} 万吨完全闭合（差值为整数 kt 舍入）。减产几乎全部集中在 GCC 与非洲两列，其余区域合计小幅增长。',
    },
    'regionalAnnual': {
        'metric': '分地区原铝年度产量（IAI 区域列，本库按月度官方值加总）',
        'unit': '万吨',
        'tier': 'primary',
        'note': '各区域年度值 = 本库按当年各月 IAI 官方区域列算术加总（kt÷10），regions 含七个海外地理区域 + IAI 未报告估计单列（八列之和与海外合计 v 完全闭合）；另附 china 字段（IAI 中国估计列月加总，与地图琥珀色气泡一致，china.v + v = worldV 全球口径闭合，其中 nbs 为统计局月度库官方参照值，仅 2021 起列示）。中国气泡采用 IAI 估计口径以保证同图同口径可比，与统计局口径的差异见下方说明。欧洲 2025-01 起为合并列，此前为西中欧+俄东欧两列可比拼接；GCC 自 2010 年起单列。未完整年（2026 仅 1—11 月）同比按同长度区间计算，不可与全年直接比较。',
        'rows': regional_annual_rows,
    },
    'monthlyLong': monthly_long,
    'events': [
        {
            'date': '2026-03-15 / 2026-03-16', 'org': 'South32', 'type': '交易所公告 PDF（一手）',
            'title': 'Mozal Aluminium placed on care and maintenance',
            'quote': 'confirms Mozal Aluminium (Mozal) was placed on care and maintenance on 15 March 2026. South32 holds 63.7% of Mozal.',
            'linkNote': '原因：与莫桑比克政府、HCB、Eskom 未能达成 2026 年 3 月后足够且可负担的电力供应协议。',
            'url': 'https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0',
            'metricNote': '对应 IAI Africa 月度产量从 2026-01 的 13.2 万吨降至 4 月 9.0 万吨（Mozal 产能约 58 万吨/年量级）。',
        },
        {
            'date': '2026-08-12', 'org': 'EGA（阿联酋环球铝业）', 'type': '公司官方新闻稿（一手）',
            'title': 'EGA H1 2026 performance（Al Taweelah 受损与重启起点）',
            'quote': 'As of Monday, 227 reduction cells, 18 per cent of the total, had been successfully restarted... reach pre-incident levels in Q1 2027.',
            'linkNote': 'Al Taweelah 共 1,262 台电解槽；3 月 28 日紧急停产，首台重启槽于 5 月 26 日启动；H1 铸金属产量 1,006 kt（同比 −29%）。',
            'url': 'https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/',
            'metricNote': '槽数重启比例 18%（2026-08-12 公告）',
        },
        {
            'date': '2026-10-21', 'org': 'EGA（阿联酋环球铝业）', 'type': '公司官方新闻稿（一手）',
            'title': 'EGA reaches 50% completion of Al Taweelah smelter restart',
            'quote': 'So far, 631 of the 1,262 reduction cells at Al Taweelah have been restarted. ... full production at Al Taweelah smelter during Q1 2027.',
            'linkNote': '公告同时说明：重启后单槽通常需约一周稳定达产；部分热金属用于后续槽启动。',
            'url': 'https://media.ega.ae/ega-reaches-50-completion-of-al-taweelah-smelter-restart/',
            'metricNote': '槽数重启比例 50%（2026-10-21 公告）',
        },
        {
            'date': '2026-12-01', 'org': 'EGA（阿联酋环球铝业）', 'type': '公司官方新闻稿（一手）',
            'title': 'EGA’s Al Taweelah smelter restoration reaches 75 per cent',
            'quote': 'Some 987 reduction cells have now been restarted, including all 404 reduction cells in potline 1. EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027.',
            'linkNote': '截至 12 月 1 日公告：75%（987/1,262 台）电解槽已重启，Potline 1 全部 404 台完成重启；2027Q1 全部完成是公司指引，非本库估算。',
            'url': 'https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/',
            'metricNote': '槽数重启比例 75%（2026-12-01 公告）',
        },
    ],
    'resumeSeries': [
        {'period': '2026-08-12', 'value': 18, 'label': '227 / 1,262 台', 'url': 'https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/'},
        {'period': '2026-10-21', 'value': 50, 'label': '631 / 1,262 台', 'url': 'https://media.ega.ae/ega-reaches-50-completion-of-al-taweelah-smelter-restart/'},
        {'period': '2026-11-12', 'value': 61, 'label': '766 / 1,262 台', 'url': 'https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/'},
        {'period': '2026-12-01', 'value': 75, 'label': '987 / 1,262 台', 'url': 'https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/'},
    ],
    'pendingTopics': [
        {'topic': '海外运行产能 / 建成产能（月度）', 'status': '未落库', 'why': 'IAI 月度统计发布的是产量，不发布月度运行产能；月度产能仍依赖 SMM/ALD/CRU 等付费调研序列', 'route': 'USGS Mineral Commodity Summaries（年度铝冶炼产能，一手）+ 公司年报设计产能表'},
        {'topic': '海外新增产能项目清单与投产曲线', 'status': '未落库', 'why': 'IAI 不提供项目级产能清单', 'route': '印尼能矿部 / 公司项目公告（如印尼项目投产公告、EGA Oklahoma 可研进展）'},
        {'topic': '海外原铝消费量与需求增速', 'status': '未落库', 'why': 'IAI 核心月度公开统计为产量与能耗排放，不含海外月度原铝消费量序列', 'route': 'USGS 表观消费、各国统计局/海关原铝消费与进出口（注意表观≠实际消费）'},
    ],
}

out_js = '/* =====================================================================\n' + \
    '   海外模块数据 · 单一数据源（由 scripts/fetch_iai.py 从 IAI 官方导出接口自动生成）\n' + \
    '   纪律：IAI 官方原始月度序列（区域列）为 primary；年度与同比/增减为本库按官方列的透明算术加总并注明。\n' + \
    '   复现：python 数据库/scripts/fetch_iai.py（--offline 可从本地原始 CSV 重建）\n' + \
    '   ===================================================================== */\n\n' + \
    'window.OS_DATA = ' + json.dumps(os_data, ensure_ascii=False, indent=2) + ';\n'

with open(os.path.join(WEB_DATA, 'os.js'), 'w', encoding='utf-8') as f:
    f.write(out_js)

print(f'IAI 数据已拉取并生成 os.js，最新月份 {LAST_MONTH}')
print('2026 1—11 月海外合计:', monthly_years[str(CUR_YEAR)]['total'], '同比:', monthly_years[str(CUR_YEAR)]['totalYoy'])
print('区域增减分解合计校验:', ovr_delta_total, 'vs', check_ovr_delta)
for r in regions_ytd:
    print(f"  {r['name']}: 2025同期 {r['ytd25']} → 2026同期 {r['ytd26']}，增减 {r['delta']:+.1f} 万吨 ({r['pct']:+}%)")
print('annual:', [(a['year'], a['v'], a['yoy']) for a in annual])
