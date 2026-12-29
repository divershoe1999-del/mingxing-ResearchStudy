# -*- coding: utf-8 -*-
"""构建 GCC 海湾子页数据（国家整合、一手公开来源）并写入 regions.js 与 source_register.json。

复现：python 数据库/scripts/build_gcc_data.py
来源纪律：
- 仅使用 IAI 官方 CSV、USGS MCS 2026 官方 PDF、公司官网运营页/业绩公告、股东方季报与官方演示稿（tier=primary）。
- 本地不保留大体积 PDF/DOCX 原件（用户要求链接追溯），只保存链接、来源元数据与关键数值/原文摘录。
"""
import csv
import io
import json
import os
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKSPACE = os.path.dirname(ROOT)
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
GCC_RAW = os.path.join(ROOT, 'data', 'raw', 'gcc')
os.makedirs(GCC_RAW, exist_ok=True)

# ---------------- 1. IAI 官方 CSV 计算月度与同比 ----------------
with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
    rd = csv.reader(f, delimiter=';')
    hdr = [h.strip('"') for h in next(rd)]
    col = hdr.index('Gulf Cooperation Council')
    kt = {}
    for row in rd:
        if not row or not row[0].strip('"'):
            continue
        y = int(row[0][:4])
        m = int(row[0][5:7])
        val = row[col].strip('"')
        if val != '':
            kt[(y, m)] = float(val)

monthly = []
for y in (2025, 2026):
    for m in range(1, 13):
        if (y, m) not in kt:
            continue
        v = round(kt[(y, m)] / 10.0, 1)
        yoy = round((kt[(y, m)] / kt[(y - 1, m)] - 1.0) * 100, 1)
        monthly.append({'period': f'{y}-{m:02d}', 'v': v, 'yoy': yoy})

assert len(monthly) == 23
assert sum(kt[(2025, m)] for m in range(1, 13)) == 6159.0
assert sum(kt[(2024, m)] for m in range(1, 13)) == 6346.0
assert sum(kt[(2026, m)] for m in range(1, 12)) == 3932.0
assert sum(kt[(2025, m)] for m in range(1, 12)) == 5638.0

# ---------------- 2. 一手原文链接（全部经本次逐条核读） ----------------
U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_USGS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_JA = 'https://www.ega.ae/en/about-us/operations/jebel-ali'
U_AT = 'https://www.ega.ae/en/about-us/operations/al-taweelah'
U_EGA_H1 = 'https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/'
U_EGA_ATK = 'https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage'
U_EGA_9M = 'https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/'
U_EGA_DEC = 'https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/'
U_ALBA_HOME = 'https://www.albasmelter.com/en/'
U_ALBA_L123 = 'https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3'
U_ALBA_ATK = 'https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026'
U_ALBA_Q1 = 'https://www.albasmelter.com/en/article/alba-reports-its-financial-results-for-the-first-quarter-of-2026'
U_ALBA_Q2 = 'https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026'
U_ALBA_Q3 = 'https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf'
U_ALBA_IR = 'https://www.albasmelter.com/uploads/Q3___9_Months_2026_IR_Presentation.pdf'
U_ALBA_FY25 = 'https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025'
U_ALBA_REG = 'https://www.albasmelter.com/en/category/regulatory-filings'
U_MADEN_AL = 'https://www.maaden.com/en/business/aluminium'
U_MADEN_Q2 = 'https://axvpvthrjz64.compat.objectstorage.me-jeddah-1.oraclecloud.com/maaden-public-website/news/maaden-releases-second-quarter-2026-results/q2-2026_press-release_eng-v2-%28usd%29.pdf'
U_MADEN_Q3 = 'https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results'
U_MADEN_Q3_DOCX = 'https://axvpvthrjz64.compat.objectstorage.me-jeddah-1.oraclecloud.com/maaden-public-website/q3-2026_press-release_eng-%28usd%29-vf.docx'
U_SOHAR_ABOUT = 'https://www.sohar-aluminium.com/About-us'
U_SOHAR_FAC = 'https://www.sohar-aluminium.com/Facilities'
U_QAT_MAR3 = 'https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production'
U_QAT_MAR12 = 'https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/'
U_QAT_Q3 = 'https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf'
U_QAT_INV = 'https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/'

# ---------------- 3. GCC 子页完整数据对象 ----------------
gcc = {
    'name': 'GCC 海湾六国',
    'iaiCol': 'Gulf Cooperation Council',
    'metricId': 'os.supply.output.gcc',
    'lead': '海湾政治六国中实际有原铝冶炼的是阿联酋、巴林、沙特、卡塔尔、阿曼五国（科威特无原铝厂，IAI 的 GCC 产量列也恰好只含这五国）。2026 年 3 月地区冲突与海峡航运受阻冲击阿联酋、巴林、卡塔尔冶炼厂，沙特与阿曼保持正常生产；二、三季度海湾产量深跌后自低点逐月恢复。以下全部按国家整合，只用官方统计与公司一手披露（核对日 2026-12-25）。',
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '按五个有原铝冶炼的海湾国家汇总建成/名义产能（科威特无原铝厂），色段区分「在产产线」与「减产/停产恢复中产线」的名义规模，不再逐厂铺表。',
        'capChartTitle': '海湾五国现有原铝产能结构（建成 / 名义口径汇总，万吨/年）',
        'capChartSub': '单位：万吨/年；色段按产线状态归属并加总等于该国建成口径（各段内含爬坡比例，详见下方图例与口径框）',
        'sec2Lead': '左图为 IAI 官方 GCC 产量列月度走势（含 2025 年各月真实同比）；右图为 USGS MCS 2026 单独列出的海湾两国（巴林、阿联酋）「年末产能 vs 2025e 产量」对照。',
        'monthlyTitle': 'IAI 海湾 GCC 原铝月度产量（万吨/月）',
        'usgsTitle': '外部官方锚点（USGS）：海湾两国年末产能 vs 2025e 产量',
        'sec3Title': '复产规划、恢复进度与事件时间线',
        'sec3Lead': '左图比较复产/恢复事项的名义规模与条件性技改上限；右图并列三项公司官方披露的运行/恢复比例（统计定义不同，不可混读）。下方影响表把正、负产能影响单列以便按性质小计。',
        'planTitle': '复产恢复与潜在技改规模分级（万吨/年）',
        'planSub': '蓝段为复产事项涉及的产线名义规模（非剩余未恢复吨数），黄段为条件性恢复规模或技改上限（均未兑现）',
        'powerTitle': '海湾冶炼厂官方恢复 / 运行进度对照（%）',
        'powerSub': '三根条分别代表电解槽台数重启比例、装置产能负荷比例、9M 产量同比保留比例（统计定义不同，不可混比）',
    },
    'boxTitles': {
        'powerCaliber': '恢复进度图口径要点与海湾能源成本注脚',
    },
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '在产产线（未停产，部分含爬坡负荷）'},
        {'k': 'capRestart', 'color': '#0284c7', 'label': '减产/停产恢复中产线（按产线名义规模归段）'},
    ],
    'capAxisNote': '国家建成 / 名义原铝产能（万吨/年；蓝段内已恢复多少见各公司官方比例披露）',
    'planLegend': [
        {'color': '#0284c7', 'label': '进行中复产（条长为整线/整厂名义规模）'},
        {'color': '#d97706', 'label': '条件性恢复或技改（上限/折算，未兑现）'},
    ],
    'planAxisNote': '涉及名义规模或公告上限（万吨/年）：蓝段非剩余未恢复吨数，黄段不计入当前供给',
    'progressAxisNote': '官方披露比例（%）：槽台数比例、装置负荷比例、产量保留比例定义不同',
    'tableCols': {
        'tblPlanCap': ['项目 / 事项', '国家', '规模说明', '目标投产 / 恢复时点', '当前进展状态', '来源'],
    },
    'capPolicyNoteText': '加总说明：数字列单元格只放纯数字（万吨/年），可直接复制进 Excel 求和；正数为新增/增产方向，负数为减产/停产方向，无数值行显示「—」且不参与加总。4 个分组性质与时间口径完全不同（3 月冲击时点规模 ≠ 年末存量；条件性规划 ≠ 进行中复产），底部只按组小计，不提供跨组净合计；SQL 同源核对可用 SELECT period_type, SUM(value) FROM datapoint WHERE metric_id=\'os.supply.region.capImpact\' AND caliber LIKE \'[reg:gcc]%\' GROUP BY period_type。',
    'kpis': [
        {'label': 'IAI GCC 产量（2026 年 1—11 月）', 'value': '393.2', 'unit': '万吨',
         'sub': '同比 −30.3%（上年同期 563.8 万吨）；11 月回升至 36.8 万吨，仍仅为 1 月的 73.7%', 'url': U_IAI},
        {'label': 'EGA Al Taweelah 电解槽重启', 'value': '75', 'unit': '%（987 / 1,262 台）',
         'sub': '2026-12-01 公告，Potline 1 全部完成；公司指引 2027Q1 完成全部槽重启（槽数≠产量恢复率）', 'url': U_EGA_DEC},
        {'label': 'Qatalum 装置产能运行水平', 'value': '约 70', 'unit': '%',
         'sub': 'Hydro 2026-11-25 投资者日披露；3 月曾维持约 60%；原铝铭牌 64.8 万吨/年', 'url': U_QAT_INV},
        {'label': 'Ma’aden 原铝产量（2026 Q3）', 'value': '25.0', 'unit': '万吨',
         'sub': '250 kmt，同比 +2%、环比 +3%；全年 95—102 万吨产量指引维持不变、趋上半区', 'url': U_MADEN_Q3},
    ],
    'monthly': monthly,
    'monthlyNote': '2025-01 → 2026-11（柱：IAI GCC 列 kt÷10；线：本库按官方同月值计算同比，2025 各月亦全部补齐）',
    'usgsCompare': [
        {'country': '巴林', 'cap': 162.0, 'out': 160.0, 'url': U_USGS, 'note': 'USGS MCS 2026 p.2：2025 年末产能 1,620 kt、2025e 产量 1,600 kt'},
        {'country': '阿联酋', 'cap': 279.0, 'out': 270.0, 'url': U_USGS, 'note': 'USGS MCS 2026 p.2：2025 年末产能 2,790 kt、2025e 产量 2,700 kt'},
    ],
    'usgsAxisNote': 'USGS MCS 2026 原表口径（e 为估计值、三位有效数字舍入；仅海湾两国被单列）',
    'capByCountry': True,
    'curCap': [
        {
            'country': '阿联酋',
            'company': 'EGA：Jebel Ali（约 100 万吨/年）＋ Al Taweelah（约 150 万吨/年）',
            'operating': 'Jebel Ali 全期未中断在产；Al Taweelah 复产爬坡中（电解槽已重启 987/1,262 台，约 75%）',
            'built': '约 250',
            'builtNum': 250,
            'capRun': 100,
            'capRestart': 150,
            'status': '一厂正常运营、一厂事故后恢复爬坡',
            'caliber': 'EGA 官网两厂运营页铭牌 ~1m + ~1.5m tonnes/year（相加为约数 ~250，非精确测量值；USGS 阿联酋年末产能对照为 279）。色段按产线状态归属：绿段 100 为 Jebel Ali 铭牌，蓝段 150 为 Al Taweelah 整厂铭牌（其内部 75% 槽数已重启，不能将 150 全部当成未恢复产能，也不能当成已达产量）。',
            'asof': '2026-12-01 复产公告 / 2026-12-25 核读',
            'url': U_AT,
        },
        {
            'country': '巴林',
            'company': 'Alba（巴林铝业，L1–L6 共 6 条电解线）',
            'operating': 'L4–6 在产（L4 向满产爬坡中）；L1–3 自 3-15 受控停产后分阶段恢复，未公布恢复比例吨数',
            'built': '162.3',
            'builtNum': 162.3,
            'capRun': 131.46,
            'capRestart': 30.84,
            'status': 'L1–3 受影响，L4–6 在产但含负荷调整与爬坡',
            'caliber': '官方 3-15 公告明确给出 Alba 总生产产能 1,623,000 MT/年（162.3 万吨/年）及 L1–3 合计占比 19%，折算 L1–3 = 162.3×19% = 30.837（取 30.84）万吨/年画蓝段；其余 L4–6 折算 131.46 万吨/年画绿段（在产产线口径，但官方 Q2/Q3 说明存在原料约束下的负荷调整且 L4 尚在爬坡，故绿段不代表全部满负荷）。USGS 年末产能对照 162.0 万吨/年。',
            'asof': '2026-03-15 停产公告 + 2026-11-10 Q3 进展',
            'url': U_ALBA_L123,
        },
        {
            'country': '沙特',
            'company': 'Ma’aden Aluminium Company（MAC，拉斯海尔，2 条电解系列）',
            'operating': '正常运营、接近满负荷（2026 年 Q1/Q2/Q3 原铝产量 24.8 / 24.2 / 25.0 万吨，全年指引趋上半区）',
            'built': '78.0',
            'builtNum': 78,
            'capRun': 78,
            'capRestart': 0,
            'status': '正常运营',
            'caliber': 'Ma’aden 官网铝业务页明确写 MAC 冶炼厂 the smelter produces 780,000 tonnes of primary aluminium annually（78.0 万吨/年原铝）；页面顶部另提 over 1 million tons of premium-grade aluminum 为含下游加工/更高口径铝产品总量表述，本页产能统一取原铝冶炼 78.0 万吨/年。USGS 未在 MCS 2026 单列沙特（并入 Other countries）。',
            'asof': '2026-11-09 Q3 业绩公告 / 2026-12-25 核读',
            'url': U_MADEN_AL,
        },
        {
            'country': '卡塔尔',
            'company': 'Qatalum（Hydro 与 QAMCO 各持股 50% 的合资产能 100% 口径）',
            'operating': '全厂减产运行中：官方披露产能运行约 70%（3 月曾维持约 60%），满产时点未公布',
            'built': '64.8',
            'builtNum': 64.8,
            'capRun': 0,
            'capRestart': 64.8,
            'status': '整厂处于减产爬坡状态（蓝段 64.8 为整厂铭牌，非零产量）',
            'caliber': 'Hydro 3-12 公告：Qatalum 原铝 nameplate capacity 648,000 metric tonnes（64.8 万吨/年，铸造产能 68.7 万吨/年不计入电解产能）。因整厂统一在约 70% 负荷下运行，把整厂 64.8 归入蓝段，表示「处于减产状态的装置名义规模」，不是说 64.8 全部停产。蓝段内含约 70% 负荷。产能按 100% 厂口径，不乘 50% 股权比例。',
            'asof': '2026-11-25 Hydro 投资者日 / 铭牌见 3-12 公告',
            'url': U_QAT_MAR12,
        },
        {
            'country': '阿曼',
            'company': 'Sohar Aluminium（OQ 40% / TAQA 40% / Rio Tinto 20%）',
            'operating': '正常运营；官网当前 About Us 表述年产能超过 40 万吨（early design 口径 39.5 万吨/年）',
            'built': '39.5',
            'builtNum': 39.5,
            'capRun': 39.5,
            'capRestart': 0,
            'status': '正常运营（安培电流提升与回收料利用后高于初始设计）',
            'caliber': '设计产能 39.5 万吨/年（Sohar 官网业务介绍与历史披露设计值 395,000 吨/年），Facilities 页写运行电流高于 395 kA、年产超过 39.5 万吨高纯铝；当前 About Us 页写 annual production capacity of more than 400,000 tonnes（>40 万吨/年），大事记记载 2024 年成品突破 40 万吨。图中柱长按可精确加总的设计基数 39.5 画，右标签与口径框同时给出 >40 的当前官方表述；USGS 未单列阿曼。',
            'asof': '2026-12-25 官网核读',
            'url': U_SOHAR_ABOUT,
        },
    ],
    'capCaliber': [
        '为什么按「产线状态」而不是「实时在产吨数」分段：海湾企业 2026 年只披露槽数重启比例或装置负荷比例，很少直接给当前在产产能吨数。为保证各国色段加总严格等于国家建成/名义产能，本图统一规定：正常运营的产线按铭牌入绿段；减产、停产或恢复爬坡中的产线按「产线名义规模」入蓝段。所以蓝段长度不是「闲置吨数」，也不代表整段已恢复满产。',
        '各国蓝段内部的真实恢复水平：阿联酋蓝段 150 是 Al Taweelah 整厂铭牌，内部电解槽已重启约 75%（987/1,262 台，非产量比例）；巴林蓝段 30.84 是按官方 162.3×19% 折算的 L1–3 规模，官方 Q3 称正逐步恢复产能但未给恢复吨数，绿段 131.46 为 L4–6 在产线折算（L4 仍在爬坡）；卡塔尔蓝段 64.8 为整厂铭牌，当前装置负荷约 70%（折算负荷约 45.4 万吨/年）。',
        '国家加总与口径边界：五国柱长简单相加为约 594.6 万吨/年（250+162.3+78+64.8+39.5），仅作量级概念——其中阿联酋是官网约数相加（USGS 年末产能口径为 279），巴林 162.3 是官方总生产产能口径（超设计铭牌运行），阿曼取设计基数 39.5（当前官网写 >40）。以上全部是电解原铝产能，未计入氧化铝、铸造/轧制、再生铝厂或海外资产（如 EGA 在美国规划的项目）。',
        '科威特与 IAI 区域名：IAI 原铝产量统计页 Includes 表明确列出 Gulf Cooperation Council 包含 Bahrain、Oman、Qatar、Saudi Arabia、United Arab Emirates 五国；科威特虽是海合会成员，但无原铝电解冶炼厂，不在 IAI 产量列，也不计入上方国家产能加总。',
    ],
    'curOut': [
        {'metric': 'IAI GCC 区域年度产量（五国口径）', 'period': '2025', 'value': '615.9', 'num': 615.9, 'pkey': '2025', 'ptype': '年度(月加总)', 'unit': '万吨',
         'caliber': 'IAI Gulf Cooperation Council 列 12 个月官方 kt 加总 6,159 kt ÷10；2024 年为 6,346 kt（634.6 万吨），本库按官方值算 2025 年同比 −2.9%。', 'url': U_IAI},
        {'metric': 'IAI GCC 区域累计产量（五国口径）', 'period': '2026 年 1—11 月', 'value': '393.2', 'num': 393.2, 'pkey': '2026-01至11', 'ptype': '累计(月加总)', 'unit': '万吨',
         'caliber': 'IAI GCC 列 2026 年 1—11 月官方 kt 加总 3,932 kt ÷10；上年同期 5,638 kt（563.8 万吨），本库计算同比 −30.3%、减少 170.6 万吨。', 'url': U_IAI},
        {'metric': 'IAI GCC 区域月度产量', 'period': '2026-11', 'value': '36.8', 'num': 36.8, 'pkey': '2026-11', 'ptype': '月度', 'unit': '万吨',
         'caliber': 'IAI GCC 列 2026-11 官方值 368 kt ÷10；同比 −27.6%（2025-11 为 50.8 万吨），较 4 月低点 27.4 万吨已回升 34.3%，但仍为 2026-01（49.9 万吨）的 73.7%。', 'url': U_IAI},
        {'metric': 'EGA Al Taweelah 厂铸金属产量', 'period': '2025', 'value': '160.0', 'num': 160.0, 'pkey': '2025', 'ptype': '年度', 'unit': '万吨',
         'caliber': 'EGA 2026-03-28 官方公告：Al Taweelah smelter produced 1.6 million tonnes of cast metal in 2025。铸金属为成品口径（含合金添加等，非 IAI 严格原铝定义），仅作单厂量级参考，不与 IAI 列相加。', 'url': U_EGA_ATK},
        {'metric': 'EGA 集团铸金属总产量（含海外与再生厂）', 'period': '2026 年 1—9 月', 'value': '137.6', 'num': 137.6, 'pkey': '2026-01至09', 'ptype': '累计(前三季度)', 'unit': '万吨',
         'caliber': 'EGA 2026-11-12 公告 9M 2026 cast metal production 1,376 kt（9M 2025 为 2,126 kt，同比 −35%）；官方脚注明确含全球原铝与再生铝厂全部成品，非纯海湾原铝；Jebel Ali 与国际再生厂全期生产未中断。', 'url': U_EGA_9M},
        {'metric': 'Alba 净成品产量（2025 全年）', 'period': '2025', 'value': '162.3139', 'num': 162.3139, 'pkey': '2025', 'ptype': '年度', 'unit': '万吨',
         'caliber': 'Alba 官网及 FY2025 业绩公告：Net Finished Production 1,623,139 MT（2024 为 1,622,261 MT，+0.05%）；净成品产量含铸造成品损耗口径差异，与 IAI 原铝出铝量口径不同。', 'url': U_ALBA_FY25},
        {'metric': 'Alba 净成品产量（减产最深单季）', 'period': '2026 Q2', 'value': '15.5469', 'num': 15.5469, 'pkey': '2026-Q2', 'ptype': '季度', 'unit': '万吨',
         'caliber': 'Alba Q2/H1 2026 官方公告：Q2 Net Finished Production 155,469 MT（同比 −61%）。说明冲击不止于占 19% 的 L1–3：公司官方确认 Q2 还因原料可获得性约束主动下调了整体生产水平。', 'url': U_ALBA_Q2},
        {'metric': 'Alba 净成品产量（前三季度累计）', 'period': '2026 年 1—9 月', 'value': '70.9395', 'num': 70.9395, 'pkey': '2026-01至09', 'ptype': '累计(前三季度)', 'unit': '万吨',
         'caliber': 'Alba Q3 2026 官方新闻稿：9M Net Finished Production 709,395 MT（同比 −41%），同期销量 800,792 MT（−33%）；官方注明 Q3 生产稳定性改善、正逐步恢复产能，L4 向满产推进。', 'url': U_ALBA_Q3},
        {'metric': 'Ma’aden 原铝产量（Q3 单季）', 'period': '2026 Q3', 'value': '25.0', 'num': 25, 'pkey': '2026-Q3', 'ptype': '季度', 'unit': '万吨',
         'caliber': 'Ma’aden Q3 2026 官方业绩报告 Aluminum production volume 250 kmt（Q3 2025 为 246 kmt，同比 +2%；Q2 2026 为 242 kmt，环比 +3%）。沙特冶炼厂未受本轮海湾减产冲击。', 'url': U_MADEN_Q3},
        {'metric': 'Ma’aden 原铝产量（前三季度加总）', 'period': '2026 年 1—9 月', 'value': '74.0', 'num': 74, 'pkey': '2026-01至09', 'ptype': '累计(前三季加总)', 'unit': '万吨',
         'caliber': '本库按 Ma’aden 官方季报单季值加总：Q1 248 kmt（Q2 公告表）+ Q2 242 kmt + Q3 250 kmt（Q3 公告表）= 740 kmt ÷10 = 74.0 万吨；非公司直接列印的累计数，公式透明可复算。', 'url': U_MADEN_Q3},
        {'metric': 'Qatalum 原铝产量（Hydro 50% 权益口径）', 'period': '2025', 'value': '32.4', 'num': 32.4, 'pkey': '2025-50pct', 'ptype': '年度(50%权益)', 'unit': '万吨（50%权益）',
         'caliber': 'Hydro Q3 2026 季报 p.12 Qatalum (50 percent) 表 Year 2025：Primary aluminium production 324 kmt 为 Hydro 50% 权益份额原值；未做翻倍改写。若按合资厂 100% 物理量折算需 ×2（约 64.8 万吨），切勿与 IAI 其他 100% 口径直接混加。', 'url': U_QAT_Q3},
        {'metric': 'Qatalum 原铝产量（Hydro 50% 权益口径）', 'period': '2026 年 1—9 月', 'value': '16.3', 'num': 16.3, 'pkey': '2026-01至09-50pct', 'ptype': '累计前三季(50%权益)', 'unit': '万吨（50%权益）',
         'caliber': 'Hydro Q3 2026 季报 p.12：First 9 months 2026 为 163 kmt（2025 同期 242 kmt，本库算同比 −32.6%）；其中 Q3 单季 44 kmt（2025 同期 82 kmt，官方同比 −46%），反映减产最深期落在二、三季度。', 'url': U_QAT_Q3},
        {'metric': 'Sohar Aluminium 成品铝产量（官方里程碑下限）', 'period': '2024', 'value': '>40.0', 'num': 40.0, 'pkey': '2024', 'ptype': '年度(下限)', 'unit': '万吨',
         'caliber': 'Sohar 官网 About Us 大事记明确记载 2024 年 Crossing 400,000 Tonnes for the finished products（成品首次突破 40 万吨）；num=40 仅为突破门槛下限而非精确产量，因此不参与任何加总。2026 年阿曼工厂正常运营未披露减产。', 'url': U_SOHAR_ABOUT},
    ],
    'outCaliber': [
        'IAI GCC 列定义与覆盖国：IAI 原铝指从电解槽出铝的液态原铝（不含铸造合金添加剂与再生铝），原始单位 kt（千吨），页面换算为万吨（÷10）。IAI 自 2010 年 1 月起把巴林、阿曼、卡塔尔、沙特、阿联酋五国从 Asia (ex China) 移入 Gulf Cooperation Council 单列，两列不可重复相加；科威特不在该列。',
        '同比来源：IAI 网页/导出提供的是月度绝对值序列，本页 2025 和 2026 年全部 23 个月的同比均由本库按 IAI 官方 CSV 同月原始 kt 值逐一计算（一位小数）。2025 年各月同比已小幅为负（−6.7% 至 −1.9%），全年 615.9 万吨较 2024 年 634.6 万吨下降 2.9%。',
        '产量不能跨企业口径相加：EGA 公布的是铸金属总产量（全球原铝与再生铝厂全部成品，含海外和再生料），Alba 是净成品产量（Net Finished Production），Qatalum 表内是 Hydro 50% 权益份额（未翻倍），Ma’aden 是原铝产量 kmt。上表各行只用于分别对照趋势，严禁把企业行加总后与 IAI GCC 区域列对账。',
        '恢复节奏判断：IAI GCC 月产从 1 月 49.9 万吨降至 4 月低点 27.4 万吨（同比 −45.7%），随后 5—11 月连续回升至 36.8 万吨；但 11 月同比仍为 −27.6%、绝对量只有 1 月的 73.7%，说明海湾供给恢复明显滞后于槽数重启比例（75%）等宣传指标。',
    ],
    'usgsCaliber': [
        '为什么用 USGS（美国地质调查局）的数据：具体编制机构是 USGS 下属 National Minerals Information Center（NMIC），其 Mineral Commodity Summaries（MCS）是公开免费（CC0）、独立编制的全球国别矿产产能与产量统计（DOI 10.3133/mcs2026）。IAI 免费公开序列只有产量、没有分国年末产能，所以引入 USGS 作为国家层面的独立产能交叉锚点；月度最新产量与冶炼厂动态仍以 IAI 和公司公告为主。',
        '2025 已结束为什么还写 2025e：e = Estimated（估计值）。MCS 2026 初版于 2026-02-06 发布（撰稿数据截止在 2025 年底至 2026 年初），各国 2025 全年最终核实年报尚未收齐，USGS 专家据已报告月份/企业季报估算全年并按三位有效数字舍入（所以出现 1,600、2,700 这类整数，而 Alba 公司实际公布为 1,623,139 MT）。USGS 后续会修订，原表脚注就写明 2024 年马来西亚产量与多国产能已因新报告修订；当前铝分册文件日期仍为 2026-02-05，未在 v1.1—v1.3 全册修订中改动。',
        '为什么海湾只画了巴林和阿联酋两根国家组：核对 USGS MCS 2026 铝分册 p.2「World Smelter Production and Capacity」原表，海湾国家中只有 Bahrain（年末产能 1,620 kt、2025e 产量 1,600 kt）和 United Arab Emirates（年末产能 2,790 kt、2025e 产量 2,700 kt）被单独列行；阿曼、卡塔尔、沙特以及科威特均未单列，被并入 Other countries（产量 6,680/7,000 kt，年末产能 10,500/11,000 kt）。Other countries 还包含世界其他几十个国家，绝不能拆算给海湾三国。',
        'USGS 与公司口径的差异怎么看：巴林 USGS 年末产能 162 万吨/年与 Alba 官方 1,623,000 MT/年基本一致，USGS 2025e 产量 160 万吨与公司实际净成品 162.31 万吨的差异来自估计时点与三位有效数字舍入；阿联酋 USGS 年末产能 279 万吨/年高于 EGA 官网 ~1m + ~1.5m 约数相加的 ~250（官网对两厂各自取约数、且铭牌/技术能力口径不同），2025e 产量 270 万吨则低于 EGA 全球铸金属 284 万吨（因后者含海外与再生铝厂成品）。',
    ],
    'planBars': [
        {'label': 'Al Taweelah 整厂复产', 'v': 150, 'kind': 'ongoing', 'tag': '槽数75%',
         'note': '整厂铭牌约 150 万吨/年；截至 2026-12-01 已重启 987/1,262 台电解槽（75%，含 Potline 1 全部 404 台），公司指引 2027Q1 完成全部槽重启。条长 150 为整厂名义规模，非剩余未恢复吨数。', 'url': U_EGA_DEC},
        {'label': 'Qatalum 恢复满产', 'v': 64.8, 'kind': 'ongoing', 'tag': '运行约70%',
         'note': '原铝铭牌 64.8 万吨/年；2026-11-25 Hydro 投资者日披露爬坡至约 70% 产能（3 月曾维持约 60%），满产恢复时点未公布。条长为整厂名义规模。', 'url': U_QAT_INV},
        {'label': 'Alba L1–3 产能恢复', 'v': 30.84, 'kind': 'cond', 'tag': '19%折算',
         'note': 'L1–3 占 Alba 官方总产能 162.3 万吨/年的 19%（折算 30.84 万吨/年）。Q3 官方称正逐步恢复此前受控调整的产能，但未公布 L1–3 已恢复比例与全面恢复日期，归条件性/未兑现。', 'url': U_ALBA_Q3},
        {'label': 'EGA E40 技改潜力', 'v': 6.7, 'kind': 'cond', 'tag': '上限·试点',
         'note': 'EGA 2026-11-12 公告：新 E40 技术正在 13 台槽试点；若成功推广至 808 台 DX 槽，可在现有电力供应下增加 52 台槽、最多提升 up to 67 ktpa（6.7 万吨/年）热金属产量（约为 EGA 原铝产能 2.5%）。属条件性技改上限。', 'url': U_EGA_9M},
    ],
    'planCap': [
        {'project': 'EGA Al Taweelah 电解槽全部重启恢复（存量复产）', 'country': '阿联酋',
         'addition': '整厂名义约 150 万吨/年（已重启 987 台，尚余 275 台槽）', 'start': '2027Q1 完成全部槽重启（公司指引）',
         'status': '进行中：已重启 75%（2026-12-01）', 'addNum': 150, 'pkey': '2027-Q1',
         'caliber': '此处 addNum=150 仅记录存量复产涉及的整厂名义规模，用于跟踪供给弹性规模，不是净新增产能、也不是剩余未恢复吨数（剩余槽对应吨数官方未披露）。',
         'url': U_EGA_DEC},
        {'project': 'Qatalum 装置负荷恢复至满产（存量复产）', 'country': '卡塔尔',
         'addition': '整厂名义 64.8 万吨/年（当前运行约 70%）', 'start': '未公布满产恢复时点',
         'status': '进行中：约 70% 负荷运行（2026-11-25）', 'addNum': 64.8, 'pkey': 'Qatalum-unspecified',
         'caliber': 'addNum=64.8 为存量复产涉及的整厂铭牌规模，非净新增、非剩余未达产吨数；当前官方负荷约 70%（按铭牌折算对应约 45.4 万吨/年负荷）。',
         'url': U_QAT_INV},
        {'project': 'EGA E40 技术升级推广（条件性技改上限）', 'country': '阿联酋',
         'addition': '最多 +6.7 万吨/年热金属（up to 67 ktpa，试点成功后推广）', 'start': '未公布推广投产时点（现为 13 台槽试点）',
         'status': '条件性潜力，未规模推广', 'addNum': 6.7, 'pkey': 'E40-cond',
         'caliber': '官方原文为 if successful 推广至 808 台 DX 槽可增加 52 台槽、up to 67 ktpa 热金属产量，属远期技术潜力上限而非已批准在建产能；计划产能指标据此保留一条真实新增吨数记录并标明条件性。',
         'url': U_EGA_9M},
        {'project': 'Alba L1–3 分阶段恢复与 L4 满产爬坡（存量恢复）', 'country': '巴林',
         'addition': 'L1–3 受影响规模按 19% 折算约 30.84 万吨/年（剩余未恢复吨数未披露）', 'start': '未公布全面恢复日期',
         'status': '进行中/条件未明：Q3 逐步恢复、L4 爬坡', 'addNum': None, 'pkey': 'Alba-L1-3-recovery',
         'caliber': '官方未披露 L1–3 当前剩余未恢复精确吨数，为避免与第 1—3 行重复折算口径混淆，本行 addNum 设为空（在库中以定性记录保存完整信息）。',
         'url': U_ALBA_Q3},
    ],
    'progressBars': [
        {'label': 'Al Taweelah 槽数重启', 'short': 'EGA Al Taweelah 电解槽重启比例', 'legend': 'Al Taweelah 电解槽重启比例',
         'v': 75, 'color': '#0284c7', 'tag': '987/1,262 台', 'period': '2026-12-01', 'org': 'EGA',
         'note': '官方披露已重启约 987 台、占 1,262 台约 75%，Potline 1 全部 404 台完成；热金属产量随槽重启增加，但公司并未说产量恢复率也是 75%。', 'url': U_EGA_DEC},
        {'label': 'Qatalum 产能运行', 'short': 'Qatalum 装置产能运行比例', 'legend': 'Qatalum 装置产能运行比例',
         'v': 70, 'color': '#0d9488', 'tag': '11-25 投资者日', 'period': '2026-11-25', 'org': 'Norsk Hydro',
         'note': 'Hydro 投资者日原文 The Qatalum ramp up to around 70 percent of capacity；按 64.8 万吨/年铭牌折算对应约 45.4 万吨/年装置负荷。', 'url': U_QAT_INV},
        {'label': 'Alba 9M 产量保留', 'short': 'Alba 2026 年 1—9 月产量同比保留水平', 'legend': 'Alba 9M 产量保留比例（100−41）',
         'v': 59, 'color': '#d97706', 'tag': '9M同比−41%', 'period': '2026-11-10', 'org': 'Alba',
         'note': '官方披露 9M 2026 净成品产量 709,395 MT、同比 −41%，即相当于上年同期的 59%（100%−41%=59%）；这是前三季度产量比值，不是年末装置产能运行率（Q3 官方称正在恢复）。', 'url': U_ALBA_Q3},
    ],
    'powerPrices': [],
    'powerCaliber': [
        '为什么海湾这格不画 Eurostat 电价而画官方恢复比例：Eurostat 非居民工业电价只覆盖欧洲，海湾没有同档位公开连续电价库（海湾铝厂普遍配套自备燃气电厂并签长期气价合同），硬凑电价反而误导。此处利用同一面板展示市场最关心的「减产后恢复了多少」。',
        '三根条各自怎么读（三者不可横向比大小或求均值）：① 75% 是 Al Taweelah 电解槽「台数」重启比例（987/1,262 台，2026-12-01），电解槽单槽产能相近但重启先后与爬坡状态不同，官方仅称 hot metal production is increasing in line with cell restart progress；② 约 70% 是 Qatalum 全厂「装置产能负荷」比例（2026-11-25 Hydro 投资者日）；③ 59% 是 Alba 前三季度「净成品产量保留比例」（官方同比 −41% 的补数，反映 Q2 深跌累积，而非 11 月当月在产负荷）。',
        '成本与气价注脚：Alba 官方季报披露 2026 年 1 月 1 日至 12 月 31 日适用天然气价为 US$4.5/MMBTU（Q1/Q3 运营指标固定值），这是理解海湾冶炼能源成本与本次减产的锚点——本次海湾减产主因是地缘冲突、供气与海峡航运中断及氧化铝/原料物流受限，而非欧洲式电价高企导致的经济性停产。',
    ],
    'planCaliber': [
        '复产规模与「净新增产能」严格区分：本图蓝段（Al Taweelah 150、Qatalum 64.8）是把现有装置恢复满产的「涉及名义规模」，只是把本来属于海湾的产量找回来，不是世界新增产能。图中条长取整线名义规模便于横向看量级，实际未恢复缺口要结合右图负荷/槽数比例看。若误把蓝段或黄段直接当成全球新增供给加总，会严重高估 2027 年供给增量。',
        '条件性项目不入当前供给：Alba L1–3 恢复（30.84 万吨折算规模）未公布完成时点；EGA E40 的 +6.7 万吨/年热金属潜力有前提条件（if successful，试点成功并推广到 808 台槽），且「up to 67 ktpa」是上限值，并非确定增量。两者均未兑现。',
        '并购 ≠ 新增海湾产能：Alba 收购法国 Aluminium Dunkerque（欧洲冶炼厂）虽于 2026-06-02 宣布签约、2026-12-22 公告获欧盟监管批准，但标的工厂在法国，且交易只是股东变更；不会给海湾地区增加一吨物理电解产能，故不画入 GCC 产能与规划图（欧洲子页亦已注明并购不等于欧洲新增产能）。',
        '下方新增「规划建设或减少产能影响表」：把 3 月减产冲击基数、条件性新增规划、进行中复产与替换项目分组登记，精确吨数（含由官方总量×官方比例明确折算的数）单列成纯数字列并标注公式，底部按组给算术小计；未给精确吨数的行留「—」绝不按 0 充数。',
    ],
    'planOut': [
        {'org': 'Ma’aden（公司全年产量指引）', 'horizon': '2026', 'value': '95.0—102.0', 'unit': '万吨（原铝年产量指引）',
         'assumption': '2026-11-09 Q3 业绩公告维持 950—1,020 kmt 全年产量指引不变，并预计全年产量趋该区间上半区；这是年度产量指引（吨），不是产能（吨/年），不能与产能影响列混加。', 'url': U_MADEN_Q3},
        {'org': 'EGA（公司复产展望）', 'horizon': '2027Q1', 'value': '完成全部电解槽重启并恢复至事故前产量水平', 'unit': '参照：Al Taweelah 2025 年铸金属 160 万吨',
         'assumption': '2026-12-01 公告 EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027；H1/9M 公告预计热金属产量在 2027Q1 达到事故前水平。属公司前瞻性展望，非本库估算，亦不保证兑现。', 'url': U_EGA_DEC},
    ],
    'planOutNote': '仅收录公司官方产量指引与复产展望（计划口径，与已实现产量分开；不引入券商预测）。',
    'capPolicy': [
        {
            'date': '2026-03-15', 'pkey': '2026-03-15', 'group': '3月减产冲击时点规模',
            'item': 'Alba 启动 Reduction Lines 1, 2 and 3 受控安全停产',
            'capNum': -30.84, 'valueText': '-30.84',
            'condition': '负数=减产/停产方向：官方披露 L1–3 合计占总生产产能 1,623,000 MT/年（162.3 万吨/年）的 19%，按 162.3×19%=30.837 取两位小数 30.84 折算。注意这是 3 月冲击时点受影响产能规模，不是 12 月末仍未恢复量（Q3 官方称已逐步恢复）。',
            'org': 'Alba（巴林铝业官网公告）', 'url': U_ALBA_L123,
        },
        {
            'date': '2026-03-28', 'pkey': '2026-03-28', 'group': '3月减产冲击时点规模',
            'item': 'EGA Al Taweelah 遇袭受损，全厂设施进入紧急停产',
            'capNum': -150, 'valueText': '-150',
            'condition': '负数=减产/停产方向：Al Taweelah 全部设施于 3-28 进入紧急停产（12-01 官方公告确认），按 EGA 官网整厂铭牌约 150 万吨/年计冲击规模。这是停产时点整厂名义基数，当前槽数已重启 75%，绝不可当作年末仍闲置 150。',
            'org': 'EGA（公司官网公告）', 'url': U_EGA_DEC,
        },
        {
            'date': '2026-03-12', 'pkey': '2026-03-12', 'group': '3月减产冲击时点规模',
            'item': 'Qatalum 受控减产，确认维持约 60% 产能运行',
            'capNum': -25.92, 'valueText': '-25.92',
            'condition': '负数=减产方向：官方确认天然气供应可支撑约 60% 产能运行，按原铝铭牌 64.8×（1−60%）=25.92 万吨/年折算 3 月时点的减产幅度。官方原文为 around 60 percent（约数），本值是按该比例折算的名义量级。3-12 时点口径。',
            'org': 'Norsk Hydro / Qatalum', 'url': U_QAT_MAR12,
        },
        {
            'date': '2026-11-12', 'pkey': '2026-11-12', 'group': '条件性新增产能规划',
            'item': 'EGA E40 电解技术试点及潜在推广增产',
            'capNum': 6.7, 'valueText': '6.7',
            'condition': '正数=潜在新增供给上限：官方披露若 E40 试点成功并推广至 808 台 DX 槽，可新增 52 台槽、增加最多 up to 67 ktpa（6.7 万吨/年）热金属产量（约为 EGA 原铝产能 2.5%）。当前仅在 13 台槽试点，未规模推广、未给出投产时点。',
            'org': 'EGA（9M 2026 业绩公告）', 'url': U_EGA_9M,
        },
        {
            'date': '2026-12-01', 'pkey': '2026-12-01', 'group': '复产进行中（未给剩余吨数）',
            'item': 'EGA Al Taweelah 剩余 275 台电解槽重启（指引 2027Q1 完成）',
            'capNum': None, 'valueText': '—',
            'condition': '已重启 987/1,262 台（75%），尚余 275 台未重启，Potline 1 全部完成；公司指引 2027Q1 完成全部槽重启。官方只给槽台数比例，为避免把槽数比当产量比折算吨数，本行数字列记「—」不参与加总（也不与上方 −150 对冲）。',
            'org': 'EGA', 'url': U_EGA_DEC,
        },
        {
            'date': '2026-11-25', 'pkey': '2026-11-25', 'group': '复产进行中（未给剩余吨数）',
            'item': 'Qatalum 由约 60% 爬坡至约 70% 产能运行',
            'capNum': None, 'valueText': '—',
            'condition': 'Hydro 投资者日披露 Qatalum 已爬坡至约 70% 产能（较 3 月约 60% 有所提升），但两个比例均为官方约数（around）且满产时点未知，不把约 10 个百分点差值硬折成精确产能吨数，数字列记「—」。',
            'org': 'Norsk Hydro', 'url': U_QAT_INV,
        },
        {
            'date': '2026-11-10', 'pkey': '2026-11-10', 'group': '复产进行中（未给剩余吨数）',
            'item': 'Alba 逐步恢复受控调整产能、L4 向满产爬坡',
            'capNum': None, 'valueText': '—',
            'condition': 'Q3 官方说明产能正在逐步恢复、L4 接近满产推进，但未披露 L1–3 具体恢复了多少吨或百分比，亦未给满产日期，故数字列记「—」，避免与第一组 L1–3 的 30.84 重复或虚对冲。',
            'org': 'Alba', 'url': U_ALBA_Q3,
        },
        {
            'date': '2026-02-17', 'pkey': '2026-02-17', 'group': '规划替换项目（非净新增）',
            'item': 'Alba 推进 New Replacement Line（NRL）可研',
            'capNum': None, 'valueText': '—',
            'condition': '官方 FY2025 业绩公告披露推进 NRL 的 Class 3 与 Bankable 可研。NRL 定位是替换既有老产线（替代 L1–3 方向的置换项目）而非纯扩张，且尚未披露设计产能吨数与最终投资决定，数字列记「—」、不作净新增加总。',
            'org': 'Alba', 'url': U_ALBA_FY25,
        },
    ],
    'events': [
        {'date': '2026-03-03', 'org': 'Norsk Hydro / QatarEnergy', 'type': '供气中断风险', 'tone': 'warn',
         'title': 'QatarEnergy 3-02 停 LNG、3-03 宣布停部分下游产品生产，Hydro 提示 Qatalum 影响待评估',
         'impact': '减产前兆（Qatalum 原铝铭牌 64.8 万吨/年）', 'url': U_QAT_MAR3},
        {'date': '2026-03-12', 'org': 'Hydro / Qatalum', 'type': '低负荷运行', 'tone': 'warn',
         'title': 'Qatalum 确认天然气供应可维持约 60% 产能，停止进一步减产但重启时点未知',
         'impact': '减产（较满产少约 40% 装置负荷）', 'url': U_QAT_MAR12},
        {'date': '2026-03-15', 'org': 'Alba', 'type': '受控安全停产', 'tone': 'warn',
         'title': 'Alba 启动 L1–3 受控安全停产：合计占总生产产能 162.3 万吨/年的 19%（约 30.84 万吨/年）',
         'impact': '减产（优先保 L4–6 原料库存利用）', 'url': U_ALBA_L123},
        {'date': '2026-03-28', 'org': 'EGA', 'type': '遇袭·紧急停产', 'tone': 'warn',
         'title': 'Al Taweelah 园区在 KEZAD 遭导弹与无人机袭击严重受损，全部设施进入紧急停产；2025 年该厂铸金属 160 万吨',
         'impact': '海湾当月最大单厂供给中断', 'url': U_EGA_ATK},
        {'date': '2026-03-29', 'org': 'Alba', 'type': '遇袭声明', 'tone': 'warn',
         'title': 'Alba 确认厂区 3-28 遭伊朗袭击（2 名员工轻伤），正在评估设施受损程度',
         'impact': '叠加原料与航运受限，为 Q2 大幅减产背景', 'url': U_ALBA_ATK},
        {'date': '2026-08-04', 'org': 'Alba', 'type': '季报·产量谷底', 'tone': 'warn',
         'title': 'Alba Q2 净成品产量 155,469 MT（−61%）：官方确认因原料可获得性约束主动下调生产水平',
         'impact': '减产幅度远超 L1–3 占比（19%），随后进入恢复期', 'url': U_ALBA_Q2},
        {'date': '2026-08-12', 'org': 'EGA', 'type': '复产进度 18%', 'tone': 'good',
         'title': 'Al Taweelah 已重启 227 台槽（约 18%，首台 5-26 启动）；H1 集团铸金属 100.6 万吨（−29%）',
         'impact': '复产启动；Jebel Ali 确认全期生产未中断', 'url': U_EGA_H1},
        {'date': '2026-11-09', 'org': 'Ma’aden', 'type': '季报·沙特稳产', 'tone': 'neutral',
         'title': 'Ma’aden Q3 原铝产量 250 kmt（同比 +2%、环比 +3%），全年 95—102 万吨指引维持并趋上半区',
         'impact': '沙特供给稳定对冲部分海湾减产', 'url': U_MADEN_Q3},
        {'date': '2026-11-10', 'org': 'Alba', 'type': '季报·逐步恢复', 'tone': 'good',
         'title': 'Alba 9M 净成品产量 70.94 万吨（−41%）；Q3 生产稳定性改善，产能逐步恢复、L4 向满产推进',
         'impact': '恢复信号明确，但累计产量缺口仍大', 'url': U_ALBA_Q3},
        {'date': '2026-11-12', 'org': 'EGA', 'type': '复产进度 61% / E40 披露', 'tone': 'good',
         'title': 'Al Taweelah 槽数重启达 766 台（61%），9M 集团铸金属 137.6 万吨（−35%）；披露 E40 试点最多可增 6.7 万吨/年',
         'impact': '复产推进＋远期技改潜力（未兑现）', 'url': U_EGA_9M},
        {'date': '2026-11-25', 'org': 'Norsk Hydro', 'type': '产能爬坡', 'tone': 'good',
         'title': 'Hydro 投资者日披露 Qatalum 已爬坡至约 70% 产能（3 月时约 60%）',
         'impact': '卡塔尔减产幅度收窄', 'url': U_QAT_INV},
        {'date': '2026-12-01', 'org': 'EGA', 'type': '复产进度 75%', 'tone': 'good',
         'title': 'Al Taweelah 槽数重启达约 75%（987/1,262 台，Potline 1 全部 404 台完成）；指引 2027Q1 完成全部槽重启',
         'impact': '复产超七成槽数，但 GCC 11 月总产量仍低于 1 月 26%', 'url': U_EGA_DEC},
    ],
    'caliber': [],
    'routeTitle': '一手来源路线与在线自核方法（核对日 2026-12-25）',
    'route': [
        '官方统计主序列：IAI 原铝产量页（Includes 表确认 GCC 五国口径）+ 官方 CSV 全量导出（本地仅存轻量 CSV 序列计算值）；外部国家产能对照用 USGS MCS 2026 铝分册 PDF 第 2 页原表（只画单独列出的巴林、阿联酋）。',
        '公司一手披露：阿联酋看 EGA 官网运营页与 media.ega.ae 业绩/复产新闻稿（含 9M、H1、3-28、12-01 原文）；巴林看 albasmelter.com 官网新闻与官方 PDF（Q3 业绩 PDF 亦可在 LSE RNS 或巴林交易所交叉核）；卡塔尔看合资股东方 Hydro 季报与新闻稿；沙特看 maaden.com 官网业务页与业绩新闻稿；阿曼看 sohar-aluminium.com 官网 About Us / Facilities。',
        '直连自核提示：沙特交易所 saudiexchange.sa 的 PDF 本机直连返回 Access Denied，但 Ma’aden 官网 maaden.com 新闻页可直接打开，且页面内 Full Report 附件托管在 Ma’aden 官方 OCI 对象存储（PDF/DOCX 均可正常下载）；Alba 个别 PDF 偶发 CDN 慢连接，官网 HTML 文章页与同内容 PDF 可互换核对。所有来源均为 tier=primary，本地只保留链接与关键摘录（见 data/raw/gcc/source_register.json）。',
    ],
    'sourceGroups': [
        {'group': '官方统计：IAI 与 USGS', 'items': [
            {'label': 'IAI 原铝产量统计页（含 GCC 五国范围说明与导出）', 'url': U_IAI},
            {'label': 'USGS MCS 2026 铝分册 PDF（p.2 产能产量表）', 'url': U_USGS},
        ]},
        {'group': '阿联酋 · EGA 官网运营页与新闻稿', 'items': [
            {'label': 'Jebel Ali 运营页（~100 万吨/年铭牌）', 'url': U_JA},
            {'label': 'Al Taweelah 运营页（~150 万吨/年铭牌、1,262 台槽）', 'url': U_AT},
            {'label': '2026-03-28 Al Taweelah 遇袭公告（2025 铸金属 160 万吨）', 'url': U_EGA_ATK},
            {'label': '2026-08-12 H1 业绩与 18% 槽数重启', 'url': U_EGA_H1},
            {'label': '2026-11-12 9M 业绩、61% 重启与 E40 技改披露', 'url': U_EGA_9M},
            {'label': '2026-12-01 槽数重启 75%、指引 2027Q1 全部完成', 'url': U_EGA_DEC},
        ]},
        {'group': '巴林 · Alba 官网公告与季报', 'items': [
            {'label': 'Alba 官网首页（2025 产量 1,623,139 MT）', 'url': U_ALBA_HOME},
            {'label': '2026-03-15 L1–3 受控停产（19%、总产能 162.3 万吨）', 'url': U_ALBA_L123},
            {'label': '2026-03-29 确认 3-28 遇袭声明', 'url': U_ALBA_ATK},
            {'label': '2026-08-04 Q2/H1 业绩（Q2 净成品 15.55 万吨，−61%）', 'url': U_ALBA_Q2},
            {'label': '2026-11-10 Q3 业绩新闻稿官方 PDF（9M 70.94 万吨）', 'url': U_ALBA_Q3},
            {'label': 'Alba Q3/9M 2026 IR 演示 PDF', 'url': U_ALBA_IR},
            {'label': 'FY2025 业绩公告（NRL 替换线可研进展）', 'url': U_ALBA_FY25},
            {'label': 'Alba 监管披露目录（含 12-22 Dunkerque 欧盟批准公告）', 'url': U_ALBA_REG},
        ]},
        {'group': '沙特 · 阿曼 · 卡塔尔（Ma’aden / Sohar / Hydro）', 'items': [
            {'label': 'Ma’aden 铝业务页（原铝 78 万吨/年）', 'url': U_MADEN_AL},
            {'label': 'Ma’aden Q2 2026 业绩公告 PDF（Q1/Q2 原铝产量与指引）', 'url': U_MADEN_Q2},
            {'label': 'Ma’aden Q3 2026 官网业绩新闻稿（附 Full Report 链接）', 'url': U_MADEN_Q3},
            {'label': 'Sohar Aluminium About Us（当前产能 >40 万吨/年）', 'url': U_SOHAR_ABOUT},
            {'label': 'Sohar Aluminium Facilities（>39.5 万吨、>395 kA）', 'url': U_SOHAR_FAC},
            {'label': 'Hydro 2026-03-03 Qatalum 潜在影响公告（铭牌 64.8 万吨）', 'url': U_QAT_MAR3},
            {'label': 'Hydro 2026-03-12 Qatalum 维持约 60% 产能公告', 'url': U_QAT_MAR12},
            {'label': 'Hydro Q3 2026 季报 PDF（Qatalum 50% 权益产量表 p.12）', 'url': U_QAT_Q3},
            {'label': 'Hydro 2026-11-25 投资者日（Qatalum 约 70%）', 'url': U_QAT_INV},
        ]},
    ],
}

# 在口径中引用 Al Taweelah Jebel Ali 对照时也把 Jebel Ali 运营页 URL 列入信源登记（sourceGroups 已含）

# ---------------- 4. 信源登记（本地仅存小 JSON 与摘录，不存大原件） ----------------
SOURCES = [
    {'url': U_IAI, 'org': '国际铝业协会（IAI）', 'title': 'Primary aluminium production（统计口径 Includes 表与全量 CSV 导出）', 'pub_date': None,
     'access_way': 'IAI 官网统计页说明 + 官方 API 导出的全量 CSV（分号分隔，GCC 列单位 kt）', 'tier': 'primary',
     'key_facts': 'Includes 表：Gulf Cooperation Council = Bahrain (1/2010-Present), Oman (1/2010-Present), Qatar (1/2010-Present), Saudi Arabia, United Arab Emirates (1/2010-Present)，科威特不在列；定义原铝为电解槽出铝液态金属、不含合金添加剂与回收铝。CSV GCC 列 2024 合计 6,346 kt、2025 合计 6,159 kt、2025 1—11 月 5,638 kt、2026 1—11 月 3,932 kt；2026-11 为 368 kt、2026-04 低点 274 kt、2026-01 为 499 kt。',
     'caliber_risk': 'GCC 政治六国与 IAI 产量列五国覆盖不同；整数 kt 舍入带来 ≤0.1 万吨误差；IAI 数值可修订。'},
    {'url': U_USGS, 'org': 'USGS National Minerals Information Center', 'title': 'Mineral Commodity Summaries 2026: Aluminum (mcs2026-aluminum.pdf)', 'pub_date': '2026-02-06',
     'access_way': 'USGS 官网公开 PDF（CC0 公共领域），pypdf 内存解析第 2 页表格', 'tier': 'primary',
     'key_facts': 'p.2 World Smelter Production and Capacity：Bahrain 2024/2025e 产量 1,620/1,600 kt、2024/2025e 年末产能 1,620/1,620 kt；United Arab Emirates 产量 2,690/2,700 kt、年末产能 2,790/2,790 kt。Oman、Qatar、Saudi Arabia、Kuwait 均未单独列行，包含在 Other countries（产量 6,680/7,000 kt，年末产能 10,500/11,000 kt）中。表注 eEstimated。',
     'caliber_risk': '2025e 为初版估计值、三位有效数字舍入；只列部分国家，Other countries 不可拆分；公司年报更新后 USGS 后续版本会修订。'},
    {'url': U_JA, 'org': 'Emirates Global Aluminium (EGA)', 'title': 'Operations: Jebel Ali（官网运营页）', 'pub_date': None,
     'access_way': '官网 HTML 核读', 'tier': 'primary',
     'key_facts': '官网指标卡：~1m tonnes per year nameplate capacity；1,577 reduction cells；2,974 MW power generation capacity。',
     'caliber_risk': '~1m 为约数（非精确到吨的名牌表），约 100 万吨/年。'},
    {'url': U_AT, 'org': 'EGA', 'title': 'Operations: Al Taweelah（官网运营页）', 'pub_date': None,
     'access_way': '官网 HTML 核读（页面顶部指标卡含 nameplate 字段）', 'tier': 'primary',
     'key_facts': '官网指标卡：~1.5m tonnes per year nameplate capacity；1,262 reduction cells；3 条 potline。',
     'caliber_risk': '~1.5m 为约数；与 Jebel Ali 相加得约 250 万吨/年，与 USGS 阿联酋 279 万吨/年口径存在差异。'},
    {'url': U_EGA_ATK, 'org': 'EGA', 'title': 'EGA Al Taweelah site at KEZAD sustains significant damage', 'pub_date': '2026-03-28',
     'access_way': 'media.ega.ae 官方新闻稿网页核读', 'tier': 'primary',
     'key_facts': 'Al Taweelah site sustained significant damage during the Iranian missile and drone attacks at Khalifa Economic Zone Abu Dhabi；员工有人受伤但无生命危险；EGA’s Al Taweelah smelter produced 1.6 million tonnes of cast metal in 2025。',
     'caliber_risk': '1.6 million tonnes 是 2025 年铸金属（cast metal）产量而非 2026 在产产能；公告本身未给精确 kt 数字（1.6 百万吨为百万位舍入表述）。'},
    {'url': U_EGA_H1, 'org': 'EGA', 'title': 'EGA delivers resilient H1 2026 performance...', 'pub_date': '2026-08-12',
     'access_way': 'media.ega.ae 官方新闻稿网页核读', 'tier': 'primary',
     'key_facts': 'H1 2026 Cast metal production 1,006 kt（H1 2025 1,420 kt，−29%），官方脚注 *** Cast metal production is all finished products from EGA’s primary and recycling plants worldwide；Jebel Ali maintained uninterrupted production throughout the period；227 reduction cells, 18 per cent of the total restarted as of Monday；首台重启槽 5-26 启动，共 1,262 台槽；热金属产量预计 Q1 2027 达事故前水平。',
     'caliber_risk': '集团铸金属含海外与再生铝厂，非纯海湾原铝；18% 是电解槽台数比例。'},
    {'url': U_EGA_9M, 'org': 'EGA', 'title': 'EGA lifts margin to 30 per cent with Al Taweelah restoration on track and global growth gathering pace', 'pub_date': '2026-11-12',
     'access_way': 'media.ega.ae 官方新闻稿网页核读', 'tier': 'primary',
     'key_facts': 'To date 766, or 61 per cent, of the reduction cells have been restarted（共 1,262 台），预计 Q1 2027 完成全部重启；9M 2026 集团 cast metal production 1,376 kt（9M 2025 为 2,126 kt，−35%）；Jebel Ali and EGA’s international recycling plants remained uninterrupted；E40 pilot on 13 reduction cells：if successful rollout across 808 DX cells enabling 52 additional cells and up to 67 thousand tonnes per year (+6.7 万吨/年) of hot metal production，约为 EGA primary production capacity 的 2.5%。',
     'caliber_risk': 'E40 的 67 ktpa 为条件性「up to」上限，当前仅 13 台槽试点；集团铸金属口径含海外与再生。'},
    {'url': U_EGA_DEC, 'org': 'EGA', 'title': 'EGA’s Al Taweelah smelter restoration reaches 75 per cent with potline 1 first to be fully restarted', 'pub_date': '2026-12-01',
     'access_way': 'media.ega.ae 官方新闻稿网页核读', 'tier': 'primary',
     'key_facts': 'restoration has reached 75 per cent completion；Some 987 reduction cells have now been restarted, including all 404 reduction cells in potline 1（共 1,262 台）；EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027；All EGA’s facilities at Al Taweelah entered emergency shutdown on 28 March；首台修复槽于 5 月 26 日重启；Hot metal production is increasing in line with the reduction cell restart progress。',
     'caliber_risk': '75% 为槽台数比例非产量恢复比例；2027Q1 为公司指引/展望。'},
    {'url': U_ALBA_HOME, 'org': 'Aluminium Bahrain (Alba)', 'title': 'Alba 官网首页（Alba Highlights）', 'pub_date': None,
     'access_way': '官网 HTML 核读', 'tier': 'primary',
     'key_facts': 'plus-1.623 million mtpa (2025)；record-breaking production of 1,623,139 metric tonnes (MT) in 2025，较 2024 年 1,622,261 MT 增加 878 MT。',
     'caliber_risk': '官网用超 162.3 万 mtpa 表述生产规模，属 2025 创纪录产量口径。'},
    {'url': U_ALBA_L123, 'org': 'Alba', 'title': 'Alba Initiates a Controlled and Safe Shutdown of Reduction Lines 1, 2 and 3', 'pub_date': '2026-03-15',
     'access_way': '官网 HTML 文章页核读（另有官方 PDF 同步披露）', 'tier': 'primary',
     'key_facts': 'Reduction Lines 1, 2 and 3, which together represent 19% of Alba’s total production capacity of 1,623,000 metric tonnes per annum；原因：preserve business continuity amid supply and transit disruptions affecting the Strait of Hormuz；优先保 L4, L5 and L6；待 overall conditions improve 后决策安全重启。',
     'caliber_risk': '19% 为官方比例、总产能 1,623,000 tpa 为公司生产产能口径；折算 L1–3 = 30.837 万吨/年是 162.3×19% 的派生计算值。'},
    {'url': U_ALBA_ATK, 'org': 'Alba', 'title': 'Alba facility was subject to an Iranian attack on Saturday 28 March 2026', 'pub_date': '2026-03-29',
     'access_way': '官网 HTML 文章页核读', 'tier': 'primary',
     'key_facts': 'Alba confirms that its facility was subject to an Iranian attack on Saturday 28 March 2026；2 of Alba’s employees sustained minor injuries；Alba is assessing the extent of the damage to its facilities。',
     'caliber_risk': '声明未披露具体受损产线与吨数，后续影响须结合 Q2/Q3 季报原文。'},
    {'url': U_ALBA_Q1, 'org': 'Alba', 'title': 'Alba Reports its Financial Results for the First Quarter of 2026', 'pub_date': '2026-05-12',
     'access_way': '官网 HTML 文章页核读', 'tier': 'primary',
     'key_facts': 'Q1 Net Finished Production totalled 339,734 MT (−14% YoY)；Sales volume 312,563 MT (−17% YoY)；Natural gas price is US$ 4.5/MMBTU, effective from 1 January 2026 until 31 December 2026。',
     'caliber_risk': '净成品产量不同于 IAI 原铝出铝量；气价是公司 2026 合同适用价，非海湾统一电价。'},
    {'url': U_ALBA_Q2, 'org': 'Alba', 'title': 'Alba Discloses its Financial Results for the Second Quarter and H1 of 2026', 'pub_date': '2026-08-04',
     'access_way': '官网 HTML 文章页核读', 'tier': 'primary',
     'key_facts': 'Q2 Net Finished Production stood at 155,469 MT (-61% YoY) primarily due to the controlled shutdown of L1-2-3；Sales volume 280,799 MT (-32% YoY)；Update on Q2 Operational Status：proactively adjusted production levels... address raw material availability constraints；LME 均价 Q2 US$3,576/t (+46% YoY)。',
     'caliber_risk': 'Q2 降幅 61% 远大于 L1–3 产能占比 19%，说明其余产线亦经历原料约束下的负荷调整。'},
    {'url': U_ALBA_Q3, 'org': 'Alba', 'title': 'Alba Reports its Financial Results for the Third Quarter of 2026（官网 PDF 新闻稿）', 'pub_date': '2026-11-10',
     'access_way': '官网 PDF 内存解析（pypdf，全文 10 页）', 'tier': 'primary',
     'key_facts': '9 Months of 2026 Operational Metrics：Net Finished Production stood at 709,395 MT, down 41% YoY；Sales Volume stood at 800,792 MT, down 33% YoY。Update on Q3 Operational Status：Q3 2026 reflected improving operational stability as Alba progressively restored production capacity following controlled adjustments to address raw-material constraints. Disciplined alumina and supply-chain management protected smelter stability and asset integrity, while Line 4 progressed towards full ramp-up。Alba 2026 Priorities 含 Prioritise the full ramp-up of Reduction Line 4。',
     'caliber_risk': '未披露 L1–3 已恢复的精确吨数或百分比，也未给全面恢复时点；709,395 MT 为前三季度累计而非 Q3 单季。'},
    {'url': U_ALBA_IR, 'org': 'Alba', 'title': 'Alba Q3 & 9 Months 2026 IR Presentation', 'pub_date': '2026-11-10',
     'access_way': '官网 PDF 内存解析（pypdf，38 页）', 'tier': 'primary',
     'key_facts': 'p.4：Production recovery progressed during Q3 with L4 approaching full ramp-up；progressive restoration of production capacity；p.14：Net Finished Production 709,395 MT (-41% YoY)，Natural Gas Price US$4.5/MMBTU (2026 全年)。',
     'caliber_risk': 'IR 演示稿与季报新闻稿一致；用于交叉印证 L4 爬坡与产量口径。'},
    {'url': U_ALBA_FY25, 'org': 'Alba', 'title': 'Alba Discloses its Financial Results for the Fourth Quarter and 12 Months of 2025', 'pub_date': '2026-02-17',
     'access_way': '官网 HTML 文章页核读', 'tier': 'primary',
     'key_facts': '2025 Net Finished Production 1,623,139 MT (+0.05% YoY)，Sales volume 1,613,360 MT；Alba 2026 Priorities 含 Alba is progressing Class 3 Feasibility Study and Bankable Feasibility Study for the New Replacement Line (NRL)。',
     'caliber_risk': 'NRL 为替换产线项目（Replacement），处可研阶段，公告未给设计产能吨数与投资决策时点。'},
    {'url': U_ALBA_REG, 'org': 'Alba', 'title': 'Regulatory Filings（Alba 官方监管披露目录）', 'pub_date': None,
     'access_way': '官网 HTML 目录核读', 'tier': 'primary',
     'key_facts': '目录含 2026-12-22 Alba announces EU Regulatory Clearance for Aluminium Dunkerque Acquisition，以及 2026-03-15、2026-11-10 等公告官方 PDF 链接。',
     'caliber_risk': '用于定位官方 PDF 与证明并购事件日期；并购法国工厂不增加海湾物理产能。'},
    {'url': U_MADEN_AL, 'org': 'Ma’aden（沙特矿业公司）', 'title': 'Aluminium Business（官网业务页）', 'pub_date': None,
     'access_way': '官网 HTML 核读', 'tier': 'primary',
     'key_facts': 'Maaden Aluminum Company (MAC)：the smelter produces 780,000 tonnes of primary aluminium annually（78 万吨/年原铝）；overview 另写 produce over 1 million tons per annum of premium-grade aluminum；MRC 轧制 46 万吨/年、MBAC 氧化铝 180 万吨/年。',
     'caliber_risk': '区分原铝冶炼 78 万吨/年与铝产品总述 >100 万吨/年、以及氧化铝/轧制产能，本库只取原铝冶炼 78。'},
    {'url': U_MADEN_Q2, 'org': 'Ma’aden', 'title': 'Ma’aden Releases Second Quarter 2026 Results (q2-2026_press-release_eng-v2-(usd).pdf)', 'pub_date': '2026-08-09',
     'access_way': 'Ma’aden 官网官方 OCI 对象存储 PDF（pypdf 内存解析）', 'tier': 'primary',
     'key_facts': 'ALUMINUM 表：Production volume Aluminum Q2-FY26 242 kmt（Q2-FY25 247 kmt，−2%；Q1-FY26 248 kmt，−2%）；Alumina 433 kmt；公司维持原铝全年产量指引 950–1,020 kmt，并指上半年趋区间上半部。',
     'caliber_risk': '产量单位为 kmt（千吨），全年指引是年产量而非产能；沙特交易所直连 PDF 403，官网 OCI 托管同源文件可下。'},
    {'url': U_MADEN_Q3, 'org': 'Ma’aden', 'title': 'MAADEN RELEASES THIRD QUARTER 2026 RESULTS（官网新闻稿）', 'pub_date': '2026-11-09',
     'access_way': '官网 HTML 新闻页核读 + 页面内 Full Report 官方 DOCX 内存解析（python-docx）', 'tier': 'primary',
     'key_facts': 'Full Report DOCX 内 ALUMINUM 表：Aluminum Production volume Q3-FY26 250 kmt（Q3-FY25 246 kmt，+2%；Q2-FY26 242 kmt，环比 +3%）；Alumina 482 kmt（同比 −1%）。Outlook：There is no change to production guidance for the Aluminum business，full-year production trending towards the upper half of aluminum production of 950–1,020 kmt and alumina production of 1,800–1,900 kmt。附注 Numbers presented may not add up precisely to the totals provided due to rounding。',
     'caliber_risk': '9M 累计 740 kmt 是本库按 Q1 248 + Q2 242 + Q3 250 加总（非公司直接印出）；全年指引为产量非产能。direct_file_url=' + U_MADEN_Q3_DOCX},
    {'url': U_SOHAR_ABOUT, 'org': 'Sohar Aluminium', 'title': 'About Us（官网当前页面）', 'pub_date': None,
     'access_way': '官网 HTML 核读', 'tier': 'primary',
     'key_facts': 'The smelter has an annual production capacity of more than 400,000 tonnes of high-quality Aluminium；股东 OQ SAOC、TAQA、Rio Tinto；Achievements 表：2024 年 Crossing 400,000 Tonnes for the finished products。',
     'caliber_risk': '当前官网产能表述为下限（>40 万吨/年），非精确值；里程碑产量同样只给突破下限。'},
    {'url': U_SOHAR_FAC, 'org': 'Sohar Aluminium', 'title': 'Facilities（官网设施页）', 'pub_date': None,
     'access_way': '官网 HTML 核读', 'tier': 'primary',
     'key_facts': 'operating current of above 395kA；produces more than 395,000 metric tonnes of high-purity aluminium per annum；单条 1.2 km potline，设计铸造能力 27mt/h 锭与 25mt/h 铝锭块。',
     'caliber_risk': '设计产能基数 39.5 万吨/年与当前 >40 万吨/年表述并存，本页产能柱取可精确加总的 39.5 并注明 >40。'},
    {'url': U_QAT_MAR3, 'org': 'Norsk Hydro', 'title': 'Potential impact on Qatalum aluminium production', 'pub_date': '2026-03-03',
     'access_way': 'Hydro 官网新闻稿核读', 'tier': 'primary',
     'key_facts': 'On March 2... QatarEnergy stopped production of LNG and associated products；On March 3... stopping the production of some downstream products... aluminium and other products；Qatalum 为 Hydro 与 QAMCO 各 50% 合资，nameplate capacity of primary aluminium of 648,000 metric tonnes and casthouse capacity of 687,000 metric tonnes，自备燃气电厂。',
     'caliber_risk': '原铝铭牌 64.8 万吨/年与铸造产能 68.7 万吨/年不可混用；产能是 100% 厂口径非 50% 权益。'},
    {'url': U_QAT_MAR12, 'org': 'Norsk Hydro', 'title': 'Qatalum maintaining scaled-down aluminium production', 'pub_date': '2026-03-12',
     'access_way': 'Hydro 官网新闻稿核读', 'tier': 'primary',
     'key_facts': 'QatarEnergy has now confirmed that gas supply will continue until further notice at a level enabling Qatalum to maintain aluminium production at around 60 percent capacity；The curtailment has been carried out in a safe and controlled manner；It is not known when the restart will commence；原铝 nameplate capacity 648,000 metric tonnes。',
     'caliber_risk': 'around 60 percent 为约数负荷比例；按 64.8×40% 折算减产 25.92 万吨/年属派生近似量级。'},
    {'url': U_QAT_Q3, 'org': 'Norsk Hydro', 'title': 'Third quarter report 2026（Hydro Q3 季报 PDF，报告期截至 2026-09-30）', 'pub_date': None,
     'access_way': 'Hydro 官网 PDF 内存解析（p.12 表与 p.28 Note 4）', 'tier': 'primary',
     'key_facts': 'p.12 Qatalum financial and operational information (50 percent)：Primary aluminium production (kmt) Q3 2026 为 44（Q3 2025 为 82，−46%）、Q2 2026 为 45、First 9 months 2026 为 163（2025 同期 242）、Year 2025 为 324。脚注 1 明确含 Hydro 的 proportionate share（50% 权益份额）。p.28 Note 4 描述一季度末状况：operates at around 60 percent of its capacity。',
     'caliber_risk': '所有产量数值均为 Hydro 50% 权益口径，不可直接当 Qatalum 全厂产量；若换算 100% 厂口径须明确 ×2 且标注派生。'},
    {'url': U_QAT_INV, 'org': 'Norsk Hydro', 'title': 'Hydro Investor Day 2026（投资者日官方新闻稿）', 'pub_date': '2026-11-25',
     'access_way': 'Hydro 官网新闻稿核读', 'tier': 'primary',
     'key_facts': 'The Slovalco restart and the Qatalum ramp up to around 70 percent of capacity, are supporting higher aluminium production throughout the global portfolio。',
     'caliber_risk': 'around 70 percent 为约数；未给出满产恢复日期。'},
]

# 检查 regions.js 与 gcc 中出现的所有 url 均已登记
reg_urls = {s['url'] for s in SOURCES}
def collect_urls(obj, out):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'url' and isinstance(v, str):
                out.add(v)
            else:
                collect_urls(v, out)
    elif isinstance(obj, list):
        for x in obj:
            collect_urls(x, out)

used_urls = set()
collect_urls(gcc, used_urls)
missing = sorted(used_urls - reg_urls)
if missing:
    raise SystemExit('以下 GCC 引用 URL 未在 SOURCES 登记：\n' + '\n'.join(missing))
print(f'GCC 引用唯一 URL {len(used_urls)} 个，全部已在 SOURCES 登记（tier=primary）；登记总数 {len(SOURCES)}。')

# ---------------- 5. 写入 regions.js（只改 gcc，保留其余地区数据对象不变） ----------------
node_bin = shutil.which('node.cmd') or shutil.which('node')
js_read = """
global.window = {};
const fs = require('fs');
eval(fs.readFileSync(process.argv[2], 'utf8'));
fs.writeFileSync(process.argv[3], JSON.stringify(window.OS_REGIONS), 'utf8');
"""
tmp_js = os.path.join(GCC_RAW, '_read_regions_tmp.js')
tmp_json = os.path.join(GCC_RAW, '_read_regions_tmp.json')
with open(tmp_js, 'w', encoding='utf-8') as f:
    f.write(js_read)
try:
    subprocess.run(['cmd.exe', '/c', node_bin, tmp_js, REGIONS_JS, tmp_json], check=True, capture_output=True)
    with open(tmp_json, encoding='utf-8') as f:
        all_regions = json.load(f)
finally:
    for p in (tmp_js, tmp_json):
        if os.path.exists(p):
            os.remove(p)

before_other = {k: v for k, v in all_regions.items() if k != 'gcc'}
all_regions['gcc'] = gcc
raw_text = open(REGIONS_JS, encoding='utf-8').read()
marker = 'window.OS_REGIONS = {'
head = raw_text[:raw_text.index(marker)]
new_text = head + 'window.OS_REGIONS = ' + json.dumps(all_regions, ensure_ascii=False, indent=2) + ';\n'
with open(REGIONS_JS, 'w', encoding='utf-8') as f:
    f.write(new_text)
for k, v in before_other.items():
    assert all_regions[k] == v
print('regions.js 已更新 gcc；其余', len(before_other), '个地区数据对象保持不变。')

# ---------------- 6. 输出 source_register.json 与关键摘录 markdown ----------------
payload = {
    'region': 'gcc',
    'generated_on': '2026-12-25',
    'storage_policy': '链接追溯模式：本地不保留大体积 PDF/DOCX/HTML 原件，只保留官方原文链接、来源元数据与关键数值摘录，点击 source.url 在线核对。',
    'sources': SOURCES,
}
with open(os.path.join(GCC_RAW, 'source_register.json'), 'w', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

lines = [
    '# GCC 海湾子页一手信源关键摘录（供离线快速核对）',
    '',
    '- 核对日期：2026-12-25',
    '- 说明：按 Q 的要求，本地不保存大体积原始 PDF/DOCX/HTML 副本，只保存可点击的官方原文链接与核对时亲眼读到的关键原文/数值。全部 tier=primary；引用网址与 `regions.js` 逐行 `url`、`al.db` 的 `source.url` 一致。',
    '',
]
for i, s in enumerate(SOURCES, 1):
    lines.append(f"## {i}. {s['title']}")
    lines.append(f"- 机构：{s['org']}")
    lines.append(f"- 发布日期：{s['pub_date'] or '官网持续更新页（未标单篇发布日）'}")
    lines.append(f"- 原文链接：{s['url']}")
    lines.append(f"- 获取方式：{s['access_way']}")
    lines.append(f"- 核对到的关键内容：{s['key_facts']}")
    lines.append(f"- 口径风险：{s['caliber_risk']}")
    lines.append('')
with open(os.path.join(GCC_RAW, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

# 清理主会话临时导出文件（若存在）
for fn in ('_gcc_tmp.json', '_eu_tmp.json', '_os_tmp.json'):
    p = os.path.join(ROOT, 'data', 'raw', fn)
    if os.path.exists(p):
        os.remove(p)
        print('removed temp', p)
print('已写出 data/raw/gcc/source_register.json 与 verified_web_excerpts.md')
