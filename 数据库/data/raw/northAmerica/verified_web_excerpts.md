# 北美洲（northAmerica）一手信源核验摘录与台账（2026-12-28 复核修订版）

- 复核方式：在 Hy 初稿基础上独立重核一手原文，修订脚本为 `scripts/build_northAmerica_review.py`（Hy 原脚本保留未动）。
- 存储纪律：本地不保存大体积 PDF/HTML 原件，只保留官方链接、元数据、页码/表名定位与关键原文句；本表 21 个 URL 与 `regions.js` 中 `northAmerica` 实际引用 URL **严格一一相等**，全部 `tier=primary`，无二手数值落库。
- 追溯方式：点击页面图下核对表「打开原文」、影响表「原文链接」、事件卡「原文链接」或底部来源墙标签即可在线打开官方原文；数据库 `source.url` 与之一致。

## 一、逐条来源元数据与核对要点

### 1. Primary Aluminium Production（官方统计页 Includes 表与 CSV 导出）
- 机构：国际铝业协会（IAI）
- 发布日期：持续更新（本地 CSV 导出至 2026-11；Includes 页 2026-12-28 核读）
- 原文链接：https://international-aluminium.org/statistics/primary-aluminium-production/
- 获取方式：IAI 官网 Includes 表在线核读 + 本地官方 CSV（IAI_primary_aluminium_all_data.csv）重算
- 核对到的关键内容：
  - Includes 表：North America = Canada, United States of America（不含墨西哥）；定义：电解槽抽出的液态原铝，不含合金添加剂与再生铝
  - CSV North America 列重算：2024 全年 3,983 kt、2025 全年 3,938 kt、2025 1—11 月 3,605 kt、2026 1—11 月 3,582 kt（同比 −0.64%）、2026-11 323 kt（2025-11 322 kt，同比 +0.31%）
- 口径风险：区域月度合计序列，按 IAI 规则不单列报告企业/国家产量；月度值可能随补报修订。

### 2. Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-02-06
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
- 获取方式：USGS 官方 PDF 下载核读 p.1–2
- 核对到的关键内容：
  - p.1：In 2025, three companies operated six primary aluminum smelters in five States；2 座满产、2 座减产，Hawesville, KY 与 New Madrid, MO 两座分别自 2022 与 2024 临时停产；2025 冶炼产能 1.31 million tons per year
  - p.2 World Smelter Production and Capacity：United States 2024 676 / 2025e 660 kt，年末产能 1,310 / 1,310 kt；Canada 2024 3,320 / 2025e 3,300 kt，年末产能 3,310 / 3,310 kt
  - 表注/说明：Capacity data for the United States, China, and other countries were revised based on company and Government reports；Other countries 2025e 7,000 kt 产量 / 10,500 kt 产能为全球余项
- 口径风险：2025e 为 USGS 估计值（e=Estimated），后续版本会修订；产能为年末时点产能，产量为全年估计产量，两者比值非官方开工率调查。

### 3. Mineral Commodity Summaries 2025 — Aluminum（MCS 2025 铝分册）
- 机构：美国地质调查局（USGS）
- 发布日期：2025（MCS 2025 版出版年，具体日见 USGS 页）
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2025/mcs2025-aluminum.pdf
- 获取方式：USGS 官方 PDF 下载用 layout 模式核读 p.1–2
- 核对到的关键内容：
  - p.2 Events, Trends, and Issues 原文：In January 2024, a 263,000-ton-per-year primary aluminum smelter in New Madrid, MO, shut down its full production with no scheduled restart
  - p.1：2024 美国冶炼产能 1.36 million tons per year（后在 MCS 2026 修订为 1.31 百万吨）
  - p.2 表：United States 2024e 冶炼产量估计为 670 kt（后被 MCS 2026 修订为 676 kt）
- 口径风险：MCS 2025 发布年份较早，其 2024 产能 1,360 kt 已被 MCS 2026 修订；本页只引用其关于 New Madrid 263,000 tpy 停产事实的原文。

### 4. 2024 Minerals Yearbook — Canada（加拿大 2024 矿产年鉴，Volume III 国家报告）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-canada.pdf
- 获取方式：USGS 官方 PDF 下载用 layout 模式核读 p.5、p.9、p.11
- 核对到的关键内容：
  - 封面：U.S. Department of the Interior, August 2026；DOI 10.5066/P1KEQASH
  - p.9 Production Table：Aluminum, primary, metal 2020–2024 = 3,118,710 / 3,137,490 / 3,033,966 / 3,276,054 / 3,314,960 t（2024 不带 e，报告值）
  - p.5 正文：Canada’s aluminum smelters produced 3.31 million metric tons (Mt) of aluminum, an increase of 1.2% compared with that in 2023
  - p.11 设施表：Alcoa 三厂及力拓五厂、Alouette 等行，但 Alcoa 三厂容量（235k/235k/207k）与 Alouette（602k、股权 100% 写错）陈旧/不准
- 口径风险：产量表精确报告值可用；设施表部分容量与股权归属陈旧，故本页加拿大产能主图不照抄该设施表，改采 Alcoa 10-K 与 Rio Tinto 20-F 加总。

### 5. Alcoa Corporation Form 10-K for fiscal year ended December 31, 2025
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-02-26
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm
- 获取方式：SEC EDGAR 官方 HTML 下载 BeautifulSoup 解析产能表与脚注
- 核对到的关键内容：
  - 产能表（Nameplate / Alcoa Consolidated，千吨/年）：Portland 358/197、São Luís (Alumar) 447/268、Baie-Comeau 324/324、Bécancour 467/350、Deschambault 287/287、Massena West NY 130/130、Evansville IN (Warrick) 215/215，合计 3,102/2,645
  - 脚注 (1)：Nameplate Capacity is an estimate based on design capacity...；Consolidated Capacity represents its share of the Nameplate Capacity
  - 截至 2025-12-31 Alcoa 闲置冶炼产能 196,000 mtpy：San Ciprián 81k、Warrick 54k、Portland 28k、Alumar 25k、Lista 8k
  - Warrick 的 54,000 mtpy 闲置包含在其 215,000 mtpy 铭牌之内（非 215+54）；Massena West 130 kt 无闲置
- 口径风险：10-K 产能表 Consolidated Capacity 为 Alcoa 权益份额，Nameplate 为全厂 100% 铭牌；加拿大 Bécancour 用全厂 467 kt 避免与力拓重复。

### 6. Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-10-29
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm
- 获取方式：SEC EDGAR 官方 HTML 下载 BeautifulSoup 解析产能表与 Note C
- 核对到的关键内容：
  - 产能表三个时点（2026-09-30 / 2026-06-30 / 2025-09-30）：Massena West 130 / Curtailed —；Warrick 215 / Curtailed 54（三期均 54）；加拿大 Baie-Comeau 324、Bécancour 350、Deschambault 287 的 Curtailed 三期均为「—」（0）
  - 表内总 Capacity 2,645 包含 Curtailed（2026-09-30 总 Curtailed 66 = Portland 12 + Warrick 54）
- 口径风险：Alcoa 权益口径表：Capacity 已是 Alcoa 份额（如 Bécancour 350 对应全厂 467），Curtailed 也嵌在 Capacity 内。

### 7. Rio Tinto 2025 Form 20-F Annual Report（2025 年报）
- 机构：Rio Tinto plc / Limited（SEC EDGAR）
- 发布日期：2026-02-19
- 原文链接：https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm
- 获取方式：SEC EDGAR 官方 HTML 下载解析设施表与产量表（官网 PDF 直接下载有对象流损坏，SEC 法定文本完整可解析）
- 核对到的关键内容：
  - 设施产能表（Capacity based on 100% ownership）：Alma 480,000；Alouette (40%) 630,000；Arvida 126,000；Arvida AP60 60,000；Bécancour (25.1%) 468,000；Grande-Baie 235,000；Kitimat 432,000；Laterrière 255,000 tonnes per year
  - 2025 原铝产量表（Total 100% basis，kt）：Alma 485、Alouette 616、Arvida 130、Arvida AP60 60、Bécancour 470、Grande-Baie 229、Kitimat 406、Laterrière 251
- 口径风险：设施表列的是 100% 厂级产能（括号内如 (40%) 为 Rio Tinto 持股比例，不可把 630,000 再乘 40% 当厂产能，也不可与其他股东重复加总）。

### 8. Rio Tinto Third quarter operations review（2026 年第三季度运营报告）
- 机构：Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）
- 发布日期：2026-10-14
- 原文链接：https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm
- 获取方式：SEC EDGAR 6-K 附件 HTML 下载核读（ex1prodresults.htm）
- 核对到的关键内容：
  - 正文：AP60 and Arvida: AP60 continued to ramp up, while the final Arvida potlines closed in June 2026 as planned
  - 项目表：Low-carbon AP60 aluminium smelter — Capacity: add 96 new AP60 pots, increasing AP60 capacity by 160,000 tonnes of primary aluminium per annum；First hot metal achieved in March 2026；30,000 tonnes of new recycling capacity at Arvida rescheduled to open in H1 2027；Pot commissioning and ramp-up will continue through 2026, with full capacity targeted during 2027
  - Rio Tinto operational data（100% basis，列顺序 Q3 2025 / Q4 2025 / Q1 2026 / Q2 2026 / Q3 2026 / 9MTHS 2025 / 9MTHS 2026，kt）：Arvida smelter 34, 24, 20, 13, 0, 106, 33；Arvida AP60 15, 16, 15, 17, 22, 45, 53
- 口径风险：100% 产量表带四舍五入，部分行季度相加与 9 个月合计差 1 kt（力拓注明 unrounded numbers）；本页只取已列明的季度值。

### 9. Rio Tinto to expand its AP60 low-carbon aluminium smelter in Quebec
- 机构：Rio Tinto
- 发布日期：2023-06-12
- 原文链接：https://www.riotinto.com/en/news/releases/2023/rio-tinto-to-expand-its-ap60-low-carbon-aluminium-smelter-in-quebec
- 获取方式：力拓官网新闻稿在线核读（https 英文版，HTTP 200）
- 核对到的关键内容：
  - 投资 $1.1 billion（CAN$1.4 billion）；add 96 new AP60 pots, increasing capacity by approximately 160,000 metric tonnes of primary aluminium per year（总 134 槽、约 220,000 tpy）
  - This new capacity will offset the 170,000 tonnes of capacity lost through the gradual closure of potrooms at the Arvida smelter from 2024
  - In addition ... 30,000 tonnes of new capacity ... recycling facility at Arvida（再生铝，非原铝）
- 口径风险：170,000 t 是自 2024 年起逐步关停的累计口径，非单一时点一次性减产；其中部分在 2024–2025 已执行。

### 10. Rio Tinto commissions $1.5 billion AP60 smelter expansion in Quebec
- 机构：Rio Tinto
- 发布日期：2026-05-29
- 原文链接：https://www.riotinto.com/en/news/releases/2026/rio-tinto-commissions-1-5-billion-ap60-smelter-expansion-in-quebec
- 获取方式：力拓官网新闻稿在线核读（HTTP 200）
- 核对到的关键内容：
  - 2026 年 3 月开始调试；expected to be completed by the end of 2026 with all 96 new pots operating（后于 10-14 Q3 报告更新满产目标至 2027 年内）
  - increase the plant’s production capacity by approximately 160,000 metric tonnes of primary aluminium annually for a total of 220,000 metric tonnes produced with the AP60 technology
- 口径风险：满产时间为 5 月时点的早期预计，已被 2026-10-14 Q3 报告的「full capacity targeted during 2027」更新，本页采用最新口径。

### 11. Alouette 官网介绍与新闻稿页（About / Press release）
- 机构：Aluminerie Alouette Inc.
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.alouette.com/en/about---press-release
- 获取方式：Alouette 官方法文介绍页在线核读（HTTP 200）
- 核对到的关键内容：
  - 原文：Sa capacité de production annuelle de plus de 630 000 tonnes d’aluminium de première fusion en fait la plus importante aluminerie des Amériques（年产能超过 63 万吨原铝）
- 口径风险：官网用 more than / plus de（超过 63 万吨），精确锚点本页产能柱采用 Rio Tinto 20-F 的 630,000 t/y。

### 12. Alouette 官网股东页（Our company — Shareholders）
- 机构：Aluminerie Alouette Inc.
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.alouette.com/en/our-company/shareholders
- 获取方式：Alouette 官网英文股东页在线核读（HTTP 200）
- 核对到的关键内容：
  - 原文五家股东：AMAG Austria Metall AG (Austria, 20%), Hydro Aluminium (Norway, 20%), Marubeni Metals & Minerals (Japan, 13.33%), QUALIUM (Canada, 6.67%) and Rio Tinto (Canada, 40%)（合计 100%）
- 口径风险：Alcoa 不是 Alouette 股东！纠正此前摘要中 Alcoa 45% 的错误印象以及 USGS 年鉴 Rio Tinto 100% 的错误写法。

### 13. Century Aluminum Company Form 10-K for fiscal year ended December 31, 2025
- 机构：Century Aluminum Company（SEC EDGAR）
- 发布日期：2026-03-03
- 原文链接：https://www.sec.gov/Archives/edgar/data/949157/000162828026013788/cenx-20251231.htm
- 获取方式：SEC EDGAR 官方 HTML 下载解析 Overview of Facilities 表与 Hawesville 出售段落
- 核对到的关键内容：
  - 设施表（Annual Production Capacity tpy / Actual 2025 Annual Production tpy）：Grundartangi Iceland 320,000 / 260,000；Sebree KY 220,000 / 217,000；Mt. Holly SC 230,000 / 161,000（合计 770,000 / 638,000）
  - Sale of Hawesville 段：On February 2, 2026, we completed the sale of our Hawesville, Kentucky facility to an affiliate of Terawulf, Inc. for $200.0 million in cash and a 6.8% non-dilutive minority equity interest...（high-performance computing/artificial intelligence data center on the site）
  - 电力表：Sebree Kenergy Through May 31, 2028 Variable rate based on market prices；Mt. Holly Santee Cooper Through December 31, 2031 Service-based rates
- 口径风险：Hawesville 已作为终止经营/持有待售剔除出 10-K 正常冶炼产能表，故表内只有 3 座厂（含冰岛），北美只取 Sebree 与 Mt. Holly。

### 14. Century Aluminum Company Form 10-Q for quarterly period ended September 30, 2026
- 机构：Century Aluminum Company（SEC EDGAR）
- 发布日期：2026-11-05
- 原文链接：https://www.sec.gov/Archives/edgar/data/949157/000162828026071033/cenx-20260930.htm
- 获取方式：SEC EDGAR 官方 HTML 核读 Inola、Mt. Holly 电力与 Hawesville 出售附注
- 核对到的关键内容：
  - Inola（EGA 60% / Century 40%，expected to produce 750,000 tonnes of aluminum per year）开工先决条件原文：Construction of the project will begin subject to the completion of detailed engineering work, completion of negotiations with Public Service Company of Oklahoma on a competitive long-term power supply agreement and the negotiation of a definitive joint venture agreement with EGA
  - 美国联邦 IRA 资金：for up to $500 million in IRA funding（Industrial Demonstrations Program）
  - Mt. Holly Santee Cooper 协议 term through December 2031，100% electrical power at cost of service based rates，sufficient energy to allow Mt. Holly to operate at full production capacity
  - Hawesville 2026 年前九个月确认 Gain on the sale of Hawesville ($287.9M)，XBRL 处置日 2026-02-02（已终止经营出售）
- 口径风险：Inola 75 万吨是项目预期产能而非在产或已核准动工产能；出售损益 2.879 亿美元不是现金对价（现金对价 2 亿美元见 10-K）。

### 15. Century Aluminum Company 2016 Form 10-K（Hawesville 历史铭牌出处）
- 机构：Century Aluminum Company（SEC EDGAR）
- 发布日期：2017-02
- 原文链接：https://www.sec.gov/Archives/edgar/data/949157/000094915717000028/a20161231q410-k.htm
- 获取方式：SEC EDGAR 官方 HTML 核读 Hawesville 段落
- 核对到的关键内容：
  - Hawesville 段原文：Hawesville has an annual production capacity of approximately 252,000 tonnes（25.2 万吨/年）
- 口径风险：2016 年为出售前历史铭牌来源；2025 10-K 因终止经营重分类已不再列该表，故铭牌追溯至公司自身早年 10-K。

### 16. Century Aluminum Company Reports Second Quarter 2026 Results（2026 Q2 业绩公告）
- 机构：Century Aluminum Company
- 发布日期：2026-08-06
- 原文链接：https://centuryaluminum.com/insights/century-aluminum-company-reports-second-quarter-2026-results/
- 获取方式：Century 官网新闻稿在线核读（HTTP 200）
- 核对到的关键内容：
  - Business Highlights 首条：Completed restart of last 90 pots at Mt. Holly
  - 正文确认 Q2 销量/产量增长部分来自 Mt. Holly expansion；2026 前六个月美国原铝出货量 Q2 95,057 t、Q1 93,668 t（注意：shipments 为销量非产量，不当作产量落库）
- 口径风险：官网发布的是 Aluminum shipments（出货量）而非产量，本页只用其复产完成事实，不把 95,057 t 当产量填表。

### 17. Century Aluminum Announces Expanded Production at Mt. Holly Smelter（首热金属公告）
- 机构：Century Aluminum Company
- 发布日期：2026-04-16
- 原文链接：https://centuryaluminum.com/insights/century-aluminum-commences-expanded-production-at-mt-holly-smelter
- 获取方式：Century 官网新闻稿在线核读（HTTP 200）
- 核对到的关键内容：
  - 2026-04-16 公告 Mt. Holly 首热金属投产；expects to reach full production by the end of June 2026；Expansion Project Adds 10% to Total U.S. Production
  - Inola 新闻背景：new Oklahoma-based smelter ... 750,000 tonnes of primary aluminum production
- 口径风险：此为 4 月节点新闻，满产完成由 8-06 Q2 业绩稿确认。

### 18. EGA and Century Aluminum enter into joint development agreement for Inola smelter（Inola 合资开发新闻稿）
- 机构：Century Aluminum Company / EGA
- 发布日期：2026-01-26
- 原文链接：https://centuryaluminum.com/insights/century-joins-ega-project-oklahoma
- 获取方式：Century 官网新闻稿在线核读（HTTP 200）
- 核对到的关键内容：
  - Jan. 26, 2026 DUBAI and CHICAGO：joint development agreement；EGA will own 60 percent ... Century ... 40 percent；Inola, Oklahoma ... expected to produce 750,000 tonnes of aluminum per year；EGA’s latest ... EX technology
  - 早期进度表述：Construction of the project is expected to start by the end of 2026. Production is expected to begin by the end of the decade（与 9 月报告主体施工 Q2 2027 起并列说明）
- 口径风险：联合开发协议（JDA）不等于最终投资决定（FID）或已开工；开工先决条件以后续 Q3 10-Q 为准。

### 19. Oklahoma Primary Aluminum Economic Impact Report（Inola 项目经济影响报告）
- 机构：Oklahoma Primary Aluminum（EGA/Century 项目方）
- 发布日期：2026-09
- 原文链接：https://oklahomaprimaryaluminum.com/media/yxdioed1/oklahoma-primary-aluminum-economic-impact-report-092026.pdf
- 获取方式：项目方官网 PDF 下载核读 p.1–2、p.4–6、p.14–16
- 核对到的关键内容：
  - p.5 进度表：Main construction (42 months) Q2 2027 to Q3 2030；First hot metal Q3 2030；Full production capacity Q3 2031
  - p.4/p.5：first hot metal in Q3 2030 and full capacity by Q3 2031；At 750,000 metric tons of annual capacity, OPA would roughly double U.S. primary aluminum production capacity
  - p.16 脚注 3：Project parameters (capital cost, timeline, capacity) reflect preliminary engineering estimates. They are subject to refinement
- 口径风险：报告明确进度与产能参数为初步工程估算，且预期寿命/就业属经济影响测算，不能视为确定开工日期。

### 20. Fact Sheet: President Donald J. Trump Strengthens Tariffs on Steel, Aluminum, and Copper Imports
- 机构：The White House（美国白宫）
- 发布日期：2026-04-02
- 原文链接：https://www.whitehouse.gov/fact-sheets/2026/04/fact-sheet-president-donald-j-trump-strengthens-tariffs-on-steel-aluminum-and-copper-imports/
- 获取方式：白宫官网 Fact Sheet 在线核读（HTTP 200）
- 核对到的关键内容：
  - Articles made entirely or almost entirely of aluminum, steel, or copper will pay a flat 50% on their full value
  - Derivative articles ... flat 25% on their full value；Certain metal-intensive industrial equipment and electrical grid equipment will pay 15% through 2027；Products made abroad but entirely with American steel, aluminum, and copper ... 10%；Products made of 15% or less ... no longer be subject
- 口径风险：页面未写 4 月 6 日生效日期（Hy 初稿事件卡中的生效日已删去，只保留公告日与税率分档）；关税税率不直接等于产能吨数。

### 21. Government of Canada invests over $190 million to advance Canada’s critical minerals sector and strengthen aluminum processing
- 机构：Innovation, Science and Economic Development Canada（加拿大工业部 ISED）
- 发布日期：2026-10-23
- 原文链接：https://www.canada.ca/en/innovation-science-economic-development/news/2026/10/government-of-canada-invests-over-190-million-to-advance-canadas-critical-minerals-sector-and-strengthen-aluminum-processing.html
- 获取方式：canada.ca 政府官网新闻稿在线核读（HTTP 200）
- 核对到的关键内容：
  - 宣布 Strategic Response Fund 投资 C$193.3 million：$164.8M 投向 Rio Tinto $818.5M 项目（Alma new billet casting centre＋Grande-Baie anode baking furnaces modernization）；$28.5M 投向 Alouette $135M project to modernize and optimize its electrolysis operations
  - Quick facts：In Canada, there are nine primary aluminum smelters, with one in Kitimat, British Columbia, and the other eight in Quebec
  - Quick facts：Alouette ... producing approximately 633,000 tonnes of primary aluminum annually
- 口径风险：资助投向铸造、阳极与能效改造，官方未给新增原铝产能吨数；C$193.3M 是加元投资额而非铝吨数。

## 二、本次复核纠正/补充 Hy 初稿的关键事项对照

1. **修复 USGS 产量库内重复落库**：Hy 把美国 66.0、加拿大 330.0 同时放进 `curOut` 和带 URL 的 `usgsCompare`（两者 `build_db.py` 都写 `output` 指标），导致同值各落 2 次。现从 `curOut` 删除这两行，只由 `usgsCompare` 各落一次（`pkey=2025e`）。
2. **修复 Century 子母项重复**：Hy 在 `curOut` 同列美国两厂合计 37.8、Sebree 21.7、Mt. Holly 16.1 三行。现只保留合计 **37.8 万吨**一行（子项写进 `caliber`），并剔除冰岛 Grundartangi。
3. **Sebree 铭牌与产量混淆更正**：Sebree 铭牌产能为 **22.0 万吨/年**（220,000 tpy），21.7 万吨（217,000 t）是其 2025 实际产量（Century 2025 10-K Overview of Facilities 表核实）；Mt. Holly 铭牌 23.0 万吨、2025 产量 16.1 万吨。
4. **美国产能柱色段闭合且无灰色残差**：131.0（USGS 2025 年末产能）= 4 座有产厂 100% 铭牌 79.5（Massena 13.0 + Warrick 21.5 + Sebree 22.0 + Mt. Holly 23.0）+ 2 座全停厂 51.5（Hawesville 25.2 + New Madrid 26.3）。Alcoa 10-K 确认 Warrick 铭牌 21.5 内含 5.4 万吨闲置（不重复相加），并在口径框说明 2026Q3 Warrick Curtailed 仍 54 kt、Hawesville 已于 2026-02-02 出售永久退出。`opNum` 留空不强填伪精确在产数。
5. **加拿大产能去掉 159.9 万吨不明残差，改为逐厂年报精确加总**：用 Alcoa 10-K 三厂 107.8（32.4+46.7+28.7）＋ Rio Tinto 20-F 的 Alouette 63.0 与力拓其余厂 158.8（Alma 48.0、Arvida 12.6、AP60 6.0、Grande-Baie 23.5、Kitimat 43.2、Laterrière 25.5）= **329.6 万吨/年**（100% 厂级、2025 年末基准），与 USGS 331.0 差 1.4 万吨如实说明；Bécancour 只计一次不随股东重复。补充 ISED 官方「全国 9 座原铝厂（魁北克 8 + BC 1）」校验，并说明 Arvida 老厂 12.6 万吨已于 2026-06 关闭的基准后变化。
6. **Alouette 股权纠错**：Alouette 官网股东页确认五家股东为 Rio Tinto 40%、AMAG 20%、Hydro 20%、Marubeni 13.33%、QUALIUM 6.67%，**无 Alcoa**；产能官网写超过 63 万吨、Rio Tinto 20-F 精确列 630,000 t/y。纠正 USGS 年鉴设施表把 Alouette 写成 Rio Tinto 100% 及 60.2 万吨旧值的错误，并解释为何加拿大产能主图用公司 10-K/20-F 而非 USGS 陈旧设施表。
7. **AP60 与 Arvida 最新进展更新**：力拓 2026-10-14 Q3 报告（SEC 6-K 附件）确认 Arvida 最后老电解槽已于 **2026 年 6 月按计划关闭**（Q3 老厂产量 **0 kt**），AP60 Q3 产量 **22 kt**，且满产目标由 5 月公告的「2026 年底」更新为 **2027 年内**；Arvida 3 万吨再生铝回收中心推迟至 **2027H1** 且非原铝不计入。规划图保留 3 条（Mt. Holly 5.75 绿对照、AP60 16 蓝爬坡、Inola 75 橙条件），图例三项精确对应。
8. **Inola 时间表与先决条件精确化**：SEC Q3 10-Q 三项开工先决条件（详细设计、PSO 长期供电协议、EGA 最终合资协议）＋最高 5 亿美元 IRA 资金已核原文；项目方 2026-09 经济影响报告 p.5 列主体施工 **2027Q2—2030Q3（42 个月）**、首热金属 **2030Q3**、满产 **2031Q3**（p.16 注明初步工程估算），与 1-26 JDA 新闻稿「2026 年底开工」表述并列解释，不再单写一个「2026 年底拟开工」。
9. **Hawesville 退出与影响表分组重构**：用 SEC 10-K（2.0 亿美元现金＋6.8% 非稀释股权、TeraWulf 关联方数据中心）替换怪链接 `centuryaluminum.com?p=10692/`，铭牌 25.2 万吨追溯至公司 2016 10-K。影响表重排为 5 个互斥分组：条件性新建 `+75`、置换扩建与关停 `16−17=−1`（注明 −17 为 2024 起累计口径）、存量复产已兑现记 `—`（不把 Mt. Holly 5.75 重复算未来增量）、永久退出铝冶炼 `-25.2`、政策与产业支持 `—`。删除把存量闲置 Warrick −5.4、New Madrid −26.3 当减产流量加总的旧组。
10. **政策数字与表述核对**：白宫 2026-04-02 Fact Sheet 核到全额价值 50% / 衍生品 25% / 设备 15% 至 2027 / 美国金属 10% / ≤15% 含量豁免，删去该页没有的「4 月 6 日生效」；加拿大 ISED 1.933 亿加元核实投向 Alma 铸锭中心、Grande-Baie 阳极炉与 Alouette 节能改造（非新增原铝产能吨数）。
11. **模板残留与文本假键清理**：`texts` 只保留 HTML 真实存在的 15 个 id（脚本自动断言集合为 HTML id 子集），去掉无效的 `powerLegend` 键；`northAmerica.html` 静态「IAI 欧洲可比」「欧洲非居民工业电价」、欧洲导语与 SVG `aria-label` 全部改为北美内容并断言页面无「欧洲」残留（导航链接除外）。

