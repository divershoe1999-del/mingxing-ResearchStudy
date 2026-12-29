# -*- coding: utf-8 -*-
"""用已核验的官方一手数据更新 web/data/cn.js（月度、年鉴对照、年末产能、ALD 在产产能、403 区块、缺口）。"""
import csv
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(ROOT, 'data', 'raw')
JS_PATH = os.path.join(ROOT, 'web', 'data', 'cn.js')

# 1. 读取官方月度 CSV
official = {}
with open(os.path.join(RAW, 'nbs_al_monthly_official.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        official[r['period']] = r

def fnum(s):
    return 'null' if s in ('', None) else (s if '.' in s else s + '.0')

def fmt_js_row(m, r):
    if m in (1, 2):
        return (f"          {{ m: {m}, v: null, yoy: null, cum: {fnum(r['cum'])}, "
                f"cumYoy: {fnum(r['cumYoy'])}, merged: true }}")
    cum_s = fnum(r['cum']) if r['cum'] != '' else 'null'
    return (f"          {{ m: {m}, v: {fnum(r['value'])}, yoy: {fnum(r['yoy'])}, "
            f"cum: {cum_s}, cumYoy: {fnum(r['cumYoy'])} }}")

years_meta = {
    '2023': (4159.4, 3.7, True, 12),
    '2024': (4400.5, 4.6, True, 12),
    '2025': (4501.6, 2.4, True, 12),
    '2026': (4253.4, 2.9, False, 11),
}
years_js = []
reconcile_js = []
for y in ['2023', '2024', '2025', '2026']:
    total, tyoy, complete, upto = years_meta[y]
    lines = [f"      '{y}': {{",
             f"        total: {total}, totalYoy: {tyoy}, complete: {'true' if complete else 'false'}" + ('' if complete else f", upto: {upto}") + ",",
             "        rows: ["]
    row_lines = []
    for m in range(1, upto + 1):
        row_lines.append(fmt_js_row(m, official[f'{y}-{m:02d}']))
    lines.append(',\n'.join(row_lines))
    lines.append("        ]")
    lines.append("      }")
    years_js.append('\n'.join(lines))

    # 加总校验：官方 1—2 月累计 + 3 月起当月值之和 vs 官方累计
    c2 = float(official[f'{y}-02']['cum'])
    s = round(c2 + sum(float(official[f'{y}-{m:02d}']['value']) for m in range(3, upto + 1)), 1)
    gap = round(s - total, 1)
    rng_txt = f'1—2 月累计 {c2} + 3—{upto} 月当月值之和 = {s}' if complete else f'1—2 月累计 {c2} + 3—{upto} 月当月值之和 = {s}'
    note = (f'{rng_txt}，官方同期累计 {total}，差额 {gap:+.1f} 万吨。'
            + ('官方累计采用「可比口径同期数」，年内企业进出统计范围与跨地区剔重会调整累计值；差额不可忽略时不要用月度加总反推全年。'
               if abs(gap) > 5 else '差额在舍入误差量级，可视为基本一致。'))
    label = y if complete else f'{y}（1—{upto} 月）'
    reconcile_js.append(
        f"      {{ year: '{label}', sum: {s}, official: {total}, gap: {gap},\n        note: '{note}' }}"
    )
# fix quote placement in reconcile strings
reconcile_block = ',\n'.join(reconcile_js).replace("）'", "）'")

monthly_block = f"""  /* ---------- 月度序列（2023—2026 · 国家统计局一手） ----------
     tier = 'primary'：直接取自国家统计局「国家数据」月度数据库新版官方接口（esData）。
     官方原铝当月值 1 月、2 月字段为空字符串（1 月免报、仅发布 1—2 月累计），
     因此本表 1—2 月当月值一律为 null，展示官方 2 月累计值；不再使用第三方「均分值」。
     复现脚本：数据库/scripts/fetch_nbs_monthly.py（Python 直连，无需登录）。 */
  monthly: {{
    metric: '原铝（电解铝）月度产量',
    unit: '万吨',
    tier: 'primary',
    caliber: '国家统计局规模以上工业口径（年主营业务收入 2,000 万元及以上）。1 月免报，官方仅发布「1—2 月累计值」，当月值字段为空；同比增速按可比口径同期数计算，月度绝对值直接相加不等于官方累计',
    sources: [
      {{ org: '国家统计局「国家数据」· 月度数据（一手）', title: '工业 → 工业主要产品产量 → 原铝（电解铝）',
        url: 'https://data.stats.gov.cn/dg/website/page.html#/pc/national/monthData',
        note: '官方原序列（新版接口 POST /dg/website/publicrelease/web/external/stream/esData，cid=15465b9b175846818afa78afc202970a）。精度 num_accuracy_text=1（一位小数），本页已落 2023-01 至 2026-11 全部官方返回值' }},
      {{ org: '国家统计局 · 月报附件 xlsx（整数口径核验）', title: '2026 年 11 月份规模以上工业生产主要数据',
        url: 'https://www.stats.gov.cn/sj/zxfb/202612/P020261215323779392709.xlsx',
        note: '月报正文表及附件 xlsx 只给整数：11 月 379 / 1—11 月 4253 / 同比 −0.6 / 累计 2.9，与数据库一位小数 378.7 / 4253.4 取整一致' }},
      {{ org: '交叉核对：世铝网 / 中商情报网（原二手转引）', title: '逐月比对结果（2026-12-23）',
        url: 'https://market.cnal.com/historical/ylcl.html',
        note: '原二手序列的 3—12 月一位小数值、同比、累计值与官方原序列 100% 吻合；但其 1 月、2 月「当月值」（如 365.9 / 376.7）经官方接口证实为第三方自行均分（官方字段为空），本页已剔除' }}
    ],
    years: {{
{',\n'.join(years_js)}
    }},
    /* 加总校验：官方 1—2 月累计 + 3 月起当月值之和 ≠ 官方累计值 */
    reconcile: [
{reconcile_block}
    ],
    reading: [
      '口径基准：2025 年全年官方月度库累计为 4,501.6 万吨（+2.4%）；1—2 月只发布合并累计 731.8 万吨（+2.6%），官方不发布单月值。',
      '2025 年节奏：5 月当月同比 +5.0% 为全年高点，8 月一度转负（−0.5%），11—12 月回升收在 +3.0%（12 月当月 387.4 万吨）。',
      '2026 年节奏：1—11 月累计 4,253.4 万吨（+2.9%）。6—8 月处于高位（397.9 / 389.6 / 397.8），9 月起连续回落，11 月 378.7 万吨为年内单月最低、当月同比 −0.6% 为年内首次转负。',
      '两年对比：2026 年 3—8 月产量普遍高于 2025 年同期，9 月起当月增速从 +3.1% 一路降至 −0.6% —— 这条下行尾巴是段 1 估算 2027 年产量时最需要解释的边际变化。'
    ]
  }},
"""

txt = open(JS_PATH, encoding='utf-8').read()

# --- replace monthly block ---
s_idx = txt.index('  /* ---------- 月度序列（2025 / 2026） ----------')
e_idx = txt.index('  /* ---------- 统计局自己的口径警告')
txt = txt[:s_idx] + monthly_block + '\n' + txt[e_idx:]

# --- update output.source.access and linkNote ---
txt = txt.replace(
    "access: '官网月报正文表 + 附件 xlsx（已下载拆解核对）'",
    "access: '官网月报正文表 + 附件 xlsx 核对整数口径；一位小数累计值已用国家数据新版官方接口直接核验（一手）'"
)
txt = txt.replace(
    "linkNote: '统计局 2026 年 11 月月报附件 xlsx（正文表为整数 379 / 4253，此处为数据库一位小数口径）'",
    "linkNote: '统计局 2026 年 11 月月报附件 xlsx 核验整数 379 / 4253；一位小数 378.7 / 4253.4 已从国家数据官方月度库接口直接拉取核验'",
    1
)

# --- yearbookOutput ---
s_idx = txt.index('  yearbookOutput: {')
e_idx = txt.index('  /* ---------- 本机返回 403 的官方链接')
yearbook_block = """  yearbookOutput: {
    metric: '原铝（电解铝）产量 · 年鉴表 13-12 口径',
    unit: '万吨',
    tier: 'primary',
    note: '★ 4,501.55 之谜已破解（2026-12-23 核读《中国统计年鉴 2026》表 13-12 原图）：4,501.55 是统计局的「年鉴最终核实口径」，不是神秘小数。统计局同一个 2025 年产量存在三个官方数值：月报正文表整数 4,502、月度数据库累计一位小数 4,501.6、年鉴表 13-12 两位小数 4,501.55（华创研报取的就是年鉴口径）。同理 2023 年年鉴 4,197.97 与月报累计 4,159.4 相差 38.57 万吨——年鉴是年报核实修订数，月报是初步快报数。两套都属一手，不能混着跨年算增速；§01 图表沿用月报/公报口径，此处单列年鉴核实值对照。',
    urls: [
      { label: '《中国统计年鉴 2026》表 13-12 原图（2024 4400.46 / 2025 4501.55）', url: 'https://www.stats.gov.cn/sj/ndsj/2026/html/C13-12.jpg' },
      { label: '《中国统计年鉴 2025》表 13-12 原图（2023 / 2024）', url: 'https://www.stats.gov.cn/sj/ndsj/2025/html/C13-12.jpg' },
      { label: '《中国统计年鉴 2024》表 13-12 原图（2022 / 2023）', url: 'https://www.stats.gov.cn/sj/ndsj/2024/html/C13-12.jpg' },
      { label: '《中国统计年鉴 2023》表 13-12 原图（2021 / 2022）', url: 'https://www.stats.gov.cn/sj/ndsj/2023/html/C13-12.jpg' },
      { label: '《中国统计年鉴 2022》表 13-12 原图（2020 / 2021）', url: 'https://www.stats.gov.cn/sj/ndsj/2022/html/C13-12.jpg' },
      { label: '《中国统计年鉴 2021》表 13-12 原图（2019 / 2020）', url: 'https://www.stats.gov.cn/sj/ndsj/2021/html/C13-12.jpg' }
    ],
    rows: [
      { year: '2019', yb: 3512.96, pub: null,    gap: null },
      { year: '2020', yb: 3708.04, pub: null,    gap: null },
      { year: '2021', yb: 3850.32, pub: 3850.3,  gap: 0.02 },
      { year: '2022', yb: 4014.43, pub: 4021.4,  gap: -6.97 },
      { year: '2023', yb: 4197.97, pub: 4159.4,  gap: 38.57 },
      { year: '2024', yb: 4400.46, pub: 4400.5,  gap: -0.04 },
      { year: '2025', yb: 4501.55, pub: 4501.6,  gap: -0.05 }
    ]
  },

"""
txt = txt[:s_idx] + yearbook_block + txt[e_idx:]

# --- officialCapacity: add 2025 ---
txt = txt.replace(
    "      { year: 2024, v: 4735.74, book: '2025 年鉴' }\n",
    "      { year: 2024, v: 4735.74, book: '2025 / 2026 年鉴' },\n      { year: 2025, v: 4776.24, book: '2026 年鉴' }\n"
)
txt = txt.replace(
    "urls: [\n      { label: '《中国统计年鉴 2025》表 13-15",
    "urls: [\n      { label: '《中国统计年鉴 2026》表 13-15 原图（2024 4735.74 / 2025 4776.24）', url: 'https://www.stats.gov.cn/sj/ndsj/2026/html/C13-15.jpg' },\n      { label: '《中国统计年鉴 2025》表 13-15",
    1
)
txt = txt.replace(
    "note: '2016—2024 年数值来自《中国统计年鉴》各年版表 13-15 原图",
    "note: '2016—2025 年数值来自《中国统计年鉴》各年版表 13-15 原图"
)
txt = txt.replace(
    "2017 年清理整顿后该序列并未下降，而是从 3816.58 升至 2022 年峰值 4793.48 —— 与「关停约 900 万吨、形成 4500 万吨天花板」的行业叙事存在口径张力，不能把 4500 当作物理产能上限。",
    "2025 年达 4,776.24 万吨（较 2024 年 +40.50 万吨 / +0.86%）。2017 年清理整顿后该序列并未下降，而是从 3,816.58 升至 2025 年的 4,776.24 —— 与「关停约 900 万吨、形成 4500 万吨天花板」的行业叙事存在口径张力，比 4,500 高 276.24 万吨，不能把 4500 当作物理设备产能上限。"
)
# --- fix lag caveat ---
txt = txt.replace(
    "'**滞后约一年半** —— 2025 年鉴收的是 2024 年数据，2026 年底看不到 2025 年全年产能'",
    "'**按年鉴年度更新、滞后至次年年鉴发布** —— 此前记录曾误判「2026 年底看不到 2025 年产能」，2026-12-23 实测《中国统计年鉴 2026》已上线，已收录 2025 年数据（4,776.24 万吨）'"
)
txt = txt.replace(
    "本页已核读 2016—2024 年完整序列",
    "本页已核读 2016—2025 年完整序列"
)

# --- replace blockedLinks & gaps with new links + resolved notes + aldCapacity ---
s_idx = txt.index('  /* ---------- 本机返回 403 的官方链接')
e_idx = txt.rindex('};')

# read ALD CSV from wind_ald_running_cap.csv
ald_rows = []
with open(os.path.join(RAW, 'wind_ald_running_cap.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        d = r['date']  # YYYYMMDD
        per = f"{d[:4]}-{d[4:6]}"
        ald_rows.append((per, float(r['value'])))
ald_points_js = ',\n'.join(f"      {{ period: '{p}', v: {v} }}" for p, v in ald_rows)

ald_block = f"""  /* ---------- 第三方数据商一手序列：ALD 在产产能（经 Wind EDB 提取，tier=primary） ----------
     按本库来源纪律，数据商原始序列与 Wind / iFinD 数据库均属 primary。
     注意指标名是「在产产能」（ALD 口径），与 SMM「运行产能」不完全同名。 */
  aldCapacity: {{
    metric: '中国：在产产能：电解铝（ALD 口径）',
    unit: '万吨',
    freq: '月',
    tier: 'primary',
    org: '北京阿拉丁中营商务咨询有限公司（ALD / 阿拉丁）',
    channel: 'Wind EDB 行业指标库',
    windCode: 'S5809465',
    caliber: 'ALD 调研的月度在产（当期在产运行）电解铝产能，月末时点值，单位万吨；为数据商原始序列，经 Wind EDB 指标 S5809465 提取',
    sourceUrl: 'https://www.aladdiny.com/',
    note: '2025-01 至 2026-11 共 23 个月，2026-11 为 4,547.1 万吨（2026-01 为 4,481.6 万吨，年内净增 65.5 万吨）。可与统计局月度产量对照看产能利用变化，但不要与 SMM「运行产能」（4,550 上下）直接混用：本序列 2026-09 为 4,540.6，而中信建投转引 ALD 同期为 4,548，说明研报转引值与 Wind 收录 ALD 序列在指标细分或修订时点上存在差异。',
    points: [
{ald_points_js}
    ]
  }},

"""

tail_block = """  /* ---------- 403 根因与新版官方入口（2026-12-23 实测定论） ---------- */
  blockedLinks: {
    note: '403 根因已查明（2026-12-23）：不是本机 IP 被封，也不是浏览器权限问题，而是统计局把旧版「国家数据」的 easyquery.htm / search.htm 页面下线了。错误页明确返回 reason:UrlACL（URL 访问控制规则拦截），本机真实浏览器（Chrome/Edge 内核）打开同样返回 403。旧版链接在网页 §08 保留作存档，查询请一律改用新版入口（已实测 HTTP 200，Python 脚本亦可直接取数）。',
    items: [
      { label: '【旧版·已下线】月度数据 easyquery.htm?cn=A01',
        url: 'https://data.stats.gov.cn/easyquery.htm?cn=A01', code: '403',
        use: '旧版页面已失效（WAF UrlACL 拦截，真实浏览器同样 403），勿再用' },
      { label: '【旧版·已下线】年度数据 easyquery.htm?cn=C01',
        url: 'https://data.stats.gov.cn/easyquery.htm?cn=C01', code: '403',
        use: '同上，旧版页面已失效' },
      { label: '【旧版·已下线】旧接口 QueryData',
        url: 'https://data.stats.gov.cn/easyquery.htm?m=QueryData&dbcode=hgyd&rowcode=zb&colcode=sj&wds=%5B%5D&dfwds=%5B%7B%22wdcode%22%3A%22sj%22%2C%22valuecode%22%3A%22LAST13%22%7D%5D',
        code: '403', use: '旧取数接口已随旧站下线，新接口见下方 200 链接' }
    ],
    newLinks: [
      { label: '【新版·可用】国家数据 · 月度数据（含原铝当月/累计/同比一位小数）',
        url: 'https://data.stats.gov.cn/dg/website/page.html#/pc/national/monthData', code: '200',
        use: '左侧指标树：工业 → 工业主要产品产量 → 原铝（电解铝）' },
      { label: '【新版·可用】国家数据 · 年度数据',
        url: 'https://data.stats.gov.cn/dg/website/page.html#/pc/national/yearData', code: '200',
        use: '新版年度查询入口（年度年末生产能力仍可同时查年鉴表 13-15 JPG 原图）' },
      { label: '【新版·可用】国家数据新版取数 API（POST JSON）',
        url: 'https://data.stats.gov.cn/dg/website/publicrelease/web/external/stream/esData', code: '200',
        use: '程序化接口，参数见 数据库/scripts/fetch_nbs_monthly.py（一键复现月度序列）' },
      { label: '【官方·可用】《中国统计年鉴 2026》在线版（含 2025 年数据）',
        url: 'https://www.stats.gov.cn/sj/ndsj/2026/indexch.htm', code: '200',
        use: '表 13-12 产量（2025=4501.55）、表 13-15 年末生产能力（2025=4776.24）免费 JPG 原图' }
    ],
    okAlt: '结论：所有原本因 403 缺的一手产量数据现已全部补齐并标为 primary（可直接引用）。Wind EDB 侧：统计局原铝产量 Wind 镜像指标（S0027563）与 ALD 开工率（S5809467）在调用时提示「访问次数过多、触发访问限制」（指标级限流，未硬刷）；ALD 在产产能（S5809465）成功提取并已入库为 primary。'
  },

  /* ---------- 待补齐的缺口（仅列尚未解决的） ---------- */
  gaps: [
    { what: 'SMM「运行产能 / 开工率」原始序列（研报引用的 4,552 / 99.77%）', why: '统计局不发布月度运行产能；SMM 序列不在 Wind EDB 该关键词检索结果内，研报转引的 SMM 值仍未追溯到 SMM 原始序列，继续留在禁用区', how: 'SMM 官网订阅导出，或机构 Wind / iFinD 终端中检索 SMM 运行产能代码后核对一致（ALD 在产产能已用 Wind EDB 序列补齐一手替代）' },
    { what: '4,500 与 4,054 / 4,776.24 的口径换算关系', why: '2017 年规范条件名单测算合规产能约 4,054、行业合规指标共识约 4,500、2025 年鉴年末设备生产能力 4,776.24，三者属不同口径且存在量级差，官方未给换算表', how: '汇总工信部《铝行业规范条件》企业名单公告产能；查统计局主要产品生产能力调查制度中「生产能力」定义（是否含已置换未拆除/在建转固产能）' },
    { what: '海外模块全部指标（os.html 仍为骨架）', why: '国内模块官方数据已补齐，海外原铝产量 / 产能 / 平衡表尚无数据', how: '国际铝业协会 IAI（iaworldaluminium.org，官方行业协会月报免费公开）、USGS 矿产年鉴、各公司公告，均为一手来源' }
  ]
"""

txt = txt[:s_idx] + ald_block + tail_block + txt[e_idx:]
open(JS_PATH, 'w', encoding='utf-8').write(txt)
print('cn.js updated successfully')

# also update index.html risk wording for output.y
idx_path = os.path.join(ROOT, 'web', 'index.html')
itxt = open(idx_path, encoding='utf-8').read()
itxt = itxt.replace(
    '统计局规上工业口径 vs SMM/ALD/安泰科调研口径存在系统性差异（本项目已踩到：统计局 2025 年 4501.55 与研报图表 4449 对不上）；是否含再生铝、是否含铝水折算也是分歧点。',
    '统计局自身就有三套官方数值：月报正文整数 4,502 / 月度库一位小数累计 4,501.6 / 2026 年鉴核实值 4,501.55（2026-12-23 已核实）；另有统计局与 SMM/ALD 调研口径差异（研报图表 20 为 4,449），以及可比口径同比与绝对值相除的差异。'
)
open(idx_path, 'w', encoding='utf-8').write(itxt)
print('index.html risk wording updated')
