# -*- coding: utf-8 -*-
"""构建非洲（africa）子页数据与一手信源台账，并写入 regions.js 的 africa 段。

复现：python 数据库/scripts/build_africa_data.py
纪律：仅 tier='primary' 官方统计 / 交易所与法定披露 / 公司年报与官网原文；
媒体转述、券商研报、咨询机构转引（含 Mozal 56/58 万吨产能、Alucam 10 万吨产能、Egyptalum 32 万吨产量等未在官网核到一手数值的说法）不入库。
本地不留大体积 PDF/HTML 原件，只保留可点击官方链接、来源元数据与关键数值摘录。
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
AF_RAW = os.path.join(ROOT, 'data', 'raw', 'africa')
os.makedirs(AF_RAW, exist_ok=True)

U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_USGS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_S32_SA = 'https://www.south32.net/what-we-do/our-locations/southern-africa'
U_S32_HILL = 'https://www.south32.net/what-we-do/our-locations/southern-africa/hillside-aluminium'
U_S32_MOZ = 'https://www.south32.net/what-we-do/our-locations/southern-africa/mozal-aluminium'
U_S32_SALE = 'https://www.south32.net/what-we-do/aluminium-value-chain-sale'
U_S32_30Y = 'https://www.south32.net/docs/default-source/media-releases/south32-hillside-aluminium-celebrates-30-years-of-production.pdf?sfvrsn=30c55858_1'
U_S32_MOZ_RNS = 'https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0'
U_S32_AR26 = 'https://announcements.asx.com.au/asxpdf/20260827/pdf/07390zpmcvxsm3.pdf'
U_S32_RNS = 'https://www.londonstockexchange.com/en/news/article/form-8-5-ept-ri/17694705'
U_EGYPTALUM = 'https://www.egyptalum.com.eg/'

# ---------------- 1. IAI 官方 CSV 核验月度、年度与同比 ----------------
with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
    rd = csv.reader(f, delimiter=';')
    hdr = [h.strip('"') for h in next(rd)]
    ci = hdr.index('Africa')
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
assert sum(y2025) == 1615.0, sum(y2025)
assert sum(y2026) == 1078.0, sum(y2026)
sum25_11 = sum(y2025[:11])
assert sum25_11 == 1478.0
yoy_11 = round((sum(y2026) / sum25_11 - 1) * 100, 2)
assert yoy_11 == -27.06, yoy_11

monthly = []
for m in range(1, 13):
    monthly.append({'period': f'2025-{m:02d}', 'v': y2025[m-1]/10,
                    'yoy': round((y2025[m-1]/kt[f'2024-{m:02d}'] - 1)*100, 2)})
for m in range(1, 12):
    monthly.append({'period': f'2026-{m:02d}', 'v': y2026[m-1]/10,
                    'yoy': round((y2026[m-1]/y2025[m-1] - 1)*100, 2)})

HILL_CAP = 72.0            # South32 官网：720 kt per year solid metal production capacity
HILL_FY26 = 71.7           # ASX 2026 年报 p.46：717 kt
HILL_FY25 = 71.8           # ASX 2026 年报 p.46：718 kt
EGY_CAP = 32.0             # Egyptalum 官网：320,000 tons annually
HILL_RUN = round(HILL_FY26 / HILL_CAP * 100, 1)
assert HILL_RUN == 99.6, HILL_RUN

SOURCE_REGISTER = [
    {
        'id': 'iai', 'org': 'International Aluminium Institute (IAI)', 'tier': 'primary',
        'title': 'Primary Aluminium Production（Areas Includes 表与月度官方导出）',
        'published': '持续更新，最新至 2026-11；核读 2026-12-28', 'url': U_IAI,
        'access': 'WebFetch 原文 + 官方 CSV/XLSX 导出',
        'key_facts': [
            'Africa Includes: Cameroon, Egypt (12/1975-Present), Ghana, Mozambique (7/2000-Present), Nigeria (10/1997-Present), South Africa',
            '无 ** 未报告国；2025 全年 1,615 kt（161.5 万吨）；2026 1—11 月 1,078 kt（107.8 万吨），同比 -27.06%',
            '2026-03 11.2 → 2026-04 9.0；2026-11 8.6（同比 -35.34%）'
        ],
        'caliber_risk': '液态原铝，不含合金添加剂与再生铝；kt ÷10 换算万吨；成员补报可回溯修订。无分国产量。'
    },
    {
        'id': 'usgs-mcs-2026', 'org': 'U.S. Geological Survey (USGS)', 'tier': 'primary',
        'title': 'Mineral Commodity Summaries 2026 — Aluminum',
        'published': '2026-02', 'url': U_USGS,
        'access': '官方 PDF 下载后提取核心表',
        'key_facts': [
            'World Smelter Production and Capacity 表未单列任何非洲国家',
            'Other countries: 2024 6,680 / 2025e 7,000 kt 产量；2024 10,500 / 2025e 11,000 kt 年末产能',
            'World total (rounded): 72,800 / 74,000 kt 产量；78,800 / 79,700 kt 年末产能；e = Estimated'
        ],
        'caliber_risk': '非洲全部进入 Other countries，不能反推分国年末产能或产量。'
    },
    {
        'id': 's32-southern-africa', 'org': 'South32 Limited', 'tier': 'primary',
        'title': 'Southern Africa（资产与产能官网页）',
        'published': '官网现行页；核读 2026-12-28', 'url': U_S32_SA,
        'access': 'WebFetch 原文',
        'key_facts': [
            'Hillside Aluminium：100% owned and operated by South32，solid metal production capacity of 720kt per year；南半球最大铝厂',
            'Mozal Aluminium：2026 年 3 月因无法确保充足且具竞争力电价进入 care and maintenance；South32 持股 63.7%'
        ],
        'caliber_risk': '官网未给 Mozal 铭牌产能数字；不采信媒体 56/58 万吨口径。'
    },
    {
        'id': 's32-ar2026', 'org': 'South32 Limited（ASX 法定年报）', 'tier': 'primary',
        'title': 'South32 Limited Annual Report 2026（截至 2026-06-30）',
        'published': '2026-08-27', 'url': U_S32_AR26,
        'access': 'ASX 官方 PDF 下载后逐页核读 p.15 / p.36 / p.48 / p.49 / p.74',
        'key_facts': [
            'Hillside（100%）：FY26 产量 717 kt，FY25 718 kt；FY27 指引 720 kt（不假设限电影响）；FY26 运营单位成本 US$2,298/t（FY25 2,507）',
            'Mozal（63.7%）：FY26 产量 248 kt，FY25 355 kt；2026-03-15 care & maintenance；FY26 运营单位成本 US$2,571/t',
            'p.74 注 19：Bayside Aluminium smelter which has been closed (135ha)',
            'p.15：2026-04-28 推进与 Eskom 的 Hillside 新长期电力方案，目标 2031 年起，须满足监管要求'
        ],
        'caliber_risk': 'South32 财年为 7 月—次年 6 月，产量为 South32 权益且为 saleable production；不能与 IAI 自然年产量直接相加。'
    },
    {
        'id': 's32-moz-rns', 'org': 'South32 Limited（ASX / LSE / JSE 市场公告）', 'tier': 'primary',
        'title': 'MOZAL ALUMINIUM PLACED ON CARE AND MAINTENANCE',
        'published': '2026-03-16', 'url': U_S32_MOZ_RNS,
        'access': 'South32 官网 exchange-releases 官方 PDF 下载后提取原文',
        'key_facts': [
            'Mozal 于 2026-03-15 进入 care and maintenance；过去六年未能确保 2026 年 3 月后充足且可负担的电力',
            '一次性成本约 US$60M、后续年度维护费约 US$5M（均 100% 基准）；Worsley 氧化铝转售第三方',
            '股权：South32 63.7%、IDC 32.4%、莫桑比克政府 3.9%'
        ],
        'caliber_risk': '公告未披露 Mozal 铭牌产能；不填精确产能柱。'
    },
    {
        'id': 's32-q-jun26', 'org': 'South32 Limited（LSE RNS）', 'tier': 'primary',
        'title': 'Quarterly Report: June 2026（RNS Number 9794M）',
        'published': '2026-07-20', 'url': U_S32_RNS,
        'access': 'LSE 官方 RNS 页面原文抓取核读',
        'key_facts': [
            'HILLSIDE ALUMINIUM (100% SHARE)：Aluminium production (kt) FY25 718 / FY26 717 / YoY (0%)；4Q25 181 / 3Q26 176 / 4Q26 179',
            'Hillside saleable production largely unchanged at 717kt in FY26, as the smelter continued to test its maximum technical capacity, despite the impact of load-shedding. FY27 production guidance remains unchanged at 720kt',
            'MOZAL ALUMINIUM (63.7% SHARE, CARE & MAINTENANCE)：FY25 355 / FY26 248 / YoY (30%)；4Q26 production "-"；FY26e guidance 240，103%',
            'Mozal Aluminium saleable production was 248kt in the period to March 2026, when the smelter was placed on care and maintenance'
        ],
        'caliber_risk': '财年与权益口径；103% 为产量对指引达成率，不是开工率。'
    },
    {
        'id': 's32-hillside', 'org': 'South32 Limited', 'tier': 'primary',
        'title': 'Hillside Aluminium（官网资产页）',
        'published': '官网现行页；核读 2026-12-28', 'url': U_S32_HILL,
        'access': 'WebFetch 原文',
        'key_facts': [
            'Key statistics：718 kt FY25 aluminium production；100% South32 share',
            '2026-07-01 宣布含 Hillside 的铝价值链资产出售给 Alcoa 的约束性有条件协议，预计 H2 FY27 完成'
        ],
        'caliber_risk': '页面关键数字为 FY25 产量而非产能；产能取自 Southern Africa 官网 720kt per year。'
    },
    {
        'id': 's32-moz', 'org': 'South32 Limited', 'tier': 'primary',
        'title': 'Mozal Aluminium（官网资产页）',
        'published': '2026-03-16 更新；核读 2026-12-28', 'url': U_S32_MOZ,
        'access': 'WebFetch 原文',
        'key_facts': [
            '16 March 2026 - Today we confirm that Mozal Aluminium (Mozal) was placed on care and maintenance on 15 March 2026',
            'South32 holds 63.7 per cent share of Mozal Aluminium, following acquisition of an additional 16.6 per cent share in May 2022'
        ],
        'caliber_risk': '官网文字页未列铭牌产能；对应 ASX/LSE/JSE 市场公告见 s32-moz-rns。'
    },
    {
        'id': 's32-sale', 'org': 'South32 Limited', 'tier': 'primary',
        'title': 'Agreement to sell aluminium value chain assets to Alcoa',
        'published': '2026-07-01；核读 2026-12-28', 'url': U_S32_SALE,
        'access': 'WebFetch 原文',
        'key_facts': [
            'Alcoa 将收购 Worsley Alumina (86%)、Hillside Aluminium (100%)、MRN bauxite mine (33%)、Brazil Alumina (36%) 与 Brazil Aluminium (40%)',
            'Mozal Aluminium is excluded from the Transaction and remains on care and maintenance, with divestment under active consideration',
            '隐含企业价值最高 US$5.6B，Alcoa 另承担约 US$1.2B 复垦拨备；需 South32 股东批准等先决条件'
        ],
        'caliber_risk': '股权交易不等于产能增减；交割前 Hillside 仍由 South32 100% 持有运营。'
    },
    {
        'id': 's32-30y', 'org': 'South32 Limited', 'tier': 'primary',
        'title': 'HILLSIDE ALUMINIUM CELEBRATES 30 YEARS OF PRODUCTION',
        'published': '2026-05-08', 'url': U_S32_30Y,
        'access': '官网 media-releases PDF 核读（WebSearch 索引原文）',
        'key_facts': [
            'Hillside 为南半球最大原铝厂、南非唯一原铝生产商（only primarily producer in South Africa）',
            '2003 年扩建后持续测试最大技术产能，年产量 720,000kt（原文单位笔误，本库采用 Southern Africa 官网 720kt per year）'
        ],
        'caliber_risk': '原文「500,000kt / 720,000kt」为 kt/t 单位笔误，本库不引用该处吨数，只采信其「南非唯一原铝厂」事实与官网 720kt per year。'
    },
    {
        'id': 'egyptalum', 'org': 'Aluminium Company of Egypt (Egyptalum)', 'tier': 'primary',
        'title': 'Egyptalum — About Egyptalum / Chairman Message（官网）',
        'published': '官网现行页；核读 2026-12-28', 'url': U_EGYPTALUM,
        'access': 'WebFetch 原文',
        'key_facts': [
            'In April 2010, all production lines were rehabilitated and upgraded to pre-baked cells to reach 320,000 tons annually',
            'Chairman Message：12 wards with advanced technology and a total of 552 cells producing annually 320 thousand tons of raw and half forged aluminum'
        ],
        'caliber_risk': '官网只披露 320,000 tpa 装机/年产能口径，未核到 2025/2026 官方实际产量；不填产量或开工率。'
    },
]

SOURCES_OUT = {
    'scope': '非洲（IAI Africa 列覆盖的喀麦隆、埃及、加纳、莫桑比克、尼日利亚、南非）',
    'verified_on': '2026-12-28',
    'discipline': '全部为 primary：IAI 官方导出、USGS MCS 2026、ASX / LSE 法定披露与公司官网/年报；媒体、券商研报与咨询机构转引（Mozal 56/58 万吨、Alucam 10 万吨、Egyptalum 32 万吨产量等未核到官网一手数值的说法）一律不入库。',
    'sources': SOURCE_REGISTER,
    'storage_policy': '链接追溯模式，不保留大体积 PDF/HTML/Excel 本地副本；仅保存链接、来源元数据、关键数值摘录与口径说明。',
}

EXCERPTS = [
    '# 非洲一手来源关键段落逐字摘录（核读日 2026-12-28）',
    '',
    '## 一、来源登记',
    '',
    '见同目录 `source_register.json`（11 条，全部 primary）。所有图表与核对表数值均可点击原文链接追溯；本目录不保存大体积原始文件副本。',
    '',
    '## 二、逐字摘录',
    '',
    '### IAI 官方 Includes 与月度导出',
    '> Africa：Cameroon, Egypt (12/1975-Present), Ghana, Mozambique (7/2000-Present), Nigeria (10/1997-Present), South Africa',
    '',
    '> 月度原值（kt）：2025 全年 135, 123, 136, 134, 139, 134, 135, 139, 134, 136, 133, 137（合计 1,615）；2026 1—11 月 132, 116, 112, 90, 93, 92, 93, 91, 86, 87, 86（合计 1,078）。',
    '',
    '> One asterisk * indicates revised; two asterisks ** indicates not reported to IAI (Estimated Unreported). Africa 现行列无 ** 标记国家。',
    '',
    '### USGS MCS 2026 Aluminum（核心表）',
    '> Other countries | Smelter production 6,680 / 7,000 | Yearend capacity 10,500 / 11,000',
    '',
    '> World total (rounded) | 72,800 / 74,000 | 78,800 / 79,700；e = Estimated。表中未单列任何非洲国家。',
    '',
    '### South32 Southern Africa（官网资产与产能）',
    '> Hillside Aluminium ... 100 per cent owned and operated by South32 with solid metal production capacity of 720kt per year.',
    '',
    '> Mozal Aluminium was placed on care and maintenance in March 2026 due to the inability to secure sufficient and competitively priced electricity. South32 holds a 63.7 per cent share of Mozal Aluminium.',
    '',
    '### South32 Annual Report 2026（ASX，p.15 / p.46 / p.47 / p.74）',
    '> HILLSIDE ALUMINIUM ... South32 share: 100 per cent ... Aluminium production (kt) FY26 717 FY25 718 ... Production is expected to be 720kt in FY27. Operating unit costs decreased by 8%, to US$2,298/t in FY26.',
    '',
    '> MOZAL ALUMINIUM (CARE AND MAINTENANCE) ... South32 share: 63.7 per cent ... On 15 March 2026, Mozal Aluminium was placed on care and maintenance, due to the inability to secure sufficient and affordable electricity supply. Aluminium production (kt) FY26 248 FY25 355.',
    '',
    '> On 28 April 2026, it was announced we were advancing discussions with Eskom on a new long-term electricity solution for Hillside Aluminium, targeted to commence in 2031 subject to compliance with all regulatory requirements.',
    '',
    '> FY26 total disturbed landholdings includes Mozal Aluminium which is in care and maintenance (215ha), and Bayside Aluminium smelter which has been closed (135ha).',
    '',
    '### South32 LSE RNS Quarterly Report: June 2026（RNS 9794M，2026-07-20）',
    '> HILLSIDE ALUMINIUM (100% SHARE)：Aluminium production (kt) FY25 718, FY26 717, YoY (0%)；4Q25 181, 3Q26 176, 4Q26 179',
    '',
    '> Hillside Aluminium saleable production was largely unchanged at 717kt in FY26, as the smelter continued to test its maximum technical capacity, despite the impact of load-shedding. FY27 production guidance remains unchanged at 720kt.',
    '',
    '> MOZAL ALUMINIUM (63.7% SHARE, CARE & MAINTENANCE)：Aluminium production (kt) FY25 355, FY26 248, YoY (30%)；4Q26 "-"；FY26e guidance 240 (b)，103%',
    '',
    '> (b) FY26e production guidance for Mozal Aluminium reflects the period ending March 2026, with the smelter transitioning to care and maintenance as planned.',
    '',
    '> Mozal Aluminium saleable production was 248kt in the period to March 2026, when the smelter was placed on care and maintenance.',
    '',
    '### South32 ASX/LSE/JSE 市场公告：MOZAL ALUMINIUM PLACED ON CARE AND MAINTENANCE（2026-03-16）',
    '> South32 Limited confirms Mozal Aluminium (Mozal) was placed on care and maintenance on 15 March 2026.',
    '',
    '> Over the past six years we have engaged extensively with the Government of the Republic of Mozambique, Eskom and other key stakeholders but were unable to secure sufficient and affordable power supply for Mozal beyond March 2026.',
    '',
    '> One-off costs ... approximately US$60M (100% basis). Ongoing annual care and maintenance costs are approximately US$5M (100% basis). South32 holds 63.7% of Mozal, the Industrial Development Corporation of South Africa Limited holds 32.4%, and the Government of the Republic of Mozambique holds 3.9%.',
    '',
    '### South32 Agreement to sell aluminium value chain assets to Alcoa（2026-07-01）',
    '> Alcoa will acquire South32\'s interests in Worsley Alumina (86%), Hillside Aluminium (100%), MRN bauxite mine (33%) ... Brazil Alumina refinery (36%) and Brazil Aluminium smelter (40%)',
    '',
    '> Mozal Aluminium is excluded from the Transaction and remains on care and maintenance, with divestment under active consideration.',
    '',
    '> implied enterprise value of up to US$5.6B ... Alcoa will also assume related rehabilitation provisions of approximately US$1.2B.',
    '',
    '### Egyptalum 官网（About Egyptalum / Chairman Message）',
    '> In April 2010, all production lines were rehabilitated and upgraded to pre-baked cells to reach 320,000 tons annually.',
    '',
    '> Now it has become 12 wards with advanced technology and a total of 552 cells producing annually 320 thousand tons of raw and half forged aluminum for local and international sale.',
    '',
    '## 三、明确的数据缺口（不填精确数字）',
    '',
    '- **Mozal 铭牌产能**：South32 官网与 ASX/LSE 公告均未披露可核铭牌产能吨数；媒体 56 万吨 / 58 万吨口径不一致，仅作线索，不画精确产能柱、不把 248 kt 权益产量除以 63.7% 反推全厂。',
    '- **埃及 2025/2026 实际产量**：Egyptalum 官网仅核到 320,000 tpa 装机/年产能，无免费公开一手年度产量，不填产量与开工率。',
    '- **喀麦隆（Alucam）、加纳（VALCO）、尼日利亚（ALSCON）**：IAI Africa 列覆盖上述国家，但未核到 2025/2026 官方公开产能/产量一手数值；媒体「Alucam 约 10 万吨」等不入库。',
    '- **南非 Bayside Aluminium**：South32 2026 年报 p.74 注 19 明确记为已关闭；South32 2026-05-08 新闻稿称 Hillside 为南非唯一原铝生产商，不填产能柱。',
    '- **USGS 分国对照**：MCS 2026 未单列任何非洲国家，全部进入 Other countries，不为凑图虚构第二列或反推分国年末产能。',
    '',
]

AF = {
    'name': '非洲',
    'iaiCol': 'Africa',
    'metricId': 'os.supply.output.africa',
    'lead': '按 IAI「Africa」列覆盖的喀麦隆、埃及、加纳、莫桑比克、尼日利亚、南非整合原铝产能、产量与规划，配套 IAI 月度走势、公司法定披露运行比例与事件时间线。2026 年非洲减产核心是 South32 莫桑比克 Mozal 于 3 月 15 日因电力转入维护保养；全部数值来自 IAI、USGS、ASX / LSE 法定披露与公司官网，来源链接在页面下方来源墙与折叠核对表中逐条可点开（核对日 2026-12-28）。',
    'capChartNote': '仅画有官方一手厂级装机吨数的两家：南非 Hillside 72.0 万吨/年（South32 官网 solid metal production capacity 720kt per year）与埃及 Egyptalum 32.0 万吨/年（官网 320,000 tons annually），合计 104.0 万吨/年，不代表非洲总产能，也不等于 IAI 区域产量。莫桑比克 Mozal 自 2026-03-15 起 care and maintenance，且 South32 官方未披露可核铭牌产能，不画精确柱；喀麦隆、加纳、尼日利亚同样因无官方 2025/2026 数值留空。',
    'monthlyNote': '月份（2025 年各月 → 2026 年 1—11 月；来源：IAI 官方月度导出 Africa 列）',
    'kpis': [
        {
            'label': 'IAI 非洲产量（2026 年 1—11 月）', 'value': '107.8', 'unit': '万吨',
            'sub': '同比 -27.06%（上年同期 147.8 万吨）；2025 全年 161.5 万吨；现行 Includes 表无 ** 未报告国',
            'url': U_IAI
        },
        {
            'label': '2026 年 3→4 月月度断崖', 'value': '9.0', 'unit': '万吨',
            'sub': '2026-03 为 11.2 万吨、2026-04 降至 9.0 万吨（同比 -32.84%）；2026-11 为 8.6 万吨（同比 -35.34%），对应 Mozal 停产',
            'url': U_IAI
        },
        {
            'label': 'Hillside 产能 / FY26 产量', 'value': '72.0', 'unit': '万吨/年',
            'sub': 'South32 100% 持有运营；FY26 产量 71.7 万吨（FY25 71.8），FY27 指引 72.0 万吨；财年 7 月—次年 6 月',
            'url': U_S32_SA
        },
        {
            'label': '埃及 Egyptalum 年产能', 'value': '32.0', 'unit': '万吨/年',
            'sub': '官网披露 2010 年 4 月预焙槽升级后 320,000 tons annually；未核到 2025/2026 官方实际产量，不推算开工率',
            'url': U_EGYPTALUM
        },
    ],
    'monthly': monthly,
    'usgsCompare': [],
    'usgsNa': 'USGS MCS 2026 未单列任何非洲国家（全部进入 Other countries）· 不为凑图反推分国数值',
    'planBars': [],
    'progressBars': [
        {
            'label': 'Hillside FY26 产量÷产能', 'short': 'Hillside · FY26 717/720 kt', 'v': HILL_RUN,
            'period': 'FY26（2025-07—2026-06）', 'tag': 'FY26 本库自算', 'color': '#0d9488',
            'legend': 'Hillside · FY26 717/720 kt（本库自算）',
            'note': 'ASX 2026 年报 p.46：FY26 产量 717 kt、FY27 指引 720 kt；South32 Southern Africa 官网：solid metal production capacity 720kt per year。99.6% 为本库以同口径 saleable production ÷ 铭牌产能自算，非官方披露开工率；FY26 受限电影响，指引不假设限电。',
            'org': 'South32 Limited（ASX 年报 + 官网）', 'url': U_S32_AR26
        },
        {
            'label': 'Mozal FY26 产量指引达成率', 'short': 'Mozal · FY26 248/240 kt（权益）', 'v': 103.0,
            'period': 'FY26（截至 2026-03）', 'tag': 'FY26 官方', 'color': '#0284c7',
            'legend': 'Mozal · FY26 248/240 kt（63.7% 权益达成率）',
            'note': 'South32 LSE RNS 20 July 2026 / ASX 2026 年报：Mozal 63.7% 权益 FY26 产量 248 kt，FY26 指引 240 kt，官方披露 103%；2026-03-15 已转 care & maintenance，4Q26 产量为 "-"。这是权益口径的产量指引达成率，不是开工率，且为财年期间，不可与 Hillside 99.6% 横向比较。',
            'org': 'South32 Limited（LSE RNS）', 'url': U_S32_RNS
        },
    ],
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '按 IAI Africa 覆盖国家整合南非 Hillside 与埃及 Egyptalum 的官方一手厂级装机产能（万吨/年）；莫桑比克 Mozal 已停产维护且无官方铭牌产能，喀麦隆、加纳、尼日利亚无官方 2025/2026 数值，均不画精确柱，口径说明见下方。',
        'capChartTitle': '南非与埃及原铝产能结构（万吨/年）',
        'capChartSub': '单位：万吨/年；南非 72.0（Hillside）+ 埃及 32.0（Egyptalum）= 104.0；仅统计可核一手装机吨数，不代表非洲总产能',
        'sec2Lead': '左图为 IAI 官方月度原铝产量走势（2026-03 后断崖对应 Mozal 停产）；右图 USGS 国家对照为空态——MCS 2026 未单列任何非洲国家，全部并入 Other countries，按纪律不反推。',
        'monthChartTitle': 'IAI 非洲月度原铝产量与同比（万吨）',
        'monthChartSub': '实线 2026 / 虚线 2025，柱为当月值；同比为右轴（跌绿涨红）',
        'usgsChartTitle': 'USGS 官方年末产能 vs 产量对照（非洲国家）',
        'usgsChartSub': 'USGS MCS 2026 未单列非洲国家：本图保持空态，不以估算或媒体数字补柱',
        'planChartTitle': '规划 / 复产项目分级（万吨/年）',
        'planChartSub': '本区暂无可核官方吨数的规划或复产项目；Mozal 无官方复产时间表与吨数',
        'powerChartTitle': '官方披露运行比例 / 达成率（%）',
        'powerChartSub': 'Hillside 为本库自算产量÷产能，Mozal 为官方产量指引达成率，口径不同不可横比',
        'capPolicyTitle': '规划建设或减少产能：新闻与政策影响表',
        'capPolicyLead': '停产、股权变更与长期电力方案的逐条新闻/政策证据；无官方精确产能吨数的事件数字列记「—」，不参与加总。',
        'timelineTitle': '事件时间线',
        'timelineLead': '按时间倒序记录 IAI 统计、South32 停产/出售/电力公告与 Egyptalum 官方产能披露。',
        'sourceTitle': '来源链接墙（一手可点开）',
        'sourceLead': '以下 11 条全部为官方统计、交易所法定披露或公司官网/年报原文，均已在数据库 source 表登记并附可点击链接。',
        'caliberTitle': '口径与来源核对',
        'routeTitle': '可追溯方式说明',
        'ruleTitle': '落库与链接追溯纪律',
    },
    'boxTitles': {
        'capCaliber': '现有产能口径要点（南非、埃及闭合与莫桑比克等数据缺口）',
        'outCaliber': '月度产量口径要点（IAI 自然年与 South32 财年隔离）',
        'usgsCaliber': '为什么这里没有 USGS 国家对照双柱图？',
        'planCaliber': '规划与复产口径要点（无官方吨数不臆造）',
        'powerCaliber': '运行比例 / 达成率口径要点（两条定义不同）',
    },
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '正常运营 / 满负荷在产'},
    ],
    'capAxisNote': '厂级一手装机产能（万吨/年；南非 Hillside 72.0、埃及 Egyptalum 32.0；Mozal 无官方铭牌产能不画）',
    'usgsAxisNote': 'USGS MCS 2026 未单列非洲国家，本图保持空态（Other countries 不反推）',
    'planLegend': [],
    'planAxisNote': '暂无可核官方吨数的规划/复产产能项目（Mozal 无官方复产时间表与吨数）',
    'progressAxisNote': 'Hillside 99.6% 为本库自算产量÷产能，Mozal 103% 为官方产量指引达成率；定义与期间不同，不可横比',
    'capPolicyNoteText': '加总说明：数字列可直接复制到 Excel 求和（单元格内无中文单位，正数=产能增加/复产方向、负数=停产/闲置/关停方向）。本区所有事件均未在官方文件中披露可核精确产能吨数，故数字列一律记「—」，分组小计显示「—」而非 0。Mozal 铭牌产能、媒体 56/58 万吨口径、Alucam 约 10 万吨等二手说法不折算进本表。',
    'capByCountry': True,
    'route': [
        '按你的要求，本地不保留大体积原始 PDF / HTML / Excel 副本；每条数据均附官方或公司原始网页/PDF 链接（图表口径说明、来源链接墙、数据库 source.url 三处一致），点击即可在线打开原文核对。',
        '本地仅保留轻量级核对台账：数据库/data/raw/africa/source_register.json（机构、标题、发布日期、获取方式、URL、关键数值与原文短句、口径风险）与 verified_web_excerpts.md（关键段落逐字摘录与数据缺口说明），配合 regions.js 的 caliber 字段交叉核对。',
        '一手路径：IAI 官方月度导出（区域产量与 Includes 表）→ USGS MCS 2026（确认非洲未单列）→ South32 ASX 年报与 LSE RNS / ASX-LSE-JSE 市场公告（Hillside 与 Mozal）→ South32 官网资产页与 Egyptalum 官网（装机产能）。',
    ],
    'planOutNote': '暂无免费公开的官方机构对非洲未来原铝年度产量的吨数预测序列（商业机构付费预测无法公开核验原始序列，券商与媒体转引不符合信源纪律）。South32 对 Hillside 的 FY27 720 kt 属公司单厂财年产量指引而非区域年度产量预测；Mozal 进入 care & maintenance 后无官方复产时间表与复产吨数，故 planOut 保持空态。',
    'caliber': [
        '本列为 IAI 区域报告产量，不含「Estimated Unreported to IAI」单列估计；现行 Includes 表中非洲六国均无 ** 未报告标记。',
        '官方原始单位 kt（千吨），本库 ÷10 换算万吨；区域列随成员补报可能修订。',
    ],
    'capCaliber': [
        '国家覆盖与数据缺口：IAI 官网 Includes 表明确 Africa = Cameroon, Egypt (12/1975-Present), Ghana, Mozambique (7/2000-Present), Nigeria (10/1997-Present), South Africa，无 ** 未报告国。IAI 免费公开数据只有区域月度产量，没有分国产能；USGS MCS 2026 未单列任何非洲国家，全部进入 Other countries，不能反推分国年末产能。',
        '南非 Hillside 72.0 万吨/年：South32 Southern Africa 官网载「100 per cent owned and operated by South32 with solid metal production capacity of 720kt per year」；ASX 2026 年报 p.46 载 FY26 产量 717 kt、FY25 718 kt、FY27 指引 720 kt，South32 持股 100%。South32 2026-05-08 新闻稿称其为南半球最大且南非唯一原铝厂；2026 年报 p.74 注 19 确认 Bayside Aluminium 已关闭，故南非不另计第二座铝厂。',
        '埃及 Egyptalum 32.0 万吨/年：官网 About Egyptalum 载「In April 2010, all production lines were rehabilitated and upgraded to pre-baked cells to reach 320,000 tons annually」，Chairman Message 载 12 wards、552 cells、年产 320 千吨 raw and half forged aluminum。官网未核到 2025/2026 实际产量，仅登记装机/年产能，不推算开工率。',
        '莫桑比克 Mozal 不画精确柱：2026-03-15 因电力转入 care & maintenance，South32 官网与 ASX/LSE 公告均未披露可核铭牌产能；媒体 56 万吨 / 58 万吨口径不一，不入库，亦不把 South32 63.7% 权益 FY26 产量 248 kt 除以持股比例反推全厂。',
        '喀麦隆、加纳、尼日利亚：IAI Africa 列覆盖上述国家，但未核到 2025/2026 官方一手产能/产量数值；喀麦隆 Alucam 的 Rio Tinto 权益已于 2014 年退出，媒体「约 10 万吨」仅作线索，不画精确柱。',
    ],
    'outCaliber': [
        'IAI Africa 官方月度序列为向 IAI 报告企业的液态原铝产量（不含合金添加剂与再生铝），单位 kt ÷10 换算万吨；最新月份 2026-11。2025 全年 161.5 万吨，2026 年 1—11 月 107.8 万吨（上年同期 147.8 万吨，同比 -27.06%），11 月 8.6 万吨（同比 -35.34%）。',
        '断崖与公司公告对齐：2026-03 为 11.2 万吨（同比 -17.65%），2026-04 降至 9.0 万吨（同比 -32.84%），与 South32 2026-03-16 公告确认 Mozal 于 2026-03-15 进入 care and maintenance 时点一致；此后月度稳定在 8.6—9.3 万吨区间。该对应关系为时点核验，不把 IAI 月度差额直接当作 Mozal 单厂产量。',
        '自然年与财年严格隔离：IAI 为自然年区域产量；South32 Hillside 与 Mozal 披露为财年（7 月—次年 6 月）且按 South32 权益计（Hillside 100%、Mozal 63.7%），不能与 IAI 非洲年度值相加或做「逐厂闭合」。IAI 数据可随成员修订而回溯调整。',
    ],
    'usgsCaliber': [
        'USGS National Minerals Information Center 的 Mineral Commodity Summaries（MCS 2026，2026-02，公共领域）提供各国同表「2025e 冶炼产量 vs 2025e 年末产能」。本库沿用其作独立官方锚点，但本次核读核心表确认：表中列出的 12 个国家/地区与 Other countries 中无任何非洲国家单列。',
        '因此本页 USGS 对照图保持空态并注明原因，非洲各国全部位于 Other countries（2024 6,680 / 2025e 7,000 kt 产量；10,500 / 11,000 kt 年末产能，全球多地区合计），按纪律不为凑图反推南非、埃及、莫桑比克等分国年末产能。厂级产能改由 South32 与 Egyptalum 官网一手披露登记。',
    ],
    'planCaliber': [
        '本区无可核官方吨数的产能扩张或复产项目：Mozal 于 2026-03-15 进入 care & maintenance 后，South32 公告仅给出一次性成本约 US$60M、年维护费约 US$5M（100% 基准），未公布复产条件、时间表或复产吨数；媒体关于「政府调解 / 未来重启」的转述不符合一手纪律。',
        'Hillside FY27 产量指引 720 kt（与 FY26 717 kt、铭牌 720 ktpa 接近）是存量产能利用率指引，不是新增产能；South32 2026-04-28 与 Eskom 推进的新长期电力方案目标 2031 年起且须满足监管要求，亦无产能吨数。',
        '股权变更不是产能增减：2026-07-01 South32 宣布将含 Hillside（100%）在内的铝价值链资产出售给 Alcoa，隐含企业价值最高 US$5.6B（含约 US$1.2B 复垦拨备），预计 H2 FY27 完成、尚待股东批准；Mozal 被排除在该交易外且剥离仍在积极考虑。',
    ],
    'powerCaliber': [
        '本区右下槽位画「运行比例 / 达成率」而非电价：Hillside 99.6% 为本库按 ASX 2026 年报 FY26 产量 717 kt ÷ South32 官网 solid metal capacity 720 kt 自算（非官方披露开工率，且 FY26 受限电影响）；Mozal 103% 为 South32 LSE RNS 官方披露的 FY26 产量 248 kt 对 FY26 指引 240 kt 的达成率（63.7% 权益、截至 2026 年 3 月）。',
        '两条定义、期间、权益口径完全不同，仅并列展示、不可横向比较或求均值。与欧洲（Eurostat 统一档位含税工业电价）、GCC（槽台数重启比例）、北美（USGS 同表产能利用率）、南美（公司权益运行比例 / 财年装机利用率 / 厂级产量÷产能）亦不可横比。',
        '电力成本背景（不折算为单厂电价）：Hillside 2026-04-28 推进与 Eskom 的新长期电力方案目标 2031 年起；Hillside FY26 运营单位成本 US$2,298/t（FY25 2,507，受兰特与能源价格指数化影响）；Mozal FY26 运营单位成本 US$2,571/t，因 2026-03 后无充足可负担电力停产维护。',
    ],
    'sourceGroups': [
        {
            'group': '官方统计（IAI / USGS）',
            'items': [
                {'label': 'IAI Primary Aluminium Production（Africa Includes 表与月度导出）', 'url': U_IAI},
                {'label': 'USGS MCS 2026 铝分册（非洲未单列，并入 Other countries）', 'url': U_USGS},
            ]
        },
        {
            'group': '交易所与法定披露（ASX / LSE）',
            'items': [
                {'label': 'South32 Annual Report 2026（ASX，Hillside 717 / Mozal 248 kt）', 'url': U_S32_AR26},
                {'label': 'South32 市场公告：Mozal Aluminium Placed on Care and Maintenance（2026-03-16）', 'url': U_S32_MOZ_RNS},
                {'label': 'South32 LSE RNS Quarterly Report: June 2026（RNS 9794M）', 'url': U_S32_RNS},
            ]
        },
        {
            'group': 'South32 官网与新闻稿',
            'items': [
                {'label': 'South32 Southern Africa（Hillside 720kt per year 产能）', 'url': U_S32_SA},
                {'label': 'South32 Hillside Aluminium 资产页', 'url': U_S32_HILL},
                {'label': 'South32 Mozal Aluminium 资产页', 'url': U_S32_MOZ},
                {'label': 'South32 Agreement to sell aluminium value chain assets to Alcoa（2026-07-01）', 'url': U_S32_SALE},
                {'label': 'Hillside Aluminium Celebrates 30 Years of Production（2026-05-08）', 'url': U_S32_30Y},
            ]
        },
        {
            'group': '埃及公司官网',
            'items': [
                {'label': 'Egyptalum 官网（About / Chairman Message：320,000 tons annually）', 'url': U_EGYPTALUM},
            ]
        },
    ],
    'curCap': [
        {
            'country': '南非', 'company': 'South32 Hillside Aluminium（100% 持有运营）',
            'built': '72.0', 'builtNum': 72.0,
            'operating': 'FY26 产量 71.7 万吨（717 kt），受限电影响仍持续测试最大技术能力；FY27 指引 72.0 万吨',
            'opNum': None, 'capRun': 72.0, 'capRestart': 0, 'capIdle': 0,
            'status': '绿段 72.0 = Hillside 官方 solid metal production capacity 720kt per year；本库按 FY26 717/720 自算 99.6%，非官方开工率。FY26 运营单位成本 US$2,298/t。',
            'caliber': 'South32 Southern Africa 官网：100 per cent owned and operated by South32 with solid metal production capacity of 720kt per year；ASX 2026 年报 p.46：FY26 717 kt、FY25 718 kt、FY27 指引 720 kt（不假设限电影响）；South32 持股 100%。2026-05-08 新闻稿称其为南半球最大且南非唯一原铝厂，年报 p.74 注 19 确认 Bayside Aluminium 已关闭。',
            'asof': '2026-06-30（FY26 末）', 'url': U_S32_SA
        },
        {
            'country': '埃及', 'company': 'Aluminium Company of Egypt（Egyptalum）',
            'built': '32.0', 'builtNum': 32.0,
            'operating': '官网仅披露 320,000 tons annually 装机/年产能，未核到 2025/2026 官方实际产量，不推算运行率',
            'opNum': None, 'capRun': 32.0, 'capRestart': 0, 'capIdle': 0,
            'status': '绿段 32.0 = 官网 2010 年 4 月预焙槽升级后 320,000 tpa；12 wards、552 cells。产量缺失不填，故不画开工比例。',
            'caliber': 'Egyptalum 官网 About Egyptalum：「In April 2010, all production lines were rehabilitated and upgraded to pre-baked cells to reach 320,000 tons annually」；Chairman Message：「12 wards ... a total of 552 cells producing annually 320 thousand tons of raw and half forged aluminum」。媒体转引的 30—35 万吨/年与 2025/2026 产量不入库。',
            'asof': '官网现行披露（核读 2026-12-28）', 'url': U_EGYPTALUM
        },
    ],
    'curOut': [
        {
            'metric': '非洲区域合计（IAI Africa）', 'country': '非洲', 'period': '2025', 'pkey': '2025', 'ptype': '年度(月加总)',
            'value': '161.5', 'num': 161.5, 'unit': '万吨',
            'caliber': '本库按 IAI 官方 CSV 月度原值加总 1,615 kt ÷10；Includes：Cameroon, Egypt, Ghana, Mozambique, Nigeria, South Africa；无 ** 未报告国。',
            'url': U_IAI
        },
        {
            'metric': '非洲区域合计（IAI Africa）', 'country': '非洲', 'period': '2026 1—11 月', 'pkey': '2026', 'ptype': '年度(月加总)',
            'value': '107.8', 'num': 107.8, 'unit': '万吨',
            'caliber': '本库按 IAI 官方 CSV 2026 年 1—11 月原值加总 1,078 kt ÷10；上年同期 1,478 kt（147.8 万吨），同比 -27.06%；11 月 8.6 万吨（同比 -35.34%）。',
            'url': U_IAI
        },
        {
            'metric': 'Hillside 原铝可销售产量（South32 100%）', 'country': '南非', 'period': 'FY26（2025-07—2026-06）',
            'pkey': 'FY26', 'ptype': '财年', 'value': '71.7', 'num': 71.7, 'unit': '万吨',
            'caliber': 'South32 ASX 2026 年报 p.46 与 LSE RNS 20 July 2026：717 kt（FY25 718 kt，同比 0%）；100% South32 权益；财年口径，不与 IAI 自然年相加。',
            'url': U_S32_AR26
        },
        {
            'metric': 'Mozal 原铝可销售产量（South32 63.7% 权益）', 'country': '莫桑比克', 'period': 'FY26（截至 2026-03）',
            'pkey': 'FY26', 'ptype': '财年(权益)', 'value': '24.8', 'num': 24.8, 'unit': '万吨',
            'caliber': 'South32 ASX 2026 年报 p.47 与 LSE RNS：248 kt（FY25 355 kt，同比 -30%）；FY26e 指引 240 kt，达成率 103%；2026-03-15 起 care & maintenance，4Q26 产量 "-"。不乘 1/0.637 反推全厂。',
            'url': U_S32_RNS
        },
        {
            'metric': 'Hillside FY27 产量指引（公司官方展望）', 'country': '南非', 'period': 'FY27e',
            'pkey': 'FY27e', 'ptype': '财年指引', 'value': '72.0', 'num': 72.0, 'unit': '万吨',
            'caliber': 'South32 ASX 2026 年报 p.34/p.46 与 LSE RNS：FY27 production guidance 720 kt，不假设任何限电影响；属公司官方展望，不是已实现产量，也不是区域年度预测。',
            'url': U_S32_AR26
        },
    ],
    'planCap': [],
    'planOut': [],
    'capPolicy': [
        {
            'date': '2026-03-15 / 2026-03-16', 'pkey': '2026-03-15', 'group': '停产 / 关停',
            'item': 'South32 莫桑比克 Mozal 因电力转入 care and maintenance',
            'capNum': None, 'valueText': '—',
            'condition': '现行电力协议 2026 年 3 月到期后未能获得充足且可负担的电力；一次性成本约 US$60M、年维护费约 US$5M（100% 基准），Worsley 氧化铝转售第三方。South32 官方未披露可核铭牌产能，不以媒体 56/58 万吨填数；IAI 非洲月度由 2026-03 的 11.2 万吨降至 2026-04 的 9.0 万吨，2026 1—11 月同比 -27.06%。',
            'org': 'South32 Limited（ASX / LSE / JSE 市场公告）', 'url': U_S32_MOZ_RNS
        },
        {
            'date': '2026-08-27 披露（历史状态）', 'pkey': '2026-08-27', 'group': '停产 / 关停',
            'item': '南非 Bayside Aluminium 冶炼厂已关闭',
            'capNum': None, 'valueText': '—',
            'condition': 'South32 Annual Report 2026 p.74 注 19 明确列为已关闭（135ha）；2026-05-08 新闻稿称 Hillside 为南非唯一原铝生产商。官方未给关停产能吨数，不倒推历史产能。',
            'org': 'South32 Limited（ASX Annual Report 2026）', 'url': U_S32_AR26
        },
        {
            'date': '2026-07-01', 'pkey': '2026-07-01', 'group': '股权变更 / 长期电力',
            'item': 'South32 将 Hillside 等铝价值链资产出售给 Alcoa（预计 H2 FY27 完成）',
            'capNum': None, 'valueText': '—',
            'condition': '含 Hillside Aluminium (100%)、Worsley Alumina (86%)、MRN (33%)、Brazil Alumina (36%)、Brazil Aluminium (40%)；隐含企业价值最高 US$5.6B，Alcoa 另承担约 US$1.2B 复垦拨备，尚待 South32 股东批准等先决条件。属股权转移而非产能增减。',
            'org': 'South32 Limited（官网公告页）', 'url': U_S32_SALE
        },
        {
            'date': '2026-07-01', 'pkey': '2026-07-01-excl', 'group': '股权变更 / 长期电力',
            'item': 'Mozal 被排除在 Alcoa 交易外，维持维护保养并考虑剥离',
            'capNum': None, 'valueText': '—',
            'condition': '官网原文：Mozal Aluminium is excluded from the Transaction and remains on care and maintenance, with divestment under active consideration。无复产时间表和复产吨数。',
            'org': 'South32 Limited（官网公告页）', 'url': U_S32_SALE
        },
        {
            'date': '2026-04-28', 'pkey': '2026-04-28', 'group': '股权变更 / 长期电力',
            'item': 'South32 与 Eskom 推进 Hillside 新长期电力方案，目标 2031 年起',
            'capNum': None, 'valueText': '—',
            'condition': 'ASX 2026 年报 p.13：targeted to commence in 2031 subject to compliance with all regulatory requirements；FY27 继续推进，先于资产出售交割。无披露新增产能吨数。',
            'org': 'South32 Limited（ASX Annual Report 2026）', 'url': U_S32_AR26
        },
        {
            'date': '2026-07-20 / 2026-08-27', 'pkey': 'FY27e', 'group': '单厂产量指引（非产能新增）',
            'item': 'Hillside FY27 产量指引 720 kt（FY26 实际 717 kt）',
            'capNum': None, 'valueText': '—',
            'condition': '存量产线维持最大技术能力测试，指引不假设限电影响；与铭牌 720 ktpa 接近，属利用率指引而非新增产能，且为 South32 财年公司展望，不计入非洲区域年度产量预测。',
            'org': 'South32 Limited（LSE RNS / ASX Annual Report 2026）', 'url': U_S32_RNS
        },
    ],
    'events': [
        {
            'date': '2026-11 / 2026-12 核读', 'org': '国际铝业协会（IAI）', 'type': '官方月度统计', 'tone': 'neutral',
            'title': 'IAI Africa 月度序列：2026 年 1—11 月 107.8 万吨，同比 -27.06%',
            'impact': '2025 全年 161.5 万吨；2026-03 11.2 → 2026-04 9.0；2026-11 为 8.6 万吨（同比 -35.34%）。Includes 表无 ** 未报告国，非洲六国均在列',
            'url': U_IAI
        },
        {
            'date': '2026-08-27', 'org': 'South32 Limited（ASX 年报）', 'type': '法定年报', 'tone': 'policy',
            'title': 'Annual Report 2026：Hillside FY26 717 kt、Mozal FY26 248 kt，Bayside 已关闭',
            'impact': 'Hillside 100% 权益、FY27 指引 720 kt、运营单位成本 US$2,298/t；Mozal 63.7% 权益、2026-03-15 起 care & maintenance、4Q26 零产量；p.74 注 19 确认 Bayside 关闭',
            'url': U_S32_AR26
        },
        {
            'date': '2026-07-20', 'org': 'South32 Limited（LSE RNS 9794M）', 'type': '季度产量公告', 'tone': 'policy',
            'title': 'Quarterly Report: June 2026：Hillside 717 kt 持平，Mozal 248 kt（指引达成 103%）',
            'impact': 'Hillside 受限电仍测试最大技术产能，FY27 指引维持 720 kt；Mozal 4Q26 产量 "-"、销量 46 kt 为库存消化；103% 为权益产量对指引达成率',
            'url': U_S32_RNS
        },
        {
            'date': '2026-07-01', 'org': 'South32 Limited', 'type': '资产出售公告', 'tone': 'policy',
            'title': '与 Alcoa 签署约束性有条件协议出售铝价值链资产，Mozal 排除在外',
            'impact': 'Hillside (100%) 等资产隐含企业价值最高 US$5.6B、另含约 US$1.2B 复垦拨备，预计 H2 FY27 完成；Mozal 维持 care & maintenance 并考虑剥离',
            'url': U_S32_SALE
        },
        {
            'date': '2026-05-08', 'org': 'South32 Limited', 'type': '公司新闻稿', 'tone': 'neutral',
            'title': 'Hillside Aluminium 投产 30 周年：南半球最大、南非唯一原铝厂',
            'impact': '1996-04-19 由曼德拉总统揭幕，2003 年扩建后持续测试最大技术产能；新闻稿中「500,000kt / 720,000kt」为单位笔误，本库产能以官网 720kt per year 为准',
            'url': U_S32_30Y
        },
        {
            'date': '2026-04-28', 'org': 'South32 Limited', 'type': '电力方案披露', 'tone': 'policy',
            'title': '推进与 Eskom 的 Hillside 新长期电力方案，目标 2031 年起',
            'impact': '须满足全部监管要求，FY27 继续推进且先于铝资产出售交割；Hillside FY26 运营单位成本受兰特走强与能源成本指数化影响，同比降 8% 至 US$2,298/t',
            'url': U_S32_AR26
        },
        {
            'date': '2026-03-16', 'org': 'South32 Limited（ASX / LSE / JSE）', 'type': '停产公告', 'tone': 'negative',
            'title': 'Mozal Aluminium 于 2026-03-15 转入 care and maintenance',
            'impact': '六年谈判后仍无法确保 2026 年 3 月后充足且可负担电力；一次性成本约 US$60M、年维护费约 US$5M（100% 基准）；股权 South32 63.7% / IDC 32.4% / 莫政府 3.9%',
            'url': U_S32_MOZ_RNS
        },
        {
            'date': '2026-02', 'org': '美国地质调查局（USGS）', 'type': '官方统计', 'tone': 'neutral',
            'title': 'Mineral Commodity Summaries 2026：非洲国家未单列，全部进入 Other countries',
            'impact': 'Other countries 2025e 产量 7,000 kt、年末产能 11,000 kt（全球多地区合计）；不为凑图反推南非、埃及、莫桑比克分国年末产能',
            'url': U_USGS
        },
        {
            'date': '官网现行（2010-04 升级）', 'org': 'Aluminium Company of Egypt（Egyptalum）', 'type': '公司官网披露', 'tone': 'neutral',
            'title': 'Egyptalum 预焙槽升级完成后年产能 320,000 吨',
            'impact': '12 wards、552 cells；官网未核到 2025/2026 官方实际产量，仅登记装机/年产能 32.0 万吨/年',
            'url': U_EGYPTALUM
        },
    ],
}

# 产能色段加总闭合断言
for row in AF['curCap']:
    assert round((row['capRun'] + row['capRestart'] + row['capIdle']) * 10, 6) == round(row['builtNum'] * 10, 6), row['country']
assert sum(r['builtNum'] for r in AF['curCap']) == 104.0
assert len(monthly) == 23

with open(os.path.join(AF_RAW, 'source_register.json'), 'w', encoding='utf-8') as f:
    json.dump(SOURCES_OUT, f, ensure_ascii=False, indent=2)
with open(os.path.join(AF_RAW, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(EXCERPTS))

s = open(REGIONS_JS, encoding='utf-8').read()
i = s.index('window.OS_REGIONS = ') + len('window.OS_REGIONS = ')
j = s.rindex(';')
d = json.loads(s[i:j])
assert set(d.keys()) == {'europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania'}
d['africa'] = AF
out = s[:i] + json.dumps(d, ensure_ascii=False, indent=2) + s[j:]
open(REGIONS_JS, 'w', encoding='utf-8').write(out)

print('已写出 data/raw/africa/source_register.json 与 verified_web_excerpts.md')
print('已更新 regions.js 的 africa 段：',
      'curCap', len(AF['curCap']), 'curOut', len(AF['curOut']),
      'planCap', len(AF['planCap']), 'planOut', len(AF['planOut']),
      'progressBars', len(AF['progressBars']),
      'capPolicy', len(AF['capPolicy']), 'events', len(AF['events']),
      'sourceGroups', [len(g['items']) for g in AF['sourceGroups']])
