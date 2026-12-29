# GCC 海湾子页重做结果与信源核对记录（2026-12-25）

## 1. 本次重做结论

Q 要求按已定稿的欧洲子页标准重做 GCC：数据用公开、权威的一手来源，按国家整合、以直观图表为主、颜色含义用色块图例、口径说明放在对应模块下方，并增设「规划建设或减少产能」新闻与政策影响表（精确吨数单列、便于加总）；本地不保留大体积原件，存官方原文链接供核对。

初版草稿已重写（写入 `web/os/data/regions.js` 的 `gcc`），同步落库 `数据库/al.db`，页面为 `数据库/web/os/gcc.html`（纯静态双击可开）。

### 初版存在的问题与本次修正

| 序号 | 初版问题 | 本次修正与一手依据 |
|---|---|---|
| 1 | 把实际年产量当产能填：巴林 `builtNum=162.3139` 取自 2025 产量 1,623,139 MT，且 `capRun/capRestart/capIdle` 三段全填 0（画出来只有标签没有柱） | 巴林改用 Alba 2026-03-15 官方公告披露的「总生产产能 1,623,000 MT/年」即 162.3 万吨/年；所有国家色段加总严格等于 `builtNum`，绝不出现 0 长度柱 |
| 2 | 阿联酋把 Al Taweelah 整厂 150 万吨/年当「重启段」却未讲清是铭牌还是当前在产，容易与 Jebel Ali 100 相加后误读 | 色段定义改为「在产产线（含部分爬坡）」与「减产/停产恢复中产线（按产线名义规模归段）」两类互斥口径，并在图下口径框明确：蓝段 150 内部槽数已重启 75%，既非全闲置也非全达产 |
| 3 | IAI 月度同比 `yoy` 2025 年 12 个月全留 `null`；2026 年同比全部为负（−46.2% 至 −0.8%），原图右轴硬编码 0—10% 会画到画布外 | 直接读本地 IAI 官方 CSV 的 `Gulf Cooperation Council` 列（kt）算全 23 个月同比；右轴改为动态自适应负值区间并画 0% 虚线参考线；柱左轴与右轴刻度均动态计算 |
| 4 | 误以为 Alba 只有 L1–3 受影响 | Alba Q2 净成品产量 155,469 MT（−61%），而 L1–3 仅占 19%——官方 Q2 公告明确承认因原料可获得性约束主动调整整体生产水平；Q3 起逐步恢复、L4 向满产爬坡，但未公布 L1–3 恢复吨数 |
| 5 | 产量指引与产能影响混排风险（如 Ma’aden 95—102 万吨全年产量指引） | 严格区分「万吨（年产量）」与「万吨/年（产能）」：产量指引放进 `planOut`（库内定性表注明计划口径），不进产能影响数值列 |
| 6 | USGS 国家对照缺失 | 核对 USGS MCS 2026 铝分册 p.2 原表，海湾只单列巴林（产能 162、2025e 产量 160）和阿联酋（产能 279、2025e 产量 270）两国；阿曼、卡塔尔、沙特并入 `Other countries`，绝不拆算 |

## 2. 核心结果速览（全部一手来源）

### 2.1 按国家现有产能（单位：万吨/年，产能不是年产量）

- **阿联酋**：约 250（EGA 官网 Jebel Ali `~1m` + Al Taweelah `~1.5m` 铭牌约数相加）。绿段 100（Jebel Ali，官方确认全期生产未中断）＋蓝段 150（Al Taweelah，3-28 全厂紧急停产，截至 12-01 电解槽重启 75%）。USGS 年末产能对照为 279（口径差异已在图下说明）。
- **巴林**：162.3（Alba 官方总生产产能 1,623,000 MT/年）。蓝段 30.84（L1–3 官方占比 19%，162.3×19%=30.837 取两位小数）＋绿段 131.46（L4–6 在产线折算，含负荷调整与 L4 爬坡）。USGS 年末产能对照 162。
- **沙特**：78.0（Ma’aden 官网铝业务页 `the smelter produces 780,000 tonnes of primary aluminium annually`）。正常运营，全部入绿段；Q3 原铝产量 250 kmt（同比 +2%），全年产量指引 950—1,020 kmt 维持不变并趋上半区。
- **卡塔尔**：64.8（Hydro 公告 Qatalum 原铝 `nameplate capacity of primary aluminium of 648,000 metric tonnes`；铸造 68.7 万吨/年不计入电解产能）。整厂约 70% 负荷运行（2026-11-25 Hydro 投资者日；3 月曾维持约 60%），蓝段 64.8 表示减产装置名义规模。
- **阿曼**：39.5 设计基数（Sohar 设计 39.5 万吨/年、>395 kA；当前 About Us 写年产能 `more than 400,000 tonnes`，图中柱长取可精确加总的设计 39.5 并在口径框注明 `>40`）。正常运营。
- **科威特**：无原铝冶炼厂，且不在 IAI `Gulf Cooperation Council` 产量列内（IAI 官网 Includes 表只列 Bahrain、Oman、Qatar、Saudi Arabia、United Arab Emirates 五国），故不画产能柱、不强行放 0 柱。

五国柱长简单相加约 594.6 万吨/年（其中含约数与设计基数差异，仅作量级参考，口径框已说明）。

### 2.2 产量与走势

- **IAI GCC 官方区域列**：2024 年 634.6 万吨 → 2025 年 615.9 万吨（同比 −2.9%，2025 年各月同比已在 −6.7% 至 −1.9% 小幅为负）；2026 年 1—11 月 393.2 万吨（上年同期 563.8 万吨，同比 −30.3%、减少 170.6 万吨）。月产从 2026-01 的 49.9 万吨跌至 4 月低点 27.4 万吨，随后 5—11 月连续回升至 11 月 36.8 万吨；11 月同比仍 −27.6%，绝对量仅为 1 月的 73.7%。
- **企业披露（口径互不相同，页面明确禁止跨行相加）**：
  - EGA 集团铸金属（含海外与再生铝厂全部成品）：2026 年 1—9 月 137.6 万吨（9M 2025 为 212.6 万吨，−35%）；Al Taweelah 单厂 2025 铸金属 160 万吨（百万位舍入表述）。
  - Alba 净成品产量：2025 年 1,623,139 MT（162.3139 万吨）；2026 Q2 155,469 MT（15.5469 万吨，−61%）；2026 1—9 月 709,395 MT（70.9395 万吨，−41%），销量 800,792 MT（−33%）。
  - Ma’aden 原铝产量：Q1 248、Q2 242、Q3 250 kmt（本库按官方三季加总 9M = 740 kmt = 74.0 万吨，公式已在口径栏写明）。
  - Qatalum（Hydro Q3 季报 p.12 表，50% 权益原值未翻倍）：2025 年 324 kmt（32.4 万吨）、2026 1—9 月 163 kmt（16.3 万吨，上年同期 242 kmt），Q3 单季 44 kmt（同比 −46%）；100% 合资厂物理量需 ×2，页面单独注明不混加。
  - Sohar：官网大事记 2024 年成品首次突破 40 万吨（40 为突破下限，不进任何加总）。

### 2.3 恢复进度与规划分级

- **官方恢复比例（%）图（替代欧洲专属的 Eurostat 电价格）**：75%（Al Taweelah 电解槽台数重启比例，987/1,262 台）、约 70%（Qatalum 装置产能运行比例）、59%（Alba 9M 产量同比 −41% 的保留比例 100%−41%）。三者定义不同，图例与口径框明确不可横向比大小或求均值。海湾无 Eurostat 同档电价库，补充 Alba 官方披露的 2026 年适用天然气价 `US$4.5/MMBTU` 作能源成本背景。
- **规划/复产图**：蓝段为进行中复产涉及名义规模（Al Taweelah 150、Qatalum 64.8），黄段为条件性恢复折算规模或技改上限（Alba L1–3 30.84 按 19% 折算；EGA E40 潜在最多 +6.7 万吨/年，官方原文 `if successful ... up to 67 ktpa`，当前仅 13 台槽试点）。
- **并购 ≠ 新增产能**：Alba 收购法国 Aluminium Dunkerque（2026-12-22 获欧盟监管批准）是法国既有产能的股东变更，不增加海湾一吨产能，不画入 GCC 产能/规划图。

### 2.4 规划建设或减少产能影响表（数字列纯数值）

| 影响分组 | 行数（带数字） | 小计（万吨/年） | 说明 |
|---|---:|---:|---|
| 3月减产冲击时点规模 | 3 | −206.76 | −30.84（Alba L1–3，162.3×19%）−150（Al Taweelah 整厂铭牌）−25.92（Qatalum 64.8×40%，约 60% 负荷折算）。是 3 月冲击时点规模，不是 12 月末存量，不与后续复产相抵 |
| 条件性新增产能规划 | 1 | 6.7 | EGA E40 推广上限（官方 `up to 67 ktpa`），未投产 |
| 复产进行中（未给剩余吨数） | 3 | — | 官方只给槽数或约数比例，不硬折吨数，显示 `—` 不参与加总 |
| 规划替换项目（非净新增） | 1 | — | Alba NRL 替换线可研阶段，替换非净增且未给吨数，显示 `—` |

## 3. 落库与校验结果

- 数据库文件：`数据库/al.db`（由 `scripts/build_db.py` 重建，网页与库同源读 `regions.js`）。
- **分地区子页落库（节点 `os.supply.region`）合计 105 条数据点**：
  - 欧洲子页 56 条：55 条 `primary`（`builtCap` 10、`operatingCap` 2、`output` 8、`planCap` 3、`powerPrice` 8、`qualitative` 14、`capImpact` 10）＋ 1 条欧委会文件转引协会比例的 `secondary` 留痕（`usable=0`）；初版混入的 GCC 脏行已全部清掉。
  - GCC 子页 49 条（全部 `tier=primary`、`usable=1`）：`builtCap` 5（合计 594.6）、`output` 15（13 条 `curOut` + 2 条 USGS 对照，USGS 值含年末产能说明）、`planCap` 3（150、64.8、6.7）、`qualitative` 15（1 条 Alba 规划说明、2 条 `planOut` 计划产量/指引、12 条事件）、`capImpact` 8（4 条有数值、4 条 NULL 存 `—`）、`recoveryProgress` 3（新指标，存 75%、70%、59%）。
- 所有 4j 段数据点 `caliber` 均带 `[reg:europe]` / `[reg:gcc]` 前缀，可直接 SQL 分地区汇总；例如：
  `SELECT period_type, COUNT(value), SUM(value) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND caliber LIKE '[reg:gcc]%' GROUP BY period_type;`
- 链接追溯：GCC 页面与数据中共 25 个唯一引用 URL（外加登记表中 1 条 Alba Q1 气价来源共 26 条登记来源），全部在 `source` 表中存在 `tier='primary'` 且 `url IS NOT NULL` 的记录；`region_source_id` 的 `note` 写明「本地不保留大体积原件，关键数值摘录见对应区域 `source_register.json`」。
- 全库纪律校验：`secondary` 且 `usable=1` 的数据点 = **0**；触发器拦截测试通过；`scripts/verify_web.js` 对 cn、os 与 7 个地区子页共 9 页输出 `TOTAL -> ALL PAGES PASSED`；无头 Edge 截图核对了欧洲与 GCC 全页及局部放大图（无 0 长度柱、无负同比出界、无标签遮挡，欧洲电价与月度图保持正常）。所有临时截图已删除。
- 本地未保存新下载的大 PDF/DOCX/HTML（全部内存读完后丢弃），只新增两个轻量核对文件：
  - `数据库/data/raw/gcc/source_register.json`（26 条一手来源元数据、关键数值与口径风险）
  - `数据库/data/raw/gcc/verified_web_excerpts.md`（逐条原文摘录与链接）

## 4. 一手信源清单（全部 tier=primary）

| # | 机构 | 发布日期 | 原文标题 | 链接 | 关键数值/核对点 |
|---:|---|---|---|---|---|
| 1 | 国际铝业协会（IAI） | 持续更新页 | Primary aluminium production（统计口径 Includes 表与全量 CSV 导出） | https://international-aluminium.org/statistics/primary-aluminium-production/ | Includes 表：Gulf Cooperation Council = Bahrain (1/2010-Present), Oman (1/2010-Present), Qatar (1/2010-Present), Saudi Arabia, United Arab Emirates (1/2010-Present)，科威特不在列；定义原铝为电解槽出铝液态金属、不含合金添加剂与回收铝。CSV GCC 列 2024 合计 6,346 kt、2025 合计 6,159 kt、2025 1—11 月 5,638 kt、2026 1—11 月 3,932 kt；2026-11 为 368 kt、2026-04 低点 274 kt、2026-01 为 499 kt。 |
| 2 | USGS National Minerals Information Center | 2026-02-06 | Mineral Commodity Summaries 2026: Aluminum (mcs2026-aluminum.pdf) | https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf | p.2 World Smelter Production and Capacity：Bahrain 2024/2025e 产量 1,620/1,600 kt、2024/2025e 年末产能 1,620/1,620 kt；United Arab Emirates 产量 2,690/2,700 kt、年末产能 2,790/2,790 kt。Oman、Qatar、Saudi Arabia、Kuwait 均未单独列行，包含在 Other countries（产量 6,680/7,000 kt，年末产能 10,500/11,000 kt）中。表注 eEstimated。 |
| 3 | Emirates Global Aluminium (EGA) | 持续更新页 | Operations: Jebel Ali（官网运营页） | https://www.ega.ae/en/about-us/operations/jebel-ali | 官网指标卡：~1m tonnes per year nameplate capacity；1,577 reduction cells；2,974 MW power generation capacity。 |
| 4 | EGA | 持续更新页 | Operations: Al Taweelah（官网运营页） | https://www.ega.ae/en/about-us/operations/al-taweelah | 官网指标卡：~1.5m tonnes per year nameplate capacity；1,262 reduction cells；3 条 potline。 |
| 5 | EGA | 2026-03-28 | EGA Al Taweelah site at KEZAD sustains significant damage | https://media.ega.ae/ega-al-taweelah-site-at-kezad-sustains-significant-damage | Al Taweelah site sustained significant damage during the Iranian missile and drone attacks at Khalifa Economic Zone Abu Dhabi；员工有人受伤但无生命危险；EGA’s Al Taweelah smelter produced 1.6 million tonnes of cast metal in 2025。 |
| 6 | EGA | 2026-08-12 | EGA delivers resilient H1 2026 performance... | https://media.ega.ae/ega-delivers-resilient-h1-2026-performance-maintaining-operational-and-supply-chain-continuity-amid-regional-disruption/ | H1 2026 Cast metal production 1,006 kt（H1 2025 1,420 kt，−29%），官方脚注 *** Cast metal production is all finished products from EGA’s primary and recycling plants worldwide；Jebel Ali maintained uninterrupted production throughout the period；227 reduction cells, 18 per cent of the total restarted as of Monday；首台重启槽 5-26 启动，共 1,262 台槽；热金属产量预计 Q1 2027 达事故前水平。 |
| 7 | EGA | 2026-11-12 | EGA lifts margin to 30 per cent with Al Taweelah restoration on track and global growth gathering pace | https://media.ega.ae/ega-lifts-margin-to-30-per-cent-with-al-taweelah-restoration-on-track-and-global-growth-gathering-pace/ | To date 766, or 61 per cent, of the reduction cells have been restarted（共 1,262 台），预计 Q1 2027 完成全部重启；9M 2026 集团 cast metal production 1,376 kt（9M 2025 为 2,126 kt，−35%）；Jebel Ali and EGA’s international recycling plants remained uninterrupted；E40 pilot on 13 reduction cells：if successful rollout across 808 DX cells enabling 52 additional cells and up to 67 thousand tonnes per year (+6.7 万吨/年) of hot metal production，约为 EGA primary production capacity 的 2.5%。 |
| 8 | EGA | 2026-12-01 | EGA’s Al Taweelah smelter restoration reaches 75 per cent with potline 1 first to be fully restarted | https://media.ega.ae/egas-al-taweelah-smelter-restoration-reaches-75-per-cent-with--potline-1-first-to-be-fully-restarted/ | restoration has reached 75 per cent completion；Some 987 reduction cells have now been restarted, including all 404 reduction cells in potline 1（共 1,262 台）；EGA expects to complete the restart of all the Al Taweelah reduction cells during Q1 2027；All EGA’s facilities at Al Taweelah entered emergency shutdown on 28 March；首台修复槽于 5 月 26 日重启；Hot metal production is increasing in line with the reduction cell restart progress。 |
| 9 | Aluminium Bahrain (Alba) | 持续更新页 | Alba 官网首页（Alba Highlights） | https://www.albasmelter.com/en/ | plus-1.623 million mtpa (2025)；record-breaking production of 1,623,139 metric tonnes (MT) in 2025，较 2024 年 1,622,261 MT 增加 878 MT。 |
| 10 | Alba | 2026-03-15 | Alba Initiates a Controlled and Safe Shutdown of Reduction Lines 1, 2 and 3 | https://www.albasmelter.com/en/article/alba-initiates-a-controlled-and-safe-shutdown-of-reduction-lines-1-2-and-3 | Reduction Lines 1, 2 and 3, which together represent 19% of Alba’s total production capacity of 1,623,000 metric tonnes per annum；原因：preserve business continuity amid supply and transit disruptions affecting the Strait of Hormuz；优先保 L4, L5 and L6；待 overall conditions improve 后决策安全重启。 |
| 11 | Alba | 2026-03-29 | Alba facility was subject to an Iranian attack on Saturday 28 March 2026 | https://www.albasmelter.com/en/article/alba-facility-was-subject-to-an-iranian-attack-on-saturday-28-march-2026 | Alba confirms that its facility was subject to an Iranian attack on Saturday 28 March 2026；2 of Alba’s employees sustained minor injuries；Alba is assessing the extent of the damage to its facilities。 |
| 12 | Alba | 2026-05-12 | Alba Reports its Financial Results for the First Quarter of 2026 | https://www.albasmelter.com/en/article/alba-reports-its-financial-results-for-the-first-quarter-of-2026 | Q1 Net Finished Production totalled 339,734 MT (−14% YoY)；Sales volume 312,563 MT (−17% YoY)；Natural gas price is US$ 4.5/MMBTU, effective from 1 January 2026 until 31 December 2026。 |
| 13 | Alba | 2026-08-04 | Alba Discloses its Financial Results for the Second Quarter and H1 of 2026 | https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-second-quarter-and-h1-of-2026 | Q2 Net Finished Production stood at 155,469 MT (-61% YoY) primarily due to the controlled shutdown of L1-2-3；Sales volume 280,799 MT (-32% YoY)；Update on Q2 Operational Status：proactively adjusted production levels... address raw material availability constraints；LME 均价 Q2 US$3,576/t (+46% YoY)。 |
| 14 | Alba | 2026-11-10 | Alba Reports its Financial Results for the Third Quarter of 2026（官网 PDF 新闻稿） | https://www.albasmelter.com/uploads/Disclosure_of_MI_Alba_Reports_its_Financial_Results_for_the_Third_Quarter_of_2026_10.11.2026_1.pdf | 9 Months of 2026 Operational Metrics：Net Finished Production stood at 709,395 MT, down 41% YoY；Sales Volume stood at 800,792 MT, down 33% YoY。Update on Q3 Operational Status：Q3 2026 reflected improving operational stability as Alba progressively restored production capacity following controlled adjustments to address raw-material constraints. Disciplined alumina and supply-chain management protected smelter stability and asset integrity, while Line 4 progressed towards full ramp-up。Alba 2026 Priorities 含 Prioritise the full ramp-up of Reduction Line 4。 |
| 15 | Alba | 2026-11-10 | Alba Q3 & 9 Months 2026 IR Presentation | https://www.albasmelter.com/uploads/Q3___9_Months_2026_IR_Presentation.pdf | p.4：Production recovery progressed during Q3 with L4 approaching full ramp-up；progressive restoration of production capacity；p.14：Net Finished Production 709,395 MT (-41% YoY)，Natural Gas Price US$4.5/MMBTU (2026 全年)。 |
| 16 | Alba | 2026-02-17 | Alba Discloses its Financial Results for the Fourth Quarter and 12 Months of 2025 | https://www.albasmelter.com/en/article/alba-discloses-its-financial-results-for-the-fourth-quarter-and-12-months-of-2025 | 2025 Net Finished Production 1,623,139 MT (+0.05% YoY)，Sales volume 1,613,360 MT；Alba 2026 Priorities 含 Alba is progressing Class 3 Feasibility Study and Bankable Feasibility Study for the New Replacement Line (NRL)。 |
| 17 | Alba | 持续更新页 | Regulatory Filings（Alba 官方监管披露目录） | https://www.albasmelter.com/en/category/regulatory-filings | 目录含 2026-12-22 Alba announces EU Regulatory Clearance for Aluminium Dunkerque Acquisition，以及 2026-03-15、2026-11-10 等公告官方 PDF 链接。 |
| 18 | Ma’aden（沙特矿业公司） | 持续更新页 | Aluminium Business（官网业务页） | https://www.maaden.com/en/business/aluminium | Maaden Aluminum Company (MAC)：the smelter produces 780,000 tonnes of primary aluminium annually（78 万吨/年原铝）；overview 另写 produce over 1 million tons per annum of premium-grade aluminum；MRC 轧制 46 万吨/年、MBAC 氧化铝 180 万吨/年。 |
| 19 | Ma’aden | 2026-08-09 | Ma’aden Releases Second Quarter 2026 Results (q2-2026_press-release_eng-v2-(usd).pdf) | https://axvpvthrjz64.compat.objectstorage.me-jeddah-1.oraclecloud.com/maaden-public-website/news/maaden-releases-second-quarter-2026-results/q2-2026_press-release_eng-v2-%28usd%29.pdf | ALUMINUM 表：Production volume Aluminum Q2-FY26 242 kmt（Q2-FY25 247 kmt，−2%；Q1-FY26 248 kmt，−2%）；Alumina 433 kmt；公司维持原铝全年产量指引 950–1,020 kmt，并指上半年趋区间上半部。 |
| 20 | Ma’aden | 2026-11-09 | MAADEN RELEASES THIRD QUARTER 2026 RESULTS（官网新闻稿） | https://www.maaden.com/news-insights/latest-news/maaden-releases-third-quarter-2026-results | Full Report DOCX 内 ALUMINUM 表：Aluminum Production volume Q3-FY26 250 kmt（Q3-FY25 246 kmt，+2%；Q2-FY26 242 kmt，环比 +3%）；Alumina 482 kmt（同比 −1%）。Outlook：There is no change to production guidance for the Aluminum business，full-year production trending towards the upper half of aluminum production of 950–1,020 kmt and alumina production of 1,800–1,900 kmt。附注 Numbers presented may not add up precisely to the totals provided due to rounding。 |
| 21 | Sohar Aluminium | 持续更新页 | About Us（官网当前页面） | https://www.sohar-aluminium.com/About-us | The smelter has an annual production capacity of more than 400,000 tonnes of high-quality Aluminium；股东 OQ SAOC、TAQA、Rio Tinto；Achievements 表：2024 年 Crossing 400,000 Tonnes for the finished products。 |
| 22 | Sohar Aluminium | 持续更新页 | Facilities（官网设施页） | https://www.sohar-aluminium.com/Facilities | operating current of above 395kA；produces more than 395,000 metric tonnes of high-purity aluminium per annum；单条 1.2 km potline，设计铸造能力 27mt/h 锭与 25mt/h 铝锭块。 |
| 23 | Norsk Hydro | 2026-03-03 | Potential impact on Qatalum aluminium production | https://www.hydro.com/en/global/media/news/2026/potential-impact-on-qatalum-aluminium-production | On March 2... QatarEnergy stopped production of LNG and associated products；On March 3... stopping the production of some downstream products... aluminium and other products；Qatalum 为 Hydro 与 QAMCO 各 50% 合资，nameplate capacity of primary aluminium of 648,000 metric tonnes and casthouse capacity of 687,000 metric tonnes，自备燃气电厂。 |
| 24 | Norsk Hydro | 2026-03-12 | Qatalum maintaining scaled-down aluminium production | https://www.hydro.com/en/global/media/news/2026/qatalum-maintaining-scaled-down-aluminium-production/ | QatarEnergy has now confirmed that gas supply will continue until further notice at a level enabling Qatalum to maintain aluminium production at around 60 percent capacity；The curtailment has been carried out in a safe and controlled manner；It is not known when the restart will commence；原铝 nameplate capacity 648,000 metric tonnes。 |
| 25 | Norsk Hydro | 持续更新页 | Third quarter report 2026（Hydro Q3 季报 PDF，报告期截至 2026-09-30） | https://www.hydro.com/globalassets/06-investors/reports-and-presentations/quarterly-reports/2026/q3u7ns/third-quarter-report-2026.pdf | p.12 Qatalum financial and operational information (50 percent)：Primary aluminium production (kmt) Q3 2026 为 44（Q3 2025 为 82，−46%）、Q2 2026 为 45、First 9 months 2026 为 163（2025 同期 242）、Year 2025 为 324。脚注 1 明确含 Hydro 的 proportionate share（50% 权益份额）。p.28 Note 4 描述一季度末状况：operates at around 60 percent of its capacity。 |
| 26 | Norsk Hydro | 2026-11-25 | Hydro Investor Day 2026（投资者日官方新闻稿） | https://www.hydro.com/en/global/media/news/2026/hydro-investor-day-2026/ | The Slovalco restart and the Qatalum ramp up to around 70 percent of capacity, are supporting higher aluminium production throughout the global portfolio。 |

> 自核提示：Ma’aden 在沙特交易所 `saudiexchange.sa` 的 PDF 本机直连返回 Access Denied，请直接点 `maaden.com` 官网新闻页（页面内 `Full Report` 链接指向官方 OCI 桶的 DOCX/PDF，已实测可正常下载）。Alba 的 Q3 官方 PDF 偶发 CDN 慢连接，若打开慢可多刷新一次或看 `source_register.json` 中的逐字摘录。
