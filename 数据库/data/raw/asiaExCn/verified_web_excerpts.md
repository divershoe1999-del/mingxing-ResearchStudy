# 亚洲除中 / 不含 GCC（asiaExCn）子页一手信源核验摘录（复核修订版）

- 核对日期：2026-12-25
- 说明：按 Q 的要求，本地不保存大体积原始 PDF/HTML 副本，只保留可点击的官方原文链接与核对时读到的关键原文/数值。全部 tier=primary；引用网址与 `regions.js`、`al.db` 的 `source.url` 一致。
- 复核要点：①补入 Hy 漏计的 LME 官方 HCAI 48 万吨/年产能与 USGS 伊朗 82.7 万吨产能；②BALCO 43.5 与 KAI 50 已含现有装机，不再作未来新增重复计入；③Vedanta 300 万吨链接改到真实出处的 2026-03-31 官方新闻稿；④右下空图改为有数据的运行/负荷比例图；⑤券商 KAI 产量与套保名义吨数误读已纠正。

## 一、逐条来源元数据与核对要点

### 1. Primary aluminium production（Includes 国别区间注释与全量月度 CSV）
- 机构：国际铝业协会（IAI）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://international-aluminium.org/statistics/primary-aluminium-production/
- 获取方式：IAI 官网统计页 + 本地已核对的官方全量 CSV（分号分隔，单位 kt）
- 核对到的关键内容：Asia (ex China) 2024 全年 4,812 kt、2025 全年 4,859 kt、2025 1—11 月 4,444 kt、2026 1—11 月 4,555 kt、2026-11 为 417 kt（同比 +4.5%）。Includes：India、Indonesia (1/1979-Present)、Kazakhstan、Turkey (3/1976-Present) 无 **；Malaysia**、Iran**、Tajikistan** (1/2020-Present)、Azerbaijan**、Japan** 等带 **。Estimated Unreported to IAI 列 2025 全年 2,754 kt，2025 与 2026 年 1—11 月均精确等于 2,520 kt（31 天月 234、30 天月 226、2 月 212）。
- 口径风险：列名 Asia (ex China) 只含向 IAI 报告的四个国家，不含 ** 未报告国；未报告估计列按月固定天数机械填列，不能用来追踪 KAI 等新厂爬坡。

### 2. Mineral Commodity Summaries 2026 — Aluminum
- 机构：美国地质调查局（USGS）
- 发布日期：2026-02-06
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
- 获取方式：USGS 官网公开 PDF（CC0 公共领域）
- 核对到的关键内容：World Smelter Production and Capacity 表：印度 2024 e4,200 / 2025e 4,200（产量）、年末产能 2024 4,200 / 2025e 4,200 kt；马来西亚 2024 e1,050 / 2025e 1,100（产量）、产能 1,080 / 1,080 kt。正文注明马来西亚 2024 产量据公司与政府报告大幅修订；印尼、哈萨克、土耳其并入 Other countries。另载印尼北加里曼丹 500,000 t/yr 冶炼厂预计 2025 年末开始运行。
- 口径风险：e 为 2026-02 发布时的估计值（三位有效数字舍入），不是最终核定值；只单列印度与马来西亚两国，不可与 IAI 列直接相加（马来西亚为 IAI ** 国）。

### 3. The Mineral Industry of Iran (Minerals Yearbook 2024)
- 机构：美国地质调查局（USGS）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-iran.pdf
- 获取方式：USGS Publications Warehouse 官方 PDF（curl 200，25 页）
- 核对到的关键内容：正文 Aluminum：伊历 FY2024 原铝产量 SALCO 243,705 t、IRALCO 175,119 t、Almahdi 152,478 t、Iran Alumina Co. (IAC) 33,224 t；表 1 Aluminum, primary, metal 2024 = 604,526 t（四厂加总精确一致）。设施表：Almahdi 257,000e t、IAC Jajarm 40,000e t、IRALCO Arak 230,000e t、SALCO 300,000e t，产能合计 827,000 t/年（82.7 万吨/年）。
- 口径风险：产能四项均带 e（USGS 估计值）；FY2024 为伊朗财年（约 2024-03-21 至 2025-03-20）非自然年；伊朗在 IAI 为 ** 未报告国。

### 4. The Mineral Industry of Tajikistan (Minerals Yearbook 2023)
- 机构：美国地质调查局（USGS）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://pubs.usgs.gov/myb/vol3/2023/myb3-2023-tajikistan.pdf
- 获取方式：USGS Publications Warehouse 官方 PDF（curl 200，10 页）
- 核对到的关键内容：表 2 Structure of the Mineral Industry：TALCO Tursunzoda smelter Annual capacity 100（千吨，表头注 e 估计值）；表 1 原铝产量 2022 62,000 t、2023 66,000 t（正文称同比增 6%）。正文提及与中国 CMEC 的 TALCO 现代化改造协议。
- 口径风险：USGS 估计年产能 100 kt 与媒体常引历史设计产能 517 kt 差异极大，前者反映受限有效产能；故不与各国名义装机混画。

### 5. LME Notice 26/285 — Listing of High Grade Primary Aluminium Brand HCAI
- 机构：伦敦金属交易所（LME）
- 发布日期：2026-11-25
- 原文链接：https://www.lme.com/-/media/files/news/notices/2026/11/brands-26-285-listing-of-high-grade-primary-aluminium-brand-hcai.pdf
- 获取方式：LME 官网官方公告 PDF（curl 200，6 页）
- 核对到的关键内容：「An annual plant capacity: 480,000mt」——Brand: HCAI，Producer: PT. Hua Chin Aluminum Indonesia，Plant 位于 Labota, Bahodopi, Kab. Morowali, Sulawesi Tengah（印尼 Morowali 工业园）。品牌立即获准用于 LME 高纯铝合约交割，仓单自 2026-12-02 起可签发。
- 口径风险：480,000 mt 为工厂年产能（plant capacity），不等于当年实际产量或全部已出口/已交割量；Hy 原稿漏计该厂。

### 6. Q4 & FY26 Earnings Presentation（Segment Summary – Aluminium）
- 机构：Vedanta Limited
- 发布日期：2026-05
- 原文链接：https://www.vedantalimited.com/uploads/investor-overview/financial-results/Q4FY26_Earnings_Presentation_final.pdf
- 获取方式：公司官网业绩演示 PDF（curl 200 全量 4.25 MB，47 页，已核读）
- 核对到的关键内容：p.11/p.33：FY26 Total Aluminum Production 2,456 kt（FY25 2,422 kt，+1%），Jharsuguda 1,857 kt、BALCO 599 kt；Aluminum Sales 2,451 kt（FY25 2,414 kt）。p.17 项目进展：BALCO Smelter Expansion (commissioning initiated)。
- 口径风险：本 PDF 不含「additional 3 MTPA greenfield in planning」字样——Hy 原稿把 300 万吨绿地规划链接错挂到此文件，已更正到 Vedanta 2026-03-31 官方新闻稿。财年为 2025-04 至 2026-03。

### 7. Integrated Annual Report 2025-26
- 机构：Bharat Aluminium Co.（BALCO）
- 发布日期：2026-08
- 原文链接：https://d2cwogunyrfjf.cloudfront.net/wp-content/uploads/2026/08/Balco-AR-2025-26-Final-Double.pdf
- 获取方式：公司官方 CDN 年报 PDF（curl 200，23.17 MB，151 页，已核读）
- 核对到的关键内容：p.6：0.9937 MTPA Installed Smelting Capacity；598 KT Hot Metal Production (FY2025-26)；60% Capacity Utilisation (FY2025-26) Including newly commissioned。p.13 销量 599 KT。新线 525 kA（PL3 持续爬坡）、自备电厂 1,740 MW。
- 口径风险：99.37 万吨装机已含新 525 kA 线；59.8 为热金属产量、59.9 为销量/集团口径差。产能利用率 60% 是含新线整体值，不可反推净新增产量。

### 8. Our Operations（Jharsuguda 与 BALCO 产能页）
- 机构：Vedanta Aluminium Metal Limited
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://vedantaaluminium.com/?p=19/
- 获取方式：公司官网运营页（curl 200，已核读）
- 核对到的关键内容：Jharsuguda「aluminium smelting capacity of 1.85 MTPA and an associated 3615 MW thermal power generation facility」；BALCO「operates a 0.58 MTPA aluminium smelter」。
- 口径风险：BALCO 此处仍写旧装机 0.58 MTPA（合 Vedanta 243 万吨），与 BALCO 年报 0.9937 MTPA 差 41.37 万吨，本库取年报新数并并列说明。

### 9. Vedanta Aluminium Reaffirms its Commitment to Odisha on Utkal Divas（官方新闻稿）
- 机构：Vedanta Aluminium Metal Limited
- 发布日期：2026-03-31
- 原文链接：https://vedantaaluminium.com/media/press-releases/list/vedanta-aluminium-reaffirms-its-commitment-to-odisha-on-utkal-divas/
- 获取方式：公司官网新闻稿 HTML（curl 200，已核读）
- 核对到的关键内容：「₹1.8 lakh crore new investments in pipeline across Odisha」；「advancing a ₹1.8 lakh crore greenfield project in Odisha’s Dhenkanal and Rayagada district… The project includes a 3 MTPA aluminium smelter, a 4,900 MW power plant, a 6 MTPA alumina refinery, and a world-class downstream Aluminium Park」。
- 口径风险：官方定位是 pipeline / envisioned 远期绿地项目，非 FID 落地或在建工程；300 万吨不可计入在建或现有产能。

### 10. Our Business at a Glance（IAR 2025-26 摘要 PDF）
- 机构：Hindalco Industries
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://www.hindalco.com/iar-summary-online-report-2026/pdf/Our%20Business%20at%20a%20Glance.pdf
- 获取方式：公司官网 PDF（curl 200，1.40 MB，已核读）
- 核对到的关键内容：Production Capacity：「1.34 million MT Aluminium Upstream (Primary Metal)」（下游 VAP 0.60 million MT）。
- 口径风险：134 万吨/年是上游原铝产能，0.60 million MT 为下游加工产能不可混入；该数为现有装机，不含未来 Aditya 扩建。

### 11. Hindalco Results Q4 FY26（业绩新闻稿）
- 机构：Hindalco Industries
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://hindalco.com/media/press-releases/hindalco-results-q4-fy26
- 获取方式：公司官网新闻稿 HTML（FetchURL 核读）
- 核对到的关键内容：Upstream 表仅披露 Shipments：FY26 1,350 KT（FY25 1,327 KT）；正文称 All Upstream expansion projects progressing well。
- 口径风险：1,350 KT 为出货量（Shipments）不是产量，仅作规模旁证且标明非产量。

### 12. Investor Presentation Q2 FY26（产能扩建分期表）
- 机构：Hindalco Industries
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://www.hindalco.com/Upload/PDF/investor-presentation-q2fy26.pdf
- 获取方式：公司官网演示 PDF（此前核读 p.27 原文）
- 核对到的关键内容：p.27 Target Commissioning：Aditya Aluminium Smelter Ph 1 (181Kt) FY 2028、Ph 2 (193Kt) FY 2029，合计 374 kt（37.4 万吨/年）。
- 口径风险：181+193=374 kt 与 BSE 法定公告 3.6 lakh t（36 万吨）差 1.4 万吨；集团主席致辞写 37.4 万吨。本库主用 37.4 并并列 BSE 36。

### 13. Hindalco announces Rs. 21,000 cr FRP facilities in Odisha（Aditya 冶炼扩建）
- 机构：Hindalco Industries（BSE/NSE 法定披露）
- 发布日期：2026-01-27
- 原文链接：https://www.hindalco.com/Upload/PDF/se-intimation-hindalco-announces-rs21000cr-frp-facilities-odisha.pdf
- 获取方式：公司官网交易所公告 PDF（3 页，已核读 p.2）
- 核对到的关键内容：p.2：「₹21,000-crore, 3.6 lakh-tonne-per-annum smelter expansion at its Aditya Aluminium complex」（用词 flagged）；同时宣布投产 1.7 lakh 吨 FRP 设施。
- 口径风险：法定公告 36 万吨/年为约数，与分期 37.4 万吨差 1.4 万吨；二者都未投产，不计入现有 134 万吨装机。

### 14. Kumar Mangalam Birla 在第 67 届 Hindalco AGM 主席致辞
- 机构：Aditya Birla 集团 / Hindalco
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://www.adityabirla.com/zh/media/stories/chairman-kumar-mangalam-birlas-speech-at-the-67th-agm-of-hindalco-industries-limited
- 获取方式：集团官网致辞页（curl 200，已核读中文/原文段落）
- 核对到的关键内容：「Aditya冶炼厂的分阶段扩建项目正在按计划进行，扩建后将增加37.4万吨产能，而Mahan冶炼厂的类似扩建项目则正在评估中。这些项目加在一起，将使Hindalco的铝冶炼产能超过200万吨。」
- 口径风险：Mahan 扩建尚在评估、未给单厂精确吨数；不能用「200−134−37.4」自行反推精确吨数入数字列。

### 15. NALCO Delivers Historic FY26 Performance（业绩新闻稿）
- 机构：NALCO（印度国家铝业公司）
- 发布日期：2026-04-02
- 原文链接：https://nalcoindia.com/pre-rel/nalco-delivers-historic-fy26-performance-setting-new-benchmarks-in-production-and-sale?lang=or
- 获取方式：公司官网新闻稿（curl 200，369 KB，正文已核读）
- 核对到的关键内容：「Highest-ever Cast Metal: 4.72 Lakh Tonne」；Calcined Alumina 22.75 LT；铝销量 4.74 LT。
- 口径风险：4.72 lakh 吨为 Cast Metal（铸造金属）口径，不等于 IAI 液态原铝定义；不可与 Angul 46 万吨电解装机直接做利用率。

### 16. 公司官网首页（冶炼厂产能）
- 机构：NALCO（印度国家铝业公司）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://nalcoindia.com/
- 获取方式：公司官网（curl 200，已核读）
- 核对到的关键内容：「Aluminium Smelter, Angul, Odisha (4,60,000 MT)」（即 460,000 MT = 46 万吨/年）。
- 口径风险：官网产能标注未细分在产与备用槽；FY26 铸造金属 47.2 万吨超 46 万吨属口径与超铭牌因素。

### 17. Integrated Annual Report 2025（PMetal-IAR2025）
- 机构：Press Metal Aluminium Holdings Berhad
- 发布日期：2026-02
- 原文链接：https://www.pressmetal.com/pdf/PMetal-IAR2025.pdf
- 获取方式：公司官网年报 PDF（curl -k 200，16.55 MB，436 页，已核读）
- 核对到的关键内容：p.8/p.10：midstream smelting capacity of 1.08 million tonnes per annum as at the end of 2025（挤压 230,000 t/年）。p.23（CEO MD&A）：2024 年 Samalaju 三期火灾受影响电解槽全部修复后，「in the second half of 2025… molten aluminium production reached 98% of nameplate capacity」。
- 口径风险：98% 是 2025 下半年熔融铝产量相对铭牌的比例，不是全年产量；年报未给受损槽吨数，火灾行影响产能保留「—」。

### 18. INALUM 官网英文首页
- 机构：PT INALUM (Persero)
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://inalum.id/en/
- 获取方式：公司官网首页（curl 200，已核读）
- 核对到的关键内容：「275.000 tons Annual aluminium production capacity」；国有股份 100%。
- 口径风险：首页 275,000 t/年为整数宣传口径，2026-06 股东会公告 Pot Upgrading 后装机为约 274,000 t/年；本库采用较新的约 27.4 万吨/年并说明。

### 19. Inalum Cetak Rekor Kinerja dan Operasional Tertinggi（2025 年度股东会公告）
- 机构：PT INALUM (Persero)
- 发布日期：2026-06-19（页面标 22 Jun）
- 原文链接：https://www.inalum.id/en/read/inalum-cetak-rekor-kinerja-dan-operasional-tertinggi-dalam-setengah-abad-perjalanan-perusahaan
- 获取方式：公司官网公告页（FetchURL 已核读）
- 核对到的关键内容：2025 年产量 280,082 mt（约 +2% yoy，50 年最高）、销量 280,141 mt；Pot Upgrading 将 Potline 2 的 170 台电解槽提至 235 kA，「menjadi sekitar 274.000 ton per tahun」。
- 口径风险：装机为「sekitar（约）274,000 吨」近似值，实际产量 280,082 t 超装机属超铭牌运行，不是错误。

### 20. Inalum Perkuat Hilirisasi Aluminium Nasional（Mempawah 项目动工公告）
- 机构：PT INALUM (Persero)
- 发布日期：2026-02-06
- 原文链接：https://www.inalum.id/en/read/inalum-perkuat-hilirisasi-aluminium-nasional-melalui-pengembangan-terintegrasi-bauksit-alumina-aluminium-di-mempawah
- 获取方式：公司官网公告页（FetchURL 已核读）
- 核对到的关键内容：2026-02-06 groundbreaking：Smelter 产能 600,000 ton per tahun（60 万吨/年）+ SGAR 二期 100 万吨/年氧化铝；总投资 Rp104,55 triliun（约 USD 6.23 billion）；供电来自 PT Bukit Asam；建成后 INALUM 铝总产能约 90 万吨/年。
- 口径风险：已动工但未披露投产日期；60 万吨为未来新增、不计入当前 INALUM 装机。90−27.4≈62.6 与 60 接近但官方未解释零头差，不做算术强凑。

### 21. 公司官网 History（PT KAI 里程碑）
- 机构：PT Alamtri Minerals Indonesia Tbk（ADMR）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://adarominerals.id/pages/view/sejarah.html
- 获取方式：公司官网页面（curl 200，HTML 全文含英文里程碑原文）
- 核对到的关键内容：「At the end of 2025… start of partial testing and commissioning of its aluminium smelter… ramp up… full production capacity of 500,000 tons per year」；「plans to expand to 1.5 million tons per year at full capacity」。
- 口径风险：50 万吨为设计满产产能（2025 末起爬坡，已计入现有装机蓝段）；150 万吨为远期愿景，远期增量 100 万吨无 FID 或投产时点。

### 22. Interim Consolidated Financial Statements 30 September 2026（9M26 合并财报）
- 机构：PT Alamtri Resources Indonesia Tbk（ADRO）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://www.alamtri.com/files/news/berkas_eng/2365/FS%20Alamtri%20Resources%20Indonesia%20Tbk%2030%20Sep%202026.pdf
- 获取方式：AlamTri 官网财报 PDF（curl 200 全量 2.45 MB，153 页，已核读 p.16/79/104/105）
- 核对到的关键内容：附注 27 Revenue：9M2026 Penjualan aluminium（铝销售收入）第三方出口 511,562 + 国内 10,849 = Sub-total 522,411（千美元，即 5.224 亿美元，上年同期为 0）；成本 337,792 千美元。附注 9：期末铝存货 238,223 千美元、铝原料 88,829 千美元。附注 10：KAI 与 DBS、Morgan Stanley Capital Group (Singapore)、Standard Chartered 签订 LME 铝价商品远期套保合约，名义数量 69,400 MT（2026 年 10 月至 2027 年 5 月），KAI 收固定价付浮动价。p.16 集团结构表 KAI 业务 Metal processing，ADRO 有效权益 56%（2025 末 55%）。
- 口径风险：该财报未披露铝产量吨数（券商 UOB 报 9M26 产量 24.9 万吨属二手研报，不入库）；69,400 吨是套期保值衍生品名义吨数，媒体（如 SMM）将其表述为实物远期销售吨数不准确。

### 23. Information Disclosure — KAI Commodity Hedging Facility（法定披露）
- 机构：PT Alamtri Resources Indonesia Tbk（ADRO）
- 发布日期：2025
- 原文链接：https://www.alamtri.com/files/news/berkas_eng/2363/ADRO_Keterbukaan%20Informasi_AlamTri%20-%20KAI_English.pdf
- 获取方式：AlamTri 官网披露 PDF（curl 200，9 页，已核读）
- 核对到的关键内容：披露 KAI 位于北加里曼丹工业园、生产铝锭，「At the end of 2025, KAI commenced partial testing and commissioning on the aluminum smelter and will strategically expand pot operations to achieve full production capacity in 2026」。
- 口径风险：法定披露定性说明 2026 年逐步达到满产，但未给出 2026 年内逐季达产吨数。

### 24. Kazakhstan Aluminium Smelter JSC（企业官方页）
- 机构：Eurasian Resources Group（ERG）
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://erg.kz/en/enterprises/ao-kazaxstanskii-elektroliznyi-zavod-kez
- 获取方式：ERG 官网企业页（curl 200，83 KB，已核读；用无 www/index.php 规范 URL）
- 核对到的关键内容：「250 thousand tonnes of high-grade aluminium per annum」；哈萨克斯坦唯一高品位原铝生产商；90% 产品出口。
- 口径风险：25 万吨为官方披露年产能；行业媒体提及 26.45 万吨非本官网口径，未混入。

### 25. About Us — Turkey’s Driving Force in Aluminum（官网产能页）
- 机构：Eti Alüminyum A.Ş.
- 发布日期：官网持续更新页 / 未标单篇发布日
- 原文链接：https://www.etialuminyum.com/en/hakkimizda
- 获取方式：公司官网 About Us 页（curl 200，89.9 万字节 HTML，已核读）
- 核对到的关键内容：「production capacity of 400,000 tons of aluminum hydroxide, 260,000 tons of alumina, and 160,000 tons of cast products per year」；铝土矿处理 550,000 t/年；太阳能 777 MW、风电 129 MW。
- 口径风险：160,000 t/年是 cast products（铸造产品，含合金与再生料加工），不是电解原铝产能，故土耳其不画产能柱。


## 二、前序核验摘录存档（其中结论与口径以本文件上方复核修订版为准）


### 1. IAI 国别清单与 ** 注释
URL: https://international-aluminium.org/statistics/primary-aluminium-production/
- Asia (ex China) 原文：`Azerbaijan**, ... India, Indonesia**(1/1973-12/1978), Indonesia (1/1979-Present), Iran**(1/1997-present), Japan** (4/2014-Present), Kazakhstan (10/2007-Present), Malaysia**, North Korea**, Tadzhikistan** (1/2020-Present), Turkey (3/1976-Present)`
- GCC 原文：`Bahrain (1/2010-Present), Oman (1/2010-Present), Qatar (1/2010-Present), Saudi Arabia, United Arab Emirates (1/2010-Present)`
- 注释原文：`Two asterisks ** indicates that primary aluminium production data were not reported to the IAI by the company or companies producing primary aluminium solely within that country; these constitute “Estimated Unreported”, where data is available.`
- 口径结论：本列仅含印度/印尼/哈萨克斯坦/土耳其四个无 ** 报告国；马来西亚（Press Metal 108 万吨/年）属 ** 未报告国，不可把 USGS 马来西亚 110 万吨加回 IAI 485.9 万吨。

### 2. USGS MCS 2026 铝章节（印刷 p.41）
URL: https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
> Smelter production Yearend capacity 2024 2025e 2024 2025e ... India e4,200 4,200 4,200 4,200 Malaysia e1,050 1,100 1,080 1,080 ... Other countries 6,680 7,000 10,500 11,000 World total (rounded) 72,800 74,000 78,800 79,700

> In San Ciprian, Spain, a 228,000-ton-per-year primary aluminum smelter restarted... Operations were expected to begin by yearend at a 500,000-ton-per-year primary aluminum smelter in North Kalimantan, Indonesia.

> Production in 2024 for Malaysia was revised significantly based on company and Government reports.

### 3. 印度三大生产商
- Vedanta Q4FY26: `Total Aluminum Production 2,456 kt (FY25 2,422 kt, +1%)；Jharsuguda 1,857 kt + Balco 599 kt`；`BALCO Smelter Expansion (commissioning initiated for 435 KTPA)`；`First Metal from India’s largest 525 kA Smelter at BALCO`。
- BALCO 2025-26 年报: `0.9937 MTPA Installed Smelting Capacity；598 KT Hot Metal Production (FY2025-26)；60% Capacity Utilisation (Including newly commissioned)`；`In FY2025-26, BALCO commissioned India's first 525 kA Potline (PL)`。
- Vedanta Aluminium 运营页: `Jharsuguda ... 1.85 MTPA`、`BALCO operates a 0.58 MTPA aluminium smelter`（与年报 0.9937 MTPA 口径差 41.37 万吨，并列不强行对齐）。
- Hindalco IAR 2025-26 业务概览: `1.34 million MT Aluminium Upstream (Primary Metal)`；Q2 FY26 演示: `Aditya Aluminium Smelter Ph 1 (181 Kt) FY 2028；Ph 2 (193 Kt) FY 2029`；BSE 2026-01-27 公告: `₹21,000-crore, 3.6 lakh-tonne-per-annum smelter expansion at Aditya`（36 万吨 vs 37.4 万吨差 1.4 万吨并列）。
- Hindalco Q4 FY26 业绩稿: `Aluminium Upstream Shipments KT FY25 1,327 → FY26 1,350`（出货非产量）。
- NALCO 2026-04-02 公告: `Highest-ever Cast Metal: 4.72 Lakh Tonne`；官网: `Aluminium Smelter, Angul, Odisha (4,60,000 MT)`。

### 4. 马来西亚、印尼、哈萨克斯坦、土耳其
- Press Metal IAR 2025: `midstream smelting capacity of 1.08 million tonnes per annum ... as at the end of 2025`；`molten aluminium production reached 98% of nameplate capacity and was sustained at this level till the end of the year`（未给绝对吨数，不倒推）。
- INALUM 2026-06-19 股东会公告: `produksi sebesar 280.082 mt ... tertinggi sepanjang 50 tahun`；`meningkatkan kapasitas produksi terpasang menjadi sekitar 274.000 ton per tahun melalui ... 235 kA pada 170 tungku di Potline 2`；官网首页 `275.000 tons Annual aluminium production capacity`。
- INALUM 2026-02-06 Mempawah 公告: `Smelter Aluminium ... kapasitas produksi sebesar 600.000 ton per tahun`；`total kapasitas produksi aluminium INALUM akan mencapai sekitar 900 ribu ton per tahun`；`Rp104,55 triliun`。
- AlamTri Minerals 历程页: `At the end of 2025, PT Kalimantan Aluminium Industry, reached a key milestone with the start of partial testing and commissioning of its aluminium smelter, and would gradually ramp up operations to achieve full production capacity of 500,000 tons per year`；`plans to expand to 1.5 million tons per year at full capacity`。
- ERG 官网 KAS 页: `250 thousand tonnes of high-grade aluminium per annum`。
- Eti Alüminyum 官网: `160,000 tons of cast products per year`（含铸造加工，非电解原铝产能，故不画柱、不填数字）。