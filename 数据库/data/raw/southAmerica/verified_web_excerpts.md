# 南美洲（southAmerica）子页一手信源核验摘录与台账（2026-12-28 复核修订版）

- 复核方式：在 Hy 初稿（`scripts/build_south_america_data.py`，保留未动）基础上独立重核全部原文，修订脚本为 `scripts/build_south_america_review.py`。
- 存储纪律：本地不保存大体积 PDF/HTML 原件，只保留官方链接、元数据、页码与关键原文句；本表 22 个 URL 与 `regions.js` 中 `southAmerica` 实际引用的 URL **严格一一相等**，全部 `tier=primary`。
- 重要提醒：PDF 中的西语/葡语点分千位（如 `450.677` 表示 450,677）与表格多栏数字对齐（CBA p.10 的 73 kt 是销量、94 kt 才是产量）均已按原文/版面坐标核对。

## 一、逐条来源元数据与核对要点

### 1. Primary Aluminium Production 官方统计页（Includes 国别表、定义与全量月度 CSV 导出）
- 机构：国际铝业协会（IAI）
- 发布日期：持续更新（本地导出至 2026-11）
- 原文链接：https://international-aluminium.org/statistics/primary-aluminium-production/
- 获取方式：官网统计页与公开 CSV（数据库本地缓存 IAI_primary_aluminium_all_data.csv）核读
- 核对到的关键内容：
  - South America Includes：Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；现行列无 ** 未报告国
  - 2024 全年 1,521 kt（152.1 万吨）、2025 全年 1,551 kt（155.1 万吨）、2025 1—11 月 1,418 kt（141.8 万吨）、2026 1—11 月 1,422 kt（142.2 万吨，同比 +0.28%）、2026-11 为 129 kt（12.9 万吨，同比 +0.8%）
- 口径风险：单位为 kt（液态原铝，不含合金添加剂与再生铝）；本页按 kt÷10 换算万吨。IAI 月度值会随成员补报回溯修订；墨西哥自 2004-01、苏里南自 2001-08 起退出本列，长历史拼接需注意。

### 2. Mineral Commodity Summaries 2026 — Aluminum（MCS 2026）
- 机构：美国地质调查局（USGS National Minerals Information Center）
- 发布日期：2026-02
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
- 获取方式：官网 PDF 直接下载（curl 200）并用 pypdf 提取 p.2 表格与 Events and Trends
- 核对到的关键内容：
  - World Smelter Production and Capacity 表：Brazil Smelter production 2024 e1,100、2025e 1,200；Yearend capacity 2024 1,280、2025e 1,280（单位 thousand metric tons，即 kt）
  - Other countries 产量 6,680 / 7,000 kt、年末产能 10,500 / 11,000 kt（全球余项，非南美合计）；World total (rounded) 产量 72,800 / 74,000 kt、产能 78,800 / 79,700 kt
  - 正文：In March, the United States imposed a 25% tariff on aluminum... By June, tariffs doubled to 50% ad valorem for most countries
- 口径风险：e = Estimated（USGS 官方估计值，按不超过三位有效数字舍入），2025e 为 2026-02 刊发时点对 2025 全年与年末产能的估计口径，后续版本可回溯修订。南美仅单列巴西，阿根廷与委内瑞拉在 Other countries，不可由 Other countries 反推。

### 3. 2024 Minerals Yearbook — Brazil（Volume III, Area Reports: International）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-brazil.pdf
- 获取方式：官网 PDF 直接下载并用 pypdf layout 模式核读封面、p.9 Production Table、p.11 Facilities Table
- 核对到的关键内容：
  - 封面 U.S. Geological Survey / August 2026；Suggested citation 注明 Minerals yearbook 2024, volume III（DOI 10.5066/P1KEQASH）
  - PRODUCTION TABLE—BRAZIL（Metric tons, gross weight）：Aluminum, primary, metal 2020 685,100；2021 771,700；2022 810,900；2023 1,021,700；2024 1,100,000e
  - FACILITIES TABLE—BRAZIL（Metal 行）：Albras Barcarena smelter 460,000e t；Alcoa-South32 JV Sao Luis (Alumar) smelter 447,000e t；CBA Alumínio City smelter 440,000e t
- 口径风险：封面出版月为 2026-08（表注数据收录至 2026-05-13，PDF 元数据生成时间为 2026-10-27）。设施表产能多带 e（估计值），其中 CBA 44.0 万吨估计高于 CBA 自报的当前运行产能 37.6 万吨；且该表部分氧化铝产能存在明显排版异常（如 CBA 精炼厂列 6,400,000e t），本页只引用电解 Metal 行并与公司披露交叉。

### 4. 2024 Minerals Yearbook — Venezuela（Volume III, Area Reports: International）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf
- 获取方式：官网 PDF 直接下载并用 pypdf layout 模式与字符坐标核读封面、p.4 正文、p.5 产量表、p.6 设施表与 p.8 脚注
- 核对到的关键内容：
  - 封面 August 2026；PRODUCTION TABLE—VENEZUELA（单位 Metric tons, gross weight）：Aluminum, primary, metal, unalloyed 2020 20,000e、2021 20,000e、2022 8,400e、2023 8,000e、2024 8,000e（即 2024 为 0.8 万吨）
  - FACILITIES TABLE—VENEZUELA：Alumina Bauxilum Refinery in Puerto Ordaz 脚注 1 产能 2,000,000 t；Metal 行 Alcasa Capacity 170,000 t（Facility name 带脚注 1）、Venalum Capacity 440,000 t（Facility name 为 do. 承接上行）；表末脚注 1 = Inactive
  - 正文 Aluminum and Bauxite and Alumina 段：In November 2024, Bauxilum alumina refinery became nonoperational following a breakdown on the company's Calciner 102... The incident halted production of metallurgical-grade alumina used by C.V.G. Venalum for aluminum production. By the end of 2024, there was no update on the future of the company
- 口径风险：Venalum 行 Facility name 印作 do.（ditto）且该单元格无单独印刷的上标 1 字符，故本页对「Inactive」严格表述为 Alcasa 带 1 Inactive、Bauxilum 标 Inactive 且官方正文明确其故障中断 Venalum 氧化铝原料；据此结合极低产量估计把 61.0 万吨设施产能归入非正常运行段，opNum 不填精确值。表注数据截至 2026-04-27，2026 年委内瑞拉当年产量无官方更新。

### 5. Alcoa 2025 Form 10-K（财政年度截至 2025-12-31）
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-02-26
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm
- 获取方式：SEC EDGAR 合规 UA 下载 HTML（约 8.9 MB，200）并检索正文与表格
- 核对到的关键内容：
  - 冶炼产能表：Brazil São Luís (Alumar) Nameplate Capacity 447（千 mtpy）、Alcoa Corporation Consolidated Capacity 268（Alcoa 权益份额）；脚注 (2)：The Poços de Caldas facility is a casthouse and does not include a smelter.
  - idle capacity includes ... 25,000 mtpy at the Alumar smelter（承接 Alcoa consolidated 2,645,000 mtpy 冶炼口径，故 25 kt 为 Alcoa 权益口径）；As of December 31, 2025 权益口径约 91% 运行
  - Alumar purchases power under several long-term power purchase agreements that expire in 2038. Long-term power secured is from renewable sources.
- 口径风险：447 kt 为 100% 厂级铭牌，268 kt 与 25 kt 闲置、91% 运行均为 Alcoa 60% 权益口径，不得混算；Alumar 运行状态已有 2026 Q3 10-Q 更新（重启已完成、Curtailed 0），本页主图采用更新后的状态。

### 6. Alcoa 2026 Q3 Form 10-Q（报告期截至 2026-09-30）
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-10-29
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm
- 获取方式：SEC submissions JSON 定位 accession 0001193125-26-437885 后下载 HTML（约 4.8 MB）并用 BeautifulSoup 解析产能表
- 核对到的关键内容：
  - Capacity Restarts 段：During the third quarter of 2026, the Company completed the restart of the Alumar (Brazil) smelter after the continued progress in the second quarter of 2026. The total annual capacity of the site is 268 kmt (Alcoa share).
  - 产能表 São Luís (Alumar) (3) Brazil：September 30, 2026 Capacity 268 / Curtailed —；June 30, 2026 Capacity 268 / Curtailed 20；September 30, 2025 Capacity 268 / Curtailed 25。脚注 (3)：In the third quarter of 2026, the Company completed the restart of its 268 kmt share of capacity at the Alumar smelter... The restart was announced in the third quarter of 2021 and production began in the second quarter of 2022.
  - AliGroup Acquisition（Note C）：收购 South32 在 Worsley 86%、Hillside 100%、MRN 33%、Alumar refinery 36%、Alumar smelter 40% 权益（不含 Mozal）；S-4 已生效、2026 年 9 月完成 26 亿美元发债；On October 15, 2026, South32 shareholders approved the Transaction；对价 $3,100M 现金＋约 17M 股 Alcoa 股票（约定值约 $1,000M）＋最高 $750M 或有对价＋自 2026-10-15 起现金部分 5% 年化 ticking fee；Closing is expected in the first half of 2027, subject to... regulatory approvals
- 口径风险：268 kmt 与 Curtailed 均严格为 Alcoa 60% 权益口径（对应该厂部分）；100% 未限产比例（本页 progressBars 的 100%）为本库按 268 与 0 自算并标 origin=tool，不等于官方公布的全年产量利用率。

### 7. Media Release: Rio Tinto strengthens its global low-carbon aluminium footprint through joint acquisition with Chalco of Votorantim's interest in CBA
- 机构：Rio Tinto（SEC Form 6-K Exhibit 99.16）
- 发布日期：2026-01-30
- 原文链接：https://www.sec.gov/Archives/edgar/data/863064/000086306426000008/ex16d30rtchalcovotorantim2.htm
- 获取方式：WebSearch 读取 SEC 官方 6-K 附件全文
- 核对到的关键内容：
  - Rio Tinto 与 Chalco 签署最终协议，通过 33% Rio Tinto / 67% Chalco 持有的合资公司收购 Votorantim 持有的 CBA 68.596% 控股权
  - 现金对价 R$10.50/股（较 20 日 VWAP R$8.67 溢价约 21.2%），对应 Votorantim 股权价值约 $902.6M（Rio Tinto 份额约 $297.8M）；交割后触发剩余股份强制要约（OPA）
  - CBA 背景：1.6 GW 可再生发电资产组合（21 座水电厂及风电场）、铝业务 100% 可再生电力、Alumínio Complex 含 0.8 Mt 氧化铝精炼产能与约 0.4 Mt 铝冶炼产能
- 口径风险：公告日期为 2026-01-30（CBA 本地 Material Fact 日期为 2026-01-29 圣保罗时间）；文中约 0.4 Mt 为约数描述，精确当前产能采用 CBA 官方演示 376 ktpa。

### 8. Integrated Annual Report 2025
- 机构：Norsk Hydro ASA
- 发布日期：2026-02-13
- 原文链接：https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf
- 获取方式：官网 PDF 用 pypdf 逐页核读（本轮重下超时，沿用本轮早前已核读的 p.302 原文与 europe 台账 p.302 记录交叉确认）
- 核对到的关键内容：
  - Production capacity Hydro Aluminium Metal 附表（PDF p.302）Albras Brazil 行：Electrolysis capacity 466 kmt (100% basis)、Casthouse 460 kmt；Primary aluminium production 448 kmt、Casthouse production 370 kmt
  - Hydro 持 Albras 51% 股份，产量与财务全额合并（fully consolidated）；长期可再生电力为其巴西运营基础
- 口径风险：466 与 448 为 100% 厂级口径，不乘 51%；448 kmt 是 2025 自然年原铝产量而非产能，370 kmt 是铸造产量不属原铝。发布日以官方新闻稿 2026-02-13 为准（网页底部 Updated 2026-06-30 是页面更新日期）。

### 9. 官方新闻稿：Integrated Annual Report 2025: Increasing resilience to reach 2030 ambitions
- 机构：Norsk Hydro ASA
- 发布日期：2026-02-13
- 原文链接：https://www.hydro.com/en/global/media/news/2026/integrated-annual-report-2025-increasing-resilience-to-reach-2030-ambitions/
- 获取方式：WebSearch 检索 hydro.com 官方新闻页并读取 Published 日期
- 核对到的关键内容：
  - 页面明确标注 Published: February 13, 2026；Annual Report 2025 官方发布入口
- 口径风险：仅用于确认年报正式发布日期与入口，Albras 产能与产量数值以年报 PDF p.302 表为准。

### 10. Quarterly Report — June 2026（PDF）
- 机构：South32 Limited
- 发布日期：2026-07-20
- 原文链接：https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3
- 获取方式：WebSearch 读取 south32.net 官方 PDF 全文（curl 直连 PDF 被 403 拦截，浏览器与搜索可读）
- 核对到的关键内容：
  - p.7 BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：Brazil Aluminium saleable production increased by 4% (or 6kt) to 144kt in FY26, exceeding revised guidance by 7%, as the smelter continued to ramp-up all three potlines.
  - p.12 Approved for release to the market ... 20 July 2026；1 July 2026 公告出售铝价值链资产（excluding Mozal Aluminium）隐含 EV 最高 US$5.6B
- 口径风险：144 kt 是 South32 40% 非运营权益产量、South32 财年 FY26（2025-07—2026-06）口径，不能乘 2.5 当作全厂产量；South32 官网 PDF 对裸 curl 返回 403 反爬，但来源为官方公开 PDF。

### 11. Quarterly Report June 2026 官方新闻发布页
- 机构：South32 Limited
- 发布日期：2026-07-20
- 原文链接：https://www.south32.net/news-media/latest-news/quarterly-report-june-2026
- 获取方式：WebSearch 读取 south32.net 官方 HTML 页
- 核对到的关键内容：
  - 发布日期 2026-07-20，提供 June 2026 Quarterly Report PDF 官方下载链接
- 口径风险：新闻页为季报导读，精确数值以同链接 PDF 为准。

### 12. Quarterly Report — September 2026（PDF）
- 机构：South32 Limited
- 发布日期：2026-10-19
- 原文链接：https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0
- 获取方式：WebSearch 读取 south32.net 官方 PDF 全文（p.1–2、p.5、p.7–9）
- 核对到的关键内容：
  - p.5 BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：1Q27 Aluminium production 40 kt（1Q26 37 kt，+8%）；Brazil Aluminium saleable production increased by 8% (or 3kt) to 40kt in the September 2026 quarter, as the smelter ramped-up, with all pots in operation by the end of the quarter. FY27 production guidance remains unchanged at 140kt.
  - Production summary：Brazil Aluminium (non-operated) 4Q26 37 / 1Q27 40 / FY27e 140 kt
  - p.2 Corporate update：On 15 October 2026, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa Corporation (the Transaction) at our Annual General Meeting. The Transaction is expected to complete in the June 2027 half year, subject to satisfaction or waiver of remaining conditions precedent.
- 口径风险：40 kt 与指引 140 kt 均为 40% 权益口径（South32 财年 1Q FY27＝2026 年 7—9 月，FY27＝2026-07 至 2027-06）；June 2027 half year 即 2027 自然年上半年（H2 FY27），与 Alcoa 10-Q 表述一致。

### 13. Quarterly Report September 2026 官方新闻页
- 机构：South32 Limited
- 发布日期：2026-10-19
- 原文链接：https://www.south32.net/news-media/latest-news/quarterly-report-september-2026
- 获取方式：FetchURL 工具直接抓取 200 成功并核对全文
- 核对到的关键内容：
  - On 15 October, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa.
  - The transaction remains on track for completion in the June 2027 half year, subject to relevant regulatory approvals
- 口径风险：新闻页为季报导读，产量吨数以季报 PDF 为准；页面本身可在浏览器直接打开。

### 14. Brazil Aluminium 官方运营资产页
- 机构：South32 Limited
- 发布日期：持续更新（页面更新于 2026-07）
- 原文链接：https://www.south32.net/what-we-do/our-locations/americas/brazil-aluminium
- 获取方式：WebSearch 读取 south32.net 官方资产页
- 核对到的关键内容：
  - South32 holds a 40 per cent share in the non-operated Alumar aluminium smelter... Alcoa holds a 60 per cent share.
  - It has a solid metal production capacity of 447kt per year. South32 share powered by 100 per cent renewable power.
  - Mozal Aluminium 位于莫桑比克 Maputo（South32 持 63.7%），2026 年 3 月进入 care and maintenance
- 口径风险：447 kt/年为全厂金属产能参考口径，股权比例为 40% 非运营权益；Mozal 位于非洲不纳入南美。

### 15. Material Fact（Fato Relevante）：控股股东 Votorantim 签署 SPA 出售 68.596% CBA 股权
- 机构：Companhia Brasileira de Alumínio（CBA）
- 发布日期：2026-01-29
- 原文链接：https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/36274b00-e274-7ec1-3525-f4424febc5f5?origin=2
- 获取方式：WebSearch 读取官方 MZI file manager PDF 全文
- 核对到的关键内容：
  - São Paulo, 29 de janeiro de 2026：Votorantim 签署 SPA 向 Chalco 与 Rio Tinto 出售 446.606.615 股，占总股本与表决权的 68.596%
  - 交割先决条件：CADE、中国/德国/韩国/乌拉圭反垄断机构批准，以及 ANEEL、CCEE 等监管批准；交割后买方有义务进行 OPA 公开要约（拟同步寻求退市要约）
- 口径风险：正式签约日期是 2026-01-29（修正 Hy 把 4T25 演示 PDF 生成日期 2026-03-05 当作签约日期）；本 PDF 只确认签约与条件，后续是否交割以 3T26 报告为准。

### 16. Apresentação Institucional（2026-03 机构演示，4T25 版）
- 机构：Companhia Brasileira de Alumínio（CBA）
- 发布日期：2026-03-19
- 原文链接：https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2
- 获取方式：官网 MZI file manager 下载 PDF（6.4 MB）用 pypdf 逐页检索与全文读取 p.9、p.25、p.26
- 核对到的关键内容：
  - p.9 Negócio Alumínio：Salas Fornos 标 430ktpa (¹)；脚注 (1) 原文 O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos.（当前 376 ktpa → 投资后 430 ktpa，净增 54 ktpa）
  - p.26 Pipeline robusto de projetos：Restart da Sala Forno 1* — Adiciona 50ktpa de capacidade na produção de alumínio líquido；脚注 * Projeto a ser executado após a conclusão do Upgrade da Sala Pasta e da Purificação do Licor
  - p.25 历史项目：Restart de 78 fornos Sala Fornos 3 — Adiciona 30ktpa de capacidade，明确标 Concluído em 2022
- 口径风险：37.6 万吨为 CBA 自报当前 Salas Fornos 产能，43.0 万吨为需投资实现的目标产能；Sala Forno 1 的 +50 ktpa 与 376→430 目标范围重叠（376+50=426 与 430 差 4 kt），不可重复相加；Sala Fornos 3 的 +30 ktpa 已于 2022 年完成，不属于未来规划。

### 17. 3T26 RESULTADOS 官方业绩发布稿（Release de Resultados）
- 机构：Companhia Brasileira de Alumínio（CBA）
- 发布日期：2026-11-04
- 原文链接：https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d
- 获取方式：官网 filemanager-cdn 下载 PDF 用 pypdf 提取 p.2–3 核对
- 核对到的关键内容：
  - p.2 日期 São Paulo, 04 de novembro de 2026；p.3 摘要：...produção de alumínio líquido de 94 mil toneladas e custo médio de produção de R$11.845/t
  - Capital Market 段：截至 30/09/2026 CBAV3 收 R$11.23；按 2026-01-29 Material Fact 向 Chalco 与 Rio Tinto 出售 68.596% 股权（参考价 R$10.50/股），As of the date of this report, the transaction had not yet been completed.（葡萄牙语：Até a data de emissão desse relatório, a operação não havia sido concluída.）
- 口径风险：94 kt 是 3T26 单季液态铝产量（公司口径），不是原铝单列销量；未交割结论截至 2026-11-04 官方报告发布日。

### 18. Apresentação de Resultados 3T26（业绩演示 PDF）
- 机构：Companhia Brasileira de Alumínio（CBA）
- 发布日期：2026-11-04
- 原文链接：https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/97cbb407-2353-460e-973c-2c35092d2dfe
- 获取方式：官网 filemanager-cdn 下载 PDF 用 pypdf layout 版面模式逐列对齐核读 p.10、p.11、p.12
- 核对到的关键内容：
  - p.10：Primários 销量 72/73/73 kt、Transformados 34/31/31 kt、Reciclagem 26/27/28 kt、Total 销量 132/131/132 kt（对应 3T25/2T26/3T26）；右下 Volume de Produção de Alumínio Líquido (kt) 为 93 / 94 / 94 kt
  - p.11：Balanço Energético 下 CUSTO MÉDIO (R$/MWH) 表——CONTRATOS 2024 246、2025 411、3T25 399、2T26 373、3T26 381；GERAÇÃO PRÓPRIA 2024 99、2025 108、3T25 107、2T26 114、3T26 112；标题 Geração própria cresceu 15% vs. 3T25, atendendo 100% das necessidades de energia na produção de alumínio
  - p.12：Custo de Produção do Alumínio Líquido 3T25 12.121（Depreciação 1.442 / Cash Cost 10.679）、2T26 11.891（1.403 / 10.488）、3T26 11.845（1.470 / 10.375）R$/t；底部 US$ Cash cost（按当季平均汇率折算）3T25 US$1.959/t、2T26 US$2.077/t、3T26 US$2.018/t
- 口径风险：US$2,018/t 是不含折旧的 cash cost 换算值（10.375÷5.14≈2,018），含折旧总成本为 R$11,845/t；必须用 layout 模式对齐列，避免把 73 kt 原铝销量误读成液态铝产量。

### 19. Memoria y Estados Financieros Consolidados al 30 de junio de 2026（2025-2026 财年年报）
- 机构：Aluar Aluminio Argentino S.A.I.C.
- 发布日期：2026-09-04（审计报告签署日）
- 原文链接：https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf
- 获取方式：官网 CDN PDF 直接下载（约 2.9 MB）用 pypdf 核读 p.3、p.5、p.8、p.9、p.11、p.56
- 核对到的关键内容：
  - p.5 LA PRODUCCIÓN — PLANTA DE PUERTO MADRYN：La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9% (comparable con el 96,8% del ejercicio anterior). La producción total de aluminio líquido alcanzó las 450.677 toneladas, siendo este volumen superior en 5.350 toneladas respecto del ejercicio anterior.（西语点分千位：450,677 t，上年 445,327 t）
  - p.3 / p.8 风电：Etapa II – Fase IV 于 2026 年 8 月完成建设、安装与调试（finalizó durante el mes de agosto de 2026 la construcción...），56 台×6 MW＝336 MW，投资约 USD 400 millones；Con la finalización de este proyecto, se dispone de una capacidad total de generación eólica de 582 MW.（此前已运行风电 245.8 MW 见 Prospecto）
  - p.5 用电结构：总耗电 6.819.827 MWh，其中 Futaleufú 水电 2.946.785 MWh、自备热电 3.048.718 MWh、自有风电 824.324 MWh；p.11 可再生电力消费占 55,3%（占阿根廷全国风电装机 13%）
  - p.3 特许权：Futaleufú 特许权原 2025-06-15 到期，经 Resolución 231/2025、374/2025（2025-09-15）、503/2025（2025-12-11）延长至 2026-06-15 后，最终经 Resolución 130/2026（2026-06-05）延至最长 2026-12-15 inclusive（或新公开招标完成孰先，可提前 90 天终止）；购电合同随特许权延长继续执行
  - p.3 关税：美国（公司最大出口目的地）对铝进口持续适用 50% 关税（aranceles del 50%）
- 口径风险：财年为 2025-07-01 至 2026-06-30，与 IAI/USGS 自然年不同；582 MW 风电是在 2026 年 8 月（财年后、年报发布前）才全部投产的，不可写成 FY2026 年内扩至 582 MW；液态铝含后续浇铸/直售分配，不与其他厂自然年产量相加。

### 20. Prospecto de Actualización（债券招募说明书更新版，2025）
- 机构：Aluar Aluminio Argentino S.A.I.C.
- 发布日期：2025-11-20
- 原文链接：https://cdn.aluar.com.ar/files/inversores/Prospecto%20de%20Actualizaci%C3%B3n.pdf
- 获取方式：官网 CDN PDF 直接下载用 pypdf 核读 p.10、p.13、p.15、p.23、p.25、p.26
- 核对到的关键内容：
  - p.10 / p.25：capacidad de producción de aluminio primario de 460.000 toneladas anuales en su planta de Puerto Madryn；784 cubas con una capacidad instalada de 460.000 toneladas anuales
  - p.13：La Ampliación de Planta II culminó en 2011 y permitió un incremento de la producción a 460.000 toneladas anuales（投资约 US$1.300 millones）；截至 2024 年完成前三期风场装机 245.8 MW
  - p.23：并行的第四期（56×6 MW＝336 MW）在建，完成后风电总容量 582 MW
- 口径风险：Prospecto 于 2025-11 签发，当时第四期风电仍在建（预估 2026Q4 完工），后来 Memoria 2026 确认实际于 2026-08 提前完工；产能 46.0 万吨不受风电投产时间影响。

### 21. Inversores 官方投资者关系页
- 机构：Aluar Aluminio Argentino S.A.I.C.
- 发布日期：持续更新
- 原文链接：https://www.aluar.com.ar/inversores
- 获取方式：官网公开投资者入口页（指向 Memoria 与 Prospecto PDF）
- 核对到的关键内容：
  - 提供 Aluar 年度财报（EEFF/Memoria）与 Prospecto de Actualización 官方 PDF 下载入口
- 口径风险：入口页不单独承载数值，具体数字以链接指向的 PDF 原文为准。

### 22. CVG 官方网站（改版维护状态留痕）
- 机构：Corporación Venezolana de Guayana（CVG）
- 发布日期：2026-12-28 核读
- 原文链接：https://www.cvg.com.ve/
- 获取方式：在线核读官网首页文本
- 核对到的关键内容：
  - 页面显示 Nueva Versión en Construcción（新版建设中），未提供 Venalum / Alcasa 2025/2026 可核验的产能或产量公告链接
- 口径风险：仅用于说明委内瑞拉官方一手渠道当前的数据缺口，从而解释本页采用 USGS 2024 矿产年鉴作为最新官方锚点；不从该维护页提取任何产能产量数值。

## 二、本次复核纠正/补充 Hy 初稿的关键事项对照

1. **Alumar 状态过时（最重要更新）**：Hy 依据 2025 年末 10-K 与 2026 年 8 月南32季报，把 Alumar 整厂 44.7 万吨画为蓝色「爬坡中」，右下比例写「权益 91% 运行 / 2.5 万吨闲置」。经 Alcoa 2026 Q3 10-Q（2026-10-29）与 South32 September 2026 季报（2026-10-19）核实：Alcoa 已于 **2026Q3 完成其 268 kt 权益重启**，Curtailed 由 25 kt（2025-09）→20 kt（2026-06）→**0（—）**（2026-09-30），South32 确认**季末全部电解槽已投入运行**。故将 Alumar 44.7 改为正常在产，巴西 128.9 万吨全部为在产产能；91% / 25 kt 仅作为 2025 年末历史口径保留在说明中。
2. **Alumar 并购进展补全**：补入 2026-10-15 South32 股东大会批准交易（South32 10-19 官方季报与新闻页核实）、S-4 生效、26 亿美元发债完成、交割预期明确为 **2027 年上半年（June 2027 half year）**（Alcoa Q3 10-Q 与 South32 季报一致）；交易范围仍不含 Mozal（Mozal 属非洲莫桑比克）。South32 季报链接由带点击声明门且 slug 奇怪的 LSE 链接换成 `south32.net` 官方 PDF 与官方 HTML 新闻页双入口。
3. **Aluar 风电时点修正**：Hy 写「FY2026 并网风电扩至 582 MW」。Memoria 2026 p.3/p.8 原文确认第四期 56×6=336 MW 于 **2026 年 8 月**才完成建设、安装与调试并投产（财年已于 2026-06-30 结束），此后风电总装机才达 **582 MW**（此前在运 245.8 MW）。因此 582 MW 已投产属实，但时点须改为 **2026-08（FY2027 初）**。同时补充 Futaleufú 水电特许权经 Resolución 130/2026 延至最长 2026-12-15 的一手风险点。
4. **CBA 产量与成本口径细化**：CBA p.10 用 `layout` 模式对齐后确认 73 kt 是 Primários 原铝**销量**，液态铝**产量**是 **94 kt/季（9.4 万吨，3T26 业绩稿 p.3 文字确认）**，与当前 37.6 万吨年产能年化吻合（已补进 `curOut`）。3T26 的 US$2,018/t 经核实存在，但它是**不含折旧的现金成本（cash cost R$10,375/t）按季均汇率折算值**，含折旧总成本是 **R$11,845/t**；已在口径框标明。电力成本补入官方 p.11 均价：自有发电 **R$112/MWh**、外购合同 **R$381/MWh**（3T26）。
5. **CBA 股权交易日期与状态更正**：Hy 把 4T25 演示 PDF 生成日期 `2026-03-05` 当成出售签约日。正式签约日为 **2026-01-29**（CBA Material Fact 原文），买方为 67% Chalco / 33% Rio Tinto 合资公司、收购 68.596% 股权、R$10.50/股；且截至 CBA **2026-11-04 3T26 报告**交易**仍未完成交割**（纠正部分媒体「2 月已交割」的二手误传）。
6. **CBA 扩建数值与历史完成项目区分**：复核确认 Hy 的 376→430 ktpa（+5.4 万吨）和 p.26 Sala Forno 1 +50 ktpa 均真实存在于官方演示 p.9/p.26，并非编造；但两者范围重叠（376+50=426≠430，差 4 kt），故只在数值列计一次 +5.4，+50 仅作条件说明；另防止误读 p.25 的 +30 ktpa（2022 年已完成 `Concluído em 2022`）。
7. **委内瑞拉由「不画柱」升级为 USGS 官方年鉴产能与产量**：Hy 因 CVG 官网维护而让委内瑞拉缺柱。本次查到 **USGS《Minerals Yearbook 2024 Venezuela》**（封面 2026-08 出版，数据截至 2026-04-27）给出设施产能 Alcasa 170,000 t（带 `1 Inactive`）与 Venalum 440,000 t（合计 **61.0 万吨/年**）以及 2024 全国原铝产量 **8,000e t（0.8 万吨，e 估计）**，正文明确 Bauxilum 唯一活性焙烧炉故障中断 Venalum 氧化铝供应。据此画 61.0 万吨柱并**全部归入非正常运行段**（橙色图例色块，无空图例），opNum 留空，既不空缺也不虚报在产。
8. **Hydro 年报日期与页码更正**：Albras 466/448 kmt 在年报 PDF **p.302**「Production capacity Hydro Aluminium Metal」附表（Hy 写的 p.155/156 是少数股东权益段落）；年报官方发布日为 **2026-02-13**（Hy 写的 2026-06-30 是网页 Updated 日期），已用 Hydro 官方发布新闻稿核实。
9. **USGS 交叉口径补充与去重**：补充 USGS 2024 巴西年鉴设施表 `e` 产能（Albras 46.0e / Alumar 44.7e / CBA 44.0e，合计 134.7）与 CBA 37.6 当前运行口径的差异解释；明确 USGS `Other countries`（7,000 / 11,000 kt）是全球余项而非南美数据；USGS 巴西 120.0 万吨只经 `usgsCompare` 落库一次不重复。
10. **图例与模板残留清理**：`capSegments` 只保留有真实非零色段的 `capRun` 与 `capIdle`（消除 Hy 版 0 值 `capIdle` 对应的无色段图例及多余蓝段图例）；右下 `progressBars` 三条保持 3 条不撞横轴，`texts` 不放 `powerLegend`；修正 `southAmerica.html` 静态模板中的「欧洲电价」「IAI 欧洲可比」等字样与 SVG `aria-label`。
