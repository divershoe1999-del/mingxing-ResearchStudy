# Phase 2 独立只读审核报告 A（SQL 与口径）

审核人：DeepSeek Harness（独立只读审核员 A）
审核对象：`C:\Users\diver\Desktop\行业研究学习\数据库\`（只读，未改动任何仓库文件）
复核方法：全部 SQL 走 `sqlite3.connect('file:.../al.db?mode=ro', uri=True)` + `PRAGMA query_only=ON`；变异测试全部在 `C:\Users\diver\AppData\Local\Temp\phase2_reviews\a_work\` 的副本上执行；导出器用 `--db <真实库> --out <临时目录>` 只读运行。

---

## 总体结论：**有条件通过（需修指定项）**

Phase 2 规则视图与导出层改版的主体正确：旧 10 个视图除 `v_os_usgs_compare` 外**逐字节未变**，防 planCap 双算、28 组小计等价锁、迁移幂等、视图创建顺序均成立。但存在 **1 个 HIGH（USGS 对照视图「全局 MAX 共同年」在部分国家换年时会静默丢行/塌缩为单国）**、**2 个 MEDIUM（导出器 NULL 月崩溃、`v_os_fact_candidate` 把数值型产量指引误归为定性）**，以及若干 LOW 待修。现数据（全部 USGS=2025）未触发 HIGH，故判「有条件通过」。

---

## 发现清单

### HIGH-1　`v_os_usgs_compare` / `v_os_usgs_compare_year` 用「全局 MAX 共同年」配对，部分国家换年即丢行/塌缩
- 位置：`os_rules.sql:271-296`（`v_os_usgs_compare`）、`os_rules.sql:435-451`（`v_os_usgs_compare_year`）；源文件 `scripts/os_rule_views.py:175-202`、`358-376`。
- 根因：`common_y` 取的是**全库单一** `MAX(substr(...))`，而不是按 `country_code` 各自取「最近共同年」。
- 实测证据（临时副本变异，US source_id=42，US 2025 out=66.0 / cap=131.0）：
  - 场景 A「US 新增 2026 产量、保留 2025 产量、产能仍 2025」：视图仍 11 行，正确回退 2025。
  - 场景 B「US 的 2025 产量被 2026 替换（删 2025 加 2026）、产能仍 2025」：**仅 10 行，US 被静默丢弃**。
  - 场景 C「US 产能+产量同时滚到 2026，其余 10 国仍 2025」：**只剩 1 行（US），其余 10 国全部被丢**，`comparison_year` 跳到 2026。
- 影响：当前 11 国均为 2025，不触发（实测 11 行、`comparison_year=2025` 正确）。但 Phase 3 一旦 USGS 换版、部分国家先到位（或某国旧年行被替换），页面会**静默丢国家**或**只剩一国**，直接违背「去写死年份」的稳健性目标。
- 建议：改为按 `country_code` 分组取各自最近共同年（相关子查询/窗口函数），并对「某国无共同年」显式输出 NULL 行而非整体丢弃。

### MEDIUM-1　`build_os_view.py` 对当月 NULL/缺月无防护，shock 模块崩溃
- 位置：`scripts/build_os_view.py:270`（`'y26': m_all[per_c]['gcc']` 无 None 防护）、`279-282`（`g_min_idx = min(..., key=lambda i: gcc_series[i]['y26'])`）。
- 实测证据：临时副本将 `2026-06` gcc 月值置 NULL 后运行导出器，返回码 1，报错：
  `TypeError: '<' not supported between instances of 'NoneType' and 'float'`（第 279 行 `g_min_idx`）。
  （对照：把**上年** 2025-06 gcc 置 NULL 则导出器正常返回 0，因为 min/max 只用 `y26`，`y25` 有 `if per_p in m_all else None` 守卫。）
- 影响：IAI 修订/抽回某月数据（真实发生过）会导致重建流水线崩溃，而非降级显示。
- 建议：`gcc_series/af_series` 的 `y26` 加 `if per_c in m_all and m_all[per_c][slug] is not None else None`，min/max 前过滤 None。

### MEDIUM-2　`v_os_fact_candidate` 把数值型 `guidanceOutput` 误归为 `qualitative_or_note`
- 位置：`scripts/os_rule_views.py:427-448`（`white_list_bucket` 的 CASE 无 `guidanceOutput` / `measure_kind='guidance'` 分支）。
- 实测证据：3 行数值型产量指引全部落入 `qualitative_or_note`：
  - dp_id=1419，value=95.0 万吨；dp_id=1525，value=14.0；dp_id=1566，value=72.0。
  - 全库 `measure_kind='guidance'` 共 5 行（3 数值 + 2 定性）全部 `white_list_bucket='qualitative_or_note'`。
- 冲突点：Phase 0 审计（`audit_phase0_inventory.py:314-316`）给 `guidanceOutput` 的 `proposed_bucket` 是 `B5_企业产量指引(guidanceOutput)`，与视图白名单分类不一致。
- 影响：Phase 3 若按 `white_list_bucket` 分桶，会把数值型指引当成「定性/注记」，破坏与 Phase 0 白名单的对应关系。
- 建议：增补 `WHEN d.metric_id='os.supply.region.guidanceOutput' THEN 'guidance_output'`（或 `WHEN d.measure_kind='guidance'`）。

### MEDIUM-3　KPI 绑定 26/28，2 个 KPI 静默回退模板静态值
- 位置：`scripts/build_os_view.py:637-644`（europe 分支）。
- 实测证据：导出器 `meta.kpiBoundCount=26`、`kpiTotalCount=28`。欧洲区 `kpis[1]`（"Alcoa 欧洲四厂在产产能 87.4"）**没有任何绑定代码分支**；`kpis[3]`（"俄铝 5 万吨尾单豁免到期 2026-12-31"）的 `r_dt` 查询（`extra_json LIKE '%豁免%' AND period GLOB '20xx-xx-xx'`）**实跑返回 0 行**。二者都退回 `data/phase2_template_seed.json` 的静态值。
- 影响：这两个 KPI 不随库更新；方案 A 允许保留卡 1–4 绑定模板，但这两处是「无告警的静默 fallback」，与导出器宣称的「全部动态」不符。
- 建议：未绑定 KPI 至少打告警（或 `meta` 中列出未绑定项），或显式标注为静态模板值。

### LOW-1　`v_os_usgs_year_best` 用 `s.pub_date DESC` 文本排序作 tiebreaker 不可靠
- 位置：`scripts/os_rule_views.py:346-347`。
- 实测证据：`source.pub_date` 实测大量非 ISO 文本（`'2026Q3 季报（对应期末 2026-09-30）'`、`'2026-08'`、`'官网现行（2026-12-28 核读）'`、`None` 等）；`usgs_myb_est` 三条来源 pub_date 为 `'2026-08'`/`None`。文本 DESC 排序不保证时间语义。当前 `(series_kind,country_code,year_key)` 并列数为 0（未触发），但属隐患。
- 建议：tiebreaker 改用 `u.dp_id DESC`（已是次 tiebreaker）或对 pub_date 做规范化日期再排序。

### LOW-2　`v_os_review_due` 内嵌 `date('now')`，结果依赖查询时点
- 位置：`scripts/os_rule_views.py:408-424`。
- 实测证据：视图用 `date('now')`（本环境实测返回 `2026-12-29`），`julianday(se.end_date)-julianday(date('now'))` 随查询日推后而变化；当前产出 `overdue_event_window=90`、`project_target_window=3`、`policy_due_or_check=0`。
- 影响：非确定性（review-due 场景可接受，但与「规则视图应为库内确定性派生」定位略有张力）。
- 建议：如需确定性，把 now 改为参数化或固定 asof。

### LOW-3　导出器仍残留年份字面量（`record_type='usgs_mcs2026'`、`nbs2025` 键），verify 的「0 硬编码」声明不完整
- 位置：`scripts/build_os_view.py:331`（`'nbs2025'`/`'nbs2025Text'`）、`:463`（`record_type='usgs_mcs2026'`）。
- 证据：`verify_phase2_rules.py:39-41` 用 `prev_ch.isalpha()` 豁免了标识符内的 `2026`/`2025`，因此 `exporterHardcodeYearLiterals=0` 的结论**不包含**这两处。backup 版 `build_os_view.py:286/401` 已有同类写法（Phase 2 前即存在），Phase 2 未新增但「写死年份清零」声明偏乐观。
- 建议：把声明改为「无独立年份字面量（标识符/record_type 值内年份除外）」，或将 `record_type` 改为不含年份的语义标签。

---

## 已核查未发现错误（附核查方法）

1. **planCap 与 capImpact 双算**：`v_os_event_ledger` 的 `ev_t` 只 `WHERE metric_id='os.supply.region.capImpact'`。实测 `SUM(value_sum)=499.54` 恰等于 capImpact 23 行带值总和，planCap 总 889.4 **未混入**（独立复算与 `verify_phase2_rules.py` 一致）。每事件至多 1 个 `tonnage_kind`（多类事件数=0），下游 `SUM(value_sum)` 安全；但 `COUNT(*)` 计的是（事件,类别）行、`DISTINCT event_id` 会去重，Phase 3 直接 `COUNT` 事件数时需注意（视图语义已注明）。
2. **旧视图是否被改坏**：`difflib` 对比 `os_rules.sql` 与 backup `phase2_20261229_153815/os_rules.sql`，10 个旧视图除 `v_os_usgs_compare` 外全部 IDENTICAL，无视图被删除；9 个新视图全部为新增。
3. **`v_os_country_cap` 白名单**：32 行与 `datapoint WHERE builtCap+curCap+usable=1` 逐行一致（32 国 32 行），未混入 `usgsCompare`/`operatingCap`/`planCap`。
4. **窗口与完整性**：`v_os_iai_window_totals` 的 `cur_ytd`（2026，11 个月）、`last_full_year`（2025，12 个月）、`last_12m`（12 个月）边界正确；`expected_months=cur_max-cur_min+1`、`cur_months` 按非空单元格计数，2 月场景（需 Jan+Feb 双非空）不会误判完整；11/11 区域 `cur_ytd` 均 `is_complete=1`。
5. **m_cum SQL 全量累计 vs Python 同比**：`cum` 恒显示（SQL 相关子查询全量累计）、`cumYoy` 由 `window_complete`（非空单元格数==upto）守卫置 None，语义自洽、无矛盾；仅当中途某月 NULL 时 `cum` 会静默少加（当前 2019–2026 无缺月，且会置 `cumYoy=None` 提示）。
6. **迁移/触发器/视图顺序**：`schema.sql:244-325` 已含 Phase 1 六表与新增列（`datapoint.asset_id/event_id/tonnage_kind/series_key/locator_id`、`source.last_checked_on/http_status`、`viewpoint.window_*`），`build_db.py:60` 的 `RV.apply_to` 在其后执行，9 个新视图**不会遇到「表不存在」**；`region_module` 模板种子用 `INSERT ... ON CONFLICT(region_code,slot) DO UPDATE` 幂等；5 对 `trg_p1_*` 触发器成对（INS+UPD）。
7. **无吨数政策不漏报**：变异测试把无吨数政策事件改早日期后能进入 `v_os_review_due`（`overdue_event_window` 命中），NULL 吨数政策不因缺数值漏报。
8. **国家-区域一致性**：`datapoint` 与国家维表 region_code 错配 0 行。
9. **`v_os_usgs_compare`（改写）与 `v_os_usgs_compare_year`（新增）一致性**：两视图当前 11 行、逐国 out/cap 数值一致（0 差异）、`comparison_year=2025`，与旧硬编码 `'2025'` 版结果一致。

---

## 审核数字速览
- 旧视图 IDENTICAL：10/10（除 `v_os_usgs_compare`）；新视图新增：9。
- `v_os_event_ledger`：131 行（全事件），23 行带 `value_sum`，`SUM(value_sum)=499.54` = capImpact 带值总和；planCap=889.4 未混入。
- `v_os_fact_candidate`：280 行，无 NULL bucket；但 3 行 `guidanceOutput` 误归 `qualitative_or_note`。
- `v_os_country_cap`：32 行 = 32 国；`in_country_cap_sum`=32。
- IAI 月度：2019–2025 各 12 个月、2026 为 11 个月，无缺月。
- 导出器：真实库只读运行成功（returncode 0）；`kpiBoundCount=26/28`。
