# 非洲（africa）一手信源核验摘录与台账（2026-12-28 复核修订版）

- 复核方式：在 Hy 初稿基础上独立重核一手原文，修订脚本为 `scripts/build_africa_review.py`（Hy 原脚本保留未动）。
- 存储纪律：本地不保存大体积 PDF/HTML 原件，只保留官方链接、元数据、页码/表名定位与关键原文句；本表 19 个 URL 与 `regions.js` 中 `africa` 实际引用 URL **严格一一相等**，全部 `tier=primary`，无二手数值落库。
- 追溯方式：点击页面图下核对表「打开原文」、影响表「原文链接」、事件卡「原文链接」或底部来源墙标签即可在线打开官方原文；数据库 `source.url` 与之一致。

## 一、逐条来源元数据与核对要点

### 1. Primary Aluminium Production（官方统计页 Includes 表与 CSV 导出）
- 机构：国际铝业协会（IAI）
- 发布日期：持续更新（本地 CSV 至 2026-11；Includes 页 2026-12-28 核读）
- 原文链接：https://international-aluminium.org/statistics/primary-aluminium-production/
- 获取方式：IAI 官网 Includes 表在线核读 + 本地官方 CSV 重算 Africa 列
- 核对到的关键内容：
  - Includes 原文：Africa = Cameroon, Egypt (12/1975-Present), Ghana, Mozambique (7/2000-Present), Nigeria (10/1997-Present), South Africa（六国均无 ** 未报告标记）
  - CSV Africa 列重算：2024 全年 1,576 kt、2025 全年 1,615 kt、2025 1—11 月 1,478 kt、2026 1—11 月 1,078 kt（同比 −27.06%）；2026-11 86 kt vs 2025-11 133 kt（同比 −35.3%）
  - 2026 各月（kt）：1 月 132、2 月 116、3 月 112、4 月 90、5 月 93、6 月 92、7 月 93、8 月 91、9 月 86、10 月 87、11 月 86
- 口径风险：只公布区域合计不单列各国；公司数据自愿报告（定义见官网），月度可修订。

### 2. Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-02-06
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.2 全球表
- 核对到的关键内容：
  - 全球冶炼产量与年末产能表单列国家中无任何非洲国家；Other countries 2024 产量 6,680 kt / 2025e 7,000 kt、年末产能 2024 10,500 kt / 2025e 11,000 kt
- 口径风险：Other countries 是全球余项而非非洲区域合计；2025e 为 USGS 估计值。

### 3. 2024 Minerals Yearbook — South Africa（南非 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-south-africa.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读产量表与 p.24 设施表
- 核对到的关键内容：
  - 封面 August 2026；产量表 p.21 Aluminum, primary, metal 2020–2024 = 717,000 / 714,000 / 718,000 / 716,000 / 723,000 t（2024 报告值，表注数据收录至 2026-04-27）
  - 正文 Aluminum 段：Hillside smelter production 723,000 t in 2024 compared with 716,000 t in 2023
  - 设施表 p.24：Aluminum, metal — South32 Ltd. — Hillside smelter（Richards Bay）Capacity 726,000 t；未列 Bayside 冶炼行
- 口径风险：年鉴设施表 Hillside 为 72.6 万吨，公司官网当前 solid metal 产能为 72.0 万吨（差 0.6 万吨口径差异）；产量 72.3 万吨为 2024 精确报告值。

### 4. 2024 Minerals Yearbook — Mozambique（莫桑比克 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-mozambique.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.6 产量表与 p.7 设施表
- 核对到的关键内容：
  - 产量表 p.6：Aluminum, primary, metal 2020–2024 = 571,000 / 564,800 / 570,200 / 516,500 / 511,800 t（2024 报告值，表注数据收录至 2026-03-04）
  - 设施表 p.7：Metal — South32-Industrial Development-Mozambican Government Joint Venture — Mozal smelter（Beluluane, Maputo Province）Capacity 580,000 t（不带 e）
- 口径风险：年鉴数据描述 2024 年生产状态（当时 Mozal 仍在产），不能代表 2026-03-15 之后仍在产；产量为 100% 口径。

### 5. 2024 Minerals Yearbook — Egypt（埃及 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-egypt.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.7 产量表与 p.8 设施表
- 核对到的关键内容：
  - 产量表 p.7：Aluminum, primary, metal 2020–2024 = 260,000e / 260,000e / 280,000e / 320,000e / 300,000e t（2024 为 e 估计值；表注数据至 2026-01-22）；另有 Aluminum, secondary 100,000e t（再生铝）
  - 设施表 p.8：Primary, metal — Egyptalum（HCMI 92.04%、Private 7.96%）— Smelter at Nag Hammadi — 320,000 t（非 e）；另有单独一行 Secondary, metal 30,000 t
- 口径风险：注意把 Primary 32.0 万吨与 Secondary 3.0 万吨分开，避免把再生铝产能混入原铝。

### 6. 2024 Minerals Yearbook — Ghana（加纳 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-ghana.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.5 产量表与 p.6 设施表
- 核对到的关键内容：
  - 产量表 p.5：Aluminum, primary, metal 2020–2024 = 30,000e / 30,000e / 14,000e / 42,000e / 14,000e t（均为 e 估计值，2024 为 1.4 万吨；表注数据至 2026-01-15）
  - 设施表 p.6：Metal — Volta Aluminum Co., Ltd. (VALCO)（Government of Ghana, 100%）— Aluminum smelter at Tema — 200,000e t（e 估计值）
- 口径风险：产量与设施产能均带 e（估计值），1.4÷20.0 的比值为基于估计数的本库计算；2026 年活跃槽情况以 GIADEC 更新公告为准。

### 7. 2024 Minerals Yearbook — Cameroon（喀麦隆 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-cameroon.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.5 产量表与 p.6 设施表
- 核对到的关键内容：
  - 产量表 p.5：Aluminum, primary, metal 2020–2024 = 47,500 / 36,500 / 45,700 / 47,200 / 28,600 t（2024 为报告值非 e，28,600 t＝2.86 万吨；表注数据至 2025-08-25）
  - 设施表 p.6：Aluminum, metal — ALUCAM-Socatral Joint Venture（ALUCAM NA%、Socatral NA%）— Smelter at Edea（Littoral Region）— 100,000 t（非 e）
- 口径风险：设施表商品栏写的是 Aluminum, metal 而非 Primary, metal（本页按 Alucam 原铝厂口径引用并在口径框如实注明标签原文），且未给 2026 在产槽数。

### 8. 2024 Minerals Yearbook — Nigeria（尼日利亚 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-nigeria.pdf
- 获取方式：USGS 官方 PDF 下载后全文检索 aluminum / aluminium / ALSCON（0 命中）
- 核对到的关键内容：
  - 封面 August 2026；p.6 表注数据收录截至 March 19, 2026
  - PRODUCTION TABLE 与 FACILITIES TABLE 均无原铝产量或电解铝产能行，全文无 aluminum/aluminium/ALSCON 字样
- 口径风险：用于证明「尼日利亚缺乏 USGS 年鉴一手铝产能锚点」这一负面事实，不从该文件提取任何铝数值。

### 9. Southern Africa 官方业务页（含 Hillside 与 Mozal 资产介绍）
- 机构：South32 Limited
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.south32.net/what-we-do/our-locations/southern-africa
- 获取方式：South32 官网在线核读（HTTP 200）
- 核对到的关键内容：
  - Hillside Aluminium：100 per cent owned and operated by South32 with solid metal production capacity of 720kt per year（位于 Richards Bay，南半球最大铝厂）
  - Mozal Aluminium：South32 holds a 63.7 per cent share；placed on care and maintenance in March 2026 due to the inability to secure sufficient and competitively priced electricity. This means the smelter has been shut down and not currently producing aluminium
- 口径风险：Hillside 为 72.0 万吨固体金属产能；Mozal 明确当前不产铝，排除权益 63.7% 与全厂 100% 混淆。

### 10. Mozal Aluminium Placed on Care and Maintenance（官方公告 PDF）
- 机构：South32 Limited（ASX / LSE / JSE 市场公告）
- 发布日期：2026-03-16
- 原文链接：https://www.south32.net/docs/default-source/exchange-releases/mozal-aluminium-placed-on-care-and-maintenance-0x8ed442965ecaad1c.pdf?sfvrsn=2528f830_0
- 获取方式：South32 官网公告 PDF 下载用 layout 模式核读全文
- 核对到的关键内容：
  - 确认 Mozal 于 15 March 2026 placed on care and maintenance
  - CEO 引述：unable to secure sufficient and affordable power supply for Mozal beyond March 2026
  - 费用原文：one-off costs to place Mozal into care and maintenance ... approximately US$60M (100% basis). Ongoing annual care and maintenance costs are approximately US$5M (100% basis)
  - 股权原文：South32 holds 63.7% of Mozal, IDC holds 32.4%, Government of the Republic of Mozambique holds 3.9%（合计 100%）
- 口径风险：公告本身未写 58 万吨产能吨数（吨数引自同页来源墙的 USGS 年鉴与 South32 AGM 备忘录）；US$60M/US$5M 是预估口径，区别于季报 US$33M+US$89M 会计确认。

### 11. South32 Quarterly Report — June 2026（2026 年 6 月季度报告 PDF）
- 机构：South32 Limited
- 发布日期：2026-07-20
- 原文链接：https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3
- 获取方式：South32 官网 PDF 下载用 layout 模式核读 p.1、p.4、p.8–11（curl 加 UA 下载成功）
- 核对到的关键内容：
  - p.1 表：Hillside Aluminium (kt) 脚注7 — FY26 717 vs FY26e 指引 720（表内 % 为 100%，四舍五入）；Mozal Aluminium (kt) 脚注7 — FY26 248 vs FY26e 240，达成 103%；脚注 (b) 说明 Mozal 指引反映截至 2026 年 3 月转保养期间
  - p.8：Hillside saleable production was largely unchanged at 717kt in FY26, as the smelter continued to test its maximum technical capacity, despite the impact of load-shedding. FY27 production guidance remains unchanged at 720kt
  - p.11：Hillside (100% share) FY26 717 / FY25 718；Mozal (63.7% share) FY26 248 / FY25 355；脚注 7：Production guidance for Hillside ... and Mozal ... does not assume any load-shedding impact
  - p.2：Mozal 转保养相关 FY26 确认成本 US$33M（遣散与合同终止）与非现金存货核销 US$89M；H1 FY26 运营单位成本指引参考 US$2,295/t（p.4）
- 口径风险：Hillside 是 100% 厂级口径，Mozal 248 kt 是 63.7% 股东权益口径；财年为 7 月—次年 6 月，不与 IAI 自然年相加。

### 12. Quarterly Report: September 2026 官方新闻发布页
- 机构：South32 Limited
- 发布日期：2026-10-19
- 原文链接：https://www.south32.net/news-media/latest-news/quarterly-report-september-2026
- 获取方式：South32 官网 HTML 新闻页在线核读（FetchURL 200）
- 核对到的关键内容：
  - 原文：On 15 October, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa
  - 原文引 CEO Matt Daley：completion in the June 2027 half year, subject to relevant regulatory approvals；Hillside Aluminium continued to test nameplate
- 口径风险：June 2027 half year 指 South32 财年半年（2027 年 1—6 月），与 Alcoa 10-Q 的 first half of 2027（日历年上半年）同义。

### 13. South32 Annual Report 2026（2026 年度报告 PDF）
- 机构：South32 Limited
- 发布日期：2026-08-27
- 原文链接：https://www.south32.net/docs/default-source/exchange-releases/2026-annual-report-0x26180fcdeb9a183c.pdf?sfvrsn=a7ba2fc0_0
- 获取方式：South32 官方 PDF 经 WebSearch 全文核读（定位 Hillside Aluminium: 30 years of meaningful relationships 与 Sale of Aluminium Value Chain Assets 章节）
- 核对到的关键内容：
  - Hillside 30 周年章节：On 28 April 2026, it was announced we were advancing discussions with Eskom on a new long-term electricity solution for Hillside Aluminium, targeted to commence in 2031 subject to compliance with all regulatory...（谈判将在 FY27 继续）
  - 铝资产出售章节：On 30 June 2026 / 1 July 2026 宣布与 Alcoa 约束性协议，隐含企业价值最高 US$5.6B，Mozal 被排除在外并维持 care and maintenance
- 口径风险：2031 起新电力方案为谈判目标、须满足监管审批，并非已生效新电价合同；本页取章节定位不写未下载核对的具体 PDF 页码。

### 14. Aluminium value chain sale 官方交易说明页
- 机构：South32 Limited
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.south32.net/what-we-do/aluminium-value-chain-sale
- 获取方式：South32 官网在线核读（HTTP 200）
- 核对到的关键内容：
  - 拟出售给 Alcoa 资产：Worsley Alumina (86%), Hillside Aluminium (100%), MRN bauxite mine (33%), Brazil Alumina refinery (36%), Brazil Aluminium smelter (40%)
  - 原文：Mozal Aluminium is excluded from the Transaction and remains on care and maintenance, with divestment under active consideration
  - 对价构成：US$3.1B upfront cash、~17.0M Alcoa 股份（US$1.0B）、约 US$750M 净债务/租赁承担、最高 US$750M 或有现金对价
- 口径风险：该页正文保留股东批准前的措辞（will seek approval...），股东批准后的最新进展以 2026-10-19 季报新闻页和 Alcoa Q3 10-Q 为准。

### 15. Notice of Annual General Meeting 2026（含 Annexure B 交易说明备忘录，2026-09-10）
- 机构：South32 Limited
- 发布日期：2026-09-10
- 原文链接：https://www.south32.net/docs/default-source/exchange-releases/notice-of-annual-general-meeting-0x54889bc4391ee278.pdf?sfvrsn=60108797_0
- 获取方式：South32 官方 PDF 经 WebSearch 全文提取核读（直接 curl 大文件连接中断，按 Annexure B 具体 Asset Summary 表名定位核对）
- 核对到的关键内容：
  - Annexure B「Hillside Asset Summary」：Ownership 100%、FY26A 产量 717 kt（FY25A 718 / FY24A 720）、Operating unit cost FY26A US$2,298/t（FY25A 2,507）；正文载与 Eskom 供电协议 expiring in 2031，AP3XLE 节能技术截至 FY26 末约 66% pots converted
  - Annexure B「Bayside smelter」段：The Bayside smelter commenced operations in 1971 ... Smelting operations at the Bayside smelter ceased in 2014；Bayside casthouse 2015 年售予 Isizinda（由 Hillside 供液态铝）
  - Annexure B「Mozal Aluminium Asset Summary」段：nameplate capacity of approximately 580kt per annum (100% basis)，historically consumed ~950MW；Ownership South32 63.7%, IDC 32.4%, Government of Mozambique 3.9%；Status On care and maintenance since 15 March 2026；South32 share 产量 FY26A 248 / FY25A 355 / FY24A 314 kt
- 口径风险：大 PDF 本地直连中断未留存完整原件（遵守链接追溯纪律），以上均来自官方 URL 的原文提取；引用时按 Asset Summary 表名核对。

### 16. South32 Finalises Energy Supply Agreement for Hillside Aluminium（Eskom 电力协议公告）
- 机构：South32 Limited
- 发布日期：2021-07-23
- 原文链接：https://www.south32.net/docs/default-source/exchange-releases/south32-finalises-energy-supply-agreement-for-hillside-0x3d6b83949c13d55a.pdf?sfvrsn=c7686bcb_0
- 获取方式：South32 官方 PDF 经 WebSearch 全文核读
- 核对到的关键内容：
  - NERSA 批准 Hillside 与 Eskom 长期供电协议：secures the smelter’s energy supply until 2031
  - 电价为 South African rand based with a rate of escalation linked to the South Africa Producer Price Index（PPI）；Eskom retains the current flexibility to interrupt supply ... minimise load-shedding
- 口径风险：现行电价机制条款（2021 签至 2031），2031 年后的新合同仍在谈判中。

### 17. Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026（Note C AliGroup Acquisition）
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-10-29
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm
- 获取方式：SEC EDGAR 官方 HTML 下载解析 Note C 原文
- 核对到的关键内容：
  - On October 15, 2026, South32 shareholders approved the Transaction；Form S-4 declared effective；2026-09 完成 26 亿美元债券发行；ticking fee 5% per annum on $3,100 cash from 2026-10-15
  - 范围原文：AliGroup includes South32’s 86% interests in the Boddington bauxite mine and the Worsley alumina refinery... 100% interests in the Hillside aluminum smelter and idled Bayside smelter property in South Africa...（不含 Mozal）
  - 交割期原文：Closing is expected in the first half of 2027, subject to the satisfaction or waiver of closing conditions, including receipt of required regulatory approvals
- 口径风险：交易尚未交割（截至 10-Q 披露日），Alcoa 还未成为 Hillside 当前运营股东；对价数字单位为百万美元。

### 18. Egyptalum 官方网站首页（About / Chairman Message）
- 机构：Aluminium Company of Egypt（Egyptalum）
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.egyptalum.com.eg/
- 获取方式：Egyptalum 官网在线核读（HTTP 200）
- 核对到的关键内容：
  - About 段：In April 2010, all production lines were rehabilitated and upgraded to pre-baked cells to reach 320,000 tons annually
  - CEO 致辞段：Now it has become 12 wards with advanced technology and a total of 552 cells producing annually 320 thousand tons of raw and half forged aluminum
- 口径风险：官网英文措辞含 raw and half forged aluminum，与 USGS 设施表 Primary metal 320,000 t 相互印证为原铝产能；CEO 致辞还提及寻求本地/国际投资者合作，未给具体扩产吨数。

### 19. Government Inaugurates Negotiations Team For VALCO Modernisation（GIADEC 官方公告）
- 机构：Ghana Integrated Aluminium Development Corporation（GIADEC，加纳国资铝业公司）
- 发布日期：2026-08-21
- 原文链接：https://giadec.com/government-inaugurates-negotiations-team-for-valco-modernisation/
- 获取方式：GIADEC 官网公告在线核读（HTTP 200）
- 核对到的关键内容：
  - 正文：active cells dropping from 127 in 2025 to about 90 as of August 2026 due to aging equipment and power and supply chain constraints
  - 谈判组由加纳国土资源部、GIADEC、财政部、总检察长办公室与 VALCO CEO 组成；2026-08-21 由部长揭牌启动
  - 背景：The Tema smelter was designed to operate more than 200 pots with a production capacity of 200,000 tonnes per annum；2008 年政府收购 100% 股权；政府承诺不整体私有化，拟让渡部分股权换取战略投资
- 口径风险：活跃槽为槽台数口径（about 90 为约数），不是吨数；找战略伙伴的谈判尚未给出已签署的产能恢复合同。

## 二、本次复核纠正/补充 Hy 初稿的关键事项对照

1. **产能国家柱从 2 国扩到 5 国有柱 + 1 国官方缺口说明（补上 Mozal 停产核心结构）**：Hy 只画了南非 72.0 与埃及 32.0 两根在产柱，页面讲非洲减产却没有 Mozal 柱。现补入莫桑比克 **58.0**（USGS 年鉴设施 580,000 t 与 South32 AGM 备忘录约 580kt 双重确认，全部计入停产维护保养段）、加纳 **20.0**（GIADEC 官方设计 200,000 tpa，活跃槽由 2025 年 127 台降至 2026-08 约 90 台）与喀麦隆 **10.0**（USGS 设施表 100,000 t、2024 原铝产量报告值 2.86 万吨）。加纳与喀麦隆官方未给精确在产吨数，不硬拆假色段，而使用渲染器原生「低负荷运行」统一图例色块；`capSegments` 只列非零的 capRun 与 capIdle，图例与色段完全对应。
2. **尼日利亚不画柱且给出可核原因**：Hy 把尼日利亚写入 IAI 覆盖文字但未解释为何不画柱。经下载全文检索 USGS《2024 Minerals Yearbook: Nigeria》（2026-08 出版，数据截至 2026-03-19），该年鉴生产表、设施表均无铝条目（aluminum/aluminium/ALSCON 全文 0 命中）；而 IAI Includes 原文确含 Nigeria (10/1997–Present)。故将尼日利亚列为 `builtNum: null` 定性表行，清楚说明官方数据缺口，不引媒体 ALSCON 吨数。
3. **未来产量指引移出实际产量指标**：Hy 把 Hillside FY27 产量指引 72.0 万吨放在 `curOut`，落库后混入 `os.supply.region.output` 实际产量指标。现移入 `planOut`（落库 `qualitative` 计划产量/指引说明），并写明 South32 季报「指引不假设限电影响（不假设 load-shedding）」前提。
4. **补入 USGS 2024 矿产年鉴五国官方产量并交叉验证**：在 `curOut` 补南非 **72.3**（报告值）、莫桑比克 **51.18**（报告值）、埃及 **30.0**（300,000e）、加纳 **1.4**（14,000e）、喀麦隆 **2.86**（报告值）五国 2024 原铝产量，各标 `pkey=2024`、`ptype=年度(USGS年鉴)`。五国合计 **157.74 万吨**，与 IAI 2024 全年 **157.6 万吨**仅差 0.14 万吨（0.09%），交叉验证高度一致。明确 `usgsCompare` 保持 `[]` 以免被渲染器与 `build_db.py` 硬编码标成「2025e 产量」，右图槽位写短说明并清空静态 `usgsLegend` 假图例。
5. **IAI 月度断崖与同比按 CSV 精确重算**：确认 2025 全年 161.5 万吨、2026 1—11 月 107.8 万吨（同比 **−27.06%**）、11 月 8.6 万吨（同比 **−35.3%**），并把 2026 年逐月序列（3 月 11.2 → 4 月 9.0 → 9—11 月 8.6—8.7 万吨平台）与 Mozal 3-15 停产时点对应写进 `outCaliber`；明确 Mozal 24.8 万吨是 **63.7% 权益**口径而 Hillside 71.7 万吨是 **100% 厂级**口径，不可相加当国家合计。
6. **Alcoa–South32 交易状态更新至股东批准后**：Hy 写「尚待股东批准」。经 South32 2026-10-19 官方季报新闻页与 Alcoa 2026 Q3 10-Q Note C 核实：**2026-10-15 股东已批准**，S-4 已生效，预计 **2027 年上半年交割**（South32 称 June 2027 half year），仍待监管批准；含 Hillside 100% 与 Bayside 闲置物业（South32 AGM 备忘录确认 Bayside 冶炼 **2014 年已停炼**、铸造厂早已出售），**不含 Mozal**。对价与 5% ticking fee 均按 10-Q 原文写入。
7. **Mozal 费用与股权按一手原文核清**：South32 2026-03-16 公告 PDF 原文确认一次性维护保养成本约 **US$60M**、年维护费约 **US$5M**（100% basis，Hy 的数字属实，予以保留并附准确口径）；同时区分 6 月季报中的 US$33M 重组与 US$89M 存货核销（财报确认明细）。Mozal 官方股权写准为 South32 63.7% / IDC **32.4%** / 政府 3.9%（合计 100%）。Hillside FY26 单位成本 **US$2,298/t** 在 AGM 备忘录核实属实；现行 Eskom 电价 ZAR PPI 联动至 2031 年与 2026-04-28 新方案谈判均有 South32 官方原文支撑。
8. **规划图空态与计划表诚实处理**：非洲暂无官方已核准净新增吨数的原铝扩建项目，故 `planBars` 保持空、`planLegend` 置空并清空 HTML 静态 `planLegend` 色块（消除 Hy 空图下挂三色图例的问题），由 `planCap` 两条 `addNum` 为空的定性行登记 VALCO 恢复性引资谈判与 Mozal 无复产时间表状态；Hillside FY27 指引单独进 `planOut`。
9. **剔除 LSE 声明门链接并补全 pub_date**：删除 `londonstockexchange.com` 声明门链接，全部换成 `south32.net` 官网 PDF/新闻页与 SEC EDGAR 直达链接；Hy 台账 11 条 `pub_date` 为 `None` 的问题全部消除，改为精确出版日或「官网现行（核读日）」，脚本强制断言 `pub_date` 非空。
10. **修复页面真显示的「欧洲」标题 bug**：Hy 在 `texts` 写了 `monthChartTitle / powerChartTitle` 等 HTML 中不存在的假 id 键，导致 `region.js` 按 id 覆盖失败，浏览器实际显示「IAI 欧洲可比原铝月度产量」与「欧洲非居民工业电价对比」！本次 `texts` 只写真实 15 个 id（由脚本断言是 HTML id 子集），并直接清理 `africa.html` 静态标题、`sec2Lead/sec3Lead`、`aria-label` 与多余静态图例。

