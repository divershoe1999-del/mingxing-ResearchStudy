# 大洋洲（oceania）一手信源核验摘录与台账（2026-12-28 复核修订版）

- 复核方式：在 Hy 初稿基础上独立重核一手原文，修订脚本为 `scripts/build_oceania_review.py`（Hy 原脚本保留未动）。
- 存储纪律：本地不保存大体积 PDF/HTML 原件，只保留官方链接、元数据、页码/表名定位与关键原文句；本表 14 个 URL 与 `regions.js` 中 `oceania` 实际引用 URL **严格一一相等**，全部 `tier=primary`，无二手数值落库。
- 追溯方式：点击页面图下核对表「打开原文」、影响表「原文链接」、事件卡「原文链接」或底部来源墙标签即可在线打开官方原文；数据库 `source.url` 与之一致。

## 一、逐条来源元数据与核对要点

### 1. Primary Aluminium Production（官方统计页 Includes 表与 CSV 导出）
- 机构：国际铝业协会（IAI）
- 发布日期：持续更新（本地 CSV 至 2026-11；Includes 页 2026-12-28 核读）
- 原文链接：https://international-aluminium.org/statistics/primary-aluminium-production/
- 获取方式：IAI 官网 Includes 表在线核读 + 本地官方 CSV 重算 Oceania 列
- 核对到的关键内容：
  - Includes 表：Oceania = Australia, New Zealand（仅两国）；液态原铝定义不含合金添加剂与再生铝
  - CSV Oceania 列重算：2024 全年 1,863 kt、2025 全年 1,878 kt（同比 +0.81%）、2025 1—11 月 1,716 kt、2026 1—11 月 1,758 kt（同比 +2.45%）、2026-11 160 kt（2025-11 156 kt，同比 +2.56%）
- 口径风险：IAI 只给澳新合并区域月度合计，不单列澳/新各自产量。

### 2. Mineral Commodity Summaries 2026 — Aluminum（MCS 2026 铝分册）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-02-06
- 原文链接：https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.2 全球表全部列
- 核对到的关键内容：
  - p.2 World Smelter Production and Capacity（列顺序 2024 产量 / 2025e 产量 / 2024 年末产能 / 2025e 年末产能，单位 kt）：Australia = 1,570 / 1,500 / 1,730 / 1,730
  - New Zealand 未单列，进入 Other countries（全球余项，2025e 7,000 kt 产量 / 11,000 kt 年末产能）
- 口径风险：2025e 为 USGS 估计值，三位有效数字舍入；澳大利亚 150.0 万吨只经 usgsCompare 落库一次。

### 3. 2024 Minerals Yearbook — Australia（澳大利亚 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-australia.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.10 产量表与 p.12 设施表
- 核对到的关键内容：
  - p.10 Production Table：Aluminum, primary, metal 2020–2024 = 1,582,947 / 1,558,529 / 1,509,646 / 1,555,474 / 1,575,895 t（2024 报告精确值，1,575,895 t＝157.5895 万吨，不带 e）
  - p.12 设施表 Metal 四厂：Portland 358,000e t、Boyne Island 584,000e t（股权 Rio Tinto 73.5% / YKK 9.5% / UACJ 9.29% / Southern Cross 7.71%）、Bell Bay 185,000e t、Tomago 590,000e t
- 口径风险：设施表数字均带 e（估计值）且 Bell Bay 185,000e 与 20-F 195,000 不同；产能主柱采用公司 20-F/10-K 精确值，年鉴主用其 2024 报告产量。

### 4. 2024 Minerals Yearbook — New Zealand（新西兰 2024 矿产年鉴）
- 机构：美国地质调查局（USGS）
- 发布日期：2026-08
- 原文链接：https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-new-zealand.pdf
- 获取方式：USGS 官方 PDF 下载 layout 模式核读 p.4 产量表与 p.5 设施表
- 核对到的关键内容：
  - p.4 Production Table：Aluminum, primary, metal 2020–2024 = 333,000 / 333,000 / 336,000 / 334,000 / 290,000 t（2024 为 290,000 t 报告值，不带 e；表注数据至 2026-01-14）
  - p.5 设施表：Aluminum, metal — New Zealand Aluminium Smelters Ltd. (NZAS)（Rio Tinto Group...）— Tiwai Point smelter — 350,000e t
- 口径风险：年鉴设施表 350,000e 带 e，与 20-F 的 323,000 t/y 和力拓公告的约 360,000 tpa 属不同口径，本页已并列说明。

### 5. Alcoa Corporation Form 10-K for fiscal year ended December 31, 2025
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-02-26
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm
- 获取方式：SEC EDGAR 官方 HTML 下载解析产能表与 Portland 电力段落
- 核对到的关键内容：
  - 产能表：Australia Portland Nameplate Capacity 358 kt、Alcoa Consolidated Capacity 197 kt
  - 截至 2025-12-31 Alcoa 闲置产能 196,000 mtpy 中含 Portland 28,000 mtpy
  - Portland 电力段原文：purchases power from the National Electricity Market (NEM) variable spot market in Victoria... swaps ... combined 587 MW that expire on June 30, 2026；entered into nine-year fixed-for-floating swap contracts with AGL Hydro Partnership for a combined 587 MW effective July 1, 2026
- 口径风险：Portland 197 kt 为 Alcoa 55% 权益份额（非全厂）；587 MW 为固定换浮动价格互换，不是到户固定电价。

### 6. Alcoa Corporation Form 10-Q for quarterly period ended September 30, 2026
- 机构：Alcoa Corporation（SEC EDGAR）
- 发布日期：2026-10-29
- 原文链接：https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm
- 获取方式：SEC EDGAR 官方 HTML 下载解析产能表与脚注 (1)(2)
- 核对到的关键内容：
  - Portland (2) 行（列顺序 2026-09-30 / 2026-06-30 / 2025-09-30）：Capacity 197 / 197 / 197 kt，Curtailed 12 / 13 / 32 kt
  - 脚注 (1)：figures represent Alcoa Corporation’s share of the facility Nameplate Capacity based on its ownership interest
  - 脚注 (2) 原文：In the second quarter of 2026, the Company completed the restart of 15 kmt of previously curtailed capacity at the Portland smelter in Australia that began in the first quarter of 2026
- 口径风险：12 kt 为 Alcoa 权益口径闲置（占 197 kt 的 6.1%），不能直接当作全厂 358 kt 的闲置吨数。

### 7. Rio Tinto 2025 Form 20-F Annual Report（2025 年报）
- 机构：Rio Tinto plc / Limited（SEC EDGAR）
- 发布日期：2026-02-19
- 原文链接：https://www.sec.gov/Archives/edgar/data/863064/000162828026009531/rio-20251231.htm
- 获取方式：SEC EDGAR 官方 HTML 下载解析设施表（Table 956）与产量表（Table 853）（官网 PDF 下载有对象流损坏，SEC HTML 完整可靠）
- 核对到的关键内容：
  - 设施表 Capacity (based on 100% ownership)：Bell Bay 195,000 t/y；Boyne Smelters (73.5%) 584,000 t/y；Tomago (51.6%) 590,000 t/y；Tiwai Point (New Zealand Aluminium Smelters) 323,000 t/y；Brisbane 相关子公司表确认 Boyne 有效集团持股 73.5%、Tomago 51.55%
  - 2025 原铝产量表 ALUMINIUM (primary) ('000 tonnes)（Total 100% / Rio Tinto share）：Bell Bay 190/190、Boyne Island 504/370、Tiwai Point 315/315、Tomago 574/296（2024 Total 分别为 187 / 507 / 290 / 587）
  - 力拓集团权益原铝产量合计 3,380 kt（2024 3,296 kt）为全球口径，已明确剔除出大洋洲产量表
- 口径风险：设施表括号内如 (73.5%) 是力拓持股比例而非产能乘数；产量表 Total 为 100% 厂级、Rio Tinto share 为权益份额，本页主用 100% 厂级列。

### 8. Rio Tinto Third quarter operations review（2026 Q3 运营报告）
- 机构：Rio Tinto plc / Limited（SEC EDGAR Form 6-K Exhibit 99.1）
- 发布日期：2026-10-14
- 原文链接：https://www.sec.gov/Archives/edgar/data/863064/000086306426000041/ex1prodresults.htm
- 获取方式：SEC EDGAR 6-K 附件 HTML 下载核读
- 核对到的关键内容：
  - 正文：Boyne: production increased YoY, reflecting improved operating stability and higher output；Pacific smelter repowering arrangements are now well progressed, following the Tomago and Bell Bay power agreements in Q3
  - 100% 厂级产量表（列顺序 Q3 2025 / Q4 2025 / Q1 2026 / Q2 2026 / Q3 2026 / 9MTHS 2025 / 9MTHS 2026，kt）：Bell Bay 49, 48, 47, 47, 48, 142, 142；Boyne 127, 127, 124, 125, 130, 377, 379；Tomago 145, 148, 141, 143, 147, 426, 431；Tiwai Point 82, 83, 82, 83, 84, 232, 249
  - 媒体索引确认官方发布日期：13 August 2026 | Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium（墨尔本本地日期）
- 口径风险：力拓 2026 全年集团原铝指引 3.25—3.45 Mt 为全球权益口径，不作为大洋洲产量或计划产量填列。

### 9. Rio Tinto signs 50MW electricity contract to support Line 4 restart in New Zealand
- 机构：Rio Tinto
- 发布日期：2026-11-17
- 原文链接：https://www.riotinto.com/en/news/releases/2026/rio-tinto-signs-50mw-electricity-contract-to-support-line-4-restart-in-new-zealand
- 获取方式：力拓官网新闻稿在线核读（FetchURL HTTP 200）
- 核对到的关键内容：
  - a three-and-a-half year, 50MW electricity agreement with Contact Energy to bring Line 4 back into operation
  - 原文：increase aluminium production by approximately 30,000 tonnes per year. This restores the smelter to its production capacity of approximately 360,000 tonnes per annum
  - expected to commence in October 2027 ... full production expected by December 2027；winter months supply reduced to 25MW；Line 4 has been idle since April 2020；谈判 next two decades at least 长期 PPA
- 口径风险：36.0 与 3.0 均为 approximately 约数；长期 20 年 PPA 仍在谈，当前只签了 3.5 年过渡协议。

### 10. Rio Tinto welcomes agreement to secure long-term future of Tomago Aluminium
- 机构：Rio Tinto
- 发布日期：2026-08-12（美东发稿）/ 2026-08-13（澳本地，力拓 Q3 媒体索引列示）
- 原文链接：https://www.riotinto.com/en/news/releases/2026/rio-tinto-welcomes-agreement-to-secure-long-term-future-of-tomago-aluminium
- 获取方式：力拓官网新闻稿在线核读（FetchURL HTTP 200）
- 核对到的关键内容：
  - 10-year PPA through to 2038，begin following the 31 December 2028 expiry of the current electricity contract（现合同与 AGL 签订，12 月 2028 到期）；power supplied by 100 per cent renewable sources from 2033
  - Tomago 配套 A$1.1 billion (in real terms) 投资（含 A$100M 脱碳）；2033 年起 100% 可再生后年减 Scope 1/2 排放 7.1 Mt
  - 股权原文：Rio Tinto (51.55 per cent), Gove Aluminium Finance Ltd (36.05 per cent) and Norsk Hydro (12.4 per cent)；Additional information：producing up to 590,000 tonnes of aluminium a year
- 口径风险：属延寿合同（2029 起生效）非新建产能；up to 590,000 t/y 与 20-F 590,000 一致。

### 11. Rio Tinto, Queensland and Commonwealth secure long-term future for Boyne aluminium smelter at Gladstone
- 机构：Rio Tinto
- 发布日期：2026-03-24（美东发稿）/ 2026-03-25（澳本地）
- 原文链接：https://www.riotinto.com/en/news/releases/2026/rio-tinto-queensland-and-commonwealth-secure-long-term-future-for-boyne-aluminium-smelter-at-gladstone
- 获取方式：力拓官网新闻稿在线核读（FetchURL HTTP 200）
- 核对到的关键内容：
  - Queensland and Commonwealth Governments will invest a combined A$2 billion over 10 years to 2040；continue aluminium production beyond the completion of its current power contract in 2029, through to at least 2040
  - Boyne 股权 Rio Tinto 73.5%, YKK 9.5%, UACJ 9.29%, Southern Cross 7.71%
  - PPA 明细（公告口径）：Upper Calliope 1.1 GW、Bungaban 1.1 GW、Smoky Creek & Guthrie’s Gap 540MW / 2160MWh、Lower Wonga 112MW / 324MWh，total more than 2.8GW 与 more than 600MW storage
- 口径风险：政府支持金额与投资承诺不是产能吨数；Boyne 现有电力合同 2029 年才到期，延寿 2030—2040 保障。

### 12. Rio Tinto, Tasmanian Government and Commonwealth Government secure the future of Bell Bay Aluminium until 2031
- 机构：Rio Tinto
- 发布日期：2026-09-30（美东发稿）/ 2026-10-01（澳本地）
- 原文链接：https://www.riotinto.com/en/news/releases/2026/rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031
- 获取方式：力拓官网修正后 URL 在线核读（FetchURL HTTP 200；Hy 原 URL 缺连字符已实测为 404 页面）
- 核对到的关键内容：
  - Hydro Tasmania will continue supplying electricity to Bell Bay Aluminium until 31 December 2031；current power supply arrangement with Hydro Tasmania ends on 31 December 2026
  - Bell Bay 100% Rio Tinto，began operating in 1955；正文写 produces about 190,000 tonnes of aluminium a year（约数，精确铭牌以 20-F 195,000 t/y 为准）
- 口径风险：Hy 原链接 `...tasmaniangovernmentandcommonwealthgovernmentsecure...` 拼接缺连字符导致 404，已彻底替换；延寿不新增吨数。

### 13. Boyne Smelters Limited 官方资产页
- 机构：Rio Tinto
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.riotinto.com/en/operations/anz/gladstone/boyne-smelters-ltd
- 获取方式：力拓官网资产页在线核读（FetchURL HTTP 200）
- 核对到的关键内容：
  - Boyne Australia’s second largest aluminium smelter，operating since 1982；BSL JV Rio Tinto 73.5% / YKK 9.50% / UACJ Australia 9.29% / Southern Cross 7.71%
  - capacity from 210,000 t/y at opening to today’s capacity of more than 500,000 tonnes of aluminium a year
- 口径风险：资产页只给大于 50 万吨的概数，精确 58.4 万吨采用力拓 20-F 法定表 584,000 t/y。

### 14. NZAS（Tiwai Point）官方资产页
- 机构：Rio Tinto / NZAS
- 发布日期：官网现行（2026-12-28 核读）
- 原文链接：https://www.riotinto.com/en/operations/anz/nzas
- 获取方式：力拓官网资产页在线核读（FetchURL HTTP 200）
- 核对到的关键内容：
  - 原文：In May 2024, NZAS signed 20-year electricity arrangements that secured the future of the smelter ... backed by a diversified mix of renewable electricity from New Zealand’s South Island
  - NZAS 使用可再生水电，大部分氧化铝由 Yarwun 与 Queensland Alumina 供应，约 90% 产品出口
- 口径风险：官网此页未显示 572 MW 数值（Hy 稿中的 572 MW 与部分需求响应精确日期本次未在该页核到原文，已删去未核实数字）；2025 产量 315 kt 用 20-F 法定表核实。

## 二、本次复核纠正/补充 Hy 初稿的关键事项对照

1. **产能柱改为国家整合两根柱并补上 Boyne 第二大厂**：Hy 把澳大利亚拆成 Tomago 59、Portland 35.8、Bell Bay 19 三行（国家重复、且漏了第二大厂 Boyne 的柱）。现按 Q 的要求整合为 **澳大利亚 172.7 万吨/年**（Tomago 59.0 + Boyne 58.4 + Portland 35.8 + Bell Bay 19.5）一根柱与 **新西兰 36.0** 一根柱（拆当前在产约 33.0 + Line 4 闲置约 3.0，精确闭合无灰残差图例）。其中 Boyne 58.4、Bell Bay 19.5、Tomago 59.0 均有力拓 2025 Form 20-F 设施表（100% ownership basis）精确法定值支撑，不再依赖 USGS 估计值或新闻稿约数；澳大利亚 172.7 与 USGS 2025e 173.0 只差 0.3 万吨（0.17%）。新西兰 32.3（20-F）与 35.0e（USGS）交叉值在口径框并列说明。
2. **消除 USGS 150 重复落库与力拓全球 338 污染**：Hy 把澳大利亚 2025e 产量 150.0 同时放在 `usgsCompare` 和 `curOut`（库内落 2 条），并把 **Rio Tinto 集团全球权益原铝产量 338.0 万吨**塞进大洋洲 `curOut` 污染 `output` 指标。现已从 `curOut` 删掉这两行（USGS 150 只由 `usgsCompare` 落一次；集团 338.0 彻底不进任何产量表，仅在口径框作反面提醒），并加脚本 `extra_checks` 断言防止回归。
3. **重构国家层面 `curOut` 产量并补入 USGS 2024 精确值**：保留 IAI 3 条（CSV 重算 187.8 / 175.8（+2.45%）/ 16.0（+2.56%））；补入**力拓澳大利亚三厂 2025 合计 126.8 万吨**（Tomago 57.4 + Boyne 50.4 + Bell Bay 19.0，20-F 同表 100% 厂级，只列合计一行避免子母翻倍，并明确说明不含 Portland）与 **NZAS 2025 产量 31.5 万吨**（20-F 100% 口径，替代动态渲染未抓到数字的官网 widget 链接，改引 SEC 20-F）；新增 **USGS 2024 澳大利亚报告精确产量 157.5895 万吨（1,575,895 t）**与 **新西兰 2024 产量 29.0 万吨（290,000 t）**（新西兰 2024 与 20-F 的 290 kt 完全一致，2025 回升至 31.5）。
4. **Portland 权益运行率更新到 2026Q3 最新数据**：Hy 右下图仍用 2025 年末闲置 28 kt 算出的旧比例 85.8%。Alcoa 2026 Q3 10-Q 显示 Portland Alcoa 权益 Curtailed 已一路降至 **12 kt**（轨迹 32 → 28 → 13 → 12 kt），2026Q2 已完成 **15 kt** 权益复产（脚注 2 原文）。现更新为 **(197−12)/197 = 93.9%**（origin=tool）。
5. **右下比例图三条改为更清晰可比口径**：Boyne 2025 产量/铭牌 **86.3%**（20-F 同卷 504/584 kt 自算）、Portland 权益未限产 **93.9%**（Q3 末自算）、NZAS 2025 产量/20-F 铭牌 **97.5%**（20-F 同卷 315/323 kt 自算，并在 note 注明若按恢复 Line 4 后约 360 kt 分母则为 87.5%）。三条颜色互异、图例自动生成、`texts` 不含 `powerLegend` 假键。
6. **修复 Bell Bay 404 失效链接与全部图例残留**：Hy 的 Bell Bay 电力公告 URL 因单词间缺连字符已返回「We couldn’t find your content」404 页；已换成实测 HTTP 200 的正确 URL（`rio-tinto-tasmanian-government-and-commonwealth-government-secure-the-future-of-bell-bay-aluminium-until-2031`），确认 Hydro Tasmania 供电至 2031-12-31。Tomago（2026-08-13 澳本地）与 Boyne（2026-03-25 澳本地）日期均按力拓媒体索引/美东发稿日并列写明。
7. **规划图与影响表口径清理**：`planBars` 只有 1 条 Tiwai Line 4（+3，`ongoing`），`planLegend` 改为只含 **1 个蓝色图例项**（Hy 原来挂绿/蓝/橙 3 项造成 2 个空色块）；左标签改为短的「Tiwai Line 4 重启」。影响表保持 3 组清晰小计：复产 `3` / 长期电力延寿 `—` / 限电闲置约束 `—`，`valueText` 统一规范。Line 4 的 2027-10 启动、2027-12 满产、冬季 25 MW 限制及长期 ≥20 年 PPA 仍在谈判均已核对公告原文。
8. **删除未核到原文的细节并补充核实的电力条款**：NZAS 官网核到「2024 年 5 月签 20 年电力安排」，但未在该页看到 Hy 写的 `572 MW` 及需求响应精确日期（03 初—06-15），已删去未核数字、保留已核事实；补充 Portland 在 Alcoa 10-K 中核实的 **587 MW 九年固定换浮动互换自 2026-07-01 生效**（明确是价格互换非到户电价）、Boyne A$2bn 至 2040 及 PPA 明细（按新闻公告 540MW/2,160MWh 等口径）、Tomago A$1.1bn 投资与股权 51.55/36.05/12.4%。
9. **模板「欧洲」字样与静态导语全清**：Hy 在 `oceania` 的 `texts` 里同样写了 `monthChartTitle / powerChartTitle` 等 HTML 不存在的假键，导致浏览器真显示「IAI 欧洲可比原铝月度产量」「欧洲非居民工业电价对比」与 Eurostat 说明！现 `texts` 只写 HTML 真实 15 个 id（脚本断言集合是 HTML id 子集），并直接替换 `oceania.html` 静态 `sec2Lead / monthlyTitle / usgsTitle / usgsSub / sec3Lead / planTitle / planSub / powerTitle / powerSub` 及所有含「欧洲」的 `aria-label`（页面断言除导航链接外 0 处「欧洲」）。

