# 海外看板改版 Phase 1 迁移与验证报告

> 执行时间：2026-12-29。执行人：协调者（Kimi），受 Q 直接委托按修正定稿执行。
> 依据：《海外看板改版_02_设计方案草案.md》（v2，Q1=A / Q2=B / Q3=A / Q4=A 已确认）、《海外看板改版_Phase0只读审计报告.md》、Q 审阅 Phase 0 后确认的修正清单。
> **Phase 1 范围**：底层库新增表/可空列、确定性 ETL 与回填、国码修正、成对触发器启用及等价锁/变异验证。**不改网页外观、不改任何 SQL 规则视图定义、不改导出器输出内容**；Phase 2（新规则视图与 `build_os_view.py` 去硬编码）尚未开始。

---

## 一、备份与可回滚性

- 迁移前完整备份目录：`数据库/data/backups/phase1_20261229_152005/`（含 `al.db` 整库、`web/` 全目录、`schema.sql`、`os_rules.sql`、`build_db.py`、`build_os_view.py` 以及 26 个文件的迁移前 SHA-256 清单 `pre_phase1_sha256.json`）。
- 最近一次备份指针：`数据库/data/backups/latest_phase1_backup.json`。
- 当前正式库迁移后 SHA-256：`a0b8c52869bcc721ab0587ce8ec563119cb0b5d7fdfb48c1318c2350e74f0b46`（迁移过程中采用事务执行，任何断言失败自动整体回滚；正式库在变异测试与既有校验脚本运行前后 SHA-256 均保持不变）。
- **回滚方法**：停机未写新数据的场景下，直接用备份目录中的 `al.db`、`schema.sql` 和 `web/` 覆盖回对应位置即可完整回到 Phase 0 状态。

---

## 二、如何保证以后 `build_db.py` 重建不丢数据

项目 `scripts/build_db.py` 每次会**删除并重建 `al.db`**（从 `schema.sql` + `regions.js` + `cn.js` 等数据源重建），因此只在 `al.db` 上手工 `UPDATE` 会在下次重建时全部丢失。本次 Phase 1 做了完整的双路径一致化处理：

1. **`数据库/schema.sql`**：
   - 6 张既有表结构全部保留，仅追加可空列（`source` +2 列、`datapoint` +5 列、`viewpoint` +5 列），所有 INSERT 语句原本均使用显式列名，完全兼容；
   - 新增 6 张表：`country`、`asset`、`source_locator`、`supply_event`、`region_module`、`asset_alias`（迁移审计表），以及 5 个新外键索引。
   - 新触发器**不放在 `schema.sql` 前置建库段**，而是在回填完成后由迁移模块统一创建，避免卡死 `build_db.py` 批量插入与自检。
2. **新增 `数据库/scripts/phase1_plan.py`**：纯规则映射数据（全部按稳定的 `fact_key` 锚定而非自增 ID），包含 23 行 `tonnage_kind` 最终映射、24 行国码修正、电价国码规则、12 对 `planCap` 配对、资产种子与事件元数据覆写。
3. **新增 `数据库/scripts/phase1_migration.py`**：封装幂等建表/补列（`ensure_schema`）、确定性回填（`apply_phase1`）、5 对 INSERT+UPDATE 成对触发器（`_install_triggers`）、硬门禁断言（`_verify_gates`）与 Temp 副本变异测试（`run_mutation_tests`）。
4. **`数据库/scripts/build_db.py`**：在全部数据插入和原有自检回滚完成之后（`# 6. 输出统计` 之前），调用 `P1M.apply_phase1(conn, write_report=True)` 并提交。因此以后正常跑 `rebuild_overseas_pipeline.py` 全新重建数据库时，Phase 1 的表、列、回填、映射、触发器全部自动重现。

**双路径一致性实证**：对「直接迁移现有库」与「`rebuild_overseas_pipeline.py` 全新重建库」两份结果做全部 12 张表逐行全列内容比对，**结果完全一致**。

---

## 三、落库后的表、列与行数结果

### 新增表数据规模（现库基础表 6 → 12，视图仍保持 14 不变）

| 表 | 行数 | 说明 |
|---|---:|---|
| `country` | 26 | 当前海外/中国引用到的国家字典（`code/name_zh/name_en/region_code/in_eu` 等），无 `iai_col`、无 `unrep` 混入；`region_code` CHECK 含 `'cn'`；伊朗 `IR` 按 IAI 归属为 `asiaExCn`（不放在海湾 `gcc`） |
| `asset` | 21 | **零产能数值列**：全部为人工确认的单一物理厂或单一项目（如 Mozal、Al Taweelah、Qatalum、Alba、Slovalco、Inola 项目等）；国家汇总合成行未伪造成单厂资产 |
| `supply_event` | 131 | **零吨数列**：由 52 行 `capImpact`、77 个独立时间线事件、2 个非配对 `planCap` 按确定性规则聚合生成（含 Inola 三行合并为一个 `EVT_INOLA`）；日期全部规范为 `start_date/end_date`（含尾日）+ `date_precision`，无 `-01` 伪造季首 |
| `region_module` | 7 | 默认 `region_code='*'` 的 7 个骨架槽位配置，供 Phase 3 `region_v2.js` 挂载 |
| `asset_alias` | 54 | 原始公司/项目字符串对照表：`confirmed=1` 共 10 条（仅限单厂直接对应），其余 44 条多厂合成/跨国字符串保守标 `confirmed=0` 不静默绑厂 |
| `source_locator` | **0** | 表已建好，但 Phase 1 **不编造页码/摘录**，故行数为 0；`datapoint.locator_id` 与 `supply_event.locator_id` 暂保持 NULL，待 Phase 2/3 按真实核到的原文页码摘录补录 |

### `datapoint` 回填统计（总数保持 1718 行不变，`os.supply.region.*` 仍 280 行）

- `tonnage_kind`：仅 **23 行带数值 `capImpact`** 有值，其余 1695 行（含全部 `planCap` 与无吨数 `capImpact`）保持 NULL。
- `event_id`：144 行非空（52 行 `capImpact` **100% 已关联事件**，12 行配对 `planCap` 与其共挂同一事件实现一处展示、另有事件/规划行关联；共挂后 SUM 吨数时必须过滤 `metric_id='os.supply.region.capImpact'`）。
- `asset_id`：35 行非空（全部为已确认单厂/单项目的 `capImpact` 或配对 `planCap` 行，且行 `country_code` 与资产厂址国 100% 一致）。
- `series_key`：32 行非空（`usgs_cap:<CC>:<yr>` 用于 USGS 年末产能、`usgs_out:<CC>:<yr>` 用于 USGS 产量，财年如 `FY2024` 单独保留前缀不与日历年混淆；`fact_key` 保持全表唯一）。
- `locator_id`：Phase 1 全部为 NULL（原因同上，不伪造定位）。

### 最终 `tonnage_kind` 分布（已替换 Kimi 原提案并写入 Phase 0 产物）

| `tonnage_kind` | 行数 | 数值合计（万吨/年） | 包含 id 与说明 |
|---|---:|---:|---|
| `realized_delta` | **2** | **−49.1** | ids **`1570`（Mozal −58）、`1379`（Alcoa +8.9）**。仅作「已核在产已兑现子集」展示，不冒充全量净影响 |
| `ongoing_nominal` | 4 | 107.9 | `1376, 1467, 1468, 1593`（新建扩建 60/37.4 与存量复产 7.5/3.0 并存，展示时按 `sub_label` 分两行标签） |
| `stock_base` | **2** | **−43.7** | `1380`（−18.5 闲置基数）+ `1500`（−25.2 Hawesville **闲置产能永久退出**，原 Kimi 提案误归 `realized_delta`，已按 Q 确认改 `stock_base` 并从可重启闲置中扣除） |
| `snapshot_shock` | 3 | −206.76 | `1424, 1425, 1426`（Alba −30.84、EGA −150、Qatalum −25.92 时点冲击规模） |
| `in_shell` | 5 | 140.5 | `1472, 1473, 1474, 1497, 1498`（装机内爬坡与 AP60/Arvida 置换 +16/−17 两腿，展示时两腿并列） |
| `conditional_future` | 7 | 550.7 | `1377, 1378, 1427, 1469, 1470, 1496, 1529` |
| NULL | 29 | — | 无精确吨数 `capImpact` 行（进时间轴不进吨数小计）；`planCap` 另全部 NULL |

- 展示子标签（`restart_idle` / `new_build` / `swap_leg_add` / `permanent_idle_exit` 等 23 行）已保存至 `数据库/data/phase1_sub_labels_for_ui.json`，供 Phase 3 UI 分列展示；**刻意未写入 `extra_json`**，以保证现有 `os_view.js` 与页面零变化。

### 国码与 `entity_level` 清洗结果

- **24 行 `country_code` 修正/回填**（逐项明细见 `data/phase1_migration_report.json` 的 `country_fixes`）：
  - `1385/1389/1397` CBAM 去 `BR` 改 `NULL`（事件 `jurisdiction_scope='eu'`）；`1535` 美国关税行改 `NULL`（事件 origin=`US`）；
  - `1531` 由误填 `MZ` 改 **`BR`**（`region_code` 保持 `southAmerica`，Alumar 在巴西且正文不含 Mozal）、`1539` 改 `NULL` 并保持 `southAmerica`——**纠正了 Phase 0 报告原建议「改回 africa」的错误**；
  - `1541→VE`、`1542/1547→BR`（替代原置 NULL 建议）；`1436`（巴林 Alba 遇袭）`IR→BH`；`1496` 与关联 `1511` Inola 由股东国 `AE` 改为物理厂址国 `US`（事件 origin=`AE`）；`1386/1393`（法国 Dunkerque 股权事件）受影响国改为 `FR`；
  - 带数值漏填国码回填：`1376/1377→SK`、`1378→RU`、`1470/1473/1474→ID`、`1497/1498→CA`、`1500→US`、`1593→NZ`；**`1379`（西班牙 San Ciprián + 挪威 Lista 跨国合计）按规则保持 `NULL`**。
- **电价 `powerPrice` 8 行**：7 个具体国家（`DE/RO/IT/NL/ES/FR/NO`）按 `extra_json.geo` 回填国码且 `entity_level='country'`；欧盟均值 `1371`（`EU27_2020`）保持 `country_code=NULL` 并改 `entity_level='region'`。
- 清洗后国家级/厂级事实行的 `country_code` 与 `country.region_code` 不一致行数：**0**（伊朗 `IR` 区域口径修正后）。

---

## 四、新增 10 个触发器（5 对 INSERT+UPDATE 成对）

总触发器数由 8 增至 **18**（原 4 对规则触发器原封不动）。全部使用防空值绕过（`COALESCE`）写法：

1. `trg_p1_asset_country_ins/upd`：`asset_id` 非空时 `country_code` 必须等于该资产厂址国且非 NULL。
2. `trg_p1_impact_tk_ins/upd`：`capImpact` 带数值行必须填六类合法 `tonnage_kind`；`planCap` 行填 `tonnage_kind` 一律拒绝（防与 `capImpact` 双加）。
3. `trg_p1_ownership_ton_ins/upd`：关联事件 `category='ownership_business'` 的 `capImpact` 行禁止带数值（股权经营不改物理供给）。
4. `trg_p1_group_global_cc_ins/upd`：`scope_basis` 为明确跨国全球口径（`group_global`/`global_total`）时 `country_code` 必须 NULL（**不按 `entity_level='company'` 一刀切**，不碰 187 行 `company` 标签行）。
5. `trg_p1_se_dates_ins/upd`：事件起止日为 10 位日期、止不早于起、`date_precision` 合法，且事件绑定 `asset_id` 时 `affected_country_code` 必须与资产国一致。

---

## 五、验证结果（全部通过）

| 验证项 | 结果 |
|---|---|
| 28 组旧小计迁移等价锁 | **通过**：与迁移前结果逐组一致，且与 Phase 0 `baseline_cap_impact_28groups.json` 按 `(region_code, grp)` 配对逐项 `display_subtotal/sum_value/numeric_count/row_count` 全相等 |
| `capImpact` 52 行守恒 | **通过**：`id/value/unit/period/source_id/fact_key/additivity_group/extra_json` 与迁移前逐行字节一致，一行未迁走或删除 |
| 280 行与总库行数守恒 | **通过**：`datapoint` 总数 1718 不变；`os.supply.region.*` 280 行不变；国家产能基准过滤 `metric_id=builtCap AND record_type=curCap` 严格 32 行/32 国 |
| USGS 同年配对 | **通过**：`usgsCompare`（2025-12-31）配 USGS 产量（2025）精确配齐 **11 国**（用 `year_key` 年对齐验证） |
| 外键与二手纪律 | `PRAGMA foreign_key_check` = **0 违规**；`secondary & usable=1` = **0**；`v_untraced` 保持 **65** 不新增 |
| 既有 3 个质量门禁视图 | `v_os_quality_gate`、`v_os_iai_vs_datapoint_check`、`v_os_iai_yoy_vs_datapoint_check` 均仍为 **0 行** |
| 视图与既有触发器保护 | 14 个视图名称与数量完全未变（新增业务视图属 Phase 2）；原 8 个触发器全部保留 |
| Phase 1 触发器变异测试（Temp 副本） | **15 / 15 通过**（含 INSERT 与 UPDATE 绕过尝试均拦截；正常写入不误伤），结果存 `data/phase1_mutation_tests.json` |
| 合法写入测试（Temp 副本） | 合法 `realized_delta` 插入通过；USGS 同 `series_key`、不同 `fact_key` 的终值版本行正常插入通过（不撞唯一索引） |
| 一键重建流水线 `rebuild_overseas_pipeline.py` | **通过**（全新 `build_db.py` → `build_os_view.py` → `verify_web.js`），全新重建库与迁移库 12 张表全量一致 |
| 13 个静态页面 `verify_web.js` | **全部 PASSED**（含 13 页 DOM、地图时间轴、SVG 边界、4 入口导航一致性） |
| `verify_step3_single_source.py` | **通过**：2025 七子页和 = 2705.9 = 总览；2026 1—11 和 = 2315.8 = SQL；跨页变异测试生效；正式 `al.db` 与 `os_view.js` SHA-256 未变 |
| `verify_os_rule_layer.py` | **通过**：28 组小计三方（原渲染/导出渲染/SQL 视图）一致；国内与 `cn./gl.` 非目标快照逐行不变；临时副本触发器测试通过 |
| **网页外观零变化证明** | 全部 `web/` 文件、`os_rules.sql` 与迁移前备份清单 `pre_phase1_sha256.json` **SHA-256 逐一比对 0 个文件变化**（含 `os_view.js` 和 `metric_stats.js`） |

---

## 六、同步更新的产物文件

- 脚本与 Schema：`数据库/schema.sql`、`数据库/scripts/build_db.py`（接入 Phase 1 后置调用）、新增 `数据库/scripts/phase1_plan.py` 与 `数据库/scripts/phase1_migration.py`。
- Phase 0 审计产物已按修正定稿更新（原文件备份在 `data/phase0_audit/pre_correction_backup/`）：
  - `region_280_disposition.json` / `.csv`（新增 `final_tonnage_kind`、`final_country_code`、`final_sub_label` 等列，保留 `original_suggested_tonnage_kind` 供对照）；
  - `phase0_summary.json`（原提案存入 `archived_initial_proposal_before_q_correction`，修正提案与确认说明入档；并修正 `planCap` 12 对求和实测为 **674.6** 万吨——Phase 0 报告正文的 675.6 系笔误，以实测 JSON 为准）；
  - `Phase0只读审计核对工作簿.xlsx`：新增最前面的 `Phase1修正定稿清单` 表，更新 `02_capImpact52行` 与 `02b_六类小计预览`，并在 `01`/`04a` 表追加 `final_country_code_Phase1` 列。
- 机器可读报告：`data/phase1_migration_report.json`、`data/phase1_final_summary.json`、`data/phase1_mutation_tests.json`、`data/phase1_sub_labels_for_ui.json`（UI 子标签映射）。

---

## 七、Phase 1 刻意未做、留待后续的事项

1. **`source_locator` 保持空表**：不编造页码与摘录。Phase 2/3 按新来源录入规则对已核一手来源逐条补 `locator`（页码/表号/接口指标键）与短摘录，历史无 `pub_date` 的 IAI 月度 API 复用来源（1126 行）继续走接口键/legacy 豁免，不卡死自动抓取。
2. **旧 `additivity_group` 与 28 组视图未改**：这是为了过一期等价锁。Phase 2 切到 `tonnage_kind` 分六类视图时，按「行数守恒 + 原值/来源不变 + 新旧小计《基线差异审批单》」走语义切换。
3. **未绑定 `asset` 的行**：除 35 行高置信单厂/项目外，其余 `asset_id` 留 NULL（尤其 32 行国家合成 `curCap` 和部分国家汇总产能），后续按国家展开厂明细时逐步人工扩充 `asset` 并绑定。
4. **`supply_event` 展示合并边界**：除已核实的 Inola 与 12 对 `planCap` 外，其余行暂各自成事件（共 131 个），后续如确认更多跨表同源事件合并，只改事件归属映射，不动数值真源。
5. **`1497` 时间口径**（`period='2027'` 但标题写「爬坡中」）：已保留原 `period` 不擅改数值口径，`supply_event` 状态纳入复核队列，建议 Phase 2 人工核对原文后修正 `period_start/end`。
