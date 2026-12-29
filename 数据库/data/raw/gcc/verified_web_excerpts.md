# GCC 海湾子页一手信源关键摘录（供离线快速核对）

- 核对日期：2026-12-25
- 说明：按 Q 的要求，本地不保存大体积原始 PDF/DOCX/HTML 副本，只保存可点击的官方原文链接与核对时亲眼读到的关键原文/数值。全部 tier=primary；引用网址与 `regions.js` 逐行 `url`、`al.db` 的 `source.url` 一致。

## 1. Primary aluminium production（统计口径 Includes 表与全量 CSV 导出）
- 机构：国际铝业协会（IAI）
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://international-aluminium.org/statistics/primary-aluminium-production/
- 获取方式：IAI 官网统计页说明 + 官方 API 导出的全量 CSV（分号分隔，GCC 列单位 kt）
- 核对到的关键内容：Includes 表：Gulf Cooperation Council = Bahrain (1/2010-Present), Oman (1/2010-Present), Qatar (1/2010-Present), Saudi Arabia, United Arab Emirates (1/2010-Present)，科威特不在列；定义原铝为电解槽出铝液态金属、不含合金添加剂与回收铝。CSV GCC 列 2024 合计 6,346 kt、2025 合计 6,159 kt、2025 1—11 月 5,638 kt、2026 1—11 月 3,932 kt；2026-11 为 368 kt、2026-04 低点 274 kt、2026-01 为 499 kt。
- 口径风险：GCC 政治六国与 IAI 产量列五国覆盖不同；整数 kt 舍入带来 ≤0.1 万吨误差；IAI 数值可修订。

## 2. Mineral Commodity Summaries 2026: Aluminum (mcs2026-aluminum.pdf)
- 机构：USGS National Minerals Information Center
- 发布日期：2026-02-06
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
- 获取方式：USGS 官网公开 PDF（CC0 公共领域），pypdf 内存解析第 2 页表格
- 核对到的关键内容：p.2 World Smelter Production and Capacity：Bahrain 2024/2025e 产量 1,620/1,600 kt、2024/2025e 年末产能 1,620/1,620 kt；United Arab Emirates 产量 2,690/2,700 kt、年末产能 2,790/2,790 kt。Oman、Qatar、Saudi Arabia、Kuwait 均未单独列行，包含在 Other countries（产量 6,680/7,000 kt，年末产能 10,500/11,000 kt）中。表注 eEstimated。
- 口径风险：2025e 为初版估计值、三位有效数字舍入；只列部分国家，Other countries 不可拆分；公司年报更新后 USGS 后续版本会修订。

## 3. Operations: Jebel Ali（官网运营页）
- 机构：Emirates Global Aluminium (EGA)
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.ega.ae/en/about-us/operations/jebel-ali
- 获取方式：官网 HTML 核读
- 核对到的关键内容：官网指标卡：~1m tonnes per year nameplate capacity；1,577 reduction cells；2,974 MW power generation capacity。
- 口径风险：~1m 为约数（非精确到吨的名牌表），约 100 万吨/年。

## 4. Operations: Al Taweelah（官网运营页）
- 机构：EGA
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.ega.ae/en/about-us/operations/al-taweelah
- 获取方式：官网 HTML 核读（页面顶部指标卡含 nameplate 字段）
- 核对到的关键内容：官网指标卡：~1.5m tonnes per year nameplate capacity；1,262 reduction cells；3 条 potline。
- 口径风险：~1.5m 为约数；与 Jebel Ali 相加得约 250 万吨/年，与 USGS 阿联酋 279 万吨/年口径存在差异。

## 5. EGA Al Taweelah site at KEZAD sustains significant damage
- 机构：EGA
- 发布日期：2026-03-28
- 原文链接：https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage
- 获取方式：media.ega.ae 官方新闻稿网页核读
- 核对到的关键内容：Al Taweelah site sustained significant damage during the Iranian missile and drone attacks at Khalifa Economic Zone Abu Dhabi；员工有人受伤但无生命危险；EGA’s Al Taweelah smelter produced 1.6 million tonnes of cast metal in 2025。
- 口径风险：1.6 million tonnes 是 2025 年铸金属（cast metal）产量而非 2026 在产产能；公告本身未给精确 kt 数字（1.6 百万吨为百万位舍入表述）。

## 6. EGA delivers resilient H1 2026 performance...
- 机构：EGA
- 发布日期：2026-08-12
- 原文链接：https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/
- 获取方式：media.ega.ae 官方新闻稿网页核读
- 核对到的关键内容：H1 2026 Cast metal production 1,006 kt（H1 2025 1,420 kt，−29%），官方脚注 *** Cast metal production is all finished products from EGA’s primary and recycling plants worldwide；Jebel Ali maintained uninterrupted production throughout the period；227 reduction cells, 18 per cent of the total restarted as of Monday；首台重启槽 5-26 启动，共 1,262 台槽；热金属产量预计 Q1 2027 达事故前水平。
- 口径风险：集团铸金属含海外与再生铝厂，非纯海湾原铝；18% 是电解槽台数比例。

## 7. EGA lifts margin to 30 per cent with Al Taweelah restoration on track and global growth gathering pace
- 机构：EGA
- 发布日期：2026-11-12
- 原文链接：https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/
- 获取方式：media.ega.ae 官方新闻稿网页核读
- 核对到的关键内容：To date 766, or 61 per cent, of the reduction cells have been restarted（共 1,262 台），预计 Q1 2027 完成全部重启；9M 2026 集团 cast metal production 1,376 kt（9M 2025 为 2,126 kt，−35%）；Jebel Ali and EGA’s international recycling plants remained uninterrupted；E40 pilot on 13 reduction cells：if successful rollout across 808 DX cells enabling 52 additional cells and up to 67 thousand tonnes per year (+6.7 万吨/年) of hot metal production，约为 EGA primary production capacity 的 2.5%。
- 口径风险：E40 的 67 ktpa 为条件性「up to」上限，当前仅 13 台槽试点；集团铸金属口径含海外与再生。

## 8. EGA’s Al Taweelah smelter restoration reaches 75 per cent with potline 1 first to be fully restarted
- 机构：EGA
- 发布日期：2026-12-01
- 原文链接：https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/
- 获取方式：media.ega.ae 官方新闻稿网页核读
- 核对到的关键内容：restoration has reached 75 per cent completion；Some 987 reduction cells have now been restarted, including all 404 reduction cells in potline 1（共 1,262 台）；EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027；All EGA’s facilities at Al Taweelah entered emergency shutdown on 28 March；首台修复槽于 5 月 26 日重启；Hot metal production is increasing in line with the reduction cell restart progress。
- 口径风险：75% 为槽台数比例非产量恢复比例；2027Q1 为公司指引/展望。

## 9. Alba 官网首页（Alba Highlights）
- 机构：Aluminium Bahrain (Alba)
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.albasmelter.com/en/
- 获取方式：官网 HTML 核读
- 核对到的关键内容：plus-1.623 million mtpa (2025)；record-breaking production of 1,623,139 metric tonnes (MT) in 2025，较 2024 年 1,622,261 MT 增加 878 MT。
- 口径风险：官网用超 162.3 万 mtpa 表述生产规模，属 2025 创纪录产量口径。

## 10. Alba Initiates a Controlled and Safe Shutdown of Reduction Lines 1, 2 and 3
- 机构：Alba
- 发布日期：2026-03-15
- 原文链接：https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3
- 获取方式：官网 HTML 文章页核读（另有官方 PDF 同步披露）
- 核对到的关键内容：Reduction Lines 1, 2 and 3, which together represent 19% of Alba’s total production capacity of 1,623,000 metric tonnes per annum；原因：preserve business continuity amid supply and transit disruptions affecting the Strait of Hormuz；优先保 L4, L5 and L6；待 overall conditions improve 后决策安全重启。
- 口径风险：19% 为官方比例、总产能 1,623,000 tpa 为公司生产产能口径；折算 L1–3 = 30.837 万吨/年是 162.3×19% 的派生计算值。

## 11. Alba facility was subject to an Iranian attack on Saturday 28 March 2026
- 机构：Alba
- 发布日期：2026-03-29
- 原文链接：https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026
- 获取方式：官网 HTML 文章页核读
- 核对到的关键内容：Alba confirms that its facility was subject to an Iranian attack on Saturday 28 March 2026；2 of Alba’s employees sustained minor injuries；Alba is assessing the extent of the damage to its facilities。
- 口径风险：声明未披露具体受损产线与吨数，后续影响须结合 Q2/Q3 季报原文。

## 12. Alba Reports its Financial Results for the First Quarter of 2026
- 机构：Alba
- 发布日期：2026-05-12
- 原文链接：https://www.albasmelter.com/en/article/alba-reports-its-financial-results-for-the-first-quarter-of-2026
- 获取方式：官网 HTML 文章页核读
- 核对到的关键内容：Q1 Net Finished Production totalled 339,734 MT (−14% YoY)；Sales volume 312,563 MT (−17% YoY)；Natural gas price is US$ 4.5/MMBTU, effective from 1 January 2026 until 31 December 2026。
- 口径风险：净成品产量不同于 IAI 原铝出铝量；气价是公司 2026 合同适用价，非海湾统一电价。

## 13. Alba Discloses its Financial Results for the Second Quarter and H1 of 2026
- 机构：Alba
- 发布日期：2026-08-04
- 原文链接：https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026
- 获取方式：官网 HTML 文章页核读
- 核对到的关键内容：Q2 Net Finished Production stood at 155,469 MT (-61% YoY) primarily due to the controlled shutdown of L1-2-3；Sales volume 280,799 MT (-32% YoY)；Update on Q2 Operational Status：proactively adjusted production levels... address raw material availability constraints；LME 均价 Q2 US$3,576/t (+46% YoY)。
- 口径风险：Q2 降幅 61% 远大于 L1–3 产能占比 19%，说明其余产线亦经历原料约束下的负荷调整。

## 14. Alba Reports its Financial Results for the Third Quarter of 2026（官网 PDF 新闻稿）
- 机构：Alba
- 发布日期：2026-11-10
- 原文链接：https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf
- 获取方式：官网 PDF 内存解析（pypdf，全文 10 页）
- 核对到的关键内容：9 Months of 2026 Operational Metrics：Net Finished Production stood at 709,395 MT, down 41% YoY；Sales Volume stood at 800,792 MT, down 33% YoY。Update on Q3 Operational Status：Q3 2026 reflected improving operational stability as Alba progressively restored production capacity following controlled adjustments to address raw-material constraints. Disciplined alumina and supply-chain management protected smelter stability and asset integrity, while Line 4 progressed towards full ramp-up。Alba 2026 Priorities 含 Prioritise the full ramp-up of Reduction Line 4。
- 口径风险：未披露 L1–3 已恢复的精确吨数或百分比，也未给全面恢复时点；709,395 MT 为前三季度累计而非 Q3 单季。

## 15. Alba Q3 & 9 Months 2026 IR Presentation
- 机构：Alba
- 发布日期：2026-11-10
- 原文链接：https://www.albasmelter.com/uploads/Q3___9_Months_2026_IR_Presentation.pdf
- 获取方式：官网 PDF 内存解析（pypdf，38 页）
- 核对到的关键内容：p.4：Production recovery progressed during Q3 with L4 approaching full ramp-up；progressive restoration of production capacity；p.14：Net Finished Production 709,395 MT (-41% YoY)，Natural Gas Price US$4.5/MMBTU (2026 全年)。
- 口径风险：IR 演示稿与季报新闻稿一致；用于交叉印证 L4 爬坡与产量口径。

## 16. Alba Discloses its Financial Results for the Fourth Quarter and 12 Months of 2025
- 机构：Alba
- 发布日期：2026-02-17
- 原文链接：https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025
- 获取方式：官网 HTML 文章页核读
- 核对到的关键内容：2025 Net Finished Production 1,623,139 MT (+0.05% YoY)，Sales volume 1,613,360 MT；Alba 2026 Priorities 含 Alba is progressing Class 3 Feasibility Study and Bankable Feasibility Study for the New Replacement Line (NRL)。
- 口径风险：NRL 为替换产线项目（Replacement），处可研阶段，公告未给设计产能吨数与投资决策时点。

## 17. Regulatory Filings（Alba 官方监管披露目录）
- 机构：Alba
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.albasmelter.com/en/category/regulatory-filings
- 获取方式：官网 HTML 目录核读
- 核对到的关键内容：目录含 2026-12-22 Alba announces EU Regulatory Clearance for Aluminium Dunkerque Acquisition，以及 2026-03-15、2026-11-10 等公告官方 PDF 链接。
- 口径风险：用于定位官方 PDF 与证明并购事件日期；并购法国工厂不增加海湾物理产能。

## 18. Aluminium Business（官网业务页）
- 机构：Ma’aden（沙特矿业公司）
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.maaden.com/en/business/aluminium
- 获取方式：官网 HTML 核读
- 核对到的关键内容：Maaden Aluminum Company (MAC)：the smelter produces 780,000 tonnes of primary aluminium annually（78 万吨/年原铝）；overview 另写 produce over 1 million tons per annum of premium-grade aluminum；MRC 轧制 46 万吨/年、MBAC 氧化铝 180 万吨/年。
- 口径风险：区分原铝冶炼 78 万吨/年与铝产品总述 >100 万吨/年、以及氧化铝/轧制产能，本库只取原铝冶炼 78。

## 19. Ma’aden Releases Second Quarter 2026 Results (q2-2026_press-release_eng-v2-(usd).pdf)
- 机构：Ma’aden
- 发布日期：2026-08-09
- 原文链接：https://axvpvthrjz64.compat.objectstorage.me-jeddah-1.oraclecloud.com/maaden-public-website/news/maaden-releases-second-quarter-2026-results/q2-2026_press-release_eng-v2-%28usd%29.pdf
- 获取方式：Ma’aden 官网官方 OCI 对象存储 PDF（pypdf 内存解析）
- 核对到的关键内容：ALUMINUM 表：Production volume Aluminum Q2-FY26 242 kmt（Q2-FY25 247 kmt，−2%；Q1-FY26 248 kmt，−2%）；Alumina 433 kmt；公司维持原铝全年产量指引 950–1,020 kmt，并指上半年趋区间上半部。
- 口径风险：产量单位为 kmt（千吨），全年指引是年产量而非产能；沙特交易所直连 PDF 403，官网 OCI 托管同源文件可下。

## 20. MAADEN RELEASES THIRD QUARTER 2026 RESULTS（官网新闻稿）
- 机构：Ma’aden
- 发布日期：2026-11-09
- 原文链接：https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results
- 获取方式：官网 HTML 新闻页核读 + 页面内 Full Report 官方 DOCX 内存解析（python-docx）
- 核对到的关键内容：Full Report DOCX 内 ALUMINUM 表：Aluminum Production volume Q3-FY26 250 kmt（Q3-FY25 246 kmt，+2%；Q2-FY26 242 kmt，环比 +3%）；Alumina 482 kmt（同比 −1%）。Outlook：There is no change to production guidance for the Aluminum business，full-year production trending towards the upper half of aluminum production of 950–1,020 kmt and alumina production of 1,800–1,900 kmt。附注 Numbers presented may not add up precisely to the totals provided due to rounding。
- 口径风险：9M 累计 740 kmt 是本库按 Q1 248 + Q2 242 + Q3 250 加总（非公司直接印出）；全年指引为产量非产能。direct_file_url=https://axvpvthrjz64.compat.objectstorage.me-jeddah-1.oraclecloud.com/maaden-public-website/q3-2026_press-release_eng-%28usd%29-vf.docx

## 21. About Us（官网当前页面）
- 机构：Sohar Aluminium
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.sohar-aluminium.com/About-us
- 获取方式：官网 HTML 核读
- 核对到的关键内容：The smelter has an annual production capacity of more than 400,000 tonnes of high-quality Aluminium；股东 OQ SAOC、TAQA、Rio Tinto；Achievements 表：2024 年 Crossing 400,000 Tonnes for the finished products。
- 口径风险：当前官网产能表述为下限（>40 万吨/年），非精确值；里程碑产量同样只给突破下限。

## 22. Facilities（官网设施页）
- 机构：Sohar Aluminium
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.sohar-aluminium.com/Facilities
- 获取方式：官网 HTML 核读
- 核对到的关键内容：operating current of above 395kA；produces more than 395,000 metric tonnes of high-purity aluminium per annum；单条 1.2 km potline，设计铸造能力 27mt/h 锭与 25mt/h 铝锭块。
- 口径风险：设计产能基数 39.5 万吨/年与当前 >40 万吨/年表述并存，本页产能柱取可精确加总的 39.5 并注明 >40。

## 23. Potential impact on Qatalum aluminium production
- 机构：Norsk Hydro
- 发布日期：2026-03-03
- 原文链接：https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production
- 获取方式：Hydro 官网新闻稿核读
- 核对到的关键内容：On March 2... QatarEnergy stopped production of LNG and associated products；On March 3... stopping the production of some downstream products... aluminium and other products；Qatalum 为 Hydro 与 QAMCO 各 50% 合资，nameplate capacity of primary aluminium of 648,000 metric tonnes and casthouse capacity of 687,000 metric tonnes，自备燃气电厂。
- 口径风险：原铝铭牌 64.8 万吨/年与铸造产能 68.7 万吨/年不可混用；产能是 100% 厂口径非 50% 权益。

## 24. Qatalum maintaining scaled-down aluminium production
- 机构：Norsk Hydro
- 发布日期：2026-03-12
- 原文链接：https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/
- 获取方式：Hydro 官网新闻稿核读
- 核对到的关键内容：QatarEnergy has now confirmed that gas supply will continue until further notice at a level enabling Qatalum to maintain aluminium production at around 60 percent capacity；The curtailment has been carried out in a safe and controlled manner；It is not known when the restart will commence；原铝 nameplate capacity 648,000 metric tonnes。
- 口径风险：around 60 percent 为约数负荷比例；按 64.8×40% 折算减产 25.92 万吨/年属派生近似量级。

## 25. Third quarter report 2026（Hydro Q3 季报 PDF，报告期截至 2026-09-30）
- 机构：Norsk Hydro
- 发布日期：官网持续更新页（未标单篇发布日）
- 原文链接：https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf
- 获取方式：Hydro 官网 PDF 内存解析（p.12 表与 p.28 Note 4）
- 核对到的关键内容：p.12 Qatalum financial and operational information (50 percent)：Primary aluminium production (kmt) Q3 2026 为 44（Q3 2025 为 82，−46%）、Q2 2026 为 45、First 9 months 2026 为 163（2025 同期 242）、Year 2025 为 324。脚注 1 明确含 Hydro 的 proportionate share（50% 权益份额）。p.28 Note 4 描述一季度末状况：operates at around 60 percent of its capacity。
- 口径风险：所有产量数值均为 Hydro 50% 权益口径，不可直接当 Qatalum 全厂产量；若换算 100% 厂口径须明确 ×2 且标注派生。

## 26. Hydro Investor Day 2026（投资者日官方新闻稿）
- 机构：Norsk Hydro
- 发布日期：2026-11-25
- 原文链接：https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/
- 获取方式：Hydro 官网新闻稿核读
- 核对到的关键内容：The Slovalco restart and the Qatalum ramp up to around 70 percent of capacity, are supporting higher aluminium production throughout the global portfolio。
- 口径风险：around 70 percent 为约数；未给出满产恢复日期。
