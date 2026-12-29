# -*- coding: utf-8 -*-
"""大洋洲（oceania）子页复核修订（在 Hy 初稿基础上独立一手核验，2026-12-28）。
产能改为澳大利亚 172.7（含 Boyne 58.4 与 Bell Bay 19.5 的 20-F 精确值）与新西兰 36.0（33.0+3.0）两根国家柱；
清除 USGS 150 重复落库与集团全球 338 污染；Portland 权益运行率更新至 2026Q3（93.9%）；
修复 Bell Bay 失效 404 链接为已核 200 的正确 URL；修正规划图空图例色块与欧洲模板残留。
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from _region_review_common import (apply_html_static, collect_urls, finalize_review,
                                   load_iai_series, make_source)

monthly, sums, vals = load_iai_series('Oceania')
assert sums['2024'] == 1863.0 and sums['2025'] == 1878.0
assert sums['25_11'] == 1716.0 and sums['26_11'] == 1758.0
assert sums['2026_11'] == 160.0 and sums['2025_11'] == 156.0
yoy_25 = round((sums['2025'] / sums['2024'] - 1) * 100, 2)
yoy_cum = round((sums['26_11'] / sums['25_11'] - 1) * 100, 2)
yoy_m11 = round((sums['2026_11'] / sums['2025_11'] - 1) * 100, 2)
assert (yoy_25, yoy_cum, yoy_m11) == (0.81, 2.45, 2.56)
print('IAI Oceania 重算通过：2025=187.8 (+0.81%), 26_1-11=175.8 (+2.45%), 26-11=16.0 (+2.56%)')

U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_MCS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_MYB_AU = 'https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf'
U_MYB_NZ = 'https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf'
U_AA_10K = 'https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm'
U_AA_10Q = 'https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm'
U_RT_20F = 'https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm'
U_RT_Q3 = 'https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm'
U_RT_LINE4 = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand'
U_RT_TOMAGO = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium'
U_RT_BOYNE = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone'
U_RT_BELLBAY = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031'
U_RT_BOYNE_PAGE = 'https://www.riotinto.com/en/operations/anz/gladstone/boyne-smelters-ltd'
U_RT_NZAS = 'https://www.riotinto.com/en/operations/anz/nzas'

oc = {
    'name': '大洋洲',
    'iaiCol': 'Oceania',
    'metricId': 'os.supply.output.oceania',
    'lead': '按 IAI「Oceania」列覆盖的澳大利亚、新西兰两国整合原铝产能与产量。产能图只画两根国家整合柱：澳大利亚四大冶炼厂 100% 厂级铭牌加总 172.7 万吨/年（Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5，采用力拓 20-F 与美铝 10-K 精确法定值，USGS 2025e 年末产能对照 173.0）；新西兰 Tiwai Point 恢复后全厂约 36.0 万吨/年拆为当前在产约 33.0 + Line 4 闲置待重启约 3.0。全部数据取自 IAI、USGS、SEC 法定披露（20-F/6-K/10-K/10-Q）与公司官网公告，链接可点击追溯（复核修订日 2026-12-28）。',
    'capChartNote': '注：柱长为国家 100% 厂级产能口径（澳大利亚为四大厂 20-F / 10-K 铭牌加总；新西兰为力拓公告恢复后约 36.0 规模，其中 Line 4 对应约 3.0 万吨/年自 2020-04 闲置单列）。各段含义见图上色块图例，不要把不同口径数值相加。',
    'monthlyNote': '月份（2025 年各月 → 2026 年 1—11 月；来源：IAI 官方月度导出 CSV 的 Oceania 列，kt÷10 换算万吨）',
    'kpis': [
        {'label': 'IAI 大洋洲产量（2026 年 1—11 月）', 'value': '175.8', 'unit': '万吨',
         'sub': '同比 +2.45%（上年同期 171.6 万吨）；2025 全年 187.8 万吨（同比 +0.81%）；2026-11 单月 16.0 万吨（同比 +2.56%）', 'url': U_IAI},
        {'label': '澳大利亚四大厂铭牌加总（100%）', 'value': '172.7', 'unit': '万吨/年',
         'sub': 'Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5（力拓 20-F 与美铝 10-K）；USGS 2025e 年末产能对照 173.0', 'url': U_RT_20F},
        {'label': '新西兰 Tiwai Point 全厂规模', 'value': '≈36.0', 'unit': '万吨/年',
         'sub': '现有在产约 33.0 + Line 4 约 3.0（2020-04 起闲置）；Line 4 预计 2027-10 启动、2027-12 满产恢复至约 36.0', 'url': U_RT_LINE4},
        {'label': 'Portland Alcoa 权益未限产比例', 'value': '93.9', 'unit': '%',
         'sub': '2026-09-30 权益 Capacity 197 kt、Curtailed 12 kt（自算 (197−12)/197）；权益闲置已由 2025 年末 28 kt 持续压降', 'url': U_AA_10Q},
    ],
    'monthly': monthly,
    'usgsCompare': [
        {'country': '澳大利亚', 'cap': 173, 'out': 150,
         'note': 'USGS MCS 2026 同表：澳大利亚 2025e 产量 1,500 kt（150.0 万吨）、2025e 年末产能 1,730 kt（173.0 万吨/年）；2024 列产量 1,570 kt、年末产能 1,730 kt（USGS 2024 澳年鉴报告精确值为 1,575,895 t＝157.5895 万吨，MCS 的三位有效数字舍入为 1,570 kt）。新西兰未在 MCS 单列，进入全球余项 Other countries；与 IAI Oceania 2025 的 187.8 万吨（含澳新）口径不同。',
         'pkey': '2025e', 'url': U_MCS},
    ],
    'planBars': [
        {'label': 'Tiwai Line 4 重启', 'v': 3, 'kind': 'ongoing', 'tag': '2027-12满产',
         'note': '力拓 2026-11-17 公告：与 Contact Energy 签 3.5 年 50 MW 过渡电力协议（冬季月份降至 25 MW），重启自 2020-04 闲置的 Line 4；满产后预计增加约 30,000 tpy（3.0 万吨/年）铝产量、恢复全厂至约 360,000 tpa。预计 2027-10 启动、2027-12 满产；双方继续谈判至少二十年的长期 PPA。',
         'url': U_RT_LINE4},
    ],
    'planLegend': [
        {'color': '#0284c7', 'label': '已签过渡电力协议 / 待重启投产'},
    ],
    'progressBars': [
        {'label': 'Boyne 产量/铭牌', 'short': 'Boyne Island 2025 产量÷铭牌（100% 厂级）', 'v': 86.3, 'period': '2025（自然年）',
         'tag': '本库自算', 'color': '#0d9488', 'legend': 'Boyne · 2025 产量÷铭牌（504/584 kt，本库自算）', 'origin': 'tool',
         'note': '本库按 Rio Tinto 2025 Form 20-F 同卷数据自算：2025 原铝产量表 Boyne Island Total（100% 厂级）504 kt ÷ 设施产能表 100% 铭牌 584,000 t/y（584 kt）= 86.3%（若用力拓 73.5% 权益产量 370 kt 则口径不同，本图统一用 100% 厂级）。力拓 Q3 报告亦指出 2026 年 Boyne 产量同比提高、运行稳定性改善。',
         'org': 'Rio Tinto 20-F（数据源自年报，比例为本库计算）', 'url': U_RT_20F},
        {'label': 'Portland 权益未限产', 'short': 'Portland Alcoa 权益未限产比例（2026Q3 末）', 'v': 93.9, 'period': '2026-09-30',
         'tag': '本库自算', 'color': '#0284c7', 'legend': 'Portland · Alcoa 权益未限产比例（2026Q3 末，本库自算）', 'origin': 'tool',
         'note': '本库按 Alcoa 2026 Q3 Form 10-Q 产能表自算：(197−12)÷197 = 93.9%（Alcoa 权益 Capacity 197 kmt、Curtailed 12 kmt）。权益闲置历史轨迹：2025-09-30 为 32 kt → 2025-12-31 为 28 kt（10-K）→ 2026-06-30 降至 13 kt → 2026-09-30 降至 12 kt；脚注 (2) 确认 2026Q2 完成 15 kmt 权益复产。是 Alcoa 权益口径而非全厂 358 kt 开工率，不折算全厂闲置吨数。',
         'org': 'Alcoa Corporation（SEC 10-Q，比例为本库计算）', 'url': U_AA_10Q},
        {'label': 'NZAS 产量/铭牌', 'short': 'NZAS Tiwai Point 2025 产量÷20-F 铭牌', 'v': 97.5, 'period': '2025（自然年）',
         'tag': '本库自算', 'color': '#d97706', 'legend': 'NZAS · 2025 产量÷20-F 铭牌（315/323 kt，本库自算）', 'origin': 'tool',
         'note': '本库按 Rio Tinto 20-F 同卷自算：Tiwai Point 2025 Total（100% 厂级）产量 315 kt ÷ 20-F 设施表 Tiwai Point 铭牌 323 kt = 97.5%。注意分母 32.3 万吨为 20-F 设施表当前铭牌；若改用 2026-11 公告 Line 4 恢复后全厂约 36.0 万吨（360 kt）作分母，则比值为 315÷360 ≈ 87.5%（分母含闲置 Line 4）。2024 年产量为 29.0 万吨（受需求响应/负荷调整影响较低），2025 已回升。',
         'org': 'Rio Tinto 20-F（数据源自年报，比例为本库计算）', 'url': U_RT_20F},
    ],
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '大洋洲 IAI 报告列只含澳大利亚与新西兰。澳大利亚按四大原铝厂 100% 铭牌整合为一根国家柱（Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5 = 172.7 万吨/年，全部在运营）；新西兰 Tiwai Point 按力拓公告恢复后约 36.0 万吨/年规模拆为当前在产约 33.0 与 Line 4 闲置约 3.0（闲置段自 2020-04 持续至 2027 年末计划满产）。',
        'capChartTitle': '大洋洲分国原铝产能结构（万吨/年，100% 厂级口径）',
        'capChartSub': '澳大利亚 172.7（四大厂在产，USGS 2025e 对照 173.0）｜新西兰约 36.0（当前在产约 33.0 + Line 4 闲置约 3.0）；色段对应见图例',
        'sec2Lead': '左图为 IAI 官方 Oceania 列（澳大利亚＋新西兰）2025-01 至 2026-11 共 23 个月月度产量与同比；右图为 USGS MCS 2026 单列的澳大利亚 2025e 年末产能与 2025e 产量对照（新西兰未在 MCS 单列）。',
        'monthlyTitle': 'IAI 大洋洲原铝月度产量与同比（2025-01—2026-11）',
        'monthlySub': '柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；IAI Oceania 列含澳大利亚与新西兰',
        'usgsTitle': '外部官方锚点（USGS MCS 2026）：澳大利亚年末产能 vs 2025e 产量',
        'usgsSub': 'USGS MCS 2026（2026-02-06 发布）：澳大利亚 2025e 年末产能 173.0 万吨 vs 2025e 产量 150.0 万吨；e = Estimated 估计值，原因见下方口径框',
        'sec3Title': '产能规划与影响、运行比例与事件时间线',
        'sec3Lead': '左图只画已签过渡电力协议、待 2027 年重启投产的 Tiwai Point Line 4（+3.0 万吨/年）；右图并列三条比例（两条 2025 产量/20-F 铭牌比值与一条 Alcoa 期末权益未限产比例，定义不同不可平均）。下方影响表区分复产增量与长期电力延寿。',
        'planTitle': '待重启规划项目（万吨/年产能）',
        'planSub': '仅 Tiwai Point Line 4（+3.0 万吨/年，已签过渡电力协议但 2027 年才投产，不计入当前在产）；长期电力协议与技改背景见下方影响表',
        'powerTitle': '运行与未限产比例对照（口径不同）',
        'powerSub': 'Boyne 2025 产量/铭牌 86.3%（自算）｜Portland Alcoa 权益未限产 93.9%（2026Q3 末，自算）｜NZAS 2025 产量/20-F 铭牌 97.5%（自算）',
    },
    'boxTitles': {
        'capCaliber': '现有产能口径要点（国家整合、100% 厂级与权益隔离）',
        'outCaliber': '产量口径要点（自然年、100% 厂级与 USGS 口径并列防重复）',
        'usgsCaliber': '为什么用 USGS 数据？2025e 是什么？与 IAI 为何不相等？',
        'planCaliber': 'Line 4 重启条件与规划图/影响表口径要点',
        'powerCaliber': '运行比例定义差异与澳新电力合同/互换协议要点',
    },
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '当前在产 / 运营产能（100% 厂级）'},
        {'k': 'capIdle', 'color': '#d97706', 'label': '闲置待重启产能（Line 4 对应规模）'},
    ],
    'capAxisNote': '原铝产能（万吨/年，100% 厂级口径）：澳大利亚为 20-F / 10-K 铭牌加总；新西兰为力拓公告恢复后约 36.0 的拆分（33.0 在产 + 3.0 闲置对应）',
    'usgsAxisNote': 'USGS MCS 2026 同表（kt 换算万吨）：澳大利亚 2025e 年末产能 1,730 kt、2025e 产量 1,500 kt；新西兰未在 MCS 单列',
    'planAxisNote': '待重启规模（万吨/年）：已签过渡电力协议但预计 2027-12 才满产，不计入当前在产',
    'progressAxisNote': '单位：%（产量÷铭牌与期末权益未限产比例定义、时点不同，不可求均值）',
    'capPolicyNoteText': '加总说明：数字列只填纯数字（单位万吨/年），可直接复制到 Excel 求和。「复产 / 新增产能」「长期电力协议 / 延寿」「限电 / 闲置约束」性质互斥，底部只对每组非空数字给组内小计，无数值组显示「—」而不写 0，不提供跨组混合净合计。长期电力协议是保住既有产能（延寿）而非新增产能，Portland 权益内闲置与 Line 4 重启对应吨数要么属存量运行负荷、要么已在第一组计列，均不重复填入数值列。SQL 复核：SELECT period_type, COUNT(value) AS n_val, SUM(value) AS sum_wt FROM datapoint WHERE metric_id=\'os.supply.region.capImpact\' AND caliber LIKE \'[reg:oceania]%\' GROUP BY period_type;',
    'capByCountry': True,
    'routeTitle': '可追溯方式说明（链接追溯模式）',
    'route': [
        '本地不保留大体积原始 PDF / HTML 副本；每条数据均附官方或公司原始网页/SEC HTML 链接（核对表、影响表、事件卡、来源墙与数据库 source.url 一致），点击即可在线核对。',
        '本区全部链接均为 tier=primary：IAI 官方统计、USGS MCS 与 Minerals Yearbook、SEC EDGAR 法定披露（Rio Tinto 20-F/6-K、Alcoa 10-K/10-Q）与力拓官网新闻稿/资产页。本地台账 data/raw/oceania/source_register.json 与 verified_web_excerpts.md 和页面引用 URL 严格一一对应。',
        '复核修订说明：本次在 Hy 初稿基础上逐项重核原文，发现并修正了 USGS 150 万吨产量重复落库、集团全球 338 万吨混入区域产量表、澳大利亚缺 Boyne 且按厂拆 4 行（非国家整合）、Portland 比例仍用 2025 年末旧闲置数（28 kt）、Bell Bay 电力协议 URL 404 失效、规划图两个空图例色块与全页多处「欧洲」标题/导语/aria-label 真显示的问题。',
    ],
    'planOutNote': '免费公开一手渠道暂缺「大洋洲区域未来原铝产量预测」序列；力拓集团 2026 原铝指引 3.25—3.45 Mt 为集团全球权益口径而非大洋洲口径，不混入本表。唯一可量化的未来产量增量节点是 Tiwai Point Line 4（满产后年产量增加约 3.0 万吨，2027-12 满产），已在上方计划产能表列示，不在本表重复造行。',
    'capCaliber': [
        '国家与厂级口径总原则：IAI 官网 Includes 表确认 Oceania = Australia, New Zealand（仅澳、新两国）。澳新冶炼厂普遍有股东合资结构（如 Boyne 力拓 73.5%、Tomago 力拓 51.55%、Portland Alcoa 55%），本图统一用 **100% 厂级产能**加总到国家，不使用股东权益份额加总（力拓 20-F 和 Alcoa 10-K/10-Q 的权益表若直接相加会漏掉合资伙伴份额或混入海外权益，造成错误）。',
        '澳大利亚 172.7 万吨/年 = 四大冶炼厂精确铭牌（100% 厂级）加总，且 Boyne 第二大厂不再缺失：① Tomago **59.0**（Rio Tinto 20-F 设施表 590,000 t/y；力拓 Tomago 公告亦写 up to 590,000 t/y；股权 Rio Tinto 51.55%、Gove Aluminium Finance 36.05%、Norsk Hydro 12.4%，全厂只计一次）；② Boyne Island **58.4**（Rio Tinto 20-F 设施表 584,000 t/y——因此 Boyne 不再只是 USGS 的 584,000e 估计值，而是有力拓法定 20-F 精确铭牌背书！股权 Rio Tinto 73.5%、YKK 9.5%、UACJ 9.29%、Southern Cross 7.71%，合计 100%；力拓 Boyne 官网资产页概括写 more than 500,000 t/y，USGS 澳年鉴设施表亦为 584,000e t，相互印证）；③ Portland **35.8**（Alcoa 2025 10-K Nameplate Capacity 358 kt；USGS 澳年鉴亦列 358,000e t；Alcoa 合并权益 197 kt）；④ Bell Bay **19.5**（Rio Tinto 20-F 设施表 195,000 t/y；力拓 Bell Bay 电力公告正文写 produces about 190,000 tonnes of aluminium a year 为约数，USGS 年鉴设施表列 185,000e t 偏低，本页统一采用 20-F 法定设施表精确值 19.5）。四厂相加 = 59.0+58.4+35.8+19.5 = **172.7 万吨/年**，与 USGS MCS 2025e 年末产能 **173.0 万吨/年**仅差 **0.3 万吨/年（0.17%）**——高度吻合。Hy 初稿漏画 Boyne 柱、把澳大利亚拆成三行（Tomago/Portland/Bell Bay）重复国家标签，且 Bell Bay 用 ≈19.0，本次全部修正。',
        '澳大利亚柱的运行状态说明：四大厂目前全部在运营，故 172.7 全部计入在产运营段。需要注意 Portland 的权益内限产细节：Alcoa 2026 Q3 10-Q 显示截至 2026-09-30 Portland Alcoa 权益 Capacity 197 kt、Curtailed 12 kt（即 Alcoa 份额内尚有 1.2 万吨未投运，2026Q2 已完成 1.5 万吨权益复产）。由于 12 kt 是 **Alcoa 权益份额口径**，其他股东方是否按比例限产未披露，不能把 12 kt 直接当全厂 358 kt 的闲置吨数去切全厂柱色段，故全厂 35.8 保持在产段，Portland 权益未限产比例（93.9%）在右下比例图单独展示。',
        '新西兰约 36.0 万吨/年的拆分与多官方口径并列：① 主图锚点采用力拓 2026-11-17 Line 4 重启公告原文——「Once fully operational, the restart is expected to increase aluminium production by approximately 30,000 tonnes per year. This restores the smelter to its production capacity of approximately 360,000 tonnes per annum」（恢复后全厂生产产能约 36.0 万吨/年，Line 4 带来约 3.0 万吨/年产量增量），因此 `builtNum` 取 36.0，`capIdle` 取 Line 4 对应的 3.0，`capRun` 取现有在产对应值 36.0−3.0 = **33.0**（两段相加严格等于 36.0，无灰色残差图例）。② 并列官方交叉值：Rio Tinto 20-F 设施表 Tiwai Point 列 **323,000 t/y（32.3 万吨）**（与 33.0 的约数差 0.7 万吨，因公告用 approximately 约数口径），USGS 2024 新西兰矿产年鉴设施表列 NZAS Tiwai Point 产能 **350,000e t（35.0 万吨，e 估计）**。因三者均为官方来源但精度/定义不同，本页如实并列不强行抹平。③ 股权与状态：力拓 20-F 确认 NZAS 当前 Rio Tinto 权益 100%、Tiwai Point 100% 产量；Line 4 自 2020 年 4 月起闲置（公告原文 Line 4 has been idle since April 2020），目前属已签过渡电力协议、待 2027 年重启状态，不是已投运产能。',
    ],
    'outCaliber': [
        'IAI 官方月度序列（Oceania 列）：液态原铝（不含合金添加剂与再生铝），单位 kt÷10 为万吨。2025 全年 1,878 kt＝**187.8 万吨**（2024 全年 1,863 kt＝186.3 万吨，同比 **+0.81%**）；2026 年 1—11 月累计 1,758 kt＝**175.8 万吨**（上年同期 1,716 kt＝171.6 万吨，同比 **+2.45%**）；2026-11 单月 160 kt＝**16.0 万吨**（2025-11 为 156 kt＝15.6 万吨，同比 +2.56%）。覆盖澳、新两国报告企业合计。',
        '本表与库内防重复纪律（本次修正 Hy 两处污染）：① USGS 澳大利亚 2025e 产量 **150.0 万吨只在右图 `usgsCompare` 落库一次**（`pkey=2025e`），不再同时放进 `curOut`（Hy 初稿两边各放一次导致库内两条 150.0）；② **删除 Hy 放入 `curOut` 的「Rio Tinto 集团权益原铝产量（全球）338.0 万吨」**——该数（3,380 kt，20-F 核实）是力拓全球权益口径（含加拿大、冰岛、巴西等海外权益），混入大洋洲 `output` 指标属于严重口径污染；本页不再把它放进任何产量行。③ 公司产量按国家主体整合：力拓澳三厂（Tomago+Boyne+Bell Bay）2025 合计 **126.8 万吨**只列一行（单厂数写进 caliber 不另立子行，防止 SQL SUM 翻倍），Portland 2025 产量未在 Alcoa 10-K 单列故不自行估算补齐；NZAS 单列新西兰 2025 产量 **31.5 万吨**（力拓 20-F 同表 Total 100% 口径，力拓全球权益表因 NZAS 100% 持股而相等）。',
        '2025 年公司 100% 厂级产量与产能利用率细节（全部出自 Rio Tinto 20-F 同一年报表，100% Total 列）：Tomago 2025 产量 **57.4 万吨**（574 kt，2024 为 587 kt）÷ 铭牌 59.0 = 97.3% 负荷水平（供参考，未单独画比例条）；Boyne Island **50.4 万吨**（504 kt，2024 为 507 kt）÷ 铭牌 58.4 = 86.3%；Bell Bay **19.0 万吨**（190 kt，2024 为 187 kt）÷ 20-F 铭牌 19.5 = 97.4%（Bell Bay 官网资产页另显示 189 kt 整数，公告约 190,000 t/y，差异为四舍五入/约数）。澳三厂相加 57.4+50.4+19.0 = **126.8 万吨（1,268 kt）**，加上未单列的 Portland 才是澳大利亚全国产量——这也解释了为什么 USGS 澳大利亚 2025e 产量 150.0 万吨与 IAI 澳新合计 187.8 万吨之间存在缺口（USGS 150.0 + NZAS 31.5 = 181.5 万吨，仍比 IAI 187.8 少 6.3 万吨，源于 USGS 估计舍入与 IAI 报告覆盖口径差异，不强行闭合）。',
        '2024 年与 2025 年分国官方锚点对照（USGS 矿产年鉴补位）：USGS 2024 澳大利亚矿产年鉴（p.10）原铝产量 **1,575,895 t（157.5895 万吨，报告精确值，不带 e）**（2020—2023 为 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 t；MCS 表 2024 列 1,570 kt 为三位有效数字舍入）。USGS 2024 新西兰矿产年鉴（p.4）原铝产量 **290,000 t（29.0 万吨，报告值）**（2020—2023 为 333,000 / 333,000 / 336,000 / 334,000 t），与力拓 20-F 同表 Tiwai Point 2024 Total **290 kt** 完全一致！2024 新西兰产量明显低于往年，而 2025 年 NZAS 回升至 31.5 万吨（+2.5 万吨）——注意 2024（29.0）与 2025（31.5）年份不同，不可直接相减当长期缺口，恰好说明 2024 低基数在 2025 得到修复。',
    ],
    'usgsCaliber': [
        '为什么引用 USGS：USGS（美国地质调查局）National Minerals Information Center 的 MCS 与矿产年鉴是免费公开的政府官方矿产统计。IAI 免费序列只有澳新合并的 Oceania 月度产量，没有分国年末产能；USGS MCS 2026 单列了澳大利亚的年末产能与年度产量估计，因此作为澳大利亚的独立官方对照锚点放在右图。',
        '2025e 是什么、2025 已结束为何还标 e：MCS 2026 于 2026 年 2 月出版（Hy 台账写 2026-02-06 发布），表内 2025e 的 e = Estimated（估计值）——出版时点距 2025 年末仅一个月，各国最终产量与年末产能盘点尚未汇编完成，USGS 先给官方估计值并在后续修订。澳大利亚 2025e 产量 1,500 kt（150.0 万吨）与年末产能 1,730 kt（173.0 万吨/年）就是这一口径；USGS 估计数按不超过三位有效数字舍入（所以 2024 产量 1,575,895 t 在 MCS 表里显示为 1,570 kt）。',
        '为什么 USGS 150.0 万吨加 NZAS 31.5 万吨仍比 IAI 187.8 万吨少 6.3 万吨：① USGS 150.0 是 2025e 估计值（三位有效数字舍入，实际年鉴 2024 报告值已达 157.59 万吨，可见 USGS 对 2025 的估计偏保守或时点较早）；② IAI Oceania 含报告企业与 IAI 估计口径的澳新合计，且可能随成员补报修订；③ NZAS 31.5 是公司财年外自然年 100% 厂级口径。三者主体覆盖与估计方法不同，按纪律并列呈现、不强行对齐，也绝不拿 USGS Other countries（2025e 7,000 kt，全球余项）冒充新西兰或大洋洲数据。',
        '矿产年鉴的补位价值：USGS 2024 矿产年鉴澳大利亚卷与新西兰卷封面均为 **2026 年 8 月**出版（数据收录截止分别为 2026 年 1 月等，详见各表注）。年鉴给出 2024 年精确到吨的报告产量（澳 1,575,895 t、新 290,000 t）与设施表，弥补了 MCS 对新西兰不点名和新澳只有三位有效数字的局限；但年鉴设施表多数带 e（如澳四厂 358e/584e/185e/590e、新 350e），因此产能主柱优先采用公司 10-K/20-F 精确铭牌。',
    ],
    'planCaliber': [
        '规划图为什么只画一条蓝段且图例只有一项：大洋洲未来可量化的原铝供给增量中，唯一已签电力协议并给出官方投产时间表的现有冶炼厂项目是 **Tiwai Point Line 4 重启（+3.0 万吨/年）**——力拓 2026-11-17 公告确认 3.5 年 50 MW 过渡电力协议已签、预计 2027-10 启动、2027-12 满产，但它尚未投产，所以归入 `ongoing`（蓝段）。因此 `planLegend` 只列这一条蓝色图例项，消除 Hy 初稿只画一根蓝条却挂绿、蓝、橙三个图例造成的两个空图例色块。大洋洲区内目前没有已公告官方吨数的其他新建电解铝规划项目，不拿媒体传闻凑数。',
        'Line 4 重启的条件与电力细节（2026-11-17 公告原文核对）：与 Contact Energy 签订 **3.5 年、50 MW** 电力协议（bridging agreement 过渡协议），可动用 predominantly renewable energy；为保障新西兰冬季整体能源安全，协议结构规定**冬季月份（winter months）供应量降至 25 MW**；启动时点为 **2027 年 10 月（October 2027）**（此前需运行准备与调试），满产预计 **2027 年 12 月（December 2027）**；满产后增加约 30,000 tpy、使全厂恢复至约 360,000 tpa（约占力拓澳新冶炼产能 3%）。双方同时继续谈判可让 Line 4 运行「至少二十年」（the next two decades at least）的长期 PPA——长期 PPA 尚未签署，所以影响表只把已有协议支撑的 +3.0 计入「复产 / 新增产能」组小计（+3），长期 PPA 事项本身不额外加吨数。',
        '影响表为什么把长期电力协议记为「—」而不加吨数：Tomago、Boyne、Bell Bay 三份 2026 年政府—电力方—公司协议都是**既有冶炼厂延寿与电力成本保障**安排（分别保住现有 59.0、58.4、约 19.5 万吨产能避开 2028/2029/2026 年底合同到期断供风险），不改变铭牌吨数，因此归入「长期电力协议 / 延寿」组且 `capNum` 全空（组小计显示「—」而非 0），既不把已有 172.7 在产产能重复算成新增，也不虚报吨数。Portland 权益闲置从 28 kt 降至 12 kt 属存量运行负荷改善（且权益口径未换算全厂），放在「限电 / 闲置约束」组记「—」作文字跟踪。',
    ],
    'powerCaliber': [
        '右图三条比例定义不同：① Boyne **86.3%** 与 ③ NZAS **97.5%** 均为 2025 自然年「100% 厂级产量 ÷ 20-F 设施表 100% 铭牌」（分母分别为 584 kt、323 kt；NZAS 若换用恢复 Line 4 后约 360 kt 分母则为约 87.5%）；② Portland **93.9%** 是 **2026-09-30 期末 Alcoa 权益份额未限产比例**（(197−12)÷197，替代 Hy 使用的 2025 年末旧数 85.8%），权益口径且为期末时点。三条均标 origin=tool（本库按官方披露数字计算），不可求均值或当同一物理指标排名。',
        'Portland 电价机制（Alcoa 10-K 原文，区别现货与金融互换）：Portland 从维多利亚州国家电力市场（NEM）现货市场购电，通过 fixed-for-floating swap（固定换浮动互换）合同管理电价敞口。原与 AGL Hydro Partnership、Origin、Alinta 合计 **587 MW** 的互换合同于 **2026-06-30 到期**；Alcoa 于 2023 年 8 月和 2024 年 9 月与 AGL Hydro Partnership 新签合计 **587 MW 的九年固定换浮动互换合同，自 2026-07-01 起生效**。注意这是金融价格互换对冲（underlying PPA 关系见 10-K），不是直接锁定全厂到户电价的直供电合同；10-K 亦注明相关互换用于管理长期 PPA 下的电价波动风险。Portland 全厂铭牌 35.8 万吨/年、Alcoa 权益 19.7 万吨（55%）。',
        'Tomago 电力与股权（2026-08 公告原文）：现 AGL 电力合同 **2028-12-31 到期**，新安排为 **10 年期 PPA 至 2038 年**（自现合同到期后接续），自 **2033 年起电力 100% 来自可再生来源**；Tomago 配套承诺在 2026—2038 年间进行 **A$1.1 billion（实际值）** 冶炼厂投资（其中 A$100M 用于脱碳倡议），并继续向新州电网提供大规模需求响应服务。力拓公告测算 2033 年 100% 可再生供电后每年可减少 Scope 1/2 排放 710 万吨。股权：Rio Tinto 51.55%、Gove Aluminium Finance 36.05%、Norsk Hydro 12.4%。',
        'Boyne 电力与可再生 PPA 组合（2026-03 公告与官网）：Boyne 现电力合同 **2029 年到期**；昆士兰政府与澳联邦政府达成为期 10 年至 **2040 年合计 A$2 billion** 的投资支持安排，确保 Boyne 在现合同到期后持续生产至**至少 2040 年**。力拓在昆士兰已签约可再生电力 **超过 2.8 GW**（另配超 600 MW 储能），按公告口径包括：Upper Calliope 光伏 1.1 GW、Bungaban 风电 1.1 GW、Smoky Creek & Guthrie’s Gap 光伏储能 540 MW / 2,160 MWh、Lightsource bp Lower Wonga 40% 份额 112 MWac / 约 3 小时（324 MWh）储能（另有 Boyne 官网列举口径）。Boyne 20-F 铭牌 58.4 万吨/年。',
        'Bell Bay 与 NZAS 电力保障：① Bell Bay（力拓 100%）：2026-09-30（美东）/10-01（澳本地）三方协议使 **Hydro Tasmania 继续供电至 2031-12-31**，澳联邦与塔州政府提供额外支持维持国际竞争力（原合同 2026-12-31 到期），属于延寿保障而非新增产能（注意 Hy 原引的力拓 Bell Bay 新闻 URL 少了连字符已 404 失效，本次已换成经实测 HTTP 200 的正确 URL）。② NZAS：Rio Tinto NZAS 官网确认 **2024 年 5 月签署 20 年电力安排**，由新西兰南岛多元化可再生电力组合支撑高纯度低碳铝生产（官网未列具体 MW 数，本页不引用未经本次核实的 572 MW 数值）；叠加 2026-11-17 Contact Energy 3.5 年 50 MW（冬季 25 MW）过渡协议支持 Line 4。大洋洲无免费统一口径的大工业含税电价统计序列，故右下画运行比例而非电价图。',
    ],
    'sourceGroups': [],
    'curCap': [
        {
            'country': '澳大利亚',
            'company': '四大冶炼厂 100% 厂级铭牌加总：Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5',
            'operating': '四厂全部在运营：2025 产量 Tomago 57.4、Boyne 50.4、Bell Bay 19.0 万吨（20-F 100% 口径），Portland 全厂在运但 Alcoa 权益内尚有 1.2 万吨限产（2026-09-30）',
            'built': '172.7', 'builtNum': 172.7, 'opNum': None,
            'capRun': 172.7, 'capRestart': 0, 'capIdle': 0,
            'status': '四厂全部计入当前在产运营段（USGS MCS 2025e 年末产能对照 173.0，差 0.3）。Portland 权益内 1.2 万吨限产属股东份额口径且未披露其他股东是否同比例限产，不在全厂柱硬切色段，由右下权益未限产比例展示。',
            'caliber': 'Tomago 590,000、Boyne 584,000、Bell Bay 195,000 t/y 引 Rio Tinto 2025 Form 20-F 设施表（100% ownership basis）；Portland 358 kt 引 Alcoa 2025 10-K Nameplate Capacity。合计 59.0+58.4+35.8+19.5 = 172.7。Boyne 补入使澳第二大厂不再缺席；Bell Bay 采用 20-F 精确 19.5 而非新闻稿约数 19.0。',
            'asof': '2025 年末铭牌—2026Q3 运行状态', 'url': U_RT_20F,
        },
        {
            'country': '新西兰',
            'company': 'Tiwai Point / NZAS（Rio Tinto 100%）：现有在产约 33.0 + Line 4 闲置约 3.0',
            'operating': '三线运行中（2025 产量 31.5 万吨、2026 年 1—9 月力拓 Q3 报告 Tiwai Point 100% 产量 249 kt）；Line 4 自 2020-04 闲置，已签过渡电力协议预计 2027-10 重启、2027-12 满产',
            'built': '36.0', 'builtNum': 36.0, 'opNum': None,
            'capRun': 33.0, 'capRestart': 0, 'capIdle': 3.0,
            'status': '柱长按力拓公告恢复后全厂约 36.0 规模列示，拆为当前在产对应约 33.0（=36.0−3.0）与 Line 4 闲置对应约 3.0，两段闭合无残差。33.0 与 3.0 均对应公告 approximately 约数口径。',
            'caliber': 'Rio Tinto 2026-11-17 公告：restart ... increase aluminium production by approximately 30,000 tonnes per year；restores ... approximately 360,000 tonnes per annum。交叉口径：Rio Tinto 20-F 设施表 Tiwai Point 323,000 t/y（32.3 万吨）；USGS 2024 新西兰年鉴设施表 350,000e t（e 估计）。',
            'asof': '2026-11（Line 4 公告恢复后口径）', 'url': U_RT_LINE4,
        },
    ],
    'curOut': [
        {'metric': '大洋洲区域合计（IAI Oceania）', 'country': '大洋洲', 'period': '2025 全年', 'pkey': '2025',
         'ptype': '年度(月加总)', 'value': '187.8', 'num': 187.8, 'unit': '万吨',
         'caliber': 'IAI 官方 CSV Oceania 列 2025 年 1—12 月原值加总 1,878 kt（澳大利亚＋新西兰），除以 10 换算万吨；2024 全年为 1,863 kt（186.3 万吨），同比 +0.81%。',
         'url': U_IAI},
        {'metric': '大洋洲区域合计（IAI Oceania）', 'country': '大洋洲', 'period': '2026 年 1—11 月', 'pkey': '2026-01/2026-11',
         'ptype': '累计(月加总)', 'value': '175.8', 'num': 175.8, 'unit': '万吨',
         'caliber': 'IAI 官方 CSV Oceania 列 2026 年 1—11 月加总 1,758 kt；上年同期 1,716 kt（171.6 万吨），同比 +2.45%。',
         'url': U_IAI},
        {'metric': '大洋洲月度值（IAI Oceania）', 'country': '大洋洲', 'period': '2026-11', 'pkey': '2026-11',
         'ptype': '月度', 'value': '16.0', 'num': 16.0, 'unit': '万吨',
         'caliber': 'IAI 官方 CSV Oceania 列 2026-11 原值 160 kt；2025-11 为 156 kt（15.6 万吨），同比 +2.56%。',
         'url': U_IAI},
        {'metric': '力拓澳大利亚三厂原铝产量合计（Tomago＋Boyne＋Bell Bay）', 'country': '澳大利亚', 'period': '2025 自然年', 'pkey': '2025',
         'ptype': '年度(公司披露)', 'value': '126.8', 'num': 126.8, 'unit': '万吨',
         'caliber': 'Rio Tinto 2025 Form 20-F 产量表（Total 100% basis，kt）：Tomago 574（57.4 万吨）＋Boyne Island 504（50.4 万吨）＋Bell Bay 190（19.0 万吨）＝1,268 kt（126.8 万吨，三厂官方披露值相加）。只列合计一行防子母重复；注意不含澳大利亚第四厂 Portland（Alcoa 10-K 未单列其产量），故不等于全澳总产量。',
         'url': U_RT_20F},
        {'metric': 'NZAS Tiwai Point 原铝产量（100% 厂级）', 'country': '新西兰', 'period': '2025 自然年', 'pkey': '2025',
         'ptype': '年度(公司披露)', 'value': '31.5', 'num': 31.5, 'unit': '万吨',
         'caliber': 'Rio Tinto 2025 Form 20-F 产量表 Tiwai Point（New Zealand）：2025 Production Total 315 kt（Rio Tinto 权益 100%），2024 为 290 kt（29.0 万吨，与 USGS 2024 新西兰年鉴报告值完全一致）。',
         'url': U_RT_20F},
        {'metric': '澳大利亚原铝产量（USGS 2024 矿产年鉴）', 'country': '澳大利亚', 'period': '2024（USGS 年鉴报告值）', 'pkey': '2024',
         'ptype': '年度(USGS年鉴)', 'value': '157.5895', 'num': 157.5895, 'unit': '万吨',
         'caliber': 'USGS Minerals Yearbook 2024 Australia（2026-08 出版）p.10 Production Table：Aluminum, primary, metal 2024 为 1,575,895 t（不带 e 报告精确值，精确换算 157.5895 万吨；2020—2023 为 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 t）。MCS 2026 表内 2024 列 1,570 kt 为三位有效数字舍入。',
         'url': U_MYB_AU},
        {'metric': '新西兰原铝产量（USGS 2024 矿产年鉴）', 'country': '新西兰', 'period': '2024（USGS 年鉴报告值）', 'pkey': '2024',
         'ptype': '年度(USGS年鉴)', 'value': '29.0', 'num': 29.0, 'unit': '万吨',
         'caliber': 'USGS Minerals Yearbook 2024 New Zealand（2026-08 出版）p.4 Production Table：Aluminum, primary, metal 2024 为 290,000 t（不带 e 报告值＝29.0 万吨；2020—2023 为 333,000 / 333,000 / 336,000 / 334,000 t，表注数据至 2026-01-14）。与力拓 20-F 2024 Tiwai 290 kt 一致；与上方 NZAS 2025 的 31.5 万吨属不同年份。',
         'url': U_MYB_NZ},
    ],
    'planCap': [
        {'project': 'Tiwai Point Line 4 重启（新西兰）', 'country': '新西兰',
         'addition': '+3.0 万吨/年（公告约数 approximately 30,000 tpy；全厂恢复至约 36.0 万吨/年）', 'addNum': 3,
         'start': '2026-11-17 签 3.5 年 50 MW 过渡协议；预计 2027-10 启动、2027-12 满产',
         'status': '已签过渡电力协议、待重启投产（计入影响表「复产 / 新增产能」组 +3，未计入当前在产）',
         'caliber': 'Rio Tinto 2026-11-17 公告：Line 4 自 2020-04 闲置；冬季月份供电降至 25 MW；双方继续谈判至少二十年长期 PPA（长期 PPA 尚未签署，不另加吨数）。',
         'url': U_RT_LINE4},
    ],
    'planOut': [],
    'capPolicy': [
        {'date': '2026-11-17', 'group': '复产 / 新增产能（已签过渡电力协议）',
         'item': 'Tiwai Point Line 4 重启：签 3.5 年 50 MW 电力协议（冬季降至 25 MW）',
         'capNum': 3, 'valueText': '3',
         'condition': '正数=待投产复产规模：公告预计增加 aluminium production by approximately 30,000 tonnes per year（3.0 万吨/年），恢复全厂至约 360,000 tpa。预计 2027-10 启动、2027-12 满产；目前仅签过渡电力协议（冬季 25 MW），长期至少 20 年 PPA 仍在谈判，未投产前不计入当前在产。',
         'org': 'Rio Tinto（官方新闻公告）', 'pkey': '2027-12', 'url': U_RT_LINE4},
        {'date': '2026-09-30 / 2026-10-01', 'group': '长期电力协议 / 延寿（存量产能保障）',
         'item': 'Bell Bay 供电由 Hydro Tasmania 续供至 2031-12-31（澳联邦与塔州政府额外支持）',
         'capNum': None, 'valueText': '—',
         'condition': '延寿保障既有产能、不新增吨数，记「—」：原 Hydro Tasmania 合同 2026-12-31 到期，新协议延至 2031-12-31（公告注明 Bell Bay 年产约 190,000 吨铝，20-F 铭牌为 19.5 万吨）。本次已修复 Hy 原稿失效 404 的 URL，改用有效官方新闻稿链接（日期为美东 9-30 发稿 / 澳本地 10-01）。',
         'org': 'Rio Tinto / Hydro Tasmania / 澳与塔州政府', 'pkey': '2031', 'url': U_RT_BELLBAY},
        {'date': '2026-08-12 / 2026-08-13', 'group': '长期电力协议 / 延寿（存量产能保障）',
         'item': 'Tomago 签 10 年 PPA 至 2038（2028 年底现合同到期后接续，2033 起 100% 可再生）',
         'capNum': None, 'valueText': '—',
         'condition': '延寿保障 59.0 万吨/年铭牌（不新增），记「—」：10 年 PPA 自现 AGL 合同 2028-12-31 到期后起算至 2038；2033 起 100% 可再生供电；Tomago 配套 A$1.1bn 实际值投资（含 A$100M 脱碳）。日期为美东 8-12 发稿 / 澳本地 8-13（力拓 Q3 媒体索引列 13 August 2026）。',
         'org': 'Rio Tinto / Tomago / 澳联邦与新州政府', 'pkey': '2038', 'url': U_RT_TOMAGO},
        {'date': '2026-03-24 / 2026-03-25', 'group': '长期电力协议 / 延寿（存量产能保障）',
         'item': 'Boyne：昆士兰与联邦政府 A$2bn 支持至 2040，现合同 2029 到期后续产至少至 2040',
         'capNum': None, 'valueText': '—',
         'condition': '延寿保障 58.4 万吨/年铭牌（不新增），记「—」：两级政府 10 年合计投资 A$2 billion（至 2040），叠加力拓已签超 2.8 GW 可再生电力 PPA 组合（Upper Calliope 1.1 GW、Bungaban 1.1 GW 等），确保 2029 年现电力合同到期后续产至少至 2040。日期为美东 3-24 / 澳本地 3-25。',
         'org': 'Rio Tinto / 昆士兰政府 / 澳联邦政府', 'pkey': '2040', 'url': U_RT_BOYNE},
        {'date': '2026-09-30（10-29 季报披露）', 'group': '限电 / 闲置约束（口径不同不加总）',
         'item': 'Portland Alcoa 权益内闲置由 2025 年末 28 kt 降至 12 kt（Q2 完成 15 kt 复产）',
         'capNum': None, 'valueText': '—',
         'condition': '记「—」不折算全厂吨数：Alcoa Q3 10-Q 确认 2026-09-30 Portland Alcoa 权益 Capacity 197 kt、Curtailed 12 kt（未限产比例 93.9%，已更新进右下图替代旧 85.8%）；历史 Curtailed 轨迹为 2025-09-30 32 kt → 2025 年末 28 kt → 2026-06-30 13 kt → 2026-09-30 12 kt。属 Alcoa 权益份额口径（非全厂 358 kt 口径），且部分已恢复部分仍闲置，不混入产能增减数字列。',
         'org': 'Alcoa Corporation（SEC 10-Q）', 'pkey': '2026-09-30', 'url': U_AA_10Q},
        {'date': '2024 年（2026-08 年鉴披露）', 'group': '限电 / 闲置约束（口径不同不加总）',
         'item': '新西兰 Tiwai Point 2024 原铝产量降至 29.0 万吨（低于往年 33.3—33.6 万吨平台）',
         'capNum': None, 'valueText': '—',
         'condition': 'USGS 2024 新西兰年鉴报告 2024 产量 290,000 t（力拓 20-F 2024 Tiwai 亦列 290 kt），年鉴未给出统一的产能削减吨数；2025 年产量已回升至 31.5 万吨，属于年度负荷波动历史背景，不作当前产能减产数字加总。',
         'org': 'USGS 2024 矿产年鉴新西兰卷 / Rio Tinto 20-F', 'pkey': '2024', 'url': U_MYB_NZ},
    ],
    'events': [
        {'date': '2026-11-17', 'org': 'Rio Tinto', 'type': 'Line 4 重启协议', 'tone': 'good',
         'title': '力拓与 Contact Energy 签 3.5 年 50 MW 协议支持 Tiwai Line 4 重启（+3 万吨/年）',
         'impact': '2027-10 启动、2027-12 满产后恢复全厂约 36 万吨/年', 'url': U_RT_LINE4},
        {'date': '2026-10-14', 'org': 'Rio Tinto（SEC 6-K）', 'type': '季度运营报告', 'tone': 'good',
         'title': '力拓 Q3 运营报告：Pacific 冶炼电力重签进展顺利；Boyne Q3 产量同比增长',
         'impact': 'Q3 100% 厂级产量：Boyne 130 kt、Tomago 147 kt、Bell Bay 48 kt、Tiwai 84 kt', 'url': U_RT_Q3},
        {'date': '2026-10-01', 'org': 'Rio Tinto / 澳与塔州政府', 'type': '长期电力延寿', 'tone': 'good',
         'title': 'Bell Bay 与 Hydro Tasmania 电力供应协议延长至 2031 年底（美东 9-30 / 澳 10-1 公告）',
         'impact': '消除 2026 年底合同到期风险，保障约 19.5 万吨铭牌持续运营', 'url': U_RT_BELLBAY},
        {'date': '2026-10-29', 'org': 'Alcoa（SEC 10-Q）', 'type': '限产恢复进度', 'tone': 'good',
         'title': 'Alcoa Q3 10-Q：Portland 权益闲置降至 12 kt（Q2 已完成 15 kt 复产）',
         'impact': 'Portland Alcoa 权益未限产比例由 2025 年末 85.8% 升至 93.9%', 'url': U_AA_10Q},
        {'date': '2026-08-13', 'org': 'Rio Tinto / Tomago', 'type': '长期电力延寿', 'tone': 'good',
         'title': 'Tomago 达成为期 10 年至 2038 年的电力购买协议，2033 年起 100% 可再生电力',
         'impact': '锁定澳最大冶炼厂（铭牌 59.0 万吨）2028 年后的长期电力路径', 'url': U_RT_TOMAGO},
        {'date': '2026-07-01', 'org': 'Alcoa（10-K 披露合同条款）', 'type': '电价互换生效', 'tone': 'policy',
         'title': 'Portland 与 AGL 新签的 587 MW 九年期固定换浮动互换合同自 7 月 1 日起生效',
         'impact': '接续 6-30 到期的旧互换组合，管理 NEM 现货电价波动敞口', 'url': U_AA_10K},
        {'date': '2026-03-25', 'org': 'Rio Tinto / 昆士兰与联邦政府', 'type': '长期电力延寿', 'tone': 'good',
         'title': 'Boyne 获两级政府 A$20 亿支持框架（至 2040），2029 年合同到期后生产至少延至 2040',
         'impact': '保障澳大利亚第二大厂（58.4 万吨铭牌）长期电力可负担性', 'url': U_RT_BOYNE},
        {'date': '2026-08（年鉴出版）', 'org': 'USGS', 'type': '官方年鉴锚点', 'tone': 'neutral',
         'title': 'USGS 2024 矿产年鉴澳新卷给出 2024 报告产量：澳大利亚 157.59 万吨、新西兰 29.0 万吨',
         'impact': '提供比 MCS 三位有效数字更精确的分国 2024 产量锚点', 'url': U_MYB_AU},
        {'date': '2026-11', 'org': 'IAI', 'type': '月度产量', 'tone': 'good',
         'title': 'IAI 大洋洲 2026 年 1—11 月产量 175.8 万吨（同比 +2.45%），11 月 16.0 万吨（+2.56%）',
         'impact': '区域月度产量延续温和增长态势', 'url': U_IAI},
    ],
}

ALL_SOURCES = [
    make_source('oc_iai', '国际铝业协会（IAI）', 'Primary Aluminium Production（官方统计页 Includes 表与 CSV 导出）',
                '持续更新（本地 CSV 至 2026-11；Includes 页 2026-12-28 核读）', U_IAI,
                'IAI 官网 Includes 表在线核读 + 本地官方 CSV 重算 Oceania 列',
                ['Includes 表：Oceania = Australia, New Zealand（仅两国）；液态原铝定义不含合金添加剂与再生铝',
                 'CSV Oceania 列重算：2024 全年 1,863 kt、2025 全年 1,878 kt（同比 +0.81%）、2025 1—11 月 1,716 kt、2026 1—11 月 1,758 kt（同比 +2.45%）、2026-11 160 kt（2025-11 156 kt，同比 +2.56%）'],
                'IAI 只给澳新合并区域月度合计，不单列澳/新各自产量。'),
    make_source('oc_mcs26', '美国地质调查局（USGS）', 'Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）',
                '2026-02-06', U_MCS, 'USGS 官方 PDF 下载 layout 模式核读 p.2 全球表全部列',
                ['p.2 World Smelter Production and Capacity（列顺序 2024 产量 / 2025e 产量 / 2024 年末产能 / 2025e 年末产能，单位 kt）：Australia = 1,570 / 1,500 / 1,730 / 1,730',
                 'New Zealand 未单列，进入 Other countries（全球余项，2025e 7,000 kt 产量 / 11,000 kt 年末产能）'],
                '2025e 为 USGS 估计值，三位有效数字舍入；澳大利亚 150.0 万吨只经 usgsCompare 落库一次。'),
    make_source('oc_myb_au', '美国地质调查局（USGS）', '2024 Minerals Yearbook — Australia（澳大利亚 2024 矿产年鉴）',
                '2026-08', U_MYB_AU, 'USGS 官方 PDF 下载 layout 模式核读 p.10 产量表与 p.12 设施表',
                ['p.10 Production Table：Aluminum, primary, metal 2020–2024 = 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 / 1,575,895 t（2024 报告精确值，1,575,895 t＝157.5895 万吨，不带 e）',
                 'p.12 设施表 Metal 四厂：Portland 358,000e t、Boyne Island 584,000e t（股权 Rio Tinto 73.5% / YKK 9.5% / UACJ 9.29% / Southern Cross 7.71%）、Bell Bay 185,000e t、Tomago 590,000e t'],
                '设施表数字均带 e（估计值）且 Bell Bay 185,000e 与 20-F 195,000 不同；产能主柱采用公司 20-F/10-K 精确值，年鉴主用其 2024 报告产量。'),
    make_source('oc_myb_nz', '美国地质调查局（USGS）', '2024 Minerals Yearbook — New Zealand（新西兰 2024 矿产年鉴）',
                '2026-08', U_MYB_NZ, 'USGS 官方 PDF 下载 layout 模式核读 p.4 产量表与 p.5 设施表',
                ['p.4 Production Table：Aluminum, primary, metal 2020–2024 = 333,000 / 333,000 / 336,000 / 334,000 / 290,000 t（2024 为 290,000 t 报告值，不带 e；表注数据至 2026-01-14）',
                 'p.5 设施表：Aluminum, metal — New Zealand Aluminium Smelters Ltd. (NZAS)（Rio Tinto Group...）— Tiwai Point smelter — 350,000e t'],
                '年鉴设施表 350,000e 带 e，与 20-F 的 323,000 t/y 和力拓公告的约 360,000 tpa 属不同口径，本页已并列说明。'),
    make_source('oc_aa_10k', 'Alcoa Corporation（SEC EDGAR）', 'Alcoa Corporation Form 10-K for fiscal year ended December 31, 2025',
                '2026-02-26', U_AA_10K, 'SEC EDGAR 官方 HTML 下载解析产能表与 Portland 电力段落',
                ['产能表：Australia Portland Nameplate Capacity 358 kt、Alcoa Consolidated Capacity 197 kt',
                 '截至 2025-12-31 Alcoa 闲置产能 196,000 mtpy 中含 Portland 28,000 mtpy',
                 'Portland 电力段原文：purchases power from the National Electricity Market (NEM) variable spot market in Victoria... swaps ... combined 587 MW that expire on June 30, 2026；entered into nine-year fixed-for-floating swap contracts with AGL Hydro Partnership for a combined 587 MW effective July 1, 2026'],
                'Portland 197 kt 为 Alcoa 55% 权益份额（非全厂）；587 MW 为固定换浮动价格互换，不是到户固定电价。'),
    make_source('oc_aa_10q', 'Alcoa Corporation（SEC EDGAR）', 'Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026',
                '2026-10-29', U_AA_10Q, 'SEC EDGAR 官方 HTML 下载解析产能表与脚注 (1)(2)',
                ['Portland (2) 行（列顺序 2026-09-30 / 2026-06-30 / 2025-09-30）：Capacity 197 / 197 / 197 kt，Curtailed 12 / 13 / 32 kt',
                 '脚注 (1)：figures represent Alcoa Corporation’s share of the facility Nameplate Capacity based on its ownership interest',
                 '脚注 (2) 原文：In the second quarter of 2026, the Company completed the restart of 15 kmt of previously curtailed capacity at the Portland smelter in Australia that began in the first quarter of 2026'],
                '12 kt 为 Alcoa 权益口径闲置（占 197 kt 的 6.1%），不能直接当作全厂 358 kt 的闲置吨数。'),
    make_source('oc_rt_20f', 'Rio Tinto plc / Limited（SEC EDGAR）', 'Rio Tinto 2025 Form 20-F Annual Report（2025 年报）',
                '2026-02-19', U_RT_20F, 'SEC EDGAR 官方 HTML 下载解析设施表（Table 956）与产量表（Table 853）（官网 PDF 下载有对象流损坏，SEC HTML 完整可靠）',
                ['设施表 Capacity (based on 100% ownership)：Bell Bay 195,000 t/y；Boyne Smelters (73.5%) 584,000 t/y；Tomago (51.6%) 590,000 t/y；Tiwai Point (New Zealand Aluminium Smelters) 323,000 t/y；Brisbane 相关子公司表确认 Boyne 有效集团持股 73.5%、Tomago 51.55%',
                 '2025 原铝产量表 ALUMINIUM (primary) (\'000 tonnes)（Total 100% / Rio Tinto share）：Bell Bay 190/190、Boyne Island 504/370、Tiwai Point 315/315、Tomago 574/296（2024 Total 分别为 187 / 507 / 290 / 587）',
                 '力拓集团权益原铝产量合计 3,380 kt（2024 3,296 kt）为全球口径，已明确剔除出大洋洲产量表'],
                '设施表括号内如 (73.5%) 是力拓持股比例而非产能乘数；产量表 Total 为 100% 厂级、Rio Tinto share 为权益份额，本页主用 100% 厂级列。'),
    make_source('oc_rt_q3', 'Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）', 'Rio Tinto Third quarter operations review（2026 Q3 运营报告）',
                '2026-10-14', U_RT_Q3, 'SEC EDGAR 6-K 附件 HTML 下载核读',
                ['正文：Boyne: production increased YoY, reflecting improved operating stability and higher output；Pacific smelter repowering arrangements are now well progressed, following the Tomago and Bell Bay power agreements in Q3',
                 '100% 厂级产量表（列顺序 Q3 2025 / Q4 2025 / Q1 2026 / Q2 2026 / Q3 2026 / 9MTHS 2025 / 9MTHS 2026，kt）：Bell Bay 49, 48, 47, 47, 48, 142, 142；Boyne 127, 127, 124, 125, 130, 377, 379；Tomago 145, 148, 141, 143, 147, 426, 431；Tiwai Point 82, 83, 82, 83, 84, 232, 249',
                 '媒体索引确认官方发布日期：13 August 2026 | Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium（墨尔本本地日期）'],
                '力拓 2026 全年集团原铝指引 3.25—3.45 Mt 为全球权益口径，不作为大洋洲产量或计划产量填列。'),
    make_source('oc_rt_line4', 'Rio Tinto', 'Rio Tinto signs 50MW electricity contract to support Line 4 restart in New Zealand',
                '2026-11-17', U_RT_LINE4, '力拓官网新闻稿在线核读（FetchURL HTTP 200）',
                ['a three-and-a-half year, 50MW electricity agreement with Contact Energy to bring Line 4 back into operation',
                 '原文：increase aluminium production by approximately 30,000 tonnes per year. This restores the smelter to its production capacity of approximately 360,000 tonnes per annum',
                 'expected to commence in October 2027 ... full production expected by December 2027；winter months supply reduced to 25MW；Line 4 has been idle since April 2020；谈判 next two decades at least 长期 PPA'],
                '36.0 与 3.0 均为 approximately 约数；长期 20 年 PPA 仍在谈，当前只签了 3.5 年过渡协议。'),
    make_source('oc_rt_tomago', 'Rio Tinto', 'Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium',
                '2026-08-12（美东发稿）/ 2026-08-13（澳本地，力拓 Q3 媒体索引列示）', U_RT_TOMAGO, '力拓官网新闻稿在线核读（FetchURL HTTP 200）',
                ['10-year PPA through to 2038，begin following the 31 December 2028 expiry of the current electricity contract（现合同与 AGL 签订，12 月 2028 到期）；power supplied by 100 per cent renewable sources from 2033',
                 'Tomago 配套 A$1.1 billion (in real terms) 投资（含 A$100M 脱碳）；2033 年起 100% 可再生后年减 Scope 1/2 排放 7.1 Mt',
                 '股权原文：Rio Tinto (51.55 per cent), Gove Aluminium Finance Ltd (36.05 per cent) and Norsk Hydro (12.4 per cent)；Additional information：producing up to 590,000 tonnes of aluminium a year'],
                '属延寿合同（2029 起生效）非新建产能；up to 590,000 t/y 与 20-F 590,000 一致。'),
    make_source('oc_rt_boyne', 'Rio Tinto', 'Rio Tinto, Queensland and Commonwealth secure long-term future for Boyne aluminium smelter at Gladstone',
                '2026-03-24（美东发稿）/ 2026-03-25（澳本地）', U_RT_BOYNE, '力拓官网新闻稿在线核读（FetchURL HTTP 200）',
                ['Queensland and Commonwealth Governments will invest a combined A$2 billion over 10 years to 2040；continue aluminium production beyond the completion of its current power contract in 2029, through to at least 2040',
                 'Boyne 股权 Rio Tinto 73.5%, YKK 9.5%, UACJ 9.29%, Southern Cross 7.71%',
                 'PPA 明细（公告口径）：Upper Calliope 1.1 GW、Bungaban 1.1 GW、Smoky Creek & Guthrie’s Gap 540MW / 2160MWh、Lower Wonga 112MW / 324MWh，total more than 2.8GW 与 more than 600MW storage'],
                '政府支持金额与投资承诺不是产能吨数；Boyne 现有电力合同 2029 年才到期，延寿 2030—2040 保障。'),
    make_source('oc_rt_bellbay', 'Rio Tinto', 'Rio Tinto, Tasmanian Government and Commonwealth Government secure the future of Bell Bay Aluminium until 2031',
                '2026-09-30（美东发稿）/ 2026-10-01（澳本地）', U_RT_BELLBAY, '力拓官网修正后 URL 在线核读（FetchURL HTTP 200；Hy 原 URL 缺连字符已实测为 404 页面）',
                ['Hydro Tasmania will continue supplying electricity to Bell Bay Aluminium until 31 December 2031；current power supply arrangement with Hydro Tasmania ends on 31 December 2026',
                 'Bell Bay 100% Rio Tinto，began operating in 1955；正文写 produces about 190,000 tonnes of aluminium a year（约数，精确铭牌以 20-F 195,000 t/y 为准）'],
                'Hy 原链接 `...tasmaniangovernmentandcommonwealthgovernmentsecure...` 拼接缺连字符导致 404，已彻底替换；延寿不新增吨数。'),
    make_source('oc_rt_boyne_page', 'Rio Tinto', 'Boyne Smelters Limited 官方资产页',
                '官网现行（2026-12-28 核读）', U_RT_BOYNE_PAGE, '力拓官网资产页在线核读（FetchURL HTTP 200）',
                ['Boyne Australia’s second largest aluminium smelter，operating since 1982；BSL JV Rio Tinto 73.5% / YKK 9.50% / UACJ Australia 9.29% / Southern Cross 7.71%',
                 'capacity from 210,000 t/y at opening to today’s capacity of more than 500,000 tonnes of aluminium a year'],
                '资产页只给大于 50 万吨的概数，精确 58.4 万吨采用力拓 20-F 法定表 584,000 t/y。'),
    make_source('oc_rt_nzas', 'Rio Tinto / NZAS', 'NZAS（Tiwai Point）官方资产页',
                '官网现行（2026-12-28 核读）', U_RT_NZAS, '力拓官网资产页在线核读（FetchURL HTTP 200）',
                ['原文：In May 2024, NZAS signed 20-year electricity arrangements that secured the future of the smelter ... backed by a diversified mix of renewable electricity from New Zealand’s South Island',
                 'NZAS 使用可再生水电，大部分氧化铝由 Yarwun 与 Queensland Alumina 供应，约 90% 产品出口'],
                '官网此页未显示 572 MW 数值（Hy 稿中的 572 MW 与部分需求响应精确日期本次未在该页核到原文，已删去未核实数字）；2025 产量 315 kt 用 20-F 法定表核实。'),
]

oc['sourceGroups'] = [
    {'group': '官方统计：IAI 与 USGS（MCS 与 2024 矿产年鉴澳新卷）', 'items': [
        {'label': 'IAI Primary Aluminium Production（Oceania = 澳、新与官方 CSV）', 'url': U_IAI},
        {'label': 'USGS MCS 2026 铝分册（澳 2025e 1,500 / 1,730 kt）', 'url': U_MCS},
        {'label': 'USGS 2024 矿产年鉴·澳大利亚卷（2024 报告产量 1,575,895 t）', 'url': U_MYB_AU},
        {'label': 'USGS 2024 矿产年鉴·新西兰卷（2024 报告产量 290,000 t）', 'url': U_MYB_NZ},
    ]},
    {'group': 'SEC 法定披露（20-F / 6-K / 10-K / 10-Q）', 'items': [
        {'label': 'Rio Tinto 2025 Form 20-F（澳新分厂 100% 铭牌与 2025 产量）', 'url': U_RT_20F},
        {'label': 'Rio Tinto 2026 Q3 运营报告（SEC 6-K 附件：100% 分厂产量与官方日期索引）', 'url': U_RT_Q3},
        {'label': 'Alcoa 2025 Form 10-K（Portland 铭牌 358 / 权益 197 kt 与 587 MW 互换）', 'url': U_AA_10K},
        {'label': 'Alcoa 2026 Q3 Form 10-Q（Portland 权益闲置降至 12 kt、Q2 完成 15 kt 复产）', 'url': U_AA_10Q},
    ]},
    {'group': '力拓官方新闻稿与资产页（全部经 HTTP 200 核读）', 'items': [
        {'label': '力拓公告：Tiwai Line 4 签 50 MW 过渡协议（2026-11-17）', 'url': U_RT_LINE4},
        {'label': '力拓公告：Tomago 10 年 PPA 至 2038（2033 起 100% 可再生）', 'url': U_RT_TOMAGO},
        {'label': '力拓公告：Bell Bay 供电至 2031-12-31（已修复 Hy 的 404 链接）', 'url': U_RT_BELLBAY},
        {'label': '力拓公告：Boyne 两级政府 A$2bn 支持至 2040', 'url': U_RT_BOYNE},
        {'label': '力拓 Boyne 资产页（>50 万吨概数与 2.8GW 可再生组合）', 'url': U_RT_BOYNE_PAGE},
        {'label': '力拓 NZAS 资产页（2024-05 签 20 年电力安排）', 'url': U_RT_NZAS},
    ]},
]

used = set()
collect_urls(oc, used)
SOURCES = [st for st in ALL_SOURCES if st['url'] in used]
assert {st['url'] for st in SOURCES} == used, f'有页面 URL 未准备台账元数据: {used - {st["url"] for st in SOURCES}}'


def extra_checks(R):
    nums = [r['num'] for r in R['curOut']]
    assert 150.0 not in nums, 'USGS 澳大利亚 150.0 仍在 curOut 重复落库'
    assert 338.0 not in nums, '力拓集团全球 338.0 仍混入大洋洲 curOut'
    # 国家柱不重复国家
    countries = [r['country'] for r in R['curCap']]
    assert len(countries) == len(set(countries)) == 2


corrections = [
    '**产能柱改为国家整合两根柱并补上 Boyne 第二大厂**：Hy 把澳大利亚拆成 Tomago 59、Portland 35.8、Bell Bay 19 三行（国家重复、且漏了第二大厂 Boyne 的柱）。现按 Q 的要求整合为 **澳大利亚 172.7 万吨/年**（Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5）一根柱与 **新西兰 36.0** 一根柱（拆当前在产约 33.0 + Line 4 闲置约 3.0，精确闭合无灰残差图例）。其中 Boyne 58.4、Bell Bay 19.5、Tomago 59.0 均有力拓 2025 Form 20-F 设施表（100% ownership basis）精确法定值支撑，不再依赖 USGS 估计值或新闻稿约数；澳大利亚 172.7 与 USGS 2025e 173.0 只差 0.3 万吨（0.17%）。新西兰 32.3（20-F）与 35.0e（USGS）交叉值在口径框并列说明。',
    '**消除 USGS 150 重复落库与力拓全球 338 污染**：Hy 把澳大利亚 2025e 产量 150.0 同时放在 `usgsCompare` 和 `curOut`（库内落 2 条），并把 **Rio Tinto 集团全球权益原铝产量 338.0 万吨**塞进大洋洲 `curOut` 污染 `output` 指标。现已从 `curOut` 删掉这两行（USGS 150 只由 `usgsCompare` 落一次；集团 338.0 彻底不进任何产量表，仅在口径框作反面提醒），并加脚本 `extra_checks` 断言防止回归。',
    '**重构国家层面 `curOut` 产量并补入 USGS 2024 精确值**：保留 IAI 3 条（CSV 重算 187.8 / 175.8（+2.45%）/ 16.0（+2.56%））；补入**力拓澳大利亚三厂 2025 合计 126.8 万吨**（Tomago 57.4 + Boyne 50.4 + Bell Bay 19.0，20-F 同表 100% 厂级，只列合计一行避免子母翻倍，并明确说明不含 Portland）与 **NZAS 2025 产量 31.5 万吨**（20-F 100% 口径，替代动态渲染未抓到数字的官网 widget 链接，改引 SEC 20-F）；新增 **USGS 2024 澳大利亚报告精确产量 157.5895 万吨（1,575,895 t）**与 **新西兰 2024 产量 29.0 万吨（290,000 t）**（新西兰 2024 与 20-F 的 290 kt 完全一致，2025 回升至 31.5）。',
    '**Portland 权益运行率更新到 2026Q3 最新数据**：Hy 右下图仍用 2025 年末闲置 28 kt 算出的旧比例 85.8%。Alcoa 2026 Q3 10-Q 显示 Portland Alcoa 权益 Curtailed 已一路降至 **12 kt**（轨迹 32 → 28 → 13 → 12 kt），2026Q2 已完成 **15 kt** 权益复产（脚注 2 原文）。现更新为 **(197−12)/197 = 93.9%**（origin=tool）。',
    '**右下比例图三条改为更清晰可比口径**：Boyne 2025 产量/铭牌 **86.3%**（20-F 同卷 504/584 kt 自算）、Portland 权益未限产 **93.9%**（Q3 末自算）、NZAS 2025 产量/20-F 铭牌 **97.5%**（20-F 同卷 315/323 kt 自算，并在 note 注明若按恢复 Line 4 后约 360 kt 分母则为 87.5%）。三条颜色互异、图例自动生成、`texts` 不含 `powerLegend` 假键。',
    '**修复 Bell Bay 404 失效链接与全部图例残留**：Hy 的 Bell Bay 电力公告 URL 因单词间缺连字符已返回「We couldn’t find your content」404 页；已换成实测 HTTP 200 的正确 URL（`rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031`），确认 Hydro Tasmania 供电至 2031-12-31。Tomago（2026-08-13 澳本地）与 Boyne（2026-03-25 澳本地）日期均按力拓媒体索引/美东发稿日并列写明。',
    '**规划图与影响表口径清理**：`planBars` 只有 1 条 Tiwai Line 4（+3，`ongoing`），`planLegend` 改为只含 **1 个蓝色图例项**（Hy 原来挂绿/蓝/橙 3 项造成 2 个空色块）；左标签改为短的「Tiwai Line 4 重启」。影响表保持 3 组清晰小计：复产 `3` / 长期电力延寿 `—` / 限电闲置约束 `—`，`valueText` 统一规范。Line 4 的 2027-10 启动、2027-12 满产、冬季 25 MW 限制及长期 ≥20 年 PPA 仍在谈判均已核对公告原文。',
    '**删除未核到原文的细节并补充核实的电力条款**：NZAS 官网核到「2024 年 5 月签 20 年电力安排」，但未在该页看到 Hy 写的 `572 MW` 及需求响应精确日期（03 初—06-15），已删去未核数字、保留已核事实；补充 Portland 在 Alcoa 10-K 中核实的 **587 MW 九年固定换浮动互换自 2026-07-01 生效**（明确是价格互换非到户电价）、Boyne A$2bn 至 2040 及 PPA 明细（按新闻公告 540MW/2,160MWh 等口径）、Tomago A$1.1bn 投资与股权 51.55/36.05/12.4%。',
    '**模板「欧洲」字样与静态导语全清**：Hy 在 `oceania` 的 `texts` 里同样写了 `monthChartTitle / powerChartTitle` 等 HTML 不存在的假键，导致浏览器真显示「IAI 欧洲可比原铝月度产量」「欧洲非居民工业电价对比」与 Eurostat 说明！现 `texts` 只写 HTML 真实 15 个 id（脚本断言集合是 HTML id 子集），并直接替换 `oceania.html` 静态 `sec2Lead / monthlyTitle / usgsTitle / usgsSub / sec3Lead / planTitle / planSub / powerTitle / powerSub` 及所有含「欧洲」的 `aria-label`（页面断言除导航链接外 0 处「欧洲」）。',
]

apply_html_static('oceania', [
    ('<p class="lead" id="sec2Lead">左图为 IAI 欧洲可比报告列月度走势（已落库序列）；右图为外部官方机构 USGS 对三个单独列出欧洲国家的「年末产能 vs 年度产量」同表对照。</p>',
     '<p class="lead" id="sec2Lead">左图为 IAI 大洋洲（澳、新）2025-01 至 2026-11 月度产量与同比；右图为 USGS MCS 2026 单列的澳大利亚 2025e 年末产能与产量对照。</p>'),
    ('<h3 class="pt" id="monthlyTitle">IAI 欧洲可比原铝月度产量（万吨/月）</h3>',
     '<h3 class="pt" id="monthlyTitle">IAI 大洋洲原铝月度产量与同比（2025-01—2026-11）</h3>'),
    ('aria-label="IAI 欧洲可比月度原铝产量走势"', 'aria-label="IAI 大洋洲月度原铝产量走势"'),
    ('<h3 class="pt" id="usgsTitle">外部官方锚点（USGS）：年末产能 vs 2025e 产量</h3>',
     '<h3 class="pt" id="usgsTitle">外部官方锚点（USGS MCS 2026）：澳大利亚年末产能 vs 2025e 产量</h3>'),
    ('<p class="lead" id="sec3Lead">规划图把「已实现对照 / 重启进行中 / 条件性规划」分开着色；电价图采用 Eurostat 统一档位口径。下方事件以时间线卡片呈现，每张卡片带原文链接。</p>',
     '<p class="lead" id="sec3Lead">左图只画已签过渡电力协议、待 2027 年重启的 Tiwai Line 4；右图并列不同口径的运行比例；影响表区分复产增量与电力延寿，事件附原文链接。</p>'),
    ('<h3 class="pt" id="planTitle">复产与规划项目分级（万吨/年产能）</h3>',
     '<h3 class="pt" id="planTitle">待重启规划项目（万吨/年产能）</h3>'),
    ('<div class="psub" id="planSub">已实现产能增量与尚未批准/未投产规划分开比较，条件性规划不算当前供给</div>',
     '<div class="psub" id="planSub">仅 Tiwai Point Line 4（+3.0 万吨/年，2027 年末满产，不计入当前在产）；长期电力延寿见下方影响表</div>'),
    ('<h3 class="pt" id="powerTitle">欧洲非居民工业电价对比（2026-S1，含税）</h3>',
     '<h3 class="pt" id="powerTitle">运行与未限产比例对照（口径不同）</h3>'),
    ('<div class="psub" id="powerSub">Eurostat nrg_pc_205 band IG（年用电 ≥150,000 MWh）标准档位电价；不等于铝厂专属 PPA 结算价</div>',
     '<div class="psub" id="powerSub">Boyne 2025 产量/铭牌 86.3%｜Portland 权益未限产 93.9%（2026Q3 末）｜NZAS 产量/铭牌 97.5%（自算）</div>'),
    ('aria-label="欧洲工业电价横向对比条形图"', 'aria-label="大洋洲运行与未限产比例对照条形图"'),
], clear_legend_ids=('powerLegend',))

finalize_review('oceania', oc, SOURCES, corrections, extra_checks=extra_checks,
               expected_sums={'复产 / 新增产能（已签过渡电力协议）': 3,
                              '长期电力协议 / 延寿（存量产能保障）': None,
                              '限电 / 闲置约束（口径不同不加总）': None})
