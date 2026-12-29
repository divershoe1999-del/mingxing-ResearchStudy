# Phase 2 独立审核报告 B：基线差异与硬编码清零核查

审核人：独立只读审核员 B（与实施者相互独立，全部结论基于自行实测）
审核日期：2026-12-29
仓库状态：只读核查，未修改仓库任何文件；SQL 全部经 `mode=ro` + `PRAGMA query_only=ON` 执行；临时产物仅写入 `Temp\phase2_reviews\`。

## 总体结论：**有条件通过（需修指定项）**

数值基线零回归属实（递归 diff 0 处数值变化），审批单第四/五节数字与 SQL 逐行一致，模板入库完整。但「硬编码清零」不彻底：总览月度年份按钮组 `osYearSeg` 仍是静态 HTML（跨年滚动即错位），事件标记去重逻辑吞掉了 ② Mozal 标记，另有 1 处显示格式回归与 3 类运行时生效的写死文案。必修 HIGH 两项后方可签批。

---

## 发现清单

### BLOCKER
无。

### HIGH

**H1. 总览月度图年份按钮组 `osYearSeg` 仍是静态 HTML，跨年滚动即失效**
- 位置：`web/os.html:146-148`（静态按钮 `2026(on)/2025/2024/对比`）、`web/os.html:855-861`（点击处理器读 `b.dataset.y`）；`dynamicStaticLabels()`（`web/os.html:816-849`）只重建了 `osGeoYearSeg`，未覆盖 `osYearSeg`。
- 实测证据：`grep 2026 web/os.html` 命中 146 行静态按钮；`dynamicStaticLabels` 全文确认无 `osYearSeg` 引用。实施者自己的 `data/phase2_roll_tests.json` 已模拟 `roll_next_year_test`（lastPeriod=2027-01、curYear=2027）——该场景下 `OS_YEAR` 初始化为 "2027"（os.html:555 动态），图表首屏画 2027 数据，但按钮组仍是 2026/2025/2024 且 2026 带 `class="on"`，高亮与内容错位，且无任何按钮可切回 2027。
- 影响：Phase 2 方案 A 核心目标「窗口随数据滚动」在 2027 年 1 月数据入库时即在总览页月度图破功；审批单第二节未披露此残留。
- 建议：`dynamicStaticLabels()` 内按 `Object.keys(D.monthly.years)` 动态重建 `osYearSeg` 年份按钮（保留 `data-y="cmp"` 对比钮），`.on` 初始态跟随 `OS_YEAR`。

**H2. shock 事件竖线标记的同月去重逻辑吞掉 ②（Mozal 标记消失）**
- 位置：`scripts/build_os_view.py:307-317`（`if mm in used_months and len(markers_raw) > 1: continue`）。
- 实测证据：只读查询候选事件（2026 窗口、realized_delta/snapshot_shock、day 精度）共 4 条：EGA -150.0（03-28）、Mozal -58.0（03-15）、Alba -30.84（03-15）、Qatalum -25.92（03-12），全部在 3 月。去重后 `overview.shock.markers` 只剩 1 条（EGA，m=3）。旧版（备份 `web__os.html:196,678-682`）固定渲染 ① Mozal ② EGA 两个标记，且旧代码已用 `xE2 = cx(3)+step*0.42` 横向错开，并不存在「重叠」问题；代码注释写「取不同月份**优先**」，实现却是同月永不回退。
- 影响：非洲曲线对应的 Mozal 停产事件在图上失去锚点，与 shock 读数[2]（非洲段）互相失联；标记数 2→1 属未披露的页面行为变化（审批单第二节只说「按真实 start_date 月份定位」，未说会少一个）。
- 建议：同月时沿用旧版横向偏移并列（`(i%2)*step*0.42` 已在渲染端支持），不要丢弃次大事件。

### MEDIUM

**M3. `shock.reading[0]` 格式回归："2567.8000 万吨"（4 位小数）**
- 位置：`scripts/build_os_view.py:288`，`fmt(ytd_cur['overseas_total'], 4)`；导出值见 `web/data/os_view.js` `overview.shock.reading[0]`。
- 实测证据：旧版文本为 "2567.8 万吨"，现版为 "2567.8000 万吨"（递归 diff 实测）；SQL `v_os_iai_window_totals` overseas_total cur=2567.8 ✓，数值本身正确，仅显示层。同比 -5.8% 与 SQL -5.83 一致。
- 建议：改 `fmt(..., 1)`。

**M4. DB 模板 payload 内写死窗口文案被原样透传，门禁扫不到**
- (a) `region_module '_tpl_overview'/main` 的 `regionalAnnualMeta.note` 含「未完整年（2026 仅 1—11 月）」，`build_os_view.py:366` 原样透传为 `overview.regionalAnnual.note`，`web/os.html:490` 显示在年度全表下方。跨年即过期。
- (b) 4 个子页模板 `texts.monthlyTitle` 写死「（2025-01—2026-11）」：northAmerica、southAmerica、africa、oceania（实测导出 `os_view.js` 各 `regions.*.texts.monthlyTitle`），`web/os/region.js:484-486` 以 textContent 应用，运行时生效。gcc/asiaExCn 的 monthlyTitle 无年份（好榜样）。europe 的 texts 无 monthlyTitle，静态占位也无年份，巧合安全。
- 证据：`verify_phase2_rules.py:29-44` 的年份字面量门禁只扫 `build_os_view.py` 源码，DB 模板 payload 与 HTML 静态占位均不在扫描面内——系统性盲区，这也是本批 MEDIUM 能穿透「全绿」的原因。
- 建议：monthlyTitle 由导出器按窗口生成（参照 `monthlyNote`，build_os_view.py:711 已是动态）；`regionalAnnualMeta.note` 的窗口子句参数化；门禁增加对 `region_module.payload_ref` 的窗口性年份字面量扫描（白名单放行事件日期/来源发布日期等史实字段）。

**M5. 七个子页 `monthlyLegend` 静态写死「2025 月度产量 / 2026 月度产量」，无任何 JS 覆盖**
- 位置：`web/os/*.html:79`（7/7 页同，如 `web/os/gcc.html:79`）；`region.js` 未调用 `setLegend('monthlyLegend', …)`，`texts` 也无此键（实测全部 7 区域 texts 键清单）。而柱色逻辑 `region.js:189-190` 已按序列最后一期年份动态着色。
- 影响：滚动到 2027 后浅色柱=2026、深色柱=2027，图例仍写 2025/2026，必错位。
- 建议：导出器生成月度图例文本（或 region.js 按 `ms` 首末期年份动态 setLegend）。

### LOW

- **L6** `web/os.html:187,202` 两个 svg `aria-label` 写死「2026 年」「2026 年 1-11 月」，无 JS 更新（无障碍文本，不影响视觉）。
- **L7** 命名债：shock/delta 渲染仍用属性名 `d.y25/d.y26`（`web/os.html:657-688`）、`r.ytd25/r.ytd26`（`web/os.html:732,778`），语义已是「上年/今年」，功能正确但误导后续维护；`warnValues` 残留键 `nbs2025/nbs2025Text`（`build_os_view.py:331`）在新版 `osChinaBox` 中已无消费者，且 `nbs2025Text` 千分位丢失（"4,501.6"→"4501.6"，死字段无显示影响）。
- **L8** 既有遗留写死（备份对比确认 Phase 2 未改动、非本次引入）：年度图 `maxV=3500` 与同比轴 −10~+12（`web/os.html:519,521`）、月度图网格步长 10（`web/os.html:572`）、`region.js:310` 电价轴 `maxV=180`、`region.js:225/254/481` 死兜底文案含 2025/2026/2025e（仅数据缺失时触发）。
- **L9** `web/os/region.js` 整文件行尾由 LF 变为 CRLF（全文 diff 噪音来源），无功能影响；旧模板 `web/os/data/regions.js` 仍在仓库但已无任何页面引用（`verify_web.js:96` 有 OS_REGIONS 未加载断言兜底）。
- **L10** shock 读数[2]「最低 8.6 万吨（9月）」：9 月与 11 月实测同为 8.6，取首个最低月为真但可注明并列，免误读。

---

## 查无问题项（实测证据摘要）

1. **前后 `os_view.js` 递归 diff**（自写 Python 全树对比，非实施者摘要）：共 62 处差异——**0 处数值变化、0 处键删除**；新增键全部为 Phase 2 预留字段（`windows`、`usgsComparison`、`usgsComparisonYear`、`reviewDueCount`、`meta.phase2`、`regionsYtd.*PeriodLabel`、`shock.markers/curYear/prevYear/upto`、`warnValues.lastPeriod/curYear/nbsFullYear/fullYear`、`source.pub`、各区域 `impactByKind/usgsOutYearLabel/usgsAxisNote` 等）。字符串变化共 24 处，逐条核过均为审批单第二节披露的动态化/去叙事化改写。Temp 目录 `os_view_before_phase2.js` 与仓库备份 `web__data__os_view.js` 同尺寸（438,963 字节）内容一致。
2. **outCaliber 同比精度修正与 SQL 一致**：`v_os_iai_window_totals.yoy_pct` 实测 gcc=-30.26、northAmerica=-0.64、oceania=2.45、southAmerica=0.28、africa=-27.06、europe=5.92，与六处文本修订逐字相符；asiaExCn 文本未改（2.5 本就精确）。属审批单披露的纯舍入修正。
3. **shock 读数算术核验**（对 `v_os_iai_monthly_yoy`）：GCC 最低 27.4（4月）/最高 49.9（1月）/最新 36.8、当月同比 -27.6%、36.8/49.9=73.7% ✓；非洲最低 8.6（9月）/最高 13.2（1月）/最新 8.6、同比 -35.3%、8.6/13.2=65.2% ✓。标记 ① EGA `2026-03-28`、m=3 月份与事件归属正确，无张冠李戴、无重复。`regionsYtd.note` 的 −159.0 闭合与 `delta_overseas_ex_unrep` 一致。
4. **审批单第四/五节 vs SQL**：`v_os_event_impact_by_kind` 15 行与审批单第五节区域矩阵逐格一致；第四节六类合计 realized_delta −49.1 / ongoing_nominal 107.9 / stock_base −43.7 / snapshot_shock −206.76 / in_shell 140.5 / conditional_future 550.7 全部吻合。交叉流量表 15 行闭合到 23 行带值 capImpact、总额 499.54 万吨/年（23 个 datapoint id 逐个核对值/tonnage_kind/region 全对，含 Inola 1496=75.0 归 US）。`in_shell` 140.5 = 141.5（BALCO 43.5 + KAI 50 + HCAI 48）+ Arvida 置换（+16/−17）两腿并列，自述自洽；`ongoing_nominal` 107.9 = 扩建 97.4 + 复产 7.5/3.0，审批单已披露「在建/扩建与存量复产合并名义规模、按子标签分行展示」，披露充分。
5. **基线锚点**：2025 七区域和 2705.9、unrep 275.4、海外含未报告 2981.3、2026 1—11 `overseas_ex_unrep`=2315.8，与 `v_os_iai_period`/`v_os_iai_window_totals` 实测一致。
6. **USGS 对照**：`overview.usgsComparison` 11 行与 `v_os_usgs_compare_year` 完全一致（含 comparison_year=2025、AE/US 等各国 out/cap 与 dp_id）；`usgsOutYearLabel="2025e"` 同源生成。
7. **模板入库完整性**：`phase2_template_seed.json` ↔ 库内 `region_module.payload_ref` 逐叶 0 差异（overview + 7 区域）；seed ↔ 旧 `regions.js`（git HEAD 提取）非数值叶路径 0 缺失；旧 `os.js` 元信息字段全部留存在 seed 的 `monthlyMeta/annualMeta/regionalAnnualMeta/regionCols` 下（初查 537 个「缺失」叶全部是 SQL 数据字段——monthly.years/annual.points/monthlyLong 等，属设计内由视图供给）。`phase1_migration.py:432-448` 种子段幂等（ON CONFLICT DO UPDATE），`build_db.py:827` 调 `apply_phase1`，全新重建可稳定生成模板行；导出对模板字段零非预期丢失（diff 无删除键）。
8. **总览交互安全性**：`osGeoYearSeg` 动态重建后事件绑定安全——监听器代理在父容器（`web/os.html:862-866`），innerHTML 重写不影响，`class="on"` 由生成逻辑（846 行）与 `setGeoYear`（503 行）双重维护；中国入图/时间轴滑块/含中饼图代码路径未变。本人只读复跑 `node scripts/verify_web.js`：TOTAL -> ALL PAGES PASSED。
9. **校验脚本适配评估（隐患等级）**：`verify_step3_single_source.py` 写死 2025/2026/23 个月/2026-11/`worldByIdx[7]`（行 81,94,181,286-297,318-355,380-444）——滚动后属「响亮失败」（fail-closed），隐患中低，建议每次数据滚动时同步更新；`verify_web.js:106-107` 的年份表只是合成点击输入、不断言渲染后的按钮文案，对 H1 按钮错位与 M5 图例错位均不可见（掩盖型，隐患中）；`verify_phase2_rules.py` 源码门禁设计良好（含 Temp 副本变异测试），但覆盖面不含 DB 模板 payload 与 HTML 静态占位（见 M4/M5）。
10. **事件标记数据面**：标记 ① 选取逻辑（窗口内 realized/snapshot 最大 |吨数|）结果正确；问题仅在 H2 的去重丢第二条。

## 修改优先级建议

- 签批前必修：H1（osYearSeg 动态化）、H2（同月标记并列而非丢弃）。
- 建议同批修复（均为小改动）：M3（fmt 1 位小数）、M4（monthlyTitle×4 + regionalAnnualMeta.note 参数化）、M5（monthlyLegend 动态化）。
- LOW 各条可随 Phase 3 一并清理。
