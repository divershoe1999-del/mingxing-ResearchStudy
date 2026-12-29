# Phase 3 改版独立审核报告 A —— 口径与数据契约审核

- 审核员：A（口径与数据契约）· 模型 DeepSeek
- 审核对象：`C:\Users\diver\Desktop\行业研究学习\数据库\`（严格只读；变异测试/导出在 `C:\Users\diver\AppData\Local\Temp\phase3_reviews\a_work\` 副本完成）
- 审核日期：以 `date('now')=2026-12-29`、最新 IAI 月度 `2026-11` 为基准
- 方法：只读 SQL（`mode=ro` + `PRAGMA query_only=ON`）+ 对副本运行 `build_os_view.py --out <a_work>\out.js` 后逐键核对实际落盘数据；7 子页契约 SQL 与前端渲染逻辑逐行比对

## 总体结论

**有条件通过（需修指定项）**

Phase 3 的安全加总纪律（六类隔离、无跨组总计、卡4并列不叠加、规划两色分列）在措辞与结构上落实到位；USGS `e` 标签与 `scope_basis` 一致；来源摘录定位诚实（明示"非逐行页码承诺"）；`tblEvents` 完整包含全部非股权事件。但存在 1 项 HIGH、4 项 MEDIUM、3 项 LOW 需修：最关键是**国家产能矩阵的「USGS 年末产能参考」列未标注参考年份**，与一手 curCap 时点跨年并列，构成"误当同年"的实读风险。

---

## 发现清单

### BLOCKER
（无）

### HIGH

**A-H1　国家产能矩阵「USGS 年末产能参考」列未标年份，跨时点并列易误当同年**
- 文件:行：
  - `scripts\build_region_v2_data.py:80-81`（country_cap 只取 `b.cap_value`/`b.out_value`，未取 `cap_period`/`comparison_year`）
  - `web\os\region_v2.js:194-198`（`tblCurCap` 表头「USGS 年末产能参考」+ 单元格 `fmt(r.usgs_cap,1)`，无年份）
  - `web\os\region_v2.js:174-175`（`capChartNote` 比值文字亦未提 USGS 年份）
- 实测证据：
  - `v_os_usgs_compare_year` 共 11 国，`cap_period` 全为 `2025-12-31`、`comparison_year` 全为 `2025`；
  - 但同一国家的 curCap `period` 与之不同时点，8/11 国不一致，例如：阿联酋 curCap `2026-12-01`(250.0) vs USGS `2025-12-31`(279.0)、印度 `2025-04`(464.37) vs USGS 420.0、巴林 `2026-03-15` vs USGS、俄罗斯 `2025-01`(407.25) vs USGS 408.0、巴西/挪威/冰岛/澳洲 `2026-07`；
  - 落盘 `countryCap[*]` 键集实查为 `[…, 'period','usgs_cap','usgs_out','value', …]`，**无** `cap_period`/`comparison_year`/`out_period` 键——年份在 SQL 层被丢弃，前端无从标注；
  - `same_cov_ratio` 也在此跨时点基础上计算（欧洲 100.3%、亚洲除中 108.4%、GCC 93.5%…），文字仅写「一手建成产能 / USGS 同国年末产能比值 = X%」。
- 影响：用户看到「阿联酋 一手 250.0（时点 2026-12）｜USGS 年末产能参考 279.0」，极易把 USGS 2025 年末参考值与 2026 时点的一手值误当同年对比，比值同理。
- 修复建议：在 `country_cap` SQL 中补取 `b.cap_period`（或 `comparison_year`），表头改为「USGS 年末产能参考（2025）」或每格显示 `fmt(r.usgs_cap,1)+'（'+r.usgs_cap_period+'）'`；比值文字补上「USGS 为 2025 年末，一手锚时点各异」的说明。

### MEDIUM

**A-M1　到期提醒排序把「未来 2 天」的紧急节点埋在数十条过期事件之后，LIMIT 6 内完全不可见**
- 文件:行：`scripts\build_region_v2_data.py:44-49`（ORDER BY + LIMIT 6）；`scripts\os_rule_views.py:426-441`；`web\os\region_v2.js:89-98`
- 实测证据：
  - 排序键 `CASE WHEN days_delta<0 THEN 0 ELSE 2 END` 把所有**过期**事件(group0)排在**未来**事件(group2)之前，再按 `ABS(days_delta)` 升序；
  - 欧洲：19 过期 + 1 未来（`Slovalco 首批 7.5 万吨闲置产能重启`，`days_delta=+2`，due 2026-12-31）；北美：13 过期 + 1 未来（`Rio Tinto Arvida 老电解车间逐步关停`，`+2`）；GCC：20 过期 + 1 未来（`EGA Al Taweelah 电解槽全部重启恢复`，`+92`）；
  - 因 `LIMIT 6` 且各区过期项均 ≥6，未来节点排序位置在欧洲为第 20 位，**不进 top3 也不进「前 6 项」折叠区**，页面上零可见。
- 影响：提醒条本意是「到期与复核提醒」，但真正 2 天后到期的政策/项目节点被 19~20 条过期事件挤出，提醒失效。
- 修复建议：排序改为按 `ABS(days_delta)` 全局升序（不分过期/未来桶），或单独给「0≤days_delta≤30」的未来节点设更高优先级插到最前；`LIMIT 6` 至少保证未来紧急项可见。

**A-M2　非洲 myb_supplement 模式下图例/轴仍写「浅蓝=年末产能」，但该模式根本无 cap_value、不画浅蓝条**
- 文件:行：`scripts\build_region_v2_data.py:116-139`（`usgs_my_extra` 只取 `value/is_estimate/period/scope_basis`，无 `cap_value`/`cap_period`）；`web\os\region_v2.js:252`（轴标题）、`258`（`if(r.cap_value != null)` 恒 false）、`272`（图例）
- 实测证据：
  - 非洲 `usgsChartMode='myb_supplement'`，`usgsChartRows`（5 行）键集实查为 `['comparison_year','country_code','is_estimate','name','out_is_estimate','out_period','out_value','period','scope_basis','url','value','year_key']`——**无 `cap_value`/`cap_period`**；
  - JS 中 `r.cap_value` 为 undefined，`undefined != null` 为 false，浅蓝产能条永不绘制；但 `usgsLegend` 恒输出 `<i style="background:#a7ded8"></i>年末产能（万吨/年）`，SVG 顶部轴文字恒写「浅蓝=年末产能（万吨/年）　青=年度产量（万吨）」。
- 影响：非洲页图例出现一个图上不存在的「浅蓝=年末产能」色标与说明，误导用户以为有产能条可对照。
- 修复建议：myb_supplement 模式下列出单独图例（仅「青=年度产量」），或轴文字按 `mode` 分支；`usgsMybExtra` 行本身不画产能条是正确的（不造假 cap_value），但图例必须同步。

**A-M3　source_locator 播种按 region 遍历、按 source_id 去重覆盖，导致 IAI 来源摘录被「南美」口径串到非洲/大洋洲页**
- 文件:行：`scripts\phase1_migration.py:451-474`（`for reg_file in sorted(glob...)` + `reg_loc_map[(sid,'信源台账已核要点')]=quote_txt` + `ON CONFLICT(source_id,locator) DO UPDATE SET quote=excluded.quote`）
- 实测证据：
  - IAI 主 URL `international-aluminium.org/statistics/primary-aluminium-production/` 在 7 个地区 `source_register.json` 各有一条**地区专属** key_facts（africa=「CSV Africa 列重算…」、europe=「原铝定义…」、gcc=「CSV GCC 列…」、southAmerica=「South America Includes…」等）；
  - 该 URL 匹配到 `source` 表 2 行（id=35、id=41），`sorted(glob)` 按字母序最后处理 `southAmerica`，其 key_facts 覆盖前 6 个地区；
  - 实查 `source_locator` 两行 quote 均为 276 字「`South America Includes：Argentina, Brazil, Mexico…2024 全年 1,521 kt…`」；
  - 该 IAI 来源落在 `africa`、`oceania` 两个子页的 `sourceCards`（经 `os.supply.region.qualitative` 引用），故**非洲/大洋洲页的 IAI 来源卡显示的是南美口径摘录**。
- 影响：来源摘录与所在地区错配，属"串源"，破坏「就近来源卡」的可信度（仅影响 africa/oceania 两页、IAI 一条来源）。
- 修复建议：IAI 这类跨区共享 URL 的 key_facts 应在 region 维度合并/打标签（或每区各存一条 region 前缀 locator），不要在 `source_id` 唯一键上直接覆盖；或对跨区 URL 只保留地区无关的「原铝定义」型通用要点。

**A-M4　时间轴跨度被 2031/2038/2040 远期电力合同事件拉长，物理供给事件被压缩到左侧 0–14%**
- 文件:行：`scripts\build_region_v2_data.py:217`（`MIN(start_date)/MAX(end_date)`）；`web\os\region_v2.js:425-444`（`leftPct/widthPct`）
- 实测证据：
  - 大洋洲非股权事件跨度 `2024-01-01 .. 2040-12-31`（≈6209 天），其中 3 条远期电力合同：Bell Bay 续供至 2031、Tomago PPA 至 2038、Boyne 政府支持至 2040；
  - 按 `leftPct=(ts-t0)/spanMs*100`，2024–2026 的物理/电力事件 `leftPct` 仅约 0–14%，而 2031/2038/2040 三条把右端拉到 96%；单日事件 `widthPct` 被 `Math.max(...,1.5)` 钳到 1.5% 后与多年事件视觉上几乎无差；
  - 欧洲(至 2030)、北美(至 2030)、非洲(至 2031)亦被单条远期事件拉长比例尺，但程度较轻。
- 影响：大洋洲页时间轴视觉上被远期电力框架事件主导，真正 2024–2026 供给事件挤在一小段、日期位置难以区分。
- 修复建议：时间跨度剔除 `power_cost` 的远期合同续期类事件（或对 >N 年跨度用对数轴/分段轴），或对 `end_date` 超过数据截止年的事件标注"框架性远期、不参与比例尺"。

### LOW

**A-L1　影响账「带数值行数」依赖未由触发器强制的隐式不变式**
- 文件:行：`scripts\os_rule_views.py:397-408`（`COUNT(*) AS row_count`）；`scripts\build_region_v2_data.py:169-177`（items SQL 未过滤 `d.value IS NOT NULL`）；`web\os\region_v2.js:417`（表头「带数值行数」直读 `row_count`）
- 实测证据：当前 DB 内 `capImpact` 行 `value IS NULL AND tonnage_kind IS NOT NULL` 计 0 行（迁移后 tonnage_kind 只在 value 非空时赋值，`phase1_migration.py:506-507`），15 个 region×kind 组的 `row_count == COUNT(value) == items.length` 全部一致，**无实况错误**。
- 影响：属潜在健壮性缺口——触发器 `trg_p1_impact_tk_ins/upd` 仅约束「value 非空时必须合法 tonnage_kind」，**不禁止**「value 为 NULL 且 tonnage_kind 已填」，一旦未来手动插入此类行，`row_count`(含 NULL) 会与「带数值行数」标签及 `items` 明细发生分歧，而 `sum_value`(SUM 忽略 NULL) 也与之脱节。
- 修复建议：视图改 `COUNT(value) AS row_count`（对齐老视图 `v_os_cap_impact_summary.numeric_count`），items SQL 显式加 `AND d.value IS NOT NULL`；可在触发器补一条约束。

**A-L2　in_shell 提示在空值时显示「参考合计 — 万吨/年已含于现有装机」**
- 文件:行：`web\os\region_v2.js:339`
- 实测证据：`inShellRefSum` 仅亚洲除中(141.5)、北美(-1.0)有值，其余 5 区为 None；`fmt(None,1)` 返回 `'—'`，页面即渲染「装机内爬坡/项目内置换参考合计 **—** 万吨/年已含于现有装机或项目内，不再外推为新增」。
- 影响：空值区读起来自相矛盾（"合计 — 已含于…"），轻微误导。
- 修复建议：`inShellRefSum == null` 时改为「本区暂无装机内爬坡/项目内置换带吨数行」之类，不硬接"已含于"结论。

**A-L3　source_locator 摘录被截断到前 2 条 key_facts（59 个来源丢弃第 3 条起）**
- 文件:行：`scripts\phase1_migration.py:466`（`'\n'.join(str(x) for x in kf[:2])`）
- 实测证据：`data/raw/*/source_register.json` 中有 59 个来源 key_facts 条数 >2（USGS mcs2026-aluminum.pdf 达 9 条、IAI 3–5 条、Hydro/South32/SEC 多为 3–4 条），播种只保留 `kf[:2]`；135 条 quote 中 76 条含换行（即拼了 2 条）。
- 影响：单条摘录字面完整不截词（最长 661 字），但"已核要点"事实层面不完整；两条 key_facts 用 `\n` 拼合后经 `innerHTML` 渲染会被 HTML 折叠成空格连排，可读性略差。
- 修复建议：按需放宽到更多条或增加显式分隔符（如「·」/换行 `<br>`）；若刻意限 2 条，在前端注明「仅列前 2 条已核要点」。

---

## 核查无问题方向（方法与结论）

1. **卡4/影响账/规划图措辞无诱导加总**：`region_v2.js:117-121,307,418` 分别写明「非全量净额」「另列跟踪不叠加」「两类独立显示不相加」「本表只有 6 行、刻意不提供跨组总计」；`impactByKind` 恒为 `TK_ORDER` 6 行、tbody 恰好 6 行、无跨组总计，实跑确认。
2. **USGS `e` 标签与 `scope_basis` 一致**：`v_os_usgs_year_best.is_estimate = (scope_basis IN ('usgs_est','usgs_myb_est') THEN 1 ELSE 0)`，故 `usgs_myb_reported→0`、`usgs_myb_est→1`；非洲 5 国实查 CM/MZ/ZA→`2024`、EG/GH→`2024e`，标签正确。
3. **影响账 row_count 与 items.length 当前无矛盾**：见 A-L1，15 组全部 `row_count==COUNT(value)==items.length`，无 NULL 值混入明细。
4. **tblEvents 完整包含未截断事件**：`supply_event` category 仅 4 类（physical_supply 83 / power_cost 17 / policy_regulation 15 / ownership_business 16），非股权 115 条全部落入三泳道（各区域 `三泳道合计==非股权总数` 一致=True），无 category 落空丢失；`tblEvents` 由三泳道全量 `allEv` 生成，`slice(0,24)` 未触发（最大泳道 gcc 物理 21 项）。
5. **locator_id 未假关联**：`datapoint.locator_id`、`supply_event.locator_id` 非 NULL 行数均为 0，来源摘录只走 `source_locator` 表、未在 datapoint 上伪造定位。
6. **source_id 确属 url**：播种用精确 URL 匹配 `SELECT id FROM source WHERE url=?`，未出现跨 URL 串源（A-M3 的错配是"同 URL 多地区 key_facts 覆盖"，非 URL 错配）。
7. **overview tblContrib 正确**：`build_overview_contrib` 按 `ABS(value) DESC` 取前 14 行、`value IS NOT NULL AND tonnage_kind IS NOT NULL`，23 行带值中前 14 正确，`tonnage_label` 中文标签与 `TK_LABEL` 一致。
8. **7 子页 script 已切 region_v2.js、region.js 保留**：`europe/gcc/asiaExCn/northAmerica/southAmerica/africa/oceania.html` 第 148 行均为 `<script src="region_v2.js">`，`web\os\region.js` 仍在（回滚可用）。

## 数据契约要点速查（供复现）

- `al.db` 副本：`C:\Users\diver\AppData\Local\Temp\phase3_reviews\a_work\al.db`（约 1.96 MB）
- 导出产物：`C:\Users\diver\AppData\Local\Temp\phase3_reviews\a_work\out.js`
- 取证脚本：`C:\Users\diver\AppData\Local\Temp\phase3_reviews\a_work\evidence*.py`、`inspect_out.py`
