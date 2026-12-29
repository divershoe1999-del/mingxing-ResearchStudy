# -*- coding: utf-8 -*-
"""构建复核修订后的亚洲除中/GCC（asiaExCn）子页数据并写入 regions.js、独立信源登记，
同时把 Hy 误放入 europe 信源目录的亚洲来源与摘录清理移出（保留欧洲自身引用链接）。

复现：python 数据库/scripts/build_asia_data.py
纪律：仅 tier='primary' 官方统计 / LME 公告 / 交易所法定披露 / 公司年报与官网原文；券商研报与媒体转引不入库。
本地不留大体积 PDF/HTML 原件，只保留可点击官方链接、来源元数据与关键原文摘录。
"""
import csv
import json
import os
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
ASIA_RAW = os.path.join(ROOT, 'data', 'raw', 'asiaExCn')
EU_RAW = os.path.join(ROOT, 'data', 'raw', 'europe')
os.makedirs(ASIA_RAW, exist_ok=True)

# ---------------- 1. IAI 官方 CSV 核验月度、年度与未报告估计列 ----------------
with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
    rd = csv.reader(f, delimiter=';')
    hdr = [h.strip('"') for h in next(rd)]
    ca = hdr.index('Asia (ex China)')
    cu = hdr.index('Estimated Unreported to IAI')
    kt, unrep = {}, {}
    for row in rd:
        if not row or not row[0].strip('"'):
            continue
        y, m = int(row[0][:4]), int(row[0][5:7])
        v = row[ca].strip('"')
        if v != '':
            kt[(y, m)] = float(v)
            u = row[cu].strip('"')
            unrep[(y, m)] = float(u) if u else 0.0

monthly = []
for y in (2025, 2026):
    for m in range(1, 13):
        if (y, m) not in kt:
            continue
        monthly.append({
            'period': f'{y}-{m:02d}',
            'v': round(kt[(y, m)] / 10.0, 1),
            'yoy': round((kt[(y, m)] / kt[(y - 1, m)] - 1.0) * 100, 1),
        })
assert len(monthly) == 23
assert sum(kt[(2024, m)] for m in range(1, 13)) == 4812.0
assert sum(kt[(2025, m)] for m in range(1, 13)) == 4859.0
assert sum(kt[(2025, m)] for m in range(1, 12)) == 4444.0
assert sum(kt[(2026, m)] for m in range(1, 12)) == 4555.0
assert kt[(2026, 11)] == 417.0
yoy_26 = (sum(kt[(2026, m)] for m in range(1, 12)) / sum(kt[(2025, m)] for m in range(1, 12)) - 1) * 100
assert round(yoy_26, 2) == 2.50

# 核实 IAI 未报告估计列是按天数机械填平：2025 与 2026 年 1—11 月加总完全一致
assert sum(unrep[(2025, m)] for m in range(1, 13)) == 2754.0
assert sum(unrep[(2025, m)] for m in range(1, 12)) == 2520.0
assert sum(unrep[(2026, m)] for m in range(1, 12)) == 2520.0
assert all(unrep[(2026, m)] == (212.0 if m == 2 else (234.0 if m in (1, 3, 5, 7, 8, 10) else 226.0)) for m in range(1, 12))

# ---------------- 2. 一手官方原文链接 ----------------
U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_USGS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_IRAN_MYB = 'https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf'
U_TAJIK_MYB = 'https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-tajikistan.pdf'
U_LME_HCAI = 'https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf'

U_VED_Q4 = 'https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf'
U_BALCO_AR = 'https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf'
U_VED_OPS = 'https://vedantaaluminium.com/?p=19/'
U_VED_UTKAL = 'https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/'
U_HIN_GLANCE = 'https://www.hindalco.com/iar-summary-online-report-2026/pdf/Our%20Business%20at%20a%20Glance.pdf'
U_HIN_Q4 = 'https://hindalco.com/media/press-releases/hindalco-results-q4-fy26'
U_HIN_Q2 = 'https://www.hindalco.com/Upload/PDF/investor-presentation-q2fy26.pdf'
U_HIN_BSE = 'https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf'
U_AB_CHAIR = 'https://www.adityabirla.com/zh/media/stories/chairman-kumar-mangalam-birlas-speech-at-the-67th-agm-of-hindalco-industries-limited'
U_NALCO_PR = 'https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or'
U_NALCO_HOME = 'https://nalcoindia.com/'

U_PM_IAR = 'https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf'
U_INA_HOME = 'https://inalum.id/en/'
U_INA_AGM = 'https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan'
U_INA_MEM = 'https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah'
U_KAI_HIST = 'https://adarominerals.id/pages/view/sejarah.html'
U_ADRO_FS = 'https://www.alamtri.com/files/news/berkas_eng/2365/FS%20Alamtri%20Resources%20Indonesia%20Tbk%2030%20Sep%202026.pdf'
U_KAI_HEDGE = 'https://www.alamtri.com/files/news/berkas_eng/2363/ADRO_Keterbukaan%20Informasi_AlamTri%20-%20KAI_English.pdf'

U_ERG_KAS = 'https://erg.kz/en/enterprises/ao-kazaxstanskii-elektroliznyi-zavod-kez'
U_ETI = 'https://www.etialuminyum.com/en/hakkimizda'

S = []
def add_src(url, org, title, pub_date, access_way, key_facts, risk):
    S.append({
        'url': url, 'org': org, 'title': title, 'pub_date': pub_date,
        'access_way': access_way, 'tier': 'primary',
        'key_facts': key_facts, 'caliber_risk': risk,
    })

add_src(U_IAI, '国际铝业协会（IAI）', 'Primary aluminium production（Includes 国别区间注释与全量月度 CSV）', None,
        'IAI 官网统计页 + 本地已核对的官方全量 CSV（分号分隔，单位 kt）',
        'Asia (ex China) 2024 全年 4,812 kt、2025 全年 4,859 kt、2025 1—11 月 4,444 kt、2026 1—11 月 4,555 kt、2026-11 为 417 kt（同比 +4.5%）。Includes：India、Indonesia (1/1979-Present)、Kazakhstan、Turkey (3/1976-Present) 无 **；Malaysia**、Iran**、Tajikistan** (1/2020-Present)、Azerbaijan**、Japan** 等带 **。Estimated Unreported to IAI 列 2025 全年 2,754 kt，2025 与 2026 年 1—11 月均精确等于 2,520 kt（31 天月 234、30 天月 226、2 月 212）。',
        '列名 Asia (ex China) 只含向 IAI 报告的四个国家，不含 ** 未报告国；未报告估计列按月固定天数机械填列，不能用来追踪 KAI 等新厂爬坡。')
add_src(U_USGS, '美国地质调查局（USGS）', 'Mineral Commodity Summaries 2026 — Aluminum', '2026-02-06',
        'USGS 官网公开 PDF（CC0 公共领域）',
        'World Smelter Production and Capacity 表：印度 2024 e4,200 / 2025e 4,200（产量）、年末产能 2024 4,200 / 2025e 4,200 kt；马来西亚 2024 e1,050 / 2025e 1,100（产量）、产能 1,080 / 1,080 kt。正文注明马来西亚 2024 产量据公司与政府报告大幅修订；印尼、哈萨克、土耳其并入 Other countries。另载印尼北加里曼丹 500,000 t/yr 冶炼厂预计 2025 年末开始运行。',
        'e 为 2026-02 发布时的估计值（三位有效数字舍入），不是最终核定值；只单列印度与马来西亚两国，不可与 IAI 列直接相加（马来西亚为 IAI ** 国）。')
add_src(U_IRAN_MYB, '美国地质调查局（USGS）', 'The Mineral Industry of Iran (Minerals Yearbook 2024)', None,
        'USGS Publications Warehouse 官方 PDF（curl 200，25 页）',
        '正文 Aluminum：伊历 FY2024 原铝产量 SALCO 243,705 t、IRALCO 175,119 t、Almahdi 152,478 t、Iran Alumina Co. (IAC) 33,224 t；表 1 Aluminum, primary, metal 2024 = 604,526 t（四厂加总精确一致）。设施表：Almahdi 257,000e t、IAC Jajarm 40,000e t、IRALCO Arak 230,000e t、SALCO 300,000e t，产能合计 827,000 t/年（82.7 万吨/年）。',
        '产能四项均带 e（USGS 估计值）；FY2024 为伊朗财年（约 2024-03-21 至 2025-03-20）非自然年；伊朗在 IAI 为 ** 未报告国。')
add_src(U_TAJIK_MYB, '美国地质调查局（USGS）', 'The Mineral Industry of Tajikistan (Minerals Yearbook 2023)', None,
        'USGS Publications Warehouse 官方 PDF（curl 200，10 页）',
        '表 2 Structure of the Mineral Industry：TALCO Tursunzoda smelter Annual capacity 100（千吨，表头注 e 估计值）；表 1 原铝产量 2022 62,000 t、2023 66,000 t（正文称同比增 6%）。正文提及与中国 CMEC 的 TALCO 现代化改造协议。',
        'USGS 估计年产能 100 kt 与媒体常引历史设计产能 517 kt 差异极大，前者反映受限有效产能；故不与各国名义装机混画。')
add_src(U_LME_HCAI, '伦敦金属交易所（LME）', 'LME Notice 26/285 — Listing of High Grade Primary Aluminium Brand HCAI', '2026-11-25',
        'LME 官网官方公告 PDF（curl 200，6 页）',
        '「An annual plant capacity: 480,000mt」——Brand: HCAI，Producer: PT. Hua Chin Aluminum Indonesia，Plant 位于 Labota, Bahodopi, Kab. Morowali, Sulawesi Tengah（印尼 Morowali 工业园）。品牌立即获准用于 LME 高纯铝合约交割，仓单自 2026-12-02 起可签发。',
        '480,000 mt 为工厂年产能（plant capacity），不等于当年实际产量或全部已出口/已交割量；Hy 原稿漏计该厂。')

add_src(U_VED_Q4, 'Vedanta Limited', 'Q4 & FY26 Earnings Presentation（Segment Summary – Aluminium）', '2026-05',
        '公司官网业绩演示 PDF（curl 200 全量 4.25 MB，47 页，已核读）',
        'p.11/p.33：FY26 Total Aluminum Production 2,456 kt（FY25 2,422 kt，+1%），Jharsuguda 1,857 kt、BALCO 599 kt；Aluminum Sales 2,451 kt（FY25 2,414 kt）。p.17 项目进展：BALCO Smelter Expansion (commissioning initiated)。',
        '本 PDF 不含「additional 3 MTPA greenfield in planning」字样——Hy 原稿把 300 万吨绿地规划链接错挂到此文件，已更正到 Vedanta 2026-03-31 官方新闻稿。财年为 2025-04 至 2026-03。')
add_src(U_BALCO_AR, 'Bharat Aluminium Co.（BALCO）', 'Integrated Annual Report 2025-26', '2026-08',
        '公司官方 CDN 年报 PDF（curl 200，23.17 MB，151 页，已核读）',
        'p.6：0.9937 MTPA Installed Smelting Capacity；598 KT Hot Metal Production (FY2025-26)；60% Capacity Utilisation (FY2025-26) Including newly commissioned。p.13 销量 599 KT。新线 525 kA（PL3 持续爬坡）、自备电厂 1,740 MW。',
        '99.37 万吨装机已含新 525 kA 线；59.8 为热金属产量、59.9 为销量/集团口径差。产能利用率 60% 是含新线整体值，不可反推净新增产量。')
add_src(U_VED_OPS, 'Vedanta Aluminium Metal Limited', 'Our Operations（Jharsuguda 与 BALCO 产能页）', None,
        '公司官网运营页（curl 200，已核读）',
        'Jharsuguda「aluminium smelting capacity of 1.85 MTPA and an associated 3615 MW thermal power generation facility」；BALCO「operates a 0.58 MTPA aluminium smelter」。',
        'BALCO 此处仍写旧装机 0.58 MTPA（合 Vedanta 243 万吨），与 BALCO 年报 0.9937 MTPA 差 41.37 万吨，本库取年报新数并并列说明。')
add_src(U_VED_UTKAL, 'Vedanta Aluminium Metal Limited', 'Vedanta Aluminium Reaffirms its Commitment to Odisha on Utkal Divas（官方新闻稿）', '2026-03-31',
        '公司官网新闻稿 HTML（curl 200，已核读）',
        '「₹1.8 lakh crore new investments in pipeline across Odisha」；「advancing a ₹1.8 lakh crore greenfield project in Odisha’s Dhenkanal and Rayagada district… The project includes a 3 MTPA aluminium smelter, a 4,900 MW power plant, a 6 MTPA alumina refinery, and a world-class downstream Aluminium Park」。',
        '官方定位是 pipeline / envisioned 远期绿地项目，非 FID 落地或在建工程；300 万吨不可计入在建或现有产能。')
add_src(U_HIN_GLANCE, 'Hindalco Industries', 'Our Business at a Glance（IAR 2025-26 摘要 PDF）', None,
        '公司官网 PDF（curl 200，1.40 MB，已核读）',
        'Production Capacity：「1.34 million MT Aluminium Upstream (Primary Metal)」（下游 VAP 0.60 million MT）。',
        '134 万吨/年是上游原铝产能，0.60 million MT 为下游加工产能不可混入；该数为现有装机，不含未来 Aditya 扩建。')
add_src(U_HIN_Q4, 'Hindalco Industries', 'Hindalco Results Q4 FY26（业绩新闻稿）', None,
        '公司官网新闻稿 HTML（FetchURL 核读）',
        'Upstream 表仅披露 Shipments：FY26 1,350 KT（FY25 1,327 KT）；正文称 All Upstream expansion projects progressing well。',
        '1,350 KT 为出货量（Shipments）不是产量，仅作规模旁证且标明非产量。')
add_src(U_HIN_Q2, 'Hindalco Industries', 'Investor Presentation Q2 FY26（产能扩建分期表）', None,
        '公司官网演示 PDF（此前核读 p.27 原文）',
        'p.27 Target Commissioning：Aditya Aluminium Smelter Ph 1 (181Kt) FY 2028、Ph 2 (193Kt) FY 2029，合计 374 kt（37.4 万吨/年）。',
        '181+193=374 kt 与 BSE 法定公告 3.6 lakh t（36 万吨）差 1.4 万吨；集团主席致辞写 37.4 万吨。本库主用 37.4 并并列 BSE 36。')
add_src(U_HIN_BSE, 'Hindalco Industries（BSE/NSE 法定披露）', 'Hindalco announces Rs. 21,000 cr FRP facilities in Odisha（Aditya 冶炼扩建）', '2026-01-27',
        '公司官网交易所公告 PDF（3 页，已核读 p.2）',
        'p.2：「₹21,000-crore, 3.6 lakh-tonne-per-annum smelter expansion at its Aditya Aluminium complex」（用词 flagged）；同时宣布投产 1.7 lakh 吨 FRP 设施。',
        '法定公告 36 万吨/年为约数，与分期 37.4 万吨差 1.4 万吨；二者都未投产，不计入现有 134 万吨装机。')
add_src(U_AB_CHAIR, 'Aditya Birla 集团 / Hindalco', 'Kumar Mangalam Birla 在第 67 届 Hindalco AGM 主席致辞', None,
        '集团官网致辞页（curl 200，已核读中文/原文段落）',
        '「Aditya冶炼厂的分阶段扩建项目正在按计划进行，扩建后将增加37.4万吨产能，而Mahan冶炼厂的类似扩建项目则正在评估中。这些项目加在一起，将使Hindalco的铝冶炼产能超过200万吨。」',
        'Mahan 扩建尚在评估、未给单厂精确吨数；不能用「200−134−37.4」自行反推精确吨数入数字列。')
add_src(U_NALCO_PR, 'NALCO（印度国家铝业公司）', 'NALCO Delivers Historic FY26 Performance（业绩新闻稿）', '2026-04-02',
        '公司官网新闻稿（curl 200，369 KB，正文已核读）',
        '「Highest-ever Cast Metal: 4.72 Lakh Tonne」；Calcined Alumina 22.75 LT；铝销量 4.74 LT。',
        '4.72 lakh 吨为 Cast Metal（铸造金属）口径，不等于 IAI 液态原铝定义；不可与 Angul 46 万吨电解装机直接做利用率。')
add_src(U_NALCO_HOME, 'NALCO（印度国家铝业公司）', '公司官网首页（冶炼厂产能）', None,
        '公司官网（curl 200，已核读）',
        '「Aluminium Smelter, Angul, Odisha (4,60,000 MT)」（即 460,000 MT = 46 万吨/年）。',
        '官网产能标注未细分在产与备用槽；FY26 铸造金属 47.2 万吨超 46 万吨属口径与超铭牌因素。')
add_src(U_PM_IAR, 'Press Metal Aluminium Holdings Berhad', 'Integrated Annual Report 2025（PMetal-IAR2025）', '2026-02',
        '公司官网年报 PDF（curl -k 200，16.55 MB，436 页，已核读）',
        'p.8/p.10：midstream smelting capacity of 1.08 million tonnes per annum as at the end of 2025（挤压 230,000 t/年）。p.23（CEO MD&A）：2024 年 Samalaju 三期火灾受影响电解槽全部修复后，「in the second half of 2025… molten aluminium production reached 98% of nameplate capacity」。',
        '98% 是 2025 下半年熔融铝产量相对铭牌的比例，不是全年产量；年报未给受损槽吨数，火灾行影响产能保留「—」。')
add_src(U_INA_HOME, 'PT INALUM (Persero)', 'INALUM 官网英文首页', None,
        '公司官网首页（curl 200，已核读）',
        '「275.000 tons Annual aluminium production capacity」；国有股份 100%。',
        '首页 275,000 t/年为整数宣传口径，2026-06 股东会公告 Pot Upgrading 后装机为约 274,000 t/年；本库采用较新的约 27.4 万吨/年并说明。')
add_src(U_INA_AGM, 'PT INALUM (Persero)', 'Inalum Cetak Rekor Kinerja dan Operasional Tertinggi（2025 年度股东会公告）', '2026-06-19（页面标 22 Jun）',
        '公司官网公告页（FetchURL 已核读）',
        '2025 年产量 280,082 mt（约 +2% yoy，50 年最高）、销量 280,141 mt；Pot Upgrading 将 Potline 2 的 170 台电解槽提至 235 kA，「menjadi sekitar 274.000 ton per tahun」。',
        '装机为「sekitar（约）274,000 吨」近似值，实际产量 280,082 t 超装机属超铭牌运行，不是错误。')
add_src(U_INA_MEM, 'PT INALUM (Persero)', 'Inalum Perkuat Hilirisasi Aluminium Nasional（Mempawah 项目动工公告）', '2026-02-06',
        '公司官网公告页（FetchURL 已核读）',
        '2026-02-06 groundbreaking：Smelter 产能 600,000 ton per tahun（60 万吨/年）+ SGAR 二期 100 万吨/年氧化铝；总投资 Rp104,55 triliun（约 USD 6.23 billion）；供电来自 PT Bukit Asam；建成后 INALUM 铝总产能约 90 万吨/年。',
        '已动工但未披露投产日期；60 万吨为未来新增、不计入当前 INALUM 装机。90−27.4≈62.6 与 60 接近但官方未解释零头差，不做算术强凑。')
add_src(U_KAI_HIST, 'PT Alamtri Minerals Indonesia Tbk（ADMR）', '公司官网 History（PT KAI 里程碑）', None,
        '公司官网页面（curl 200，HTML 全文含英文里程碑原文）',
        '「At the end of 2025… start of partial testing and commissioning of its aluminium smelter… ramp up… full production capacity of 500,000 tons per year」；「plans to expand to 1.5 million tons per year at full capacity」。',
        '50 万吨为设计满产产能（2025 末起爬坡，已计入现有装机蓝段）；150 万吨为远期愿景，远期增量 100 万吨无 FID 或投产时点。')
add_src(U_ADRO_FS, 'PT Alamtri Resources Indonesia Tbk（ADRO）', 'Interim Consolidated Financial Statements 30 September 2026（9M26 合并财报）', None,
        'AlamTri 官网财报 PDF（curl 200 全量 2.45 MB，153 页，已核读 p.16/79/104/105）',
        '附注 27 Revenue：9M2026 Penjualan aluminium（铝销售收入）第三方出口 511,562 + 国内 10,849 = Sub-total 522,411（千美元，即 5.224 亿美元，上年同期为 0）；成本 337,792 千美元。附注 9：期末铝存货 238,223 千美元、铝原料 88,829 千美元。附注 10：KAI 与 DBS、Morgan Stanley Capital Group (Singapore)、Standard Chartered 签订 LME 铝价商品远期套保合约，名义数量 69,400 MT（2026 年 10 月至 2027 年 5 月），KAI 收固定价付浮动价。p.16 集团结构表 KAI 业务 Metal processing，ADRO 有效权益 56%（2025 末 55%）。',
        '该财报未披露铝产量吨数（券商 UOB 报 9M26 产量 24.9 万吨属二手研报，不入库）；69,400 吨是套期保值衍生品名义吨数，媒体（如 SMM）将其表述为实物远期销售吨数不准确。')
add_src(U_KAI_HEDGE, 'PT Alamtri Resources Indonesia Tbk（ADRO）', 'Information Disclosure — KAI Commodity Hedging Facility（法定披露）', '2025',
        'AlamTri 官网披露 PDF（curl 200，9 页，已核读）',
        '披露 KAI 位于北加里曼丹工业园、生产铝锭，「At the end of 2025, KAI commenced partial testing and commissioning on the aluminum smelter and will strategically expand pot operations to achieve full production capacity in 2026」。',
        '法定披露定性说明 2026 年逐步达到满产，但未给出 2026 年内逐季达产吨数。')

add_src(U_ERG_KAS, 'Eurasian Resources Group（ERG）', 'Kazakhstan Aluminium Smelter JSC（企业官方页）', None,
        'ERG 官网企业页（curl 200，83 KB，已核读；用无 www/index.php 规范 URL）',
        '「250 thousand tonnes of high-grade aluminium per annum」；哈萨克斯坦唯一高品位原铝生产商；90% 产品出口。',
        '25 万吨为官方披露年产能；行业媒体提及 26.45 万吨非本官网口径，未混入。')
add_src(U_ETI, 'Eti Alüminyum A.Ş.', 'About Us — Turkey’s Driving Force in Aluminum（官网产能页）', None,
        '公司官网 About Us 页（curl 200，89.9 万字节 HTML，已核读）',
        '「production capacity of 400,000 tons of aluminum hydroxide, 260,000 tons of alumina, and 160,000 tons of cast products per year」；铝土矿处理 550,000 t/年；太阳能 777 MW、风电 129 MW。',
        '160,000 t/年是 cast products（铸造产品，含合金与再生料加工），不是电解原铝产能，故土耳其不画产能柱。')

# ---------------- 3. 组装 asiaExCn 数据结构 ----------------
asia = {
    'name': '亚洲（除中国，不含 GCC）',
    'iaiCol': 'Asia (ex China)；2010 年起不含已单列的 GCC 六国',
    'metricId': 'os.supply.output.asiaExCn',
    'lead': '本页已按一手公开来源复核修订（核对日 2026-12-25）：现有产能按国家整合，用色块图例区分正常在产装机与装机内新建爬坡；月度序列取自 IAI 官方 CSV，外部锚点用 USGS MCS 2026 同年末产能/产量对照；右下用官方披露的运行/负荷比例替代无统一公开序列的区域电价。未来扩建、远期概念、装机内爬坡与受损恢复分表分组加总，全部数值均可点击官方原文链接核对。',
    'capChartNote': '画柱范围：印度、印度尼西亚、马来西亚、伊朗、哈萨克斯坦五国已核到一手年产能吨数，合计 805.47 万吨/年（绿＋蓝段）；土耳其与塔吉克斯坦因口径问题只列下方折叠核对表不画柱。蓝段是「已含在现有装机内的新建调试/爬坡产线」，不是未来新增产能。',
    'monthlyNote': '月份（2025 年各月 → 2026 年各月；来源：IAI 官方月度导出 Asia (ex China) 列，2026 至 11 月）',
    'kpis': [
        {'label': 'IAI 亚洲除中产量（2026 年 1—11 月）', 'value': '455.5', 'unit': '万吨',
         'sub': '同比 +2.50%（上年同期 444.4 万吨）；2025 全年 485.9 万吨，不含 ** 未报告国', 'url': U_IAI},
        {'label': '印度公司口径原铝产能加总', 'value': '464.37', 'unit': '万吨/年',
         'sub': 'Vedanta 284.37（含 BALCO 新线 43.5 爬坡）+ Hindalco 134 + NALCO 46；USGS 2025e 为 420', 'url': U_BALCO_AR},
        {'label': '马来西亚 Press Metal 冶炼产能', 'value': '108', 'unit': '万吨/年',
         'sub': '2025 下半年熔融铝达铭牌 98%；IAI ** 未报告国，产量不计入左图 IAI 列', 'url': U_PM_IAR},
        {'label': '印尼现有装机（含新建爬坡）', 'value': '125.4', 'unit': '万吨/年',
         'sub': 'INALUM 27.4 在产 + KAI 50 爬坡 + HCAI 48（LME 公告 plant capacity，原稿漏计已补）', 'url': U_LME_HCAI},
    ],
    'monthly': monthly,
    'usgsCompare': [
        {'country': '印度', 'cap': 420, 'out': 420, 'note': 'USGS 2025e 冶炼产量 4,200 kt、年末产能 4,200 kt（均 e 估计值，三位有效数字舍入）'},
        {'country': '马来西亚', 'cap': 108, 'out': 110, 'note': 'USGS 2025e 冶炼产量 1,100 kt、年末产能 1,080 kt；2024 产量据公司与政府报告大幅修订'},
    ],
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '正常在产 / 常规运行（装机内）'},
        {'k': 'capRestart', 'color': '#0284c7', 'label': '新建产线调试 / 爬坡中（装机内）'},
    ],
    'capAxisNote': '建成 / 名义年产能（万吨/年）：绿色＋蓝色＝当前装机合计，蓝段已含在装机内',
    'usgsAxisNote': 'USGS MCS 2026 同表国家口径（万吨；e 为估计值、三位有效数字舍入）',
    'planBars': [
        {'label': 'Mempawah 冶炼厂（已动工）', 'v': 60, 'kind': 'ongoing', 'tag': '已动工',
         'note': '2026-02-06 动工，60 万吨/年原铝 + SGAR 二期 100 万吨/年氧化铝，总投资 Rp104.55 triliun（约 62.3 亿美元）；未披露投产日，不计入现有装机。', 'url': U_INA_MEM},
        {'label': 'Aditya 冶炼扩建（已公告投资）', 'v': 37.4, 'kind': 'ongoing', 'tag': '已公告投资',
         'note': 'Q2 FY26 演示 Ph1 181 kt（FY2028）+ Ph2 193 kt（FY2029）= 374 kt；BSE 2026-01-27 公告为 3.6 lakh t（36 万吨）₹21,000 crore；集团主席致辞亦写 37.4 万吨。此处取 37.4，36 口径并列留存。', 'url': U_HIN_Q2},
        {'label': 'KAI 远期扩产增量（规划目标）', 'v': 100, 'kind': 'cond', 'tag': '远期意向',
         'note': '官网里程碑载远期计划满负荷扩至 150 万吨/年，扣除一期 50 万吨（已计入现有装机蓝段）后远期增量为 100 万吨/年；无最终投资决议与投产时点。', 'url': U_KAI_HIST},
        {'label': 'Vedanta 绿地新厂（Dhenkanal 规划）', 'v': 300, 'kind': 'cond', 'tag': '远期绿地',
         'note': 'Vedanta Aluminium 2026-03-31 官方新闻稿：拟在奥里萨邦 Dhenkanal 与 Rayagada 推进 ₹1.8 lakh crore 绿地项目，含 3 MTPA（300 万吨/年）电解铝厂、4,900 MW 电厂与 6 MTPA 氧化铝厂；原稿误挂 Q4FY26 季报演示链接已更正，未披露 FID 与投产时点。', 'url': U_VED_UTKAL},
    ],
    'planLegend': [
        {'color': '#0284c7', 'label': '已动工 / 已公告投资（未投产）'},
        {'color': '#d97706', 'label': '远期意向 / 绿地概念（无 FID 与投产时点）'},
    ],
    'planAxisNote': '未投产规划产能（万吨/年）：蓝＝已动工或已公告投资，橙＝远期意向；均不含已计入现有装机的爬坡线',
    'progressBars': [
        {'label': 'Press Metal 熔融铝', 'short': 'Press Metal 熔融铝/铭牌', 'legend': 'Press Metal：熔融铝 / 铭牌', 'v': 98,
         'color': '#0d9488', 'tag': 'H2 官方披露', 'period': '2025-H2', 'org': 'Press Metal（IAR 2025）',
         'note': 'IAR 2025：2024 年 Samalaju 三期火灾受损电解槽全部修复后，2025 下半年熔融铝产量达到铭牌产能的 98%（官方直接披露比例，非全年产量）。', 'url': U_PM_IAR},
        {'label': 'BALCO 产能利用率', 'short': 'BALCO 产能利用率', 'legend': 'BALCO：产能利用率（含新线）', 'v': 60,
         'color': '#0284c7', 'tag': '含新线口径', 'period': 'FY2025-26', 'org': 'BALCO（2025-26 年报）',
         'note': 'BALCO 年报关键指标：Installed Smelting Capacity 0.9937 MTPA，Hot Metal Production 598 KT，Capacity Utilisation 60% Including newly commissioned。', 'url': U_BALCO_AR},
        {'label': 'INALUM 产量/装机', 'short': 'INALUM 产量/装机比', 'legend': 'INALUM：年产量 / 技改后装机（本库算）', 'v': 102.2,
         'color': '#d97706', 'tag': '本库计算', 'period': '2025', 'org': '本库按 INALUM 官方值计算', 'origin': 'tool',
         'note': '本库计算：2025 实际产量 280,082 mt ÷ Pot Upgrading 后官方装机约 274,000 t/年 = 102.22%（超铭牌运行；分母为官方「约」近似值，比例亦为约数）。', 'url': U_INA_AGM},
    ],
    'progressAxisNote': '比例（%）：绿/蓝为年报直接披露比例（定义不同），橙为本库按官方年产量÷技改后装机计算',
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '按国家汇总核到一手吨数的原铝产能：印度、印尼、马来西亚、伊朗、哈萨克五国画柱（合计 805.47 万吨/年）；绿段为正常在产装机，蓝段为已含在装机内的新建调试/爬坡产线（不是未来新增）。土耳其与塔吉克斯坦仅列下方折叠核对表、不画柱。',
        'capChartTitle': '亚洲（除中/GCC）主要国家现有原铝产能（万吨/年）',
        'capChartSub': '单位：万吨/年；每根柱总长＝该国当前建成/名义装机，蓝段是从装机中拆出的新建爬坡部分（见色块图例与下方口径框）',
        'sec2Lead': '左图为 IAI 官方月度产量（Asia (ex China) 报告列，不含 ** 未报告国）；右图为 USGS MCS 2026 单独列出的印度、马来西亚「2025e 年末产能 vs 2025e 产量」同表对照（USGS 该表把其余国家并入 Other countries）。',
        'monthlyTitle': 'IAI 亚洲（除中国、不含 GCC）原铝月度产量（万吨/月）',
        'monthlySub': '左轴为月产量（万吨），右轴为当月同比（%）；2025 与 2026 各月同比均由 IAI 官方月度原值计算',
        'usgsTitle': '外部官方锚点（USGS）：印度、马来西亚年末产能 vs 2025e 产量',
        'sec3Title': '扩建规划、运行负荷与事件时间线',
        'sec3Lead': '左图把「未计入现有装机」的未来扩建按推进确定性分级（已动工/已公告投资 vs 远期意向）；右图展示官方披露的运行/负荷比例，替代不可比、无统一公开序列的区域电价。下方影响表按性质分组小计，事件卡片均可点开原文链接。',
        'planTitle': '未来扩建项目分级（未计入现有装机，万吨/年）',
        'planSub': '只画尚未计入上方现有装机的未来项目：蓝色＝已动工或已公告投资（未投产），橙色＝远期意向/绿地概念（无 FID 与投产时点）',
        'powerTitle': '官方披露运行 / 负荷比例（%）',
        'powerSub': '替代无统一公开序列的区域电价：展示已核实的企业运行负荷指标，各条定义不同不可相加',
    },
    'boxTitles': {
        'capCaliber': '现有产能口径要点（产能 vs 产量、装机内爬坡与口径分歧）',
        'outCaliber': '月度产量口径要点（IAI 报告列、** 未报告国与估算列）',
        'usgsCaliber': '为什么用美国地质调查局（USGS）数据？2025e 代表什么？',
        'planCaliber': '未来规划分级口径要点（为何不再画 BALCO 43.5 与 KAI 50）',
        'powerCaliber': '运行/负荷图口径与电价边界说明',
    },
    'capPolicyNoteText': '加总说明：数字单元格只放纯数字（单位万吨/年），可直接复制进 Excel 求和；无精确吨数显示「—」且不参与加总。四个分组物理含义完全不同、绝不可跨组相加：①已动工/已公告扩建 97.4＝未计入现有装机的近期新增；②远期概念/意向 400＝无 FID 的远期上限（另有 Mahan 评估中无数）；③装机内新线爬坡 141.5＝01 图所有蓝色色段之和（印度 43.5＋印尼 KAI 50＋印尼 HCAI 48），已包含在上方现有产能柱内，不是未来新增；④受损恢复未披露吨数显示「—」。SQL 同源核对：SELECT period_type, SUM(value) FROM datapoint WHERE metric_id=\'os.supply.region.capImpact\' AND caliber LIKE \'[reg:asiaExCn]%\' GROUP BY period_type。',
    'capByCountry': True,
    'routeTitle': '可追溯方式说明（链接追溯，不留大原件）',
    'route': [
        '按你的要求，本地不保留大体积 PDF / HTML / Excel 原件；每条数据与每张图都附官方原文 URL（图表行链接、底部来源链接墙、al.db 的 source.url 三处一致），点击即可在线打开核对。',
        '本地仅保存小型核对台账：数据库/data/raw/asiaExCn/source_register.json（机构、标题、日期、获取方式、URL、tier=primary、关键数值与口径风险）与 verified_web_excerpts.md（关键段落逐字摘录）；亚洲来源已从 europe 同名文件中分离。',
        '核对优先打开：IAI 全量 CSV（Asia (ex China) 列）、LME 26/285 公告（HCAI 48 万吨）、Press Metal IAR 2025（1.08 Mt 与 98%）、BALCO 年报（0.9937 MTPA 与 60%）、Vedanta 2026-03-31 新闻稿（3 MTPA 绿地）、AlamTri 9M26 财报（5.224 亿美元铝收入与 69,400 吨套保名义量）、USGS 2024 Iran 年鉴设施表。',
        '明确排除的二手口径：券商 UOB 研报的 KAI 9M26 产量 24.9 万吨、全年目标 37 万吨为券商估算/转述，不入可用库；SMM 把 KAI 套保名义吨数 69,400 MT 表述为实物远期合约的说法已按财报附注 10 原文纠正；本区 IAI 列月度值 23 个月已逐月与原 CSV 核对 100% 一致。',
    ],
    'planOutNote': '暂无免费公开的官方机构对亚洲（除中国/GCC）区域未来原铝产量的吨数预测序列（商业机构付费预测无法公开核验原始序列，券商转引不符合信源纪律；公司出货/销售目标也不等于区域产量预测）。未来项目产能见左图与「规划建设或减少产能影响表」。',
    'capCaliber': [
        '产能 vs 产量不混用：本图全部是建成/名义年产能（万吨/年），不把年度产量画进产能柱；氧化铝、氢氧化铝、挤压材、下游 VAP 与自备电厂 MW 均不计入（如 Eti 官网 160,000 t/年 cast products 含铸造加工，不作电解原铝产能）。',
        '蓝段口径全页统一：蓝段＝已计入当前装机、但仍在调试/爬坡的新建产线设计装机（印度 BALCO 新线 43.5、印尼 KAI 50 与 HCAI 48，合计 141.5 万吨/年），绿色＝其余常规运行装机。印度绿段 420.87 为本库按 464.37−43.5 倒算的基数（公司未单列此数），蓝段本身也不是「已经多生产的净产量」。',
        '印度 464.37 = Vedanta 284.37（Jharsuguda 185＋BALCO 年报装机 99.37）+ Hindalco 134（IAR 上游 1.34 million MT）+ NALCO 46（官网 Angul 4,60,000 MT）。Vedanta 运营页仍写 BALCO 0.58 MTPA（旧数），与年报差 41.37 万吨；USGS 2025e 印度年末产能 420 万吨比公司加总低约 44.37 万吨（接近 BALCO 43.5 新线规模），USGS 未给专门脚注，本库并列呈现不强凑。',
        '印尼 125.4 = INALUM 约 27.4（2025 股东会公告 Pot Upgrading 后约 274,000 t/年；官网首页仍写旧整数 275,000）+ KAI 50.0（2025 末起调试爬坡）+ HCAI 48.0（LME 2026-11-25 公告 26/285 明载 Annual plant capacity: 480,000mt，PT Hua Chin Aluminum Indonesia，Morowali）。Hy 原稿漏计 HCAI 48 万吨，本次补入；HCAI 官方未给独立年产量吨数，保守归入新建爬坡蓝段。',
        '马来西亚 108（Press Metal IAR 2025 1.08 million t/年）与伊朗 82.7（USGS 2024 Iran 年鉴四厂 257,000e+40,000e+230,000e+300,000e t/年合计，均带 e 估计标记）在 IAI 都属 ** 未报告国；哈萨克 25（ERG 官网 250 thousand t/年）是 IAI 报告国。',
        '未画柱的两国：土耳其 Eti Alüminyum 官网只给 cast products 16 万吨（非电解口径）；塔吉克 TALCO 在 USGS 2023 年鉴表 2 列年产能 10 万吨（e 估计，2023 产量 6.6 万吨），与历史设计 51.7 万吨口径冲突大，不混进公司名义装机柱图。故本图 5 国合计 805.47 万吨/年 ≠ 地理全区全部物理产能。',
    ],
    'outCaliber': [
        'IAI 月度序列是「向 IAI 报告国」的原铝产量（不含合金添加剂与再生铝），官方 CSV 单位 kt ÷10 换算万吨；最新月为 2026-11（41.7 万吨，同比 +4.5%）。23 个月数值与同比已逐月同官方 CSV 核对一致。2010 年起 GCC 六国在 IAI 单列 GCC 列，与 Asia (ex China) 列不重叠。',
        '** 未报告国边界：现行 Asia (ex China) 无 ** 的报告国只有印度、印尼、哈萨克、土耳其四国；马来西亚（Press Metal 108 万吨/年产能）、伊朗、塔吉克（2020 起）、阿塞拜疆、日本等标 **，其产量进入全球单列 Estimated Unreported to IAI，不加回 IAI 亚洲列。因此 IAI 2025 年 485.9 万吨与 2026 年 1—11 月 455.5 万吨不是地理全区的总产量，更不能把 USGS 马来西亚 110 万吨直接加进去。',
        '为什么 KAI 大爬坡在 IAI 曲线里不明显：IAI「Estimated Unreported to IAI」列实测为按天数机械估算——2025 年 1—11 月与 2026 年 1—11 月合计完全相同（都是 2,520 kt），每月数值只随月份天数变（31 天月 234 kt、30 天月 226 kt、2 月 212 kt，2025 全年 2,754 kt）。该列不会随某厂投产而跳升，新厂产量体现需要等 IAI 调整国家报告或估算口径；公司季报收入与 LME 交割公告是更及时的旁证。',
        '财年、自然年与出货/产量口径：印度公司财年为 4 月 1 日—次年 3 月 31 日，伊朗财年约 3 月 21 日—次年 3 月 20 日；NALCO 47.2 万吨是 Cast Metal 铸造金属口径，Hindalco 135.0 万吨是上游出货量（非产量），均已单独标注，不与 IAI 自然年液态原铝列相加。USGS 2025e（420、110 万吨）为独立国家估计锚点，仅作交叉验证。',
    ],
    'usgsCaliber': [
        '为什么用美国地质调查局（USGS）的数据：USGS National Minerals Information Center 的 Mineral Commodity Summaries（MCS 2026，DOI 10.3133/mcs2026，CC0 公共领域免费开放）与 Minerals Yearbook 是全球各国非燃料矿产统计的权威官方出版物。IAI 免费公开数据只有报告国产量、没有分国「年末产能」，USGS 提供同表「冶炼产量 vs 年末冶炼产能」，可作独立官方交叉锚点（本库也用它补 IAI ** 国伊朗、塔吉克的官方产能参照）。',
        '右图为什么只画印度与马来西亚两列：USGS MCS 2026 铝章节的国家表里，亚洲除中/GCC 只单列印度和马来西亚（印尼、哈萨克、土耳其并入 Other countries 合计行，不拆单国），所以按同表口径只画这两国，不从别的来源凑第三国。伊朗与塔吉克的一手年产能来自 USGS 各国 Minerals Yearbook 分册设施表，已画在上方 01 现有产能图（口径不同，不与本图混）。',
        '2025 标 e 与修订节奏：USGS 不是没用新数据，而是 MCS 每年 2 月初发布时多数国家上一年报尚未定稿，按国际统计惯例标 e（Estimated）并保留三位有效数字（4,200、1,100 都是舍入值）。MCS 2026 正文已明确说明马来西亚 2024 产量因公司与政府报告大幅修订；2025 的最终核定数一般要到 2027 年初 MCS 2027 或更晚的 Minerals Yearbook 才落定。',
    ],
    'planCaliber': [
        '未来规划与装机内爬坡严格分开：分级图只画「尚未计入现有装机（01 图 builtNum）」的未来项目——蓝色为已动工或已公告投资未投产（Mempawah 60、Aditya 37.4），橙色为远期意向/绿地概念（KAI 远期增量 100、Vedanta 绿地 300）。',
        'BALCO 43.5 与 KAI 50 为什么从本图移到 01 蓝段：BALCO 年报装机 0.9937 MTPA（99.37 万吨）已含 43.5 万吨新线，KAI 50 万吨也已计入印尼现有装机，Hy 原稿既把它们画在现有装机柱里、又放进未来规划图和「进行中」影响组小计 +93.5，造成口径重复。本次改为只在 01 蓝段与影响表第 3 组体现，其规模不再进入 planCap 数值指标（落库为定性行说明）。',
        'Aditya 扩建 37.4 与 36 万吨并列：Q2 FY26 演示分期 181 kt（FY2028）+193 kt（FY2029）= 37.4 万吨，Aditya Birla 集团主席 AGM 致辞亦写 37.4 万吨；BSE 法定公告为 3.6 lakh t（36 万吨、₹21,000 crore）。本库主用分期合计 37.4（图、planCap、影响表一致），同时保留 BSE 36 万吨说明，不取平均、不重复相加。',
        'Vedanta 300 万吨出处更正：Hy 原稿写「additional 3 MTPA of greenfield expansion in planning」并把链接指向 Q4FY26 季报演示，经下载全 PDF（47 页）检索该文件并无此句。Vedanta Aluminium 2026-03-31 官方新闻稿明确给出 Dhenkanal/Rayagada ₹1.8 lakh crore 绿地项目含 3 MTPA 电解铝厂（配 4,900 MW 电厂与 6 MTPA 氧化铝厂），本页已改用该真实一手链接。另 Hindalco Mahan 扩建官方称「正在评估中」未给单厂吨数，影响表以「—」登记。下方影响表与折叠核对表均与本节同源。',
    ],
    'powerCaliber': [
        '为什么右下改成运行/负荷比例图：本区（除中国/GCC）没有 Eurostat 那样免费公开、统一档位的官方非居民电价序列。与其放一张文字说明框占图位，本页用三项核到原文的运行/负荷指标：Press Metal 2025 下半年熔融铝达铭牌 98%（官方原文）、BALCO FY2025-26 含新线产能利用率 60%（官方原文）、INALUM 2025 产量÷技改后装机 = 102.2%（本库按官方 280,082 mt ÷ 约 274,000 t/年计算，超铭牌运行，橙色表示本库计算值）。三者分母与时间口径不同，不可平均或相加。',
        '区域电力结构背景（定性）：印度主力冶炼厂多靠自备煤电（如 BALCO 自备 1,740 MW，Jharsuguda 3,615 MW），马来西亚 Press Metal 依托砂拉越水电 PPA，印尼 INALUM 依托多巴湖水电、KAI 初期依托园区配套电力（远期规划 Mentarang 水电）。电价多属内部发电成本或长期商业合同，公开二手均价无法核验单厂结算电价，故不填电价数字；后续若取得监管批复电价或年报披露购电单价再补。',
    ],
    'curCap': [
        {'country': '印度', 'company': '国家加总：Vedanta 284.37 + Hindalco 134 + NALCO 46',
         'built': '464.37', 'builtNum': 464.37,
         'operating': '三家冶炼主体均运行；BALCO 43.5 万吨新线爬坡（含新线利用率 60%）', 'opNum': None,
         'capRun': 420.87, 'capRestart': 43.5,
         'status': '无披露闲置电解产能；蓝段 43.5 为装机内爬坡新线，绿段 420.87 为扣减后基数',
         'caliber': 'Vedanta 284.37 = Jharsuguda 185（官网 1.85 MTPA）+ BALCO 年报装机 99.37（官网运营页仍写旧值 0.58 MTPA，差 41.37 万吨）；Hindalco 134（IAR 上游 1.34 million MT）；NALCO 46（官网 Angul 4,60,000 MT）。绿段 420.87＝本库按 464.37−43.5 倒算，非公司单列数。USGS 2025e 年末产能 420 万吨。',
         'asof': 'FY2025-26 年报 / 官网 2026-12 核读', 'url': U_BALCO_AR},
        {'country': '印度尼西亚', 'company': 'INALUM 27.4 + KAI 50.0 + HCAI 48.0',
         'built': '125.4', 'builtNum': 125.4,
         'operating': 'INALUM 正常在产（2025 产 28.01 万吨）；KAI 50 调试爬坡、HCAI 48 新建爬坡', 'opNum': None,
         'capRun': 27.4, 'capRestart': 98,
         'status': '无披露停产闲置；蓝段 98＝KAI 50＋HCAI 48 新建产线装机',
         'caliber': 'INALUM 取 2025 股东会公告 Pot Upgrading 后约 274,000 t/年（官网首页仍写旧整数 275,000）。KAI 50 为 ADMR 官网一期设计产能（2025 末起部分测试调试）。HCAI 48 为 LME 公告 26/285 明载 Annual plant capacity: 480,000mt（PT Hua Chin Aluminum Indonesia，Morowali，青山/华峰合资）——Hy 原稿漏计已补。另有 Mempawah 60 动工未投产，不在本柱。',
         'asof': '2025 年报 / 2026-11-25 LME 公告', 'url': U_LME_HCAI},
        {'country': '马来西亚', 'company': 'Press Metal（Mukah + Samalaju 系列冶炼厂）',
         'built': '108', 'builtNum': 108,
         'operating': '2025 下半年熔融铝产量达铭牌 98%（官方只给比例不给绝对吨数）', 'opNum': None,
         'capRun': 108, 'capRestart': 0,
         'status': '2024 年 Samalaju 三期火灾受损槽已全部修复，无披露闲置产能',
         'caliber': 'Press Metal IAR 2025：midstream smelting capacity of 1.08 million tonnes per annum as at the end of 2025（熔融铝 98% 是下半年产量比铭牌比例，不折算成在产产能数）。马来西亚在 IAI 标 ** 未报告国，USGS 2025e 产量 110 万吨不在 IAI Asia (ex China) 列内。',
         'asof': '2025-12-31（IAR 2025）', 'url': U_PM_IAR},
        {'country': '伊朗', 'company': '四家电解厂：SALCO 30 + Almahdi 25.7 + IRALCO 23 + Jajarm 4',
         'built': '82.7', 'builtNum': 82.7,
         'operating': '伊历 FY2024 四厂原铝产量合计 60.45 万吨（USGS 表 1 为 604,526 t）', 'opNum': None,
         'capRun': 82.7, 'capRestart': 0,
         'status': 'USGS 设施表年产能均带 e（估计值）；未披露停产闲置槽吨数',
         'caliber': 'USGS Minerals Yearbook 2024 Iran 设施表：Almahdi 257,000e、IAC Jajarm 40,000e、IRALCO Arak 230,000e、SALCO 300,000e t/年，合计 827,000 t/年（82.7 万吨/年，e 为 USGS 估计值）。伊朗在 IAI 标 Iran**（1/1997-Present），其产量不计入左图 IAI 列。',
         'asof': 'USGS 2024 年鉴（伊历 FY2024）', 'url': U_IRAN_MYB},
        {'country': '哈萨克斯坦', 'company': 'Kazakhstan Aluminium Smelter JSC（ERG，巴甫洛达尔）',
         'built': '25', 'builtNum': 25,
         'operating': '25（哈萨克斯坦唯一原铝生产商，90% 产品出口）', 'opNum': 25,
         'capRun': 25, 'capRestart': 0,
         'status': '正常运行（ERG 官网口径）',
         'caliber': 'ERG 官网企业页「250 thousand tonnes of high-grade aluminium per annum」，URL 已改为实测可打开的规范地址（不带 www/index.php）。KAS 为 IAI Asia (ex China) 无 ** 报告国。',
         'asof': 'ERG 官网当前页（2026-12 核读）', 'url': U_ERG_KAS},
        {'country': '土耳其', 'company': 'Eti Alüminyum（Seydişehir 综合厂）',
         'built': '官网未披露电解原铝吨数', 'builtNum': None,
         'operating': '土耳其唯一全流程铝生产商，持续在产', 'opNum': None,
         'capRun': 0, 'capRestart': 0,
         'status': '不画柱：官网 160,000 t/年 cast products 含铸造加工非电解产能',
         'caliber': 'Eti Alüminyum 官网 About Us：铝土矿处理 550,000 t/年、氢氧化铝 400,000 t/年、氧化铝 260,000 t/年、cast products 160,000 t/年（含合金与回收铸造，不作电解原铝产能）。土耳其在 IAI 为无 ** 报告国（Turkey 3/1976-Present），产量在 IAI 列内。',
         'asof': '官网当前页（2026-12 核读）', 'url': U_ETI},
        {'country': '塔吉克斯坦', 'company': 'OJSC TALCO（Tursunzoda 冶炼厂）',
         'built': 'USGS 估 10 万吨(e) / 历史设计 51.7 万吨', 'builtNum': None,
         'operating': 'USGS 年鉴产量：2023 年 6.6 万吨、2022 年 6.2 万吨', 'opNum': None,
         'capRun': 0, 'capRestart': 0,
         'status': '产能口径冲突大，不画进公司名义装机柱图（避免把受限有效产能与铭牌混画）',
         'caliber': 'USGS Minerals Yearbook 2023 Tajikistan 表 2 列 TALCO Annual capacity 100 kt（表头注 e 估计），而常引历史设计产能 517 kt；前者更接近受限有效产能估计。塔吉克在 IAI 标 Tajikistan**（1/2020-Present），不在 IAI 报告列。',
         'asof': 'USGS 2023 年鉴', 'url': U_TAJIK_MYB},
    ],
    'curOut': [
        {'metric': '亚洲（除中国，不含 GCC）区域合计（IAI Asia (ex China)）', 'country': '亚洲除中', 'period': '2025',
         'pkey': '2025', 'ptype': '年度(月加总)', 'value': '485.9', 'num': 485.9, 'unit': '万吨',
         'caliber': '本库按 IAI 官方 CSV 月度原值加总 4,859 kt ÷10（已落库区域月度序列）。仅含向 IAI 报告国（印度/印尼/哈萨克/土耳其），不含 ** 未报告国。',
         'url': U_IAI},
        {'metric': '亚洲（除中国，不含 GCC）区域合计（IAI Asia (ex China)）', 'country': '亚洲除中', 'period': '2026 1—11 月',
         'pkey': '2026', 'ptype': '年度(月加总)', 'value': '455.5', 'num': 455.5, 'unit': '万吨',
         'caliber': '本库按 IAI 官方 CSV 2026 年 1—11 月加总 4,555 kt ÷10；同比 +2.50%（上年同期 4,444 kt＝444.4 万吨），较上年同期增加 11.1 万吨。',
         'url': U_IAI},
        {'metric': '亚洲（除中国，不含 GCC）月度值（IAI Asia (ex China)）', 'country': '亚洲除中', 'period': '2026-11',
         'pkey': '2026-11', 'ptype': '月度', 'value': '41.7', 'num': 41.7, 'unit': '万吨',
         'caliber': 'IAI 官方月度导出 417 kt ÷10，与左图最后一根柱同源（同比 +4.5%）。', 'url': U_IAI},
        {'metric': '印度原铝冶炼产量（USGS 2025e）', 'country': '印度', 'period': '2025e',
         'pkey': '2025e', 'ptype': '年度(USGS估计)', 'value': '420.0', 'num': 420, 'unit': '万吨',
         'caliber': 'USGS MCS 2026 铝章节 4,200 kt（e 估计值、三位有效数字舍入）；年末冶炼产能同为 4,200 kt。', 'url': U_USGS},
        {'metric': '马来西亚原铝冶炼产量（USGS 2025e）', 'country': '马来西亚', 'period': '2025e',
         'pkey': '2025e', 'ptype': '年度(USGS估计)', 'value': '110.0', 'num': 110, 'unit': '万吨',
         'caliber': 'USGS MCS 2026 铝章节 1,100 kt（2024 为 e1,050 kt 且经公司/政府报告大幅修订）；该国为 IAI ** 国，不在 IAI Asia (ex China) 报告列内。', 'url': U_USGS},
        {'metric': 'Vedanta Limited 原铝总产量（FY26）', 'country': '印度', 'period': 'FY2026（2025-04—2026-03）',
         'pkey': 'FY2026', 'ptype': '财年产量', 'value': '245.6', 'num': 245.6, 'unit': '万吨',
         'caliber': 'Q4FY26 演示 Segment Summary：Total Aluminum Production 2,456 kt（FY25 2,422 kt，+1%）；Jharsuguda 1,857 kt + BALCO 599 kt。财年口径，不与 IAI 自然年列直接相加。', 'url': U_VED_Q4},
        {'metric': 'BALCO 热金属产量（FY2025-26）', 'country': '印度', 'period': 'FY2025-26',
         'pkey': 'FY2025-26', 'ptype': '财年产量', 'value': '59.8', 'num': 59.8, 'unit': '万吨',
         'caliber': 'BALCO 年报 598 KT Hot Metal Production（Vedanta 演示列 599 kt，差 0.1 万吨舍入/口径差）；装机 0.9937 MTPA，含新线产能利用率 60%。与上行 Vedanta 含 BALCO 的口径重叠，不可相加。', 'url': U_BALCO_AR},
        {'metric': 'Hindalco 印度铝上游出货量（FY26，出货非产量）', 'country': '印度', 'period': 'FY26（2025-04—2026-03）',
         'pkey': 'FY26', 'ptype': '财年出货(非产量)', 'value': '135.0', 'num': 135, 'unit': '万吨',
         'caliber': 'Q4 FY26 新闻稿 Aluminium Upstream Shipments 1,350 KT（FY25 1,327 KT）。这是出货量不是产量，仅作规模旁证，不与产量相加。', 'url': U_HIN_Q4},
        {'metric': 'NALCO 铸造金属产量（FY2025-26）', 'country': '印度', 'period': 'FY2025-26',
         'pkey': 'FY2025-26', 'ptype': '财年铸造金属产量', 'value': '47.2', 'num': 47.2, 'unit': '万吨',
         'caliber': 'NALCO 2026-04-02 公告 Highest-ever Cast Metal: 4.72 Lakh Tonne（472 kt）。铸造金属口径与 IAI 液态原铝不同；Angul 电解装机 46 万吨。', 'url': U_NALCO_PR},
        {'metric': 'INALUM 原铝产量（2025，历史最高）', 'country': '印度尼西亚', 'period': '2025',
         'pkey': '2025', 'ptype': '年度产量', 'value': '28.0082', 'num': 28.0082, 'unit': '万吨',
         'caliber': 'INALUM 2025 股东会公告 280,082 mt（销量 280,141 mt）；Pot Upgrading 后装机约 27.4 万吨/年，产量略超装机。KAI 产量官方未在财报披露吨数（ADRO 仅披露铝收入 5.224 亿美元）。', 'url': U_INA_AGM},
        {'metric': '伊朗原铝产量（USGS 年鉴 FY2024）', 'country': '伊朗', 'period': '伊历 FY2024',
         'pkey': 'FY2024-IR', 'ptype': '财年产量(USGS年鉴)', 'value': '60.4526', 'num': 60.4526, 'unit': '万吨',
         'caliber': 'USGS MYB 2024 Iran 表 1 为 604,526 t（÷10,000＝60.4526 万吨），与四厂正文加总一致；伊朗在 IAI 为 ** 未报告国，不在左图 IAI 列内。', 'url': U_IRAN_MYB},
    ],
    'planOut': [],
    'planCap': [
        {'project': 'INALUM Mempawah 铝冶炼厂（西加里曼丹）', 'country': '印度尼西亚', 'pkey': '2026-02-06', 'kind': '在建未投产',
         'addition': '60.0 万吨/年原铝（未来新增，未计入现有装机）', 'addNum': 60,
         'start': '2026-02-06 已动工；未披露投产日期', 'status': '在建（配 SGAR 二期 100 万吨/年氧化铝与 Bukit Asam 供电，总投资约 62.3 亿美元）',
         'caliber': '未计入当前 INALUM 27.4 装机，属于未投产未来新增产能。', 'url': U_INA_MEM},
        {'project': 'Hindalco Aditya 冶炼厂分阶段扩建', 'country': '印度', 'pkey': 'FY2028 / FY2029', 'kind': '已公告投资未投产',
         'addition': '37.4 万吨/年（Ph1 18.1 + Ph2 19.3；BSE 公告约数 36）', 'addNum': 37.4,
         'start': 'Ph1 目标 FY2028、Ph2 目标 FY2029（Q2 FY26 演示）', 'status': '已公告投资 ₹21,000 crore（BSE 2026-01-27）；未投产',
         'caliber': '取 Q2 FY26 演示与集团主席致辞一致的 37.4 万吨/年，BSE 公告 3.6 lakh t（36 万吨）为另一表述，差 1.4 万吨不强对齐。未计入现有 134 万吨上游装机。', 'url': U_HIN_Q2},
        {'project': 'KAI 北加里曼丹远期扩至 150 万吨/年（远期增量）', 'country': '印度尼西亚', 'pkey': '远期未定', 'kind': '远期意向',
         'addition': '100 万吨/年（150 目标 − 50 一期，增量口径）', 'addNum': 100,
         'start': '无投产日期（官网里程碑远期规划）', 'status': '远期概念目标，无投资决议落地证明',
         'caliber': '150 万吨远期总目标中的一期 50 万吨已计入现有装机，本行只计剩余 100 万吨增量，避免与现有蓝段重复。', 'url': U_KAI_HIST},
        {'project': 'Vedanta Dhenkanal / Rayagada 绿地电解铝项目', 'country': '印度', 'pkey': '远期未定', 'kind': '远期绿地',
         'addition': '300 万吨/年（3 MTPA smelter）', 'addNum': 300,
         'start': '2026-03-31 官方新闻稿列为 pipeline；无投产日期', 'status': '绿地概念推进（配 4,900 MW 电厂与 6 MTPA 氧化铝厂，总投资 ₹1.8 lakh crore）',
         'caliber': '出处为 Vedanta Aluminium 2026-03-31 官方新闻稿（非 Q4FY26 季报演示）；未披露 FID 与投产时点，不计入当前供给。', 'url': U_VED_UTKAL},
        {'project': 'BALCO 新 525 kA 产线（装机内爬坡，不作未来新增）', 'country': '印度', 'pkey': 'FY2026 起爬坡', 'kind': '装机内爬坡',
         'addition': '43.5 万吨/年（已含在印度 464.37 与蓝段内，非未来新增）', 'addNum': None,
         'start': 'FY2026 内启动调试、产出首铝', 'status': '装机内爬坡中（BALCO 含新线产能利用率 60%）',
         'caliber': 'addNum 故意留空转定性落库，防止与 01 图现有装机重复计入数值型规划产能指标；设计规模 43.5 万吨已画在 01 蓝段与影响表第 3 组。', 'url': U_VED_Q4},
        {'project': 'KAI 北加里曼丹一期（装机内爬坡，不作未来新增）', 'country': '印度尼西亚', 'pkey': '2025年末起', 'kind': '装机内爬坡',
         'addition': '50.0 万吨/年（已含在印尼 125.4 与蓝段内，非未来新增）', 'addNum': None,
         'start': '2025 年末启动部分测试与调试', 'status': '装机内爬坡中（目标 2026 年逐步达到满产）',
         'caliber': 'addNum 留空转定性落库；50 万吨设计规模已在 01 印尼蓝段与影响表第 3 组体现。', 'url': U_KAI_HIST},
    ],
    'capPolicy': [
        # 第 1 组：未计入现有装机的近期建设/公告扩建 → 小计 97.4
        {'date': '2026-02-06', 'pkey': '2026-02-06', 'group': '已动工/已公告扩建（未计入现有装机）',
         'item': 'INALUM Mempawah 铝冶炼厂 60 万吨/年动工', 'capNum': 60, 'valueText': '60',
         'condition': '正数＝未投产未来新增：2026-02-06 动工，配 100 万吨/年氧化铝（SGAR 二期）与 Bukit Asam 供电，未披露投产日；不计入当前装机。',
         'org': 'PT INALUM（Persero）', 'url': U_INA_MEM},
        {'date': '2026-01-27（分期见 Q2 演示）', 'pkey': '2026-01-27', 'group': '已动工/已公告扩建（未计入现有装机）',
         'item': 'Hindalco Aditya 冶炼厂扩建（取分期 37.4，BSE 约数 36）', 'capNum': 37.4, 'valueText': '37.4',
         'condition': '正数＝已公告投资未投产：取 Q2 FY26 分期 181 kt（FY28）+193 kt（FY29）与主席致辞 37.4 万吨；BSE 公告 36 万吨/年、₹21,000 crore 并列。未计入现有 134 万吨装机。',
         'org': 'Hindalco Industries', 'url': U_HIN_BSE},
        # 第 2 组：远期概念/意向（无 FID） → 数字行小计 400，另 1 行 —
        {'date': '2026-03-31', 'pkey': '2026-03-31', 'group': '远期概念/意向扩产（未计入现有装机，无 FID）',
         'item': 'Vedanta 奥里萨邦 Dhenkanal/Rayagada 绿地 3 MTPA 电解铝项目', 'capNum': 300, 'valueText': '300',
         'condition': '正数＝远期绿地概念上限：官方新闻稿列 ₹1.8 lakh crore 投资管线（含 3 MTPA 铝厂、4,900 MW 电厂、6 MTPA 氧化铝厂），无 FID 与投产时点（已更正原稿错误链接）。',
         'org': 'Vedanta Aluminium Metal Limited', 'url': U_VED_UTKAL},
        {'date': '官网里程碑（2026-12 核）', 'pkey': '2026-12-25', 'group': '远期概念/意向扩产（未计入现有装机，无 FID）',
         'item': 'KAI 远期由 50 万吨扩至 150 万吨/年（本行只计增量 100）', 'capNum': 100, 'valueText': '100',
         'condition': '正数＝远期意向增量：一期 50 万吨已计入现有装机蓝段，这里只计 150−50 的远期增量；无投产日期与投资决议公告。',
         'org': 'PT Alamtri Minerals Indonesia Tbk', 'url': U_KAI_HIST},
        {'date': '第 67 届 AGM 致辞（2026 核）', 'pkey': '2026-12-25', 'group': '远期概念/意向扩产（未计入现有装机，无 FID）',
         'item': 'Hindalco Mahan 冶炼厂扩建处于评估中（无单厂吨数）', 'capNum': None, 'valueText': '—',
         'condition': '官方致辞称 Mahan 类似扩建「正在评估中」，仅说 Aditya＋Mahan 使冶炼产能超 200 万吨/年，未给 Mahan 精确吨数；不以 200−134−37.4 反推填数。',
         'org': 'Aditya Birla 集团 / Hindalco', 'url': U_AB_CHAIR},
        # 第 3 组：装机内新线爬坡 → 小计 141.5（严格等于 01 图蓝段总和）
        {'date': 'FY2026 起（年报核）', 'pkey': 'FY2026', 'group': '装机内新线爬坡（已含于现有产能）',
         'item': 'BALCO 43.5 万吨新线调试爬坡（装机内规模）', 'capNum': 43.5, 'valueText': '43.5',
         'condition': '装机口径非未来新增：已含在印度 464.37 装机与本图 01 蓝段内；是设计装机而非净增产量，绝不可再加到现有产能或第 1 组上（含新线利用率 60%）。',
         'org': 'Vedanta Limited / BALCO', 'url': U_BALCO_AR},
        {'date': '2025 年末起调试', 'pkey': '2025-12', 'group': '装机内新线爬坡（已含于现有产能）',
         'item': 'KAI 北加里曼丹一期 50 万吨/年调试爬坡（装机内规模）', 'capNum': 50, 'valueText': '50',
         'condition': '装机口径非未来新增：已含在印尼 125.4 装机与 01 蓝段内；官方披露 2026 年逐步扩槽达满产，但未给精确已达产吨数，数字为设计装机。',
         'org': 'AlamTri Minerals / KAI', 'url': U_KAI_HIST},
        {'date': '2026-11-25（LME 公告）', 'pkey': '2026-11-25', 'group': '装机内新线爬坡（已含于现有产能）',
         'item': 'HCAI Morowali 厂 48 万吨/年装机（LME 公告口径，补原稿漏计）', 'capNum': 48, 'valueText': '48',
         'condition': '装机口径非未来新增：数字为 LME 26/285 公告 plant capacity 480,000 mt，已含在印尼 125.4 装机与 01 蓝段内，不代表当年净增产量。',
         'org': '伦敦金属交易所（LME）/ PT HCAI', 'url': U_LME_HCAI},
        # 第 4 组：减少/受损恢复事件未披露吨数 → 小计 —
        {'date': '2024-09 火灾 → 2025 修复', 'pkey': '2025-H2', 'group': '减少/受损恢复事件（未披露精确吨数）',
         'item': 'Press Metal Samalaju 三期火灾停产与全部修复', 'capNum': None, 'valueText': '—',
         'condition': '年报确认受损电解槽已全部修复、2025 下半年熔融铝产量恢复至铭牌 98%；IAR 未给受损槽产能吨数，故不按比例倒推减产或恢复吨数（显示 — 而非 0）。',
         'org': 'Press Metal Aluminium Holdings Berhad', 'url': U_PM_IAR},
    ],
    'events': [
        {'date': '2026-11-25', 'org': '伦敦金属交易所（LME 公告 26/285）', 'type': '品牌上市 / 产能锚点', 'tone': 'policy',
         'title': 'LME 批准印尼 HCAI 高纯铝品牌，官方公告载年产能 48 万吨',
         'impact': 'PT Hua Chin Aluminum Indonesia（Morowali，480,000 mt/年）立即获准交割，仓单自 12 月 2 日签发；补入印尼现有装机',
         'url': U_LME_HCAI},
        {'date': '截至 2026-09-30（9M26 财报）', 'org': 'Alamtri Resources Indonesia（ADRO）', 'type': '官方财报披露', 'tone': 'good',
         'title': 'KAI 铝业务 9M2026 实现销售收入 5.224 亿美元（其中出口 5.116 亿美元）',
         'impact': '期末铝存货 2.382 亿美元；69,400 吨为 LME 铝价套保衍生品名义吨数（非实物销量），官方未给产量吨数，券商 24.9 万吨产量估计不入库',
         'url': U_ADRO_FS},
        {'date': '2026-06-19', 'org': 'INALUM（2025 年度股东会）', 'type': '产量纪录 / 技改', 'tone': 'good',
         'title': '2025 产量 280,082 mt 创 50 年新高；Pot Upgrading 后装机约 27.4 万吨/年',
         'impact': '170 台 Potline 2 槽升至 235 kA；销量 280,141 mt，产量超技改后装机（负荷比约 102.2%）',
         'url': U_INA_AGM},
        {'date': '2026-04-02', 'org': 'NALCO（印度国企）', 'type': '产量纪录', 'tone': 'good',
         'title': 'FY2025-26 铸造金属产量 4.72 lakh 吨（47.2 万吨）创历史新高',
         'impact': 'Cast Metal 铸造口径，Angul 电解装机 46 万吨/年；氧化铝煅烧 22.75 LT、铝销量 4.74 LT',
         'url': U_NALCO_PR},
        {'date': '2026-03-31', 'org': 'Vedanta Aluminium Metal Limited', 'type': '远期绿地规划', 'tone': 'policy',
         'title': '官方新闻稿重申奥里萨邦 ₹1.8 lakh crore 绿地投资管线（含 300 万吨/年电解铝）',
         'impact': 'Dhenkanal/Rayagada 项目含 3 MTPA 铝厂＋4,900 MW 电厂＋6 MTPA 氧化铝厂；属远期概念无 FID，已更正原稿误挂链接',
         'url': U_VED_UTKAL},
        {'date': '2026-02-06', 'org': 'INALUM / MIND ID', 'type': '项目动工', 'tone': 'policy',
         'title': 'Mempawah 60 万吨/年铝冶炼厂与 100 万吨/年氧化铝（SGAR 二期）正式动工',
         'impact': '总投资 Rp104.55 triliun（约 62.3 亿美元）；未披露投产日，计入未来扩建组（未计入现有装机）',
         'url': U_INA_MEM},
        {'date': '2026-02-06', 'org': 'USGS（MCS 2026）', 'type': '官方统计发布', 'tone': 'neutral',
         'title': '2025e 印度产量/年末产能均 420 万吨、马来西亚产量 110 万吨（产能 108 万吨）',
         'impact': '2025e 为估计值；马来西亚 2024 产量据公司与政府报告大幅修订',
         'url': U_USGS},
        {'date': '2026-01-27', 'org': 'Hindalco（BSE/NSE 披露）', 'type': '扩建公告', 'tone': 'policy',
         'title': '宣布 ₹21,000 crore、36 万吨/年 Aditya 冶炼厂扩建（分期演示 37.4 万吨）',
         'impact': 'Q2 演示 Ph1 18.1 万吨 FY28 + Ph2 19.3 万吨 FY29 与主席致辞 37.4 万吨一致；BSE 36 万为约数口径差',
         'url': U_HIN_BSE},
        {'date': 'FY2026（截至 2026-03）', 'org': 'Vedanta Limited / BALCO', 'type': '产量纪录 / 新线爬坡', 'tone': 'good',
         'title': 'Vedanta FY26 原铝产量 2,456 kt 创纪录；BALCO 装机升至 0.9937 MTPA',
         'impact': 'Jharsuguda 1,857 kt＋BALCO 599 kt；BALCO 新 525 kA 线 43.5 万吨装机内爬坡，含新线利用率 60%',
         'url': U_VED_Q4},
        {'date': '2025 下半年（IAR 2025 披露）', 'org': 'Press Metal', 'type': '火灾修复 / 满负荷', 'tone': 'good',
         'title': 'Samalaju 三期火灾受损槽全数修复，熔融铝产量达铭牌 98%',
         'impact': '总冶炼产能 1.08 Mt/年；属既有产能恢复而非新增装机，受损吨数官方未披露',
         'url': U_PM_IAR},
    ],
    'sourceGroups': [
        {'group': '官方统计、矿产年鉴与 LME 交易所公告', 'items': [
            {'label': 'IAI Primary Aluminium Production（Includes 与月度 CSV）', 'url': U_IAI},
            {'label': 'USGS MCS 2026 铝章节（印度/马来西亚 2025e）', 'url': U_USGS},
            {'label': 'USGS 2024 Iran 矿产年鉴（四厂产能 82.7 万吨、产量 60.45 万吨）', 'url': U_IRAN_MYB},
            {'label': 'USGS 2023 Tajikistan 矿产年鉴（TALCO 表 2 产能 10 万吨 e）', 'url': U_TAJIK_MYB},
            {'label': 'LME 公告 26/285（批准 HCAI 品牌，产能 48 万吨/年）', 'url': U_LME_HCAI},
        ]},
        {'group': '印度企业年报、交易所披露与官方新闻稿', 'items': [
            {'label': 'Vedanta Q4FY26 业绩演示（产量 2,456 kt）', 'url': U_VED_Q4},
            {'label': 'BALCO 2025-26 年报（装机 0.9937 MTPA、利用率 60%）', 'url': U_BALCO_AR},
            {'label': 'Vedanta Aluminium 运营页（旧 BALCO 口径对照）', 'url': U_VED_OPS},
            {'label': 'Vedanta 2026-03-31 官方新闻稿（3 MTPA 绿地出处）', 'url': U_VED_UTKAL},
            {'label': 'Hindalco IAR 业务概览（上游产能 134 万吨）', 'url': U_HIN_GLANCE},
            {'label': 'Hindalco Q4 FY26 业绩稿（上游出货 1,350 KT）', 'url': U_HIN_Q4},
            {'label': 'Hindalco Q2 FY26 演示（Aditya 181+193 kt）', 'url': U_HIN_Q2},
            {'label': 'Hindalco BSE 公告（2026-01-27 ₹21,000 cr / 36 万吨）', 'url': U_HIN_BSE},
            {'label': 'Aditya Birla 主席 67 届 AGM 致辞（37.4 与 Mahan 评估）', 'url': U_AB_CHAIR},
            {'label': 'NALCO FY26 业绩公告（铸造金属 4.72 LT）', 'url': U_NALCO_PR},
            {'label': 'NALCO 官网（Angul 冶炼 460,000 MT）', 'url': U_NALCO_HOME},
        ]},
        {'group': '马来西亚与印尼企业一手年报、公告与财报', 'items': [
            {'label': 'Press Metal IAR 2025（1.08 Mt 与熔融铝 98%）', 'url': U_PM_IAR},
            {'label': 'INALUM 官网首页（275,000 t/年宣传口径）', 'url': U_INA_HOME},
            {'label': 'INALUM 2025 股东会公告（280,082 mt、技改后约 27.4 万吨）', 'url': U_INA_AGM},
            {'label': 'INALUM Mempawah 60 万吨冶炼厂动工公告', 'url': U_INA_MEM},
            {'label': 'AlamTri Minerals 历程页（KAI 50 万吨调试与 150 万吨远期）', 'url': U_KAI_HIST},
            {'label': 'ADRO 9M2026 合并财报（铝收入 5.224 亿美元、套保名义 69,400 吨）', 'url': U_ADRO_FS},
            {'label': 'ADRO 关于 KAI 套保的法定披露（2025 末起调试扩槽）', 'url': U_KAI_HEDGE},
        ]},
        {'group': '哈萨克斯坦与土耳其公司官方产能页', 'items': [
            {'label': 'ERG 官网 Kazakhstan Aluminium Smelter（25 万吨/年）', 'url': U_ERG_KAS},
            {'label': 'Eti Alüminyum 官网 About Us（cast products 16 万吨非电解）', 'url': U_ETI},
        ]},
    ],
}

# ---------------- 4. 断言：所有引用 URL 均已登记，tier 全部 primary ----------------
reg_urls = {s['url'] for s in S}
assert len(reg_urls) == len(S), 'SOURCES 存在重复 URL'
assert all(s['tier'] == 'primary' for s in S)

def collect_urls(obj, out):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'url' and isinstance(v, str):
                out.add(v)
            else:
                collect_urls(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_urls(v, out)

used = set()
collect_urls(asia, used)
missing = used - reg_urls
assert not missing, f'未在 source_register 登记的 URL：{missing}'
unused = reg_urls - used
print('SOURCES 条数:', len(S), '被页面引用 URL 数:', len(used), '仅登记未直接引用（保留作背景核对）:', len(unused))

# 逻辑自检：蓝段之和 == 影响表装机内爬坡组小计；未投产图合计 == 影响表第 1+2 数字行合计（注意 KAI 100/Vedanta 300 组归属一致）
blue_sum = round(sum(r.get('capRestart', 0) for r in asia['curCap']), 2)
ramp_grp = [r for r in asia['capPolicy'] if r['group'].startswith('装机内新线爬坡')]
assert round(sum(r['capNum'] for r in ramp_grp), 2) == blue_sum == 141.5
unbuilt_fut_sum = round(sum(b['v'] for b in asia['planBars'] if b['kind'] == 'ongoing'), 2)
g1_sum = round(sum(r['capNum'] for r in asia['capPolicy'] if r['group'].startswith('已动工')), 2)
assert unbuilt_fut_sum == g1_sum == 97.4
cond_sum = round(sum(b['v'] for b in asia['planBars'] if b['kind'] == 'cond'), 2)
g2_num_sum = round(sum(r['capNum'] for r in asia['capPolicy'] if r['group'].startswith('远期概念') and r['capNum'] is not None), 2)
assert cond_sum == g2_num_sum == 400.0
plan_addnum_sum = round(sum(r['addNum'] for r in asia['planCap'] if r['addNum'] is not None), 2)
assert plan_addnum_sum == 497.4 and all(r['addNum'] in (60, 37.4, 100, 300) for r in asia['planCap'] if r['addNum'] is not None)
assert round(sum(r['builtNum'] for r in asia['curCap'] if r['builtNum'] is not None), 2) == 805.47
assert all(r['num'] is not None for r in asia['curOut'])
assert 'powerLegend' not in asia['texts']
print('分组小计自检通过：未投产在建/公告 97.4；远期数字行 400（另有 Mahan —）；装机内蓝段 141.5（=01 蓝段总和）；无吨数恢复事件 —')

# ---------------- 5. 只替换 regions.js 中 asiaExCn，校验其余 6 个对象不变 ----------------
node_bin = shutil.which('node.cmd') or shutil.which('node')
js_read = """
const fs = require('fs');
global.window = {};
eval(fs.readFileSync(process.argv[2], 'utf8'));
fs.writeFileSync(process.argv[3], JSON.stringify(window.OS_REGIONS), 'utf8');
"""
tmp_js = os.path.join(ASIA_RAW, '_read_regions_tmp.js')
tmp_json = os.path.join(ASIA_RAW, '_read_regions_tmp.json')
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

before_other = {k: v for k, v in all_regions.items() if k != 'asiaExCn'}
all_regions['asiaExCn'] = asia
raw_text = open(REGIONS_JS, encoding='utf-8').read()
marker = 'window.OS_REGIONS = {'
head = raw_text[:raw_text.index(marker)]
new_text = head + 'window.OS_REGIONS = ' + json.dumps(all_regions, ensure_ascii=False, indent=2) + ';\n'
with open(REGIONS_JS, 'w', encoding='utf-8') as f:
    f.write(new_text)
for k, v in before_other.items():
    assert all_regions[k] == v, f'非目标地区 {k} 被改动！'
print('regions.js 已更新 asiaExCn；其余', len(before_other), '个地区数据对象保持不变。')

# ---------------- 6. 清理欧洲目录里误放的亚洲信源与摘录 ----------------
# 欧洲自身引用的全部 URL（不动欧洲真正用到的 IAI / USGS 等共享链接）
eu_used = set()
collect_urls(before_other.get('europe', {}), eu_used)
hy_asia_tmp = os.path.join(ROOT, 'data', 'raw', '_asia_tmp.json')
hy_sg_urls = set()
if os.path.exists(hy_asia_tmp):
    hy_tmp = json.load(open(hy_asia_tmp, encoding='utf-8'))
    for g in hy_tmp.get('sourceGroups', []):
        for it in g.get('items', []):
            hy_sg_urls.add(it['url'])

eu_reg_path = os.path.join(EU_RAW, 'source_register.json')
eu_reg = json.load(open(eu_reg_path, encoding='utf-8'))
orig_n = len(eu_reg['sources'])
removed_urls = []
kept_sources = []
for s in eu_reg['sources']:
    is_hy_asia = s['key'].startswith('asia') or (s['url'] in hy_sg_urls and s['url'] not in eu_used)
    if is_hy_asia and s['url'] not in eu_used:
        removed_urls.append(s['url'])
        continue
    kept_sources.append(s)
eu_reg['sources'] = kept_sources
eu_reg['scope'] = eu_reg.get('scope', '').replace('；2026-12-25 追加亚洲（除中国/GCC）子页 24 条一手来源', '')
json.dump(eu_reg, open(eu_reg_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
print(f'europe/source_register.json: {orig_n} -> {len(kept_sources)} 条（移出亚洲条目 {len(removed_urls)} 条；保留欧洲引用共享链接）')

eu_md_path = os.path.join(EU_RAW, 'verified_web_excerpts.md')
eu_md = open(eu_md_path, encoding='utf-8').read()
cut_marker = '## 亚洲（除中国，不含 GCC）子页信源在线核验逐字摘录（2026-12-25）'
asia_excerpt_old = ''
if cut_marker in eu_md:
    pos = eu_md.index(cut_marker)
    # 往前保留分隔空行
    eu_clean = eu_md[:pos].rstrip() + '\n'
    asia_excerpt_old = eu_md[pos:]
    open(eu_md_path, 'w', encoding='utf-8').write(eu_clean)
    print('europe/verified_web_excerpts.md 已截去尾部亚洲段落，现长度', len(eu_clean))

# ---------------- 7. 写出 asiaExCn 独立信源台账与摘录 ----------------
payload = {
    'region': 'asiaExCn',
    'generated_on': '2026-12-25',
    'storage_policy': '链接追溯模式：本地不保留大体积 PDF/DOCX/HTML 原件，只保留官方原文链接、来源元数据与关键数值摘录，点击 source.url 在线核对。全部 tier=primary。',
    'sources': S,
}
with open(os.path.join(ASIA_RAW, 'source_register.json'), 'w', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

lines = [
    '# 亚洲除中 / 不含 GCC（asiaExCn）子页一手信源核验摘录（复核修订版）',
    '',
    '- 核对日期：2026-12-25',
    '- 说明：按 Q 的要求，本地不保存大体积原始 PDF/HTML 副本，只保留可点击的官方原文链接与核对时读到的关键原文/数值。全部 tier=primary；引用网址与 `regions.js`、`al.db` 的 `source.url` 一致。',
    '- 复核要点：①补入 Hy 漏计的 LME 官方 HCAI 48 万吨/年产能与 USGS 伊朗 82.7 万吨产能；②BALCO 43.5 与 KAI 50 已含现有装机，不再作未来新增重复计入；③Vedanta 300 万吨链接改到真实出处的 2026-03-31 官方新闻稿；④右下空图改为有数据的运行/负荷比例图；⑤券商 KAI 产量与套保名义吨数误读已纠正。',
    '',
    '## 一、逐条来源元数据与核对要点',
    '',
]
for i, s in enumerate(S, 1):
    lines.append(f"### {i}. {s['title']}")
    lines.append(f"- 机构：{s['org']}")
    lines.append(f"- 发布日期：{s['pub_date'] or '官网持续更新页 / 未标单篇发布日'}")
    lines.append(f"- 原文链接：{s['url']}")
    lines.append(f"- 获取方式：{s['access_way']}")
    lines.append(f"- 核对到的关键内容：{s['key_facts']}")
    lines.append(f"- 口径风险：{s['caliber_risk']}")
    lines.append('')

# 幂等保留旧版已归档的第二部分
prev_md_path = os.path.join(ASIA_RAW, 'verified_web_excerpts.md')
archive_sec = ''
if os.path.exists(prev_md_path):
    prev_md = open(prev_md_path, encoding='utf-8').read()
    m2 = '## 二、前序核验摘录存档'
    if m2 in prev_md:
        archive_sec = prev_md[prev_md.index(m2):]

if asia_excerpt_old:
    lines += ['## 二、前序核验摘录存档（其中结论与口径以本文件上方复核修订版为准）', '']
    body_lines = asia_excerpt_old.splitlines()[3:]
    lines += body_lines
elif archive_sec:
    lines += ['']
    lines += archive_sec.rstrip().splitlines()

with open(os.path.join(ASIA_RAW, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))
print('已写出 data/raw/asiaExCn/source_register.json 与 verified_web_excerpts.md')
