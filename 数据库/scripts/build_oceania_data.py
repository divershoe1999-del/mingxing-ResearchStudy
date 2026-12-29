# -*- coding: utf-8 -*-
"""构建大洋洲（oceania）子页数据与一手信源台账，并写入 regions.js 的 oceania 段。

复现：python 数据库/scripts/build_oceania_data.py
纪律：仅 tier='primary' 官方统计 / 交易所与法定披露 / 公司年报与官网原文；
媒体转述、券商研报与咨询机构转引（含 Boyne 55.5 万吨等未核到官方精确值的数字）不入库。
本地不留大体积 PDF/HTML/Excel 原件，只保留可点击官方链接、来源元数据与关键数值摘录。
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
OC_RAW = os.path.join(ROOT, 'data', 'raw', 'oceania')
os.makedirs(OC_RAW, exist_ok=True)

U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_USGS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_RIO_AR25 = 'https://www.riotinto.com/-/media/content/documents/invest/reports/annual-reports/2025-annual-report.pdf'
U_RIO_BOYNE_DEAL = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone'
U_RIO_TOMAGO = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium'
U_RIO_BELLBAY = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmaniangovernmentandcommonwealthgovernmentsecurethefutureofbellbayaluminiumuntil2031'
U_RIO_LINE4 = 'https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand'
U_RIO_BSL = 'https://www.riotinto.com/en/operations/anz/gladstone/boyne-smelters-ltd'
U_RIO_BBA = 'https://riotinto.com/en/operations/anz/bell-bay'
U_RIO_NZAS = 'https://www.riotinto.com/en/operations/anz/nzas'
U_NZAS = 'https://www.nzas.co.nz/'
U_AA_10K = 'https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm'
U_AA_PORTLAND = 'https://www.alcoa.com/australia/en/pdf/smelting-portland-aluminum-smelter-fact-sheet.pdf'

# ---------------- 1. IAI 官方 CSV 核验月度、年度与同比 ----------------
with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
    rd = csv.reader(f, delimiter=';')
    hdr = [h.strip('"') for h in next(rd)]
    ci = hdr.index('Oceania')
    kt = {}
    for row in rd:
        if not row or not row[0].strip('"'):
            continue
        v = row[ci].strip('"')
        if v:
            kt[row[0].strip('"')[:7]] = float(v)

y2025 = [kt[f'2025-{m:02d}'] for m in range(1, 13)]
y2026 = [kt[f'2026-{m:02d}'] for m in range(1, 12)]
assert len(y2025) == 12 and len(y2026) == 11
assert sum(y2025) == 1878.0, sum(y2025)
assert sum(y2026) == 1758.0, sum(y2026)
sum25_11 = sum(y2025[:11])
assert sum25_11 == 1716.0, sum25_11
yoy_11 = round((sum(y2026) / sum25_11 - 1) * 100, 2)
assert yoy_11 == 2.45, yoy_11

monthly = []
for m in range(1, 13):
    monthly.append({'period': f'2025-{m:02d}', 'v': y2025[m-1]/10,
                    'yoy': round((y2025[m-1]/kt[f'2024-{m:02d}'] - 1)*100, 2)})
for m in range(1, 12):
    monthly.append({'period': f'2026-{m:02d}', 'v': y2026[m-1]/10,
                    'yoy': round((y2026[m-1]/y2025[m-1] - 1)*100, 2)})

# ---------------- 2. 厂级一手数值与自算比例 ----------------
TOMAGO_CAP = 59.0      # Rio Tinto 2026-08-13：producing up to 590,000 tonnes of aluminium a year
PORTLAND_CAP = 35.8    # Alcoa 10-K / Fact Sheet：358,000 mtpy nameplate
BELLBAY_CAP = 19.0     # Rio Tinto 2026-10-01：about 190,000 tonnes a year（近似值）
TAP_CAP = 36.0         # Rio Tinto 2026-11-17：approximately 360,000 tonnes per annum
TAP_RESTART = 3.0      # Rio Tinto 2026-11-17：approximately 30,000 tonnes per year（Line 4）
TAP_RUN = TAP_CAP - TAP_RESTART
assert TAP_RUN == 33.0
TAP_2025 = 31.5        # Rio Tinto 官网 NZAS 资产页：315 Kt（2025 figures）
BELLBAY_2025 = 18.9    # Rio Tinto 官网 Bell Bay 资产页：189 Kt（2025 figures）
PORTLAND_AA_CAP = 19.7 # Alcoa 10-K：Alcoa Corporation Consolidated Capacity 197 (000 mtpy)
PORTLAND_AA_IDLE = 2.8 # Alcoa 10-K：28,000 mtpy idle at the Portland smelter（Alcoa 权益口径内）
assert round((TAP_2025 / TAP_CAP) * 100, 1) == 87.5
assert round((BELLBAY_2025 / BELLBAY_CAP) * 100, 1) == 99.5
assert round(((PORTLAND_AA_CAP - PORTLAND_AA_IDLE) / PORTLAND_AA_CAP) * 100, 1) == 85.8

SOURCE_REGISTER = [
    {
        'id': 'iai', 'org': 'International Aluminium Institute (IAI)', 'tier': 'primary',
        'title': 'Primary Aluminium Production（Areas Includes 表与月度官方导出）',
        'published': '持续更新，最新至 2026-11；核读 2026-12-28', 'url': U_IAI,
        'access': 'WebFetch 原文 + 官方 CSV/XLSX 导出',
        'key_facts': [
            'Oceania Includes: Australia, New Zealand；无 ** 未报告国',
            '2025 全年 1,878 kt（187.8 万吨，同比 +0.81%）；2026 1—11 月 1,758 kt（175.8 万吨，上年同期 1,716 kt，同比 +2.45%）',
            '2026-11 160 kt（16.0 万吨，同比 +2.56%）；2026-01 164 kt（同比 +4.46%）'
        ],
        'caliber_risk': '液态原铝，不含合金添加剂与再生铝；kt ÷10 换算万吨；成员补报可回溯修订。IAI 免费公开数据无分国产能/产量。'
    },
    {
        'id': 'usgs-mcs-2026', 'org': 'U.S. Geological Survey (USGS)', 'tier': 'primary',
        'title': 'Mineral Commodity Summaries 2026 — Aluminum',
        'published': '2026-02', 'url': U_USGS,
        'access': '官方 PDF 下载后提取核心表',
        'key_facts': [
            'Australia | Smelter production 2024 1,570 / 2025e 1,500 | Yearend capacity 2024 1,730 / 2025e 1,730（kt）',
            '新西兰未单列，进入 Other countries（2024 6,680 / 2025e 7,000 kt 产量；10,500 / 11,000 kt 年末产能）',
            'World total (rounded)：72,800 / 74,000 kt 产量；78,800 / 79,700 kt 年末产能；e = Estimated'
        ],
        'caliber_risk': 'USGS 澳大利亚 2025e 1,500 kt 与 IAI Oceania 2025 1,878 kt 口径不同（含国别范围、估计方法与报告企业差异），不相加、不强行闭合；不能由 Other countries 反推新西兰数值。'
    },
    {
        'id': 'rio-ar2025', 'org': 'Rio Tinto plc / Limited（法定年报）', 'tier': 'primary',
        'title': 'Rio Tinto Integrated Annual Report / Annual Report 2025',
        'published': '2026-02', 'url': U_RIO_AR25,
        'access': '官网 PDF 下载后逐页核读 p.29 / p.55 / p.58 / p.61 / p.63 / p.165 / p.180 / p.222 / p.224',
        'key_facts': [
            'p.29：Rio Tinto 权益原铝产量 2025 3,380 kt（2024 3,296，+3%）；NZAS 于 2025 Q4 恢复满产（Meridian 要求 2025-03 初至 06-15 降用电）',
            'p.29 / p.180 / p.192：2024-11-01 起 BSL 持股升至 73.5%、NZAS 升至 100%',
            'p.58 / p.61 / p.63：Tomago 现电力合同 2028 年到期前存在关闭风险；2025-12 与联邦/NSW 政府启动新能源路径讨论；Boyne 已签 2.7GW 可再生 PPA + 540MW 储能',
            'p.165 / p.208：2024 年 NZAS 签订总规模 572 MW 水电长期 PPA；Boyne 可再生项目投运后可覆盖约 80% 年均用电需求',
            'p.222 / p.224：Tomago Aluminium Joint Venture 51.55%；Boyne Smelters Limited 73.5%（联营企业）'
        ],
        'caliber_risk': '集团权益原铝产量含加拿大、冰岛等全球资产，不能当作大洋洲产量；Tomago 为 jointly controlled operation、BSL 为联营，权益口径与 100% 厂级产能必须区分。'
    },
    {
        'id': 'rio-boyne-2026', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'Rio Tinto, Queensland and Commonwealth secure long-term future for Boyne aluminium smelter at Gladstone',
        'published': '2026-03-25', 'url': U_RIO_BOYNE_DEAL,
        'access': '官网新闻稿原文核读',
        'key_facts': [
            '昆士兰州与联邦政府 10 年内至 2040 合计投入 A$2 billion；力拓已签 PPA 支撑 A$7.5 billion 新可再生与储能投资',
            'Boyne 现电力合同 2029 年到期后继续生产至至少 2040 年',
            '力拓昆士兰可再生签约超 2.8GW、储能超 600MW（Upper Calliope 1.1GW、Bungaban 1.1GW、Smoky Creek & Guthrie’s Gap 540MW/2160MWh、Lower Wonga 112MW/324MWh）',
            'BSL 股权：Rio Tinto 73.5%、YKK Aluminium 9.5%、UACJ 9.29%、Southern Cross Aluminium 7.71%；澳洲第二大铝厂'
        ],
        'caliber_risk': '公告未披露 Boyne 精确铭牌产能，仅官网资产页给「more than 500,000 tonnes」下限；政府补贴与延寿不等于新增产能吨数。'
    },
    {
        'id': 'rio-tomago-2026', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium',
        'published': '2026-08-13', 'url': U_RIO_TOMAGO,
        'access': '官网新闻稿原文核读',
        'key_facts': [
            'Tomago Aluminium 签 10 年 PPA 供电至 2038，2033 起 100% 可再生；现 AGL 合同 2028-12-31 到期',
            '至 2038 年投资 A$1.1 billion（实际值），含 A$100 million 脱碳项目；2033 年起每年减排 Scope 1+2 约 7.1 million tonnes',
            'Tomago 年产铝最高 590,000 tonnes（up to 590,000 tonnes a year），占澳大利亚年度铝产量近 40%',
            '股权：Rio Tinto 51.55%、Gove Aluminium Finance Ltd 36.05%、Norsk Hydro 12.4%'
        ],
        'caliber_risk': '「up to 590,000 tonnes」为最大年产能力；投资与减排为展望，不构成新增产能吨数或实际产量。'
    },
    {
        'id': 'rio-bellbay-2026', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'Rio Tinto, Tasmanian Government and Commonwealth Government secure the future of Bell Bay Aluminium until 2031',
        'published': '2026-10-01', 'url': U_RIO_BELLBAY,
        'access': '官网新闻稿原文核读',
        'key_facts': [
            'Hydro Tasmania 继续向 Bell Bay 供电至 2031-12-31（现协议 2026-12-31 到期）；塔州与联邦政府提供额外支持',
            'Bell Bay 100% 由 Rio Tinto 持有，1955 年投产，年产约 190,000 tonnes of aluminium a year'
        ],
        'caliber_risk': '「about 190,000 tonnes」为近似年产能/产量表述，与官网 2025 产量 189 Kt 接近；本库以近似值画柱并显式标注。'
    },
    {
        'id': 'rio-line4-2026', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'Rio Tinto signs 50MW electricity contract to support Line 4 restart in New Zealand',
        'published': '2026-11-17', 'url': U_RIO_LINE4,
        'access': '官网新闻稿原文核读',
        'key_facts': [
            '与 Contact Energy 签 3.5 年、50MW 电力协议（冬季降至 25MW），支持 Tiwai Point Line 4 重启',
            '满产后新增约 30,000 tonnes/year，使全厂恢复至约 360,000 tonnes per annum；约占力拓澳新冶炼产能 3%',
            'Line 4 重启预计 2027-10 启动、2027-12 达满产；Line 4 自 2020-04 起闲置',
            '按当时现货铝价，预计为新西兰新增约 NZ$100 million 年出口收入；双方继续谈判可覆盖至少未来二十年的长期 PPA'
        ],
        'caliber_risk': '3.0 万吨/年为官方「approximately」口径与未来规划，2027-12 才满产，不计入当前有效供给；非已实现产量。'
    },
    {
        'id': 'rio-bsl', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'Boyne Smelters Limited（官网资产页）',
        'published': '官网现行页；核读 2026-12-28', 'url': U_RIO_BSL,
        'access': 'WebFetch 原文',
        'key_facts': [
            'BSL 1982 年投产，为澳洲第二大铝厂；股权 Rio Tinto 73.5%、YKK Aluminium 9.50%、UACJ Australia 9.29%、Southern Cross Aluminium 7.71%',
            'Growth：产能由 210,000 tonnes of aluminium per year 提升至 today’s capacity of more than 500,000 tonnes of aluminium a year',
            '已签约采购 2.8GW 昆士兰可再生能源，项目投运后预计减排约 5Mtpa'
        ],
        'caliber_risk': '官网仅给「more than 500,000 tonnes」下限，无精确铭牌产能；媒体 55.5 万吨等数字不入库，不画精确产能柱。'
    },
    {
        'id': 'rio-bellbay', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'Bell Bay Aluminium（官网资产页）',
        'published': '2025 figures；核读 2026-12-28', 'url': U_RIO_BBA,
        'access': 'WebFetch 原文',
        'key_facts': [
            'Product Aluminium；2025 Production 189 Kt；100% Ownership；1955 Started',
            '运营三条 pot lines、铸造厂、炭素厂与码头'
        ],
        'caliber_risk': '189 Kt 为 2025 实际产量而非铭牌产能；本库以新闻稿「about 190,000 tonnes」近似年产能画柱并显式标注。'
    },
    {
        'id': 'rio-nzas', 'org': 'Rio Tinto plc / Limited', 'tier': 'primary',
        'title': 'NZAS（官网资产页）',
        'published': '2025 figures；核读 2026-12-28', 'url': U_RIO_NZAS,
        'access': 'WebFetch 原文',
        'key_facts': [
            'Product Aluminium；2025 Production 315 Kt；100% Ownership；1971 Started',
            '2024-05 签订 20 年电力安排，保障 Tiwai Point 未来竞争力；约 90% 产品出口'
        ],
        'caliber_risk': '315 Kt 为 2025 实际产量（当年 3 月初—6 月中旬受 Meridian 限电影响），非满产能力；满产能力以 2026-11-17 公告约 360,000 tpa 为准。'
    },
    {
        'id': 'nzas-official', 'org': 'New Zealand Aluminium Smelters Limited（NZAS）', 'tier': 'primary',
        'title': 'New Zealand\'s Aluminium Smelter（公司官网）',
        'published': '官网现行页；核读 2026-12-28', 'url': U_NZAS,
        'access': 'WebFetch 原文',
        'key_facts': [
            'Tiwai Point 为新西兰唯一原铝厂，年产 more than 335,000 tonnes，使用可再生电力；NZAS 100% owned by Rio Tinto',
            'Operational Data：337,176 Production (2023) in tonnes；1971 Commenced Production；796 Employees / 202 Contractors',
            '1971 两条 reduction lines 投产、1983 增第三条、1996 增较小的第四条（Line 4）'
        ],
        'caliber_risk': '「more than 335,000 tonnes」与 337,176 t (2023) 为常规年份表述/历史实际值，非 2025/2026 精确产量；画柱统一采用 Rio Tinto 2026-11-17 约 360,000 tpa 名义产能。'
    },
    {
        'id': 'aa-10k-2025', 'org': 'Alcoa Corporation（SEC Form 10-K）', 'tier': 'primary',
        'title': 'Alcoa Corporation 2025 Form 10-K（截至 2025-12-31）',
        'published': '2026-02', 'url': U_AA_10K,
        'access': 'SEC EDGAR 合规 User-Agent 下载原文后检索 Portland 段落',
        'key_facts': [
            'Australia Portland：Nameplate Capacity 358 (000 mtpy)；Alcoa Corporation Consolidated Capacity 197 (000 mtpy)',
            '截至 2025-12-31，Alcoa 权益内 Portland idle capacity 28,000 mtpy（总 Alcoa 合并闲置 196,000 mtpy 之一）',
            'Alcoa 持有 Portland 55%（AWAC 代表合资方管理）；2025-11 批准约 400 名 hourly employees 的三年集体协议',
            'Portland 电力：NEM 现货 + 与 AGL/Origin/Alinta 的 587 MW 固定换浮动互换至 2026-06-30；2023-08 与 2024-09 与 AGL 签九年期 587 MW 互换自 2026-07-01 生效'
        ],
        'caliber_risk': '28,000 mtpy 闲置属于 Alcoa 197 kt 合并权益口径，不能按比例折算为全厂 358 kt 闲置吨数；权益运行率≠全厂开工率。'
    },
    {
        'id': 'aa-portland-factsheet', 'org': 'Alcoa of Australia', 'tier': 'primary',
        'title': 'PORTLAND ALUMINIUM SMELTER AUSTRALIA（官方 Fact Sheet）',
        'published': '2025 数据更新版；核读 2026-12-28', 'url': U_AA_PORTLAND,
        'access': 'Alcoa 官网 PDF 下载核读',
        'key_facts': [
            'Portland 1986 年投产，合资：Alcoa of Australia 55%、CITIC 22.5%、Marubeni Aluminium Australia 22.5%；Alcoa 负责日常运营',
            'annual nameplate production capacity of 358,000 metric tons，产 22.5 kg 铝锭',
            '2025 年 Portland Aluminium Smelter 生产了接近全澳铝产量的 20%'
        ],
        'caliber_risk': '358,000 mtpy 为厂级铭牌产能；与 10-K 的 197 kt 为 Alcoa 合并权益口径，二者不可相加。'
    },
]

SOURCES_OUT = {
    'scope': '大洋洲（IAI Oceania 列覆盖的澳大利亚与新西兰原铝产区）',
    'verified_on': '2026-12-28',
    'discipline': '全部为 primary：IAI 官方导出、USGS MCS 2026、SEC 法定披露、Rio Tinto 年报与官网公告、Alcoa 官网与 NZAS 官网；媒体、券商研报与咨询机构转引（含 Boyne 55.5 万吨等未核到官方精确值的数字）一律不入库。',
    'sources': SOURCE_REGISTER,
    'storage_policy': '链接追溯模式，不保留大体积 PDF/HTML/Excel 本地副本；仅保存链接、来源元数据、关键数值摘录与口径说明。',
}

EXCERPTS = [
    '# 大洋洲一手来源关键段落逐字摘录（核读日 2026-12-28）',
    '',
    '## 一、来源登记',
    '',
    '见同目录 `source_register.json`（13 条，全部 primary）。所有图表与核对表数值均可点击原文链接追溯；本目录不保存大体积原始文件副本。',
    '',
    '## 二、逐字摘录',
    '',
    '### IAI 官方 Includes 与月度导出',
    '> Oceania：Australia, New Zealand（无 ** 未报告国）',
    '',
    '> 月度原值（kt）：2025 全年 157, 143, 158, 154, 157, 154, 158, 160, 156, 163, 156, 162（合计 1,878）；2026 1—11 月 164, 144, 159, 156, 161, 159, 166, 164, 161, 164, 160（合计 1,758）。',
    '',
    '> One asterisk * indicates revised; two asterisks ** indicates not reported to IAI (Estimated Unreported)。',
    '',
    '### USGS MCS 2026 Aluminum（核心表）',
    '> Australia | Smelter production 1,570 / 1,500 | Yearend capacity 1,730 / 1,730（2024 / 2025e，kt）',
    '',
    '> Other countries | 6,680 / 7,000 | 10,500 / 11,000；World total (rounded) | 72,800 / 74,000 | 78,800 / 79,700；e = Estimated。新西兰未单列。',
    '',
    '### Rio Tinto Annual Report 2025（p.29 / p.58 / p.61 / p.165 / p.180 / p.222 / p.224）',
    '> Aluminium production (\'000 tonnes — Rio Tinto share) 3,380 (2025) / 3,296 (2024), 3%',
    '',
    '> The YoY increase in production reflected increased ownership interests in Boyne Smelters from 59.4% to 71% effective 1 October and further to 73.5% from 1 November 2024, and Tiwai Point Smelter from 79.4% to 100% effective 1 November 2024. New Zealand Aluminium Smelter (NZAS) returned to full production rates in Q4 following the call from Meridian Energy to reduce electricity usage from early March to 15 June 2025.',
    '',
    '> Earlier this year, we announced that Tomago faced the risk of closure before 2030 due to challenges in securing a competitive energy solution after its current electricity contract expires. Following constructive engagement, Tomago Aluminium has welcomed a joint announcement by the federal and New South Wales Governments to explore a new pathway for reliable, long-term, and competitively-priced energy beyond 2028.',
    '',
    '> In December 2025 we announced that Tomago was engaging with the federal and New South Wales governments to support the provision of an internationally competitive energy supply for the smelter.',
    '',
    '> In 2024, our New Zealand Aluminium Smelters signed long term PPAs with electricity generators for a total of 572 MW of hydroelectricity.',
    '',
    '> Tomago Aluminium Joint Venture — Aluminium smelting — Group interest 51.55%；Boyne Smelters Limited (associate) — Australia Aluminium smelting — 73.5%',
    '',
    '### Rio Tinto 2026-03-25：Boyne 长期电力协议',
    '> The Queensland and Commonwealth Governments will invest a combined A$2 billion over 10 years to 2040 ... ensures Boyne Smelters Limited ... will continue aluminium production beyond the completion of its current power contract in 2029, through to at least 2040.',
    '',
    '> BSL is owned by Rio Tinto (73.5%), YKK Aluminium (9.5%), UACJ (9.29%) and Southern Cross Aluminium (7.71%). ... Rio Tinto has contracted more than 2.8GW of new renewable energy and more than 600MW storage capacity from five projects since January 2024.',
    '',
    '### Rio Tinto 2026-08-13：Tomago 长期电力协议',
    '> Tomago Aluminium will enter into a 10-year power purchase agreement (PPA) for electricity supply to the smelter through to 2038, with the power to be supplied by 100 per cent renewable sources from 2033. The PPA will begin following the 31 December 2028 expiry of the current electricity contract.',
    '',
    '> Tomago Aluminium will support the new agreement with A$1.1 billion (in real terms) of investment in the smelter between now and 2038, including A$100 million for decarbonisation initiatives. ... reduce the smelter\'s Scope 1 and 2 operating carbon emissions by 7.1 million tonnes per year.',
    '',
    '> Tomago Aluminium Company is Australia\'s largest aluminium smelter, producing up to 590,000 tonnes of aluminium a year – almost 40 per cent of Australia\'s annual aluminium production. ... owned by Rio Tinto (51.55 per cent), Gove Aluminium Finance Ltd (36.05 per cent) and Norsk Hydro (12.4 per cent).',
    '',
    '### Rio Tinto 2026-10-01：Bell Bay 延至 2031',
    '> Hydro Tasmania will continue supplying electricity to Bell Bay Aluminium until 31 December 2031, and the Australian and Tasmanian Governments will provide additional support ... Bell Bay Aluminium is 100% owned by Rio Tinto and began operating in 1955 ... produces about 190,000 tonnes of aluminium a year. Bell Bay\'s current power supply arrangement with Hydro Tasmania ends on 31 December 2026.',
    '',
    '### Rio Tinto 2026-11-17：Tiwai Point Line 4 重启',
    '> Rio Tinto will restart additional smelting capacity at the Tiwai Point aluminium smelter in New Zealand, following the signing of a three-and-a-half year, 50MW electricity agreement [with Contact Energy].',
    '',
    '> Once fully operational, the restart is expected to increase aluminium production by approximately 30,000 tonnes per year. This restores the smelter to its production capacity of approximately 360,000 tonnes per annum, adding approximately three percent smelting capacity across the company\'s Australia and New Zealand operations.',
    '',
    '> The Line 4 restart is expected to commence in October 2027, following operational preparations and commissioning activities, with full production expected by December 2027. The contract is structured to reduce supply to 25MW over winter months ... Line 4 has been idle since April 2020.',
    '',
    '### Rio Tinto 官网资产页',
    '> Boyne Smelters Limited：A series of multimillion dollar investments increased its capacity from 210,000 tonnes of aluminium per year to today\'s capacity of more than 500,000 tonnes of aluminium a year.',
    '',
    '> Bell Bay Aluminium：Product Aluminium / 189 Kt Production / 100% Ownership / 1955 Started（2025 figures）',
    '',
    '> NZAS：Product Aluminium / 315 Kt Production / 100% Ownership / 1971 Started（2025 figures）',
    '',
    '### NZAS 官网',
    '> Each year the smelter produces more than 335,000 tonnes of the world\'s purest aluminium using electricity from renewable sources. ... NZAS is 100% owned by Rio Tinto.',
    '',
    '> Operational Data：796 Employees / 202 Contractors / 337,176 Production (2023) in tonnes / 1971 Commenced Production',
    '',
    '### Alcoa Corporation 2025 Form 10-K（SEC EDGAR）',
    '> Australia Portland：Nameplate Capacity 358 (000 mtpy)；Alcoa Corporation Consolidated Capacity 197 (000 mtpy)',
    '',
    '> As of December 31, 2025, Alcoa had approximately 196,000 mtpy of idle smelting capacity relative to total Alcoa consolidated capacity of 2,645,000 mtpy. The idle capacity includes: ... 28,000 mtpy at the Portland smelter ...',
    '',
    '> Australia Portland This smelter purchases power from the National Electricity Market (NEM) variable spot market in the state of Victoria and has fixed-for-floating swap contracts with AGL Hydro Partnership, Origin Energy Electricity Limited, and Alinta Energy CEA Trading Pty Ltd, for a combined 587 MW that expire on June 30, 2026. In August 2023 and September 2024, the smelter entered into nine-year fixed-for-floating swap contracts with AGL Hydro Partnership for a combined 587 MW effective July 1, 2026.',
    '',
    '> 55% interest in the Portland, Australia smelter that AWAC manages on behalf of the joint venture partners',
    '',
    '### Alcoa Portland Fact Sheet',
    '> Portland Aluminium opened in 1986 and is a joint venture between Alcoa of Australia (55%), CITIC (22.5%) and Marubeni Aluminium Australia (22.5%). ... The smelter has an annual nameplate production capacity of 358,000 metric tons ... In 2025 ... Portland Aluminium Smelter in Victoria produced nearly 20 per cent of the nation\'s aluminium.',
    '',
    '## 三、明确的数据缺口（不填精确数字）',
    '',
    '- **Boyne Smelters 精确铭牌产能**：Rio Tinto 官网资产页仅载「today\'s capacity of more than 500,000 tonnes of aluminium a year」，2026-03-25 协议公告未给吨数；行业/媒体 55.5 万吨等口径不入库，不画精确产能柱，也不把「>50.0」当成 50.0 加入柱高。',
    '- **USGS 新西兰条目**：MCS 2026 未单列新西兰，全部进入 Other countries；不为凑图反推新西兰年末产能，厂级数值改用 Rio Tinto/NZAS 官方公告。',
    '- **IAI 区域产量与 USGS 澳大利亚差异**：IAI Oceania 2025 1,878 kt 包含澳大利亚与新西兰；USGS 2025e Australia 1,500 kt + NZAS 官网 2025 315 Kt = 1,815 kt，仍差 63 kt。两者国别范围、企业报告与估计方法不同，按纪律并列展示、不强行闭合。',
    '- **Portland 权益闲置折算全厂**：Alcoa 10-K 的 28,000 mtpy 闲置为 Alcoa 197 kt 合并权益口径，不按比例折算至 358 kt 厂级铭牌；仅计算 Alcoa 权益运行率并显式标注。',
    '- **区域年度产量预测（planOut）**：未核到免费公开的官方机构对大洋洲未来原铝年度产量吨数预测序列；Tiwai Point Line 4 的 +3.0 万吨/年为单厂官方规划产能，非区域年度产量预测，planOut 保持空态。',
    '',
]

OC = {
    'name': '大洋洲',
    'iaiCol': 'Oceania',
    'metricId': 'os.supply.output.oceania',
    'lead': '按 IAI「Oceania」列覆盖的澳大利亚与新西兰整合原铝产能、产量与规划，配套 IAI 月度走势、USGS 澳大利亚官方锚点、公司披露运行比例与事件时间线。2026 年大洋洲主线是澳新四大冶炼厂（Tomago、Boyne、Bell Bay、Tiwai Point）陆续锁定 2028/2029/2026 年后的长期电力，以及 2026-11-17 力拓签署 50MW 协议重启 Tiwai Point Line 4（+3.0 万吨/年，2027-12 满产）。全部数值来自 IAI、USGS、SEC 法定披露、力拓年报与官网公告、Alcoa 官网与 NZAS 官网，来源链接在页面下方来源墙与折叠核对表中逐条可点开（核对日 2026-12-28）。',
    'capChartNote': '仅画有官方一手厂级吨数的四厂：澳大利亚 Tomago 59.0（Rio Tinto 2026-08-13 公告，最高年产 590,000 t）、Portland 35.8（Alcoa 10-K / Fact Sheet，358,000 mtpy 铭牌）、Bell Bay ≈19.0（Rio Tinto 2026-10-01 公告「about 190,000 tonnes」近似值），新西兰 Tiwai Point 36.0（Rio Tinto 2026-11-17 公告「approximately 360,000 tonnes per annum」，其中 Line 4 闲置约 3.0）。四厂合计 149.8 万吨/年，不代表大洋洲总产能，也不等于 IAI 区域产量。澳洲第二大厂 Boyne Smelters 官网仅给「more than 500,000 tonnes」下限、无精确铭牌产能，不画精确柱。',
    'monthlyNote': '月份（2025 年各月 → 2026 年 1—11 月；来源：IAI 官方月度导出 Oceania 列）',
    'kpis': [
        {
            'label': 'IAI 大洋洲产量（2026 年 1—11 月）', 'value': '175.8', 'unit': '万吨',
            'sub': '同比 +2.45%（上年同期 171.6 万吨）；2025 全年 187.8 万吨；现行 Includes 表无 ** 未报告国',
            'url': U_IAI
        },
        {
            'label': 'USGS 澳大利亚年末产能 / 2025e 产量', 'value': '173.0', 'unit': '万吨',
            'sub': 'USGS MCS 2026：2025e 产量 150.0 万吨（本库自算利用率 86.7%）；2024 产量 157.0 / 产能 173.0；新西兰未单列',
            'url': U_USGS
        },
        {
            'label': 'Tomago 最高年产能力', 'value': '59.0', 'unit': '万吨/年',
            'sub': 'Rio Tinto 2026-08-13：占澳大利亚年度铝产量近 40%；10 年 PPA 至 2038（2033 起 100% 可再生），现 AGL 合同 2028-12-31 到期',
            'url': U_RIO_TOMAGO
        },
        {
            'label': 'Tiwai Point Line 4 规划复产', 'value': '+3.0', 'unit': '万吨/年',
            'sub': 'Rio Tinto 2026-11-17：50MW/3.5 年 Contact Energy 协议；2027-10 启动、2027-12 满产，全厂恢复约 36.0 万吨/年',
            'url': U_RIO_LINE4
        },
    ],
    'monthly': monthly,
    'usgsCompare': [
        {
            'country': '澳大利亚', 'cap': 173.0, 'out': 150.0,
            'note': 'USGS MCS 2026 同表：2025e 产量 1,500 kt、年末产能 1,730 kt；2024 产量 1,570 kt、年末产能 1,730 kt。本库自算 2025e 利用率 86.7%。新西兰未单列，进入 Other countries。IAI Oceania 2025 1,878 kt 含澳新，口径不同不强行闭合。',
            'url': U_USGS
        }
    ],
    'usgsAxisNote': 'USGS MCS 2026 仅单列澳大利亚（2025e 产量 150.0 / 年末产能 173.0 万吨）；新西兰未单列，进入 Other countries，不反推',
    'planBars': [
        {
            'label': 'Tiwai Point Line 4 重启（新西兰，+3.0）',
            'v': TAP_RESTART, 'kind': 'ongoing', 'tag': '2027-10 启动',
            'note': 'Rio Tinto 2026-11-17：与 Contact Energy 签 3.5 年 50MW 过渡电力协议（冬季降至 25MW），重启自 2020-04 闲置的 Line 4；满产后新增约 30,000 tpa，使 Tiwai Point 全厂恢复至约 360,000 tpa，预计 2027-10 启动、2027-12 满产。双方继续谈判可覆盖至少二十年的长期 PPA，尚不计入当前有效供给。',
            'url': U_RIO_LINE4
        }
    ],
    'planLegend': [
        {'k': 'done', 'color': '#0d9488', 'label': '已兑现'},
        {'k': 'ongoing', 'color': '#0284c7', 'label': '已签协议 / 待投产'},
        {'k': 'cond', 'color': '#d97706', 'label': '条件性规划'},
    ],
    'planAxisNote': '大洋洲唯一有官方吨数的规划项目：Tiwai Point Line 4 重启 +3.0 万吨/年（2027-12 满产）；长期电力延寿协议不构成新增产能',
    'progressBars': [
        {
            'label': 'Bell Bay 2025 产量÷约数产能', 'short': 'Bell Bay · 189/≈190 kt', 'v': 99.5,
            'period': '2025（自然年）', 'tag': '2025 本库自算', 'color': '#0d9488',
            'legend': 'Bell Bay · 189/≈190 kt（本库自算）',
            'note': 'Rio Tinto 官网 Bell Bay 资产页：2025 Production 189 Kt、100% Ownership；2026-10-01 公告：produces about 190,000 tonnes of aluminium a year。99.5% 为本库以实际产量÷近似年产能自算，非官方开工率；分母为约数存在误差。',
            'org': 'Rio Tinto（官网资产页 + 2026-10-01 公告）', 'url': U_RIO_BBA
        },
        {
            'label': 'Portland Alcoa 权益运行率', 'short': 'Portland · (197−28)/197 kt（Alcoa 权益）', 'v': 85.8,
            'period': '2025-12-31 时点', 'tag': '2025 本库自算', 'color': '#0284c7',
            'legend': 'Portland · (197−28)/197 kt（Alcoa 权益运行率）',
            'note': 'Alcoa 2025 Form 10-K：Portland 名义 358 kt、Alcoa 合并权益 197 kt，截至 2025-12-31 Alcoa 权益内闲置 28,000 mtpy。85.8% 为本库以 (197−28)/197 自算的 Alcoa 权益运行率，不是全厂 358 kt 开工率，也不按比例折算全厂闲置吨数。',
            'org': 'Alcoa Corporation（SEC Form 10-K）', 'url': U_AA_10K
        },
        {
            'label': 'NZAS 2025 产量÷重启后名义产能', 'short': 'NZAS · 315/360 kt', 'v': 87.5,
            'period': '2025（自然年）', 'tag': '2025 本库自算', 'color': '#d97706',
            'legend': 'NZAS · 315/360 kt（本库自算）',
            'note': 'Rio Tinto 官网 NZAS 资产页：2025 Production 315 Kt；2026-11-17 公告：全厂恢复后约 360,000 tpa。87.5% 为本库自算，分母含 2020-04 起闲置的 Line 4（重启预计 2027-12 满产），且 2025 年 3 月初—6 月中旬受 Meridian Energy 降用电要求影响，非官方开工率。',
            'org': 'Rio Tinto（官网 NZAS 页 + 2026-11-17 公告）', 'url': U_RIO_NZAS
        },
    ],
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '按 IAI Oceania 覆盖国家整合澳大利亚 Tomago、Portland、Bell Bay 与新西兰 Tiwai Point 的官方一手厂级装机/年产能力（万吨/年）；澳洲第二大厂 Boyne 官网仅给「>50.0 万吨/年」下限、无精确铭牌，不画精确柱，口径说明见下方。',
        'capChartTitle': '澳大利亚与新西兰原铝产能结构（万吨/年）',
        'capChartSub': '单位：万吨/年；澳大利亚 Tomago 59.0 + Portland 35.8 + Bell Bay ≈19.0 = 113.8；新西兰 Tiwai Point 36.0（其中 Line 4 闲置约 3.0）；Boyne >50.0 未计入',
        'sec2Lead': '左图为 IAI 官方月度原铝产量走势（2025 全年 187.8 → 2026 1—11 月 175.8，同比 +2.45%）；右图为 USGS MCS 2026 澳大利亚官方年末产能 vs 产量对照（新西兰未单列，不反推）。',
        'monthChartTitle': 'IAI 大洋洲月度原铝产量与同比（万吨）',
        'monthChartSub': '实线 2026 / 虚线 2025，柱为当月值；同比为右轴（跌绿涨红）',
        'usgsChartTitle': 'USGS 官方年末产能 vs 产量对照（澳大利亚）',
        'usgsChartSub': 'USGS MCS 2026 单列澳大利亚（2025e 产量 150.0 / 年末产能 173.0 万吨）；新西兰进入 Other countries，不反推',
        'planChartTitle': '规划 / 复产项目分级（万吨/年）',
        'planChartSub': 'Tiwai Point Line 4 重启 +3.0 万吨/年（2027-10 启动、2027-12 满产）；四大冶炼厂长期电力协议为延寿保障，不折算新增产能吨数',
        'powerChartTitle': '官方披露运行比例（本库自算，%）',
        'powerChartSub': 'Bell Bay 近似产能利用率、Portland Alcoa 权益运行率与 NZAS 名义产能利用率定义不同，不可横比',
        'capPolicyTitle': '规划建设或减少产能：新闻与政策影响表',
        'capPolicyLead': '长期电力协议、复产规划与限电/闲置事件的逐条官方证据；无官方精确产能吨数的事件数字列记「—」，不参与加总。',
        'timelineTitle': '事件时间线',
        'timelineLead': '按时间倒序记录 IAI 统计、USGS 官方锚点与 Rio Tinto / Alcoa / NZAS 的公告和年报。',
        'sourceTitle': '来源链接墙（一手可点开）',
        'sourceLead': '以下 13 条全部为官方统计、SEC 法定披露或公司官网/年报原文，均已在数据库 source 表登记并附可点击链接。',
        'caliberTitle': '口径与来源核对',
        'routeTitle': '可追溯方式说明',
        'ruleTitle': '落库与链接追溯纪律',
    },
    'boxTitles': {
        'capCaliber': '现有产能口径要点（四厂闭合、Boyne 下限与 USGS 差异）',
        'outCaliber': '月度产量口径要点（IAI 自然年、USGS 与 NZAS 口径隔离）',
        'usgsCaliber': '为什么 USGS 对照图只有澳大利亚一列？',
        'planCaliber': '规划与延寿口径要点（仅 Line 4 有官方吨数）',
        'powerCaliber': '三条运行比例口径要点（定义不同，不可横比）',
    },
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '正常运营 / 在产'},
        {'k': 'capIdle', 'color': '#d97706', 'label': '停产闲置（Line 4 待重启）'},
    ],
    'capAxisNote': '厂级一手装机/年产能力（万吨/年；Tomago 59.0、Portland 35.8、Bell Bay ≈19.0、Tiwai Point 36.0 含闲置 3.0；Boyne 官网仅给 >50.0 下限不画）',
    'capPolicyNoteText': '加总说明：数字列可直接复制到 Excel 求和（单元格内无中文单位，正数=产能增加/复产方向、负数=停产/闲置/关停方向）。本区仅 Tiwai Point Line 4 重启有官方精确吨数（+3.0 万吨/年，2027-12 满产）；Boyne / Tomago / Bell Bay / Portland 的长期电力协议与延寿安排均未披露新增产能吨数，数字列记「—」，分组小计显示「—」而非 0。Boyne「>50.0」下限与媒体 55.5 万吨口径不折算进本表。',
    'capByCountry': True,
    'route': [
        '按你的要求，本地不保留大体积原始 PDF / HTML / Excel 副本；每条数据均附官方或公司原始网页/PDF 链接（图表口径说明、来源链接墙、数据库 source.url 三处一致），点击即可在线打开原文核对。',
        '本地仅保留轻量级核对台账：数据库/data/raw/oceania/source_register.json（机构、标题、发布日期、获取方式、URL、关键数值与原文短句、口径风险）与 verified_web_excerpts.md（关键段落逐字摘录与数据缺口说明），配合 regions.js 的 caliber 字段交叉核对。',
        '一手路径：IAI 官方月度导出（区域产量与 Includes 表）→ USGS MCS 2026（澳大利亚锚点与新西兰未单列确认）→ Rio Tinto 2025 年报与 2026 年四份官方电力/重启公告 → Rio Tinto 澳洲/新西兰资产页、NZAS 官网与 Alcoa 10-K / Fact Sheet（厂级产能、权益与电力合同）。',
    ],
    'planOutNote': '暂无免费公开的官方机构对大洋洲未来原铝年度产量的吨数预测序列（商业机构付费预测无法公开核验原始序列，券商与媒体转引不符合信源纪律）。Tiwai Point Line 4 重启 +3.0 万吨/年、Bell Bay 供电延至 2031 与 Tomago PPA 至 2038 均为单厂公告，不是区域年度产量预测，故 planOut 保持空态。',
    'caliber': [
        '本列为 IAI 区域报告产量，不含「Estimated Unreported to IAI」单列估计；现行 Includes 表中大洋洲两国（Australia, New Zealand）均无 ** 未报告标记。',
        '官方原始单位 kt（千吨），本库 ÷10 换算万吨；区域列随成员补报可能修订。',
    ],
    'capCaliber': [
        '国家覆盖：IAI 官网 Includes 表明确 Oceania = Australia, New Zealand，无 ** 未报告国。IAI 免费公开数据只有区域月度产量，没有分国产能；USGS MCS 2026 单列澳大利亚年末产能 1,730 kt，新西兰进入 Other countries，不能反推分国年末产能。',
        '澳大利亚 Tomago 59.0 万吨/年：Rio Tinto 2026-08-13 公告「producing up to 590,000 tonnes of aluminium a year – almost 40 per cent of Australia\'s annual aluminium production」，为澳大利亚最大铝厂；股权 Rio Tinto 51.55%、Gove Aluminium Finance 36.05%、Norsk Hydro 12.4%（Rio Tinto 2025 年报 p.222 列作 joint operation）。「up to」为最大年产能力，非 2025 实际产量。',
        '澳大利亚 Portland 35.8 万吨/年：Alcoa 2025 Form 10-K 与官网 Fact Sheet 均载 Nameplate Capacity 358 (000 mtpy)；股权 Alcoa of Australia 55%（10-K 载 Alcoa 持有 55%）、CITIC 22.5%、Marubeni Aluminium Australia 22.5%；10-K 另载 Alcoa Corporation Consolidated Capacity 197 kt 及截至 2025-12-31 权益内闲置 28 kt（权益口径，不折算全厂）。',
        '澳大利亚 Bell Bay ≈19.0 万吨/年：Rio Tinto 2026-10-01 公告「produces about 190,000 tonnes of aluminium a year」，官网资产页载 2025 产量 189 Kt、100% Ownership；19.0 为近似年产能/产量口径，已显式标注「≈」。',
        '新西兰 Tiwai Point 36.0 万吨/年：Rio Tinto 2026-11-17 公告「restores the smelter to its production capacity of approximately 360,000 tonnes per annum」，其中 Line 4 自 2020-04 闲置、重启后新增约 30,000 tpa，故本图拆为运行 33.0 + 闲置 3.0（均为官方「approximately」口径）。NZAS 100% 由 Rio Tinto 持有（2024-11-01 完成收购 Sumitomo 剩余 20.64%）。',
        '澳大利亚 Boyne Smelters 不画精确柱：Rio Tinto 官网资产页载产能由 210,000 tpa 增至「today\'s capacity of more than 500,000 tonnes of aluminium a year」，2026-03-25 公告未给铭牌吨数；行业/媒体 55.5 万吨等数字不入库，亦不把「>50.0」当 50.0 计入柱高。股权 Rio Tinto 73.5%、YKK 9.5%、UACJ 9.29%、Southern Cross 7.71%（年报 p.224 列作 associate）。',
        '口径不可强行闭合：四厂画柱合计 149.8（澳大利亚 113.8 + 新西兰 36.0），加上 Boyne >50.0 后澳大利亚四厂 >163.8，与 USGS 澳大利亚 2025e 年末产能 173.0 仍有差异；Boyne 缺精确铭牌、Bell Bay 与 Tiwai Point 为约数，故并列展示而非凑数等式。',
    ],
    'outCaliber': [
        'IAI Oceania 官方月度序列为向 IAI 报告企业的液态原铝产量（不含合金添加剂与再生铝），单位 kt ÷10 换算万吨；最新月份 2026-11。2025 全年 187.8 万吨（同比 +0.81%），2026 年 1—11 月 175.8 万吨（上年同期 171.6 万吨，同比 +2.45%），11 月 16.0 万吨（同比 +2.56%）。',
        'USGS 澳大利亚 2025e 产量 150.0 万吨（1,500 kt）显著低于 IAI Oceania 2025 187.8 万吨；即使加上 Rio Tinto 官网 NZAS 2025 产量 31.5 万吨，合计 181.5 万吨仍差 6.3 万吨。差异源于国别覆盖范围、报告企业与估计方法不同，按纪律并列呈现、不强行对齐或反推。',
        '自然年与公司财年/权益口径隔离：IAI 与 USGS 均为自然年；Rio Tinto 2025 年报 p.29 的 3,380 kt 为集团全球权益原铝产量（含加拿大、冰岛等），不是大洋洲产量；Alcoa 10-K 的 197 kt 为 Portland 的 Alcoa 合并权益口径，不与厂级 358 kt 相加。NZAS 2025 315 Kt 受 2025-03 初至 06-15 Meridian 降用电要求影响，Q4 已恢复满产。',
    ],
    'usgsCaliber': [
        'USGS National Minerals Information Center 的 Mineral Commodity Summaries（MCS 2026，2026-02，公共领域）提供各国同表「2025e 冶炼产量 vs 2025e 年末产能」。本库沿用其作独立官方锚点：核心表仅单列 Australia（2024 产量 1,570 / 2025e 1,500 kt；年末产能 1,730 / 1,730 kt），本库 ÷10 换算为 157.0 / 150.0 与 173.0 / 173.0 万吨，自算 2025e 利用率 86.7%。',
        '新西兰未在该表单列，全部进入 Other countries（2024 6,680 / 2025e 7,000 kt 产量；10,500 / 11,000 kt 年末产能，为全球多地区合计）。因此 USGS 对照图只画澳大利亚一列，不为凑图反推新西兰年末产能；新西兰厂级产能改由 Rio Tinto/NZAS 官方公告登记。',
    ],
    'planCaliber': [
        '唯一有官方吨数的规划产能项目是 Tiwai Point Line 4 重启：Rio Tinto 2026-11-17 与 Contact Energy 签 3.5 年 50MW 过渡电力协议（冬季降至 25MW），重启自 2020-04 闲置的 Line 4，满产后新增约 30,000 tpa（+3.0 万吨/年），全厂恢复至约 360,000 tpa；预计 2027-10 启动、2027-12 达满产。双方仍在谈判可覆盖至少二十年的长期 PPA。',
        '四大厂的长期电力协议均属「延寿 / 保障现有产能」，不构成新增产能吨数：Boyne 2026-03-25 昆士兰与联邦政府 10 年至 2040 合计投入 A$2 billion，现合同 2029 到期后至少延至 2040；Tomago 2026-08-13 签 10 年 PPA 至 2038（2033 起 100% 可再生，现 AGL 合同 2028-12-31 到期，至 2038 投资 A$1.1 billion 含 A$100 million 脱碳，2033 年起年减排 Scope 1+2 7.1 Mt）；Bell Bay 2026-10-01 Hydro Tasmania 供电延至 2031-12-31（现协议 2026-12-31 到期）；Portland 依 Alcoa 10-K 自 2026-07-01 起签九年期 587 MW 固定换浮动电力互换。',
        '上述投资额、减排量与政府补贴均不折算为产能吨数；媒体关于 Tomago A$8bn 一揽子援助或 Boyne 55.5 万吨铭牌的口径未作为本库数值来源。',
    ],
    'powerCaliber': [
        '本区右下槽位画「本库自算运行比例」而非电价，三条定义、期间与权益口径不同，仅并列展示、不可横向比较或求均值：',
        '① Bell Bay 99.5% = 2025 实际产量 189 Kt ÷ 官方「about 190,000 tonnes」近似年产能（分母为约数，存在误差）；② Portland 85.8% = (197−28)/197，为 Alcoa 合并权益口径下截至 2025-12-31 的运行率，非 358 kt 厂级开工率；③ NZAS 87.5% = 2025 实际产量 315 Kt ÷ 2026-11-17 公告约 360 Kt 名义产能，分母含自 2020-04 闲置的 Line 4，且 2025 年 3 月初—6 月中旬受限电影响。',
        '与欧洲（Eurostat 统一档位含税工业电价）、GCC（槽台数重启比例）、北美（USGS 同表产能利用率）、南美（权益运行比例 / 财年装机利用率 / 厂级产量÷产能）、非洲（Hillside 产量÷产能与 Mozal 指引达成率）亦不可横比。',
        '电力合同背景（不折算为单厂电价）：Tomago 10 年 PPA 至 2038 且 2033 起 100% 可再生；Boyne 力拓已签昆士兰超 2.8GW 可再生 + 超 600MW 储能；Bell Bay Hydro Tasmania 供电至 2031；NZAS 2024 年签 572 MW 水电长期 PPA；Portland 587 MW 九年期固定换浮动互换自 2026-07-01 生效。',
    ],
    'sourceGroups': [
        {
            'group': '官方统计（IAI / USGS）',
            'items': [
                {'label': 'IAI Primary Aluminium Production（Oceania Includes 表与月度导出）', 'url': U_IAI},
                {'label': 'USGS MCS 2026 铝分册（澳大利亚 1,500 / 1,730 kt；新西兰未单列）', 'url': U_USGS},
            ]
        },
        {
            'group': 'Rio Tinto 法定年报与 2026 年官方公告',
            'items': [
                {'label': 'Rio Tinto Annual Report 2025（p.29 / p.58 / p.165 / p.222 / p.224）', 'url': U_RIO_AR25},
                {'label': 'Boyne 长期电力协议：政府 A$2bn 至 2040（2026-03-25）', 'url': U_RIO_BOYNE_DEAL},
                {'label': 'Tomago 10 年 PPA 至 2038 / 590,000 tpa（2026-08-13）', 'url': U_RIO_TOMAGO},
                {'label': 'Bell Bay 供电延至 2031 / 约 190,000 tpa（2026-10-01）', 'url': U_RIO_BELLBAY},
                {'label': 'Tiwai Point Line 4 重启：50MW / +30,000 tpa（2026-11-17）', 'url': U_RIO_LINE4},
            ]
        },
        {
            'group': 'Rio Tinto 官网资产页与 NZAS 官网',
            'items': [
                {'label': 'Boyne Smelters Limited（官网：>500,000 tpa 下限）', 'url': U_RIO_BSL},
                {'label': 'Bell Bay Aluminium（官网：2025 产量 189 Kt）', 'url': U_RIO_BBA},
                {'label': 'NZAS（官网：2025 产量 315 Kt）', 'url': U_RIO_NZAS},
                {'label': 'NZAS 公司官网（Tiwai Point 唯一新西兰原铝厂，2023 产量 337,176 t）', 'url': U_NZAS},
            ]
        },
        {
            'group': 'Alcoa 法定披露与官网',
            'items': [
                {'label': 'Alcoa 2025 Form 10-K（SEC：Portland 358 / 197 / 闲置 28 kt）', 'url': U_AA_10K},
                {'label': 'Alcoa Portland Aluminium Smelter Fact Sheet（358,000 mtpy 铭牌）', 'url': U_AA_PORTLAND},
            ]
        },
    ],
    'curCap': [
        {
            'country': '澳大利亚', 'company': 'Tomago Aluminium（力拓 51.55% / Gove 36.05% / Hydro 12.4%）',
            'built': '59.0', 'builtNum': 59.0,
            'operating': '澳大利亚最大铝厂，最高年产 590,000 t、约占全澳产量近 40%；2028 年电力合同到期风险已由 2026-08-13 十年 PPA 化解',
            'opNum': None, 'capRun': 59.0, 'capRestart': 0, 'capIdle': 0,
            'status': '绿段 59.0 = 官方「up to 590,000 tonnes of aluminium a year」最大年产能力；2026-08-13 十年 PPA 至 2038（2033 起 100% 可再生），A$1.1bn 投资为存量改造非新增产能。',
            'caliber': 'Rio Tinto 2026-08-13 公告 Additional information；股权 Rio Tinto 51.55% / Gove Aluminium Finance Ltd 36.05% / Norsk Hydro 12.4%；Rio Tinto 2025 年报 p.222 列作 joint operation。非 2025 实际产量。',
            'asof': '2026-08-13（公告）', 'url': U_RIO_TOMAGO
        },
        {
            'country': '澳大利亚', 'company': 'Portland Aluminium（Alcoa 55% / CITIC 22.5% / Marubeni 22.5%）',
            'built': '35.8', 'builtNum': 35.8,
            'operating': '2025 年产接近全澳铝产量 20%；Alcoa 权益内截至 2025-12-31 闲置 28 kt（不折算全厂）',
            'opNum': None, 'capRun': 35.8, 'capRestart': 0, 'capIdle': 0,
            'status': '绿段 35.8 = 10-K 与 Fact Sheet 一致载 358,000 mtpy 厂级铭牌；Alcoa 合并权益 197 kt 与权益内闲置 28 kt 单列说明，不折算至厂级色段。',
            'caliber': 'Alcoa 2025 Form 10-K：Australia Portland Nameplate Capacity 358 (000 mtpy)、Alcoa Corporation Consolidated Capacity 197 (000 mtpy)、截至 2025-12-31 Portland idle 28,000 mtpy（Alcoa 权益口径内）；Fact Sheet：Alcoa of Australia 55%、CITIC 22.5%、Marubeni 22.5%，1986 年投产。',
            'asof': '2025-12-31（10-K）', 'url': U_AA_10K
        },
        {
            'country': '澳大利亚', 'company': 'Rio Tinto Bell Bay Aluminium（100% 持有）',
            'built': '≈19.0', 'builtNum': 19.0,
            'operating': '2025 实际产量 189 Kt；Hydro Tasmania 供电安排已延至 2031-12-31',
            'opNum': None, 'capRun': 19.0, 'capRestart': 0, 'capIdle': 0,
            'status': '绿段 ≈19.0 = 2026-10-01 公告「about 190,000 tonnes of aluminium a year」近似值，非精确铭牌；本库按 189/≈190 自算 99.5%，非官方开工率。',
            'caliber': 'Rio Tinto 2026-10-01 公告：100% owned by Rio Tinto、1955 年投产、produces about 190,000 tonnes of aluminium a year；官网资产页：2025 Production 189 Kt、100% Ownership、三条 pot lines。',
            'asof': '2026-10-01（公告）/ 2025（产量）', 'url': U_RIO_BELLBAY
        },
        {
            'country': '新西兰', 'company': 'New Zealand Aluminium Smelters / Tiwai Point（力拓 100% 持有）',
            'built': '≈36.0', 'builtNum': 36.0,
            'operating': '2025 实际产量 315 Kt（3 月初—6 月中旬受 Meridian 降用电影响，Q4 恢复满产）；Line 4 自 2020-04 闲置、计划 2027-12 满产重启',
            'opNum': None, 'capRun': 33.0, 'capRestart': 0, 'capIdle': 3.0,
            'status': '绿段 33.0 + 橙段 3.0 = 36.0（官方 approximately 360,000 tpa）；橙段为自 2020-04 闲置的 Line 4，2026-11-17 签 50MW/3.5 年协议重启，新增约 30,000 tpa，2027-10 启动、2027-12 满产。',
            'caliber': 'Rio Tinto 2026-11-17 公告：approximately 30,000 tonnes per year、approximately 360,000 tonnes per annum、Line 4 idle since April 2020；官网 NZAS 资产页：2025 Production 315 Kt、100% Ownership；NZAS 官网：>335,000 t/年、2023 产量 337,176 t、四条 reduction lines。',
            'asof': '2026-11-17（公告）/ 2025（产量）', 'url': U_RIO_LINE4
        },
    ],
    'curOut': [
        {
            'metric': '大洋洲区域合计（IAI Oceania）', 'country': '大洋洲', 'period': '2025', 'pkey': '2025', 'ptype': '年度(月加总)',
            'value': '187.8', 'num': 187.8, 'unit': '万吨',
            'caliber': '本库按 IAI 官方 CSV 月度原值加总 1,878 kt ÷10；Includes：Australia, New Zealand；无 ** 未报告国。同比 +0.81%（2024 1,863 kt）。',
            'url': U_IAI
        },
        {
            'metric': '大洋洲区域合计（IAI Oceania）', 'country': '大洋洲', 'period': '2026 1—11 月', 'pkey': '2026', 'ptype': '年度(月加总)',
            'value': '175.8', 'num': 175.8, 'unit': '万吨',
            'caliber': '本库按 IAI 官方 CSV 2026 年 1—11 月原值加总 1,758 kt ÷10；上年同期 1,716 kt（171.6 万吨），同比 +2.45%；11 月 16.0 万吨（同比 +2.56%）。',
            'url': U_IAI
        },
        {
            'metric': '澳大利亚冶炼产量（USGS MCS 2026）', 'country': '澳大利亚', 'period': '2025e', 'pkey': '2025', 'ptype': '年度(官方估计)',
            'value': '150.0', 'num': 150.0, 'unit': '万吨',
            'caliber': 'USGS MCS 2026 核心表：Australia 2025e 1,500 kt（2024 1,570 kt）；年末产能 1,730 kt 不变。与 IAI Oceania 2025 187.8 万吨口径不同，不相加、不闭合。',
            'url': U_USGS
        },
        {
            'metric': 'Rio Tinto 集团权益原铝产量（全球，非大洋洲）', 'country': '集团口径', 'period': '2025', 'pkey': '2025', 'ptype': '年度(权益)',
            'value': '338.0', 'num': 338.0, 'unit': '万吨',
            'caliber': 'Rio Tinto Annual Report 2025 p.29：Aluminium production 3,380 (\'000 tonnes — Rio Tinto share)，同比 +3%（2024 3,296），含加拿大、冰岛等全球资产，仅作集团背景，不并入大洋洲区域产量。',
            'url': U_RIO_AR25
        },
        {
            'metric': 'NZAS Tiwai Point 原铝产量（力拓 100%）', 'country': '新西兰', 'period': '2025', 'pkey': '2025', 'ptype': '年度(自然年)',
            'value': '31.5', 'num': 31.5, 'unit': '万吨',
            'caliber': 'Rio Tinto 官网 NZAS 资产页：2025 Production 315 Kt、100% Ownership；2025 年 3 月初—6 月中旬受 Meridian Energy 降用电要求影响，Q4 恢复满产。',
            'url': U_RIO_NZAS
        },
        {
            'metric': 'Bell Bay Aluminium 原铝产量（力拓 100%）', 'country': '澳大利亚', 'period': '2025', 'pkey': '2025', 'ptype': '年度(自然年)',
            'value': '18.9', 'num': 18.9, 'unit': '万吨',
            'caliber': 'Rio Tinto 官网 Bell Bay 资产页：2025 Production 189 Kt、100% Ownership；2026-10-01 公告年产约 190,000 tonnes。',
            'url': U_RIO_BBA
        },
    ],
    'planCap': [
        {
            'project': 'Tiwai Point Line 4 重启（新西兰）',
            'country': '新西兰', 'pkey': '2027-12', 'kind': '已签协议 / 待投产',
            'addition': '+3.0 万吨/年（approximately 30,000 tonnes per year；全厂恢复至约 360,000 tpa）',
            'addNum': 3.0,
            'start': '2026-11-17 与 Contact Energy 签 3.5 年 50MW 协议；预计 2027-10 启动、2027-12 满产',
            'status': '已签过渡电力协议、待建设调试；冬季供电降至 25MW 保障新西兰能源安全；双方继续谈判可覆盖至少二十年的长期 PPA；不计入当前有效供给',
            'caliber': 'Rio Tinto 2026-11-17 公告；Line 4 自 2020-04 闲置，重启后约占力拓澳新冶炼产能 3%。',
            'url': U_RIO_LINE4
        }
    ],
    'planOut': [],
    'capPolicy': [
        {
            'date': '2026-11-17', 'pkey': '2026-11-17', 'group': '复产 / 新增产能',
            'item': 'Tiwai Point Line 4 重启：50MW / 3.5 年电力协议，新增约 3.0 万吨/年',
            'capNum': 3.0, 'valueText': '+3.0',
            'condition': '与 Contact Energy 协议冬季降至 25MW；预计 2027-10 启动、2027-12 满产，全厂恢复至约 36.0 万吨/年，约占力拓澳新冶炼产能 3%；另按当时现货铝价预计新增 NZ$100 million 年出口收入。双方继续谈判可覆盖至少二十年的长期 PPA。',
            'org': 'Rio Tinto plc / Limited', 'url': U_RIO_LINE4
        },
        {
            'date': '2026-10-01', 'pkey': '2026-10-01', 'group': '长期电力协议 / 延寿',
            'item': 'Bell Bay 供电由 Hydro Tasmania 延至 2031-12-31',
            'capNum': None, 'valueText': '—',
            'condition': '现供电协议 2026-12-31 到期；塔斯马尼亚州与联邦政府提供额外支持维持国际竞争力；Bell Bay 100% 力拓持有、年产约 19.0 万吨。属存量延寿，未披露新增产能吨数。',
            'org': 'Rio Tinto plc / Limited', 'url': U_RIO_BELLBAY
        },
        {
            'date': '2026-08-13', 'pkey': '2026-08-13', 'group': '长期电力协议 / 延寿',
            'item': 'Tomago 签 10 年 PPA 至 2038，2033 起 100% 可再生',
            'capNum': None, 'valueText': '—',
            'condition': '现 AGL 电力合同 2028-12-31 到期；至 2038 年投资 A$1.1 billion（含 A$100 million 脱碳），2033 年起年减排 Scope 1+2 7.1 Mt；Tomago 最高年产 59.0 万吨、近 40% 全澳产量。属存量保障与改造，未新增产能吨数。',
            'org': 'Rio Tinto plc / Limited', 'url': U_RIO_TOMAGO
        },
        {
            'date': '2026-03-25', 'pkey': '2026-03-25', 'group': '长期电力协议 / 延寿',
            'item': 'Boyne 现电力合同 2029 到期后续产至至少 2040',
            'capNum': None, 'valueText': '—',
            'condition': '昆士兰州与联邦政府 10 年内至 2040 合计投入 A$2 billion（Future Made in Australia）；力拓已签昆士兰超 2.8GW 可再生与超 600MW 储能 PPA，支撑 A$7.5 billion 新投资。BSL 股权力拓 73.5%，官网仅给产能 >50.0 万吨/年下限，无新增产能吨数。',
            'org': 'Rio Tinto plc / Limited', 'url': U_RIO_BOYNE_DEAL
        },
        {
            'date': '2026-02（10-K 载）', 'pkey': '2025-12-31', 'group': '长期电力协议 / 延寿',
            'item': 'Portland 自 2026-07-01 起签九年期 587 MW 电力互换',
            'capNum': None, 'valueText': '—',
            'condition': 'Alcoa 2025 Form 10-K：原与 AGL/Origin/Alinta 的 587 MW 固定换浮动互换于 2026-06-30 到期；2023-08 与 2024-09 与 AGL 签九年期 587 MW 互换自 2026-07-01 生效，管理 NEM 现货风险。属电力套保续约，非新增产能。',
            'org': 'Alcoa Corporation（SEC Form 10-K）', 'url': U_AA_10K
        },
        {
            'date': '2025-03 初—06-15', 'pkey': '2025-06-15', 'group': '限电 / 闲置',
            'item': 'Meridian 要求 NZAS 降低用电，2025 Q4 已恢复满产',
            'capNum': None, 'valueText': '—',
            'condition': 'Rio Tinto 2025 年报 p.29：NZAS returned to full production rates in Q4 following the call from Meridian Energy to reduce electricity usage from early March to 15 June 2025；当年产量 315 Kt，官方未披露限电减产吨数，故记「—」。',
            'org': 'Rio Tinto plc / Limited（Annual Report 2025）', 'url': U_RIO_AR25
        },
        {
            'date': '2025-12-31 时点', 'pkey': '2025-12-31-idle', 'group': '限电 / 闲置',
            'item': 'Portland Alcoa 权益内闲置 28 kt（截至 2025-12-31）',
            'capNum': None, 'valueText': '—',
            'condition': 'Alcoa 2025 Form 10-K：28,000 mtpy idle at the Portland smelter 属 Alcoa 合并权益 197 kt 口径内；不按比例折算至 358 kt 厂级铭牌，故数字列记「—」而非 −2.8。',
            'org': 'Alcoa Corporation（SEC Form 10-K）', 'url': U_AA_10K
        },
    ],
    'events': [
        {
            'date': '2026-11 / 2026-12 核读', 'org': '国际铝业协会（IAI）', 'type': '官方月度统计', 'tone': 'neutral',
            'title': 'IAI Oceania 月度序列：2026 年 1—11 月 175.8 万吨，同比 +2.45%',
            'impact': '2025 全年 187.8 万吨（+0.81%）；2026-11 为 16.0 万吨（同比 +2.56%）；Includes 为 Australia, New Zealand，无 ** 未报告国',
            'url': U_IAI
        },
        {
            'date': '2026-11-17', 'org': 'Rio Tinto plc / Limited', 'type': '公司公告', 'tone': 'positive',
            'title': '签署 50MW / 3.5 年 Contact Energy 协议，重启 Tiwai Point Line 4',
            'impact': '新增约 30,000 tpa，全厂恢复至约 360,000 tpa（约占力拓澳新冶炼产能 3%）；2027-10 启动、2027-12 满产；冬季降至 25MW；Line 4 自 2020-04 闲置',
            'url': U_RIO_LINE4
        },
        {
            'date': '2026-10-01', 'org': 'Rio Tinto plc / Limited', 'type': '公司公告', 'tone': 'positive',
            'title': 'Bell Bay 供电由 Hydro Tasmania 延至 2031-12-31',
            'impact': '现协议 2026-12-31 到期；塔州与联邦提供额外支持；Bell Bay 100% 力拓持有、年产约 190,000 t（2025 实际 189 Kt）',
            'url': U_RIO_BELLBAY
        },
        {
            'date': '2026-08-13', 'org': 'Rio Tinto plc / Limited', 'type': '公司公告', 'tone': 'positive',
            'title': 'Tomago 签 10 年 PPA 至 2038，2033 起 100% 可再生',
            'impact': '现 AGL 合同 2028-12-31 到期；至 2038 投资 A$1.1bn（含 A$100m 脱碳），年减排 7.1 Mt；Tomago 最高年产 590,000 t、近 40% 全澳产量；力拓持 51.55%',
            'url': U_RIO_TOMAGO
        },
        {
            'date': '2026-03-25', 'org': 'Rio Tinto plc / Limited', 'type': '公司公告', 'tone': 'positive',
            'title': 'Boyne：昆士兰与联邦政府 A$2bn 支持现合同 2029 到期后至少延至 2040',
            'impact': '力拓昆士兰可再生签约超 2.8GW、储能超 600MW，支撑 A$7.5bn 新投资；BSL 股权力拓 73.5%，澳洲第二大铝厂',
            'url': U_RIO_BOYNE_DEAL
        },
        {
            'date': '2026-02', 'org': '美国地质调查局（USGS）', 'type': '官方统计', 'tone': 'neutral',
            'title': 'Mineral Commodity Summaries 2026：澳大利亚 2025e 产量 1,500 kt / 年末产能 1,730 kt',
            'impact': '2024 产量 1,570 kt、年末产能 1,730 kt；新西兰未单列，进入 Other countries；不与 IAI Oceania 187.8 万吨强行闭合',
            'url': U_USGS
        },
        {
            'date': '2026-02（核读）', 'org': 'Alcoa Corporation（SEC Form 10-K）', 'type': '法定年报', 'tone': 'neutral',
            'title': 'Portland 铭牌 358 kt / Alcoa 权益 197 kt / 权益内闲置 28 kt',
            'impact': 'Alcoa 持股 55%；587 MW 电力互换自 2026-07-01 起续九年；2025-11 批准约 400 名员工三年集体协议',
            'url': U_AA_10K
        },
        {
            'date': '2025-12', 'org': 'Rio Tinto / 澳大利亚联邦与 NSW 政府', 'type': '政策联合声明', 'tone': 'policy',
            'title': '启动 Tomago 2028 年后长期能源路径磋商',
            'impact': 'Rio Tinto 2025 年报 p.61/p.63 记载：2025-12 宣布与联邦及新南威尔士州政府合作提供具国际竞争力的电力，最终安排以约束性协议为准',
            'url': U_RIO_AR25
        },
        {
            'date': '2025-03 初—06-15', 'org': 'Rio Tinto / Meridian Energy', 'type': '限电事件', 'tone': 'negative',
            'title': 'Meridian 要求 NZAS 降用电，NZAS 于 2025 Q4 恢复满产',
            'impact': '当年 NZAS 产量 315 Kt（官网 2025 figures）；力拓集团 2025 权益原铝产量 3,380 kt，同比 +3%',
            'url': U_RIO_AR25
        },
        {
            'date': '2024-05 / 2024-11-01', 'org': 'Rio Tinto plc / Limited', 'type': '股权与电力协议', 'tone': 'neutral',
            'title': 'NZAS 签 20 年 572 MW 水电 PPA；力拓完成收购 Sumitomo 剩余 20.64% 股权',
            'impact': 'NZAS 成为力拓 100% 全资子公司（2024-11-01 生效）；2025 年报 p.208 确认 572 MW 水电长期 PPA',
            'url': U_RIO_NZAS
        },
    ],
}

# 产能色段加总闭合断言
for row in OC['curCap']:
    assert round((row['capRun'] + row['capRestart'] + row['capIdle']) * 10, 6) == round(row['builtNum'] * 10, 6), row['country']
assert sum(r['builtNum'] for r in OC['curCap']) == 149.8
assert len(monthly) == 23
assert sum(1 for r in OC['capPolicy'] if r['capNum'] is not None) == 1

with open(os.path.join(OC_RAW, 'source_register.json'), 'w', encoding='utf-8') as f:
    json.dump(SOURCES_OUT, f, ensure_ascii=False, indent=2)
with open(os.path.join(OC_RAW, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(EXCERPTS))

s = open(REGIONS_JS, encoding='utf-8').read()
i = s.index('window.OS_REGIONS = ') + len('window.OS_REGIONS = ')
j = s.rindex(';')
d = json.loads(s[i:j])
assert set(d.keys()) == {'europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania'}
d['oceania'] = OC
out = s[:i] + json.dumps(d, ensure_ascii=False, indent=2) + s[j:]
open(REGIONS_JS, 'w', encoding='utf-8').write(out)

print('已写出 data/raw/oceania/source_register.json 与 verified_web_excerpts.md')
print('已更新 regions.js 的 oceania 段：',
      'curCap', len(OC['curCap']), 'curOut', len(OC['curOut']),
      'planCap', len(OC['planCap']), 'planOut', len(OC['planOut']),
      'progressBars', len(OC['progressBars']),
      'capPolicy', len(OC['capPolicy']), 'events', len(OC['events']),
      'sourceGroups', [len(g['items']) for g in OC['sourceGroups']])
