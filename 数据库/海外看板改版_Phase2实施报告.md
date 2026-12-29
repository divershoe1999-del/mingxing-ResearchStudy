# 海外看板改版 Phase 2 实施报告（方案 A）

> 实施日期：2026-12-29。实施方式（Q 确认）：按方案 A 落地 + 模板文案一次性迁入 `region_module.payload_ref` +「1 人实施 + 2 个独立只读审核 Agent」。
> 审核员：A = DeepSeek（`dsh`），审 SQL 与口径；B = Kimi CLI（`kimi`），审基线差异与硬编码清零。两位均经历「初审 → 实施者修复 → 独立复审」，结论均为**通过**，复审后残留小项亦已收尾并全量复测通过。
> 配套文档：《海外看板改版_Phase2新旧口径差异审批单.md》（Q 签批用）、《Phase2独立审核/复审结论与闭环记录.md》（逐条问题映射与复审原话要点）。

---

## 一、Phase 2 做了什么（严格对齐方案 A）

1. **模板文案入 `region_module.payload_ref`，导出器彻底不读 JS 模板**
   - 一次性抽取脚本 `scripts/extract_template_seed.py` 从 `regions.js`/`os.js` 抽取模板为 `data/phase2_template_seed.json`（版本化留存）；种子经 `apply_phase1` 幂等 upsert 进 `region_module`（`region_code` 为 `_tpl_overview` / `_tpl_region` 共 8 行，加上默认骨架槽位 7 行，`region_module` 共 **15 行**）。
   - `build_db.py` 全新重建数据库时自动把这些模板行写回 `region_module`，因此重建不丢模板。
   - `build_os_view.py` **删除了 `load_templates()` 与全部 Node/`subprocess` 调用**，只以 `mode=ro` 连接 SQLite 读取正式列、`v_os_*` 视图与 `region_module`。已在无关空目录 cwd 下运行 CLI 验证：导出的 JSON 与正式 `os_view.js` 完全一致。
2. **去写死年份、月份窗口与定性叙事**
   - 导出器内零独立年份过滤字面量（正则扫描 0 命中）、无「减产冲击 / Mozal 停产后维持低位」文案；最新月 `last_per`、当前年 `y_cur`、上年 `y_prev`、最近完整年 `y_full` 全部由 SQL 月度序列动态派生。
   - USGS 版次（如 `MCS 2026`）从 `source.title` 正则提取，`e` 值年份来自 USGS 共同对照年；`source.pub` 与 `meta.lastMonth` 动态滚动。
   - 同比与累计增加**非空月数完整性检查**（`window_complete`）：当期或基期缺月时同比输出 NULL / `—` 并标记 `isCompleteWindow=0`，绝不用不完整和硬算同比。
3. **新增 Phase 2 规则视图并去 `v_os_usgs_compare` 写死**
   - 视图总数 **23**（原 3 个通用视图 + `v_os_*` 由 11 增至 **20**）：10 个旧 `v_os_*` 定义逐字节未变（含旧 28 组 `v_os_cap_impact_summary`），仅 `v_os_usgs_compare` 去掉 `'2025'` 写死且保留原 9 列契约（当前数据仍返回原 11 国同值）；新增 9 个视图如下：

| 新视图 | 作用 | 关键约束 |
|---|---|---|
| `v_os_iai_window_totals` | 预设窗口（当年 YTD / 最近完整年 / 最近 12 月）长表，含同期累计、增减与同比 | 33 行（3×11 列），月数或基期不全时 `is_complete=0` 且 `yoy_pct=NULL` |
| `v_os_country_cap` | 国家建成产能白名单锚视图 | 强制 `builtCap` + `curCap` + `usable=1`，32 行/32 国，排除 `usgsCompare`、`operatingCap` |
| `v_os_region_cap_summary` | 各地区已核产能加总与覆盖国数、时点范围 | 由 `v_os_country_cap` 汇总 |
| `v_os_usgs_year_best` | USGS 年度分国版本择优 | `MYB reported > MYB est > MCS est`，`fact_key` 不动，分区含国/指标类/年 |
| `v_os_usgs_compare_year` | USGS 同年产能产量对照（供 Phase 3） | **各国各自最近共同年**配对，无共同年保留行 `out_value=NULL`（1 国 1 行） |
| `v_os_event_impact_by_kind` | 按 `tonnage_kind` 六类分组小计 | 严格按单类分组，不跨类求净合计；行数合计 = 23 带值行 |
| `v_os_event_ledger` | 事件台账（事件元数据 + 吨数小计） | 子查询**强制只取 `metric_id='capImpact'`**，实测 SUM = 499.54（排除 `planCap` 889.4） |
| `v_os_review_due` | 政策/项目到期与观点待复核 | 用规范化 `end_date` 比较，无吨数政策不因 NULL 漏报（运营视图，按设计随查询日期 `date('now')` 变化） |
| `v_os_fact_candidate` | 280 行白名单去向审计 | 每行有 `white_list_bucket`（含 `guidance_output`），`in_country_cap_sum=1` 恰 32 行 |

4. **总览页前端动态化（旧 DOM 结构与交互保留）**
   - `web/os.html`：页头最新月副标、时间轴滑块年份按钮、年度图例、月度年份按钮组 `osYearSeg`（含 `cmp` 钮）与图例、02 节标题与导语、shock 标题/图例/事件注释、增减分解标题/导语/表头全部改为从 `OS_VIEW_DATA` 动态渲染；shock 上下两区纵轴与增减分解横轴刻度改为按数据自适应；年度图产量与同比轴改为按数据自适应。
   - 事件竖线 ①② 来自库内窗口期已兑现/时点冲击吨数前二事件，按真实月份定位（同月横向错位并列，不丢标记；当前数据仍为 **① Mozal 03-15、② EGA 03-28**）。
   - `web/os/region.js`：月度柱当年色按序列最后一期年份判断（替代写死 `indexOf('2026')`）；`monthlyLegend` 按首尾年份动态 `setLegend`；USGS 双柱图年份标签动态且对 `out=NULL` 做了缺值保护。
5. **明确未做（留 Phase 3 与 `region_v2.js` 一起切，符合方案 A）**
   - 旧 28 组影响小计表、`capPolicyGroups` 旧小计和卡 1–4 页面结构未替换；
   - 六类新小计只写入 `regions[slug].impactByKind` 与 `overview.impactByKind` 作为预留键，`region.js` 当前不渲染它们。

---

## 二、改动与新增文件清单

- **修改**：`数据库/schema.sql`（Phase 1 时改，Phase 2 无新增列）、`数据库/scripts/os_rule_views.py` 与自动生成的 `os_rules.sql`、`数据库/scripts/build_os_view.py`、`数据库/scripts/build_db.py`（Phase 1 接入 `apply_phase1`，Phase 2 模板种子由该函数自动携带）、`数据库/scripts/phase1_migration.py`（增加 `region_module` 模板种子段与幂等视图检查）、`数据库/scripts/rebuild_overseas_pipeline.py`（接入第 4 步门禁）、`数据库/web/os.html`、`数据库/web/os/region.js`。
- **新增脚本/数据**：`scripts/extract_template_seed.py`（离线一次性工具，运行期不被调用）、`scripts/verify_phase2_rules.py`（Phase 2 专项门禁）、`scripts/phase2_review_regressions.py`（审核发现问题的固定回归测试）、`data/phase2_template_seed.json`。
- **新增测试/核验产物**：`data/phase2_rules_verification.json`、`data/phase2_roll_tests.json`、`data/phase2_baseline_diff_approval.json`、`海外看板改版_Phase2新旧口径差异审批单.md`、`Phase2独立审核/`（两份初审原报告 + 复审与闭环记录）。

---

## 三、验证矩阵（全部实测通过）

| 验证项 | 结果与关键数字 |
|---|---|
| 一键重建流水线 `rebuild_overseas_pipeline.py` | 通过：`build_db.py` 全新重建 → `build_os_view.py` 纯库导出 → 13 页 `verify_web.js` 全过 → `verify_phase2_rules.py` 全过 |
| `verify_phase2_rules.py`（已纳入流水线第 4 步） | 通过：导出器源码 0 年份字面量/0 禁用词；9 个新视图与模板配置齐全；国家产能白名单 32 行；事件台账 SUM 499.54 = 仅 `capImpact` 总和，排除 `planCap` 889.4；28 组口径结构不变；缺月同比置 NULL 与无吨数政策到期变异测试通过；**复审回归测试模块全过** |
| 复审回归测试（`phase2_review_regressions.py`） | 通过：USGS 场景 C（US 单独换 2026 → 11 行、US 取 2026 值 `[77.0, 140.0]`、其余 10 国 2025 保留）；场景 B（US 无共同年 → 两视图与导出均 11 行、US `out=NULL`）；当月 NULL shock 不崩且无 4 位小数；`markers` = 2；guidance 桶正确；**Node mock DOM 模拟 2027-01 数据实测年度按钮组生成 `2027(on)/2026/2025/cmp`、点击切回正常、月度图例动态变为 2026/2027** |
| 时间滚动测试（`data/phase2_roll_tests.json`） | 通过：补 `2026-12` 后自动滚成 12 个月完整窗口（`1—12 月`）；补到下一自然年 `01` 后标题、`curOut` 三行期间与同比窗口自动切到新年份 |
| `verify_step3_single_source.py` | 通过：2025 七子页和 **2705.9** = 总览；2026 1—11 和 **2315.8** = SQL；跨页对拍与变异测试全绿（正式库与 `os_view.js` 哈希未变） |
| `verify_os_rule_layer.py` | 通过：28 组小计三方（原渲染/导出渲染/SQL）28/28 一致；`usgsCompare` 核心字段全等；`curCap/planCap/planOut` 深度相等；国内与非目标快照零回归 |
| 前后 `os_view.js` 数值零回归 | 独立审核员 B 全树递归 diff 复核：页面业务数值 **0 变化**、**0 键删除**；唯一变化的元数据计数为 `meta.kpiBoundCount` 26 → 27（欧洲豁免到期卡由模板静态改为 SQL 绑定），并新增 `kpiUnboundList` 公开剩余 1 张模板静态卡 |

---

## 四、独立审核结论汇总

- **初审**：审核 A「有条件通过」（1H/3M/3L）；审核 B「有条件通过」（0B/2H/3M/5L）。
- **复审**：两位均给出 **「通过」**——初审各项全部闭环，数值零回归属实；复审各指出 1 个新小项（A：`v_os_usgs_compare_year` 在场景 B 的 INNER JOIN 不一致；B：`regionalAnnual.note` 的 NBS 起始年文字取错年份），已在复审后当场修复并重新跑通上述全部验证矩阵（见《Phase2独立审核/复审结论与闭环记录.md》）。

---

## 五、遗留事项与使用说明

1. **给 Q 的签批动作**：请审阅《海外看板改版_Phase2新旧口径差异审批单.md》并在第六节勾选/批注（尤其是「Phase 3 采用六类小计结构替换页面旧影响小计、卡 4 用子集两小格展示」的原则同意）。
2. **关于「去 JS 模板」边界**：导出器 `build_os_view.py` 已完全不读 JS；但底层建库 ETL `build_db.py` 仍从 `regions.js`/`cn.js`/`index.html` 读取原始种子生成 `datapoint.extra_json` 展示文本与初始行（Phase 1 已确认这是数据库 ETL 种子层，页面消费端只读 `os_view.js`，页面源码断言不加载 `OS_REGIONS`/`OS_DATA` 仍全过）。彻底把 ETL 也改成不依赖 `regions.js` 属于更后面的数据源迁移工程，不在 Phase 2 方案 A 范围。
3. **字段命名小债**：`shock` 序列元素属性名沿用 `y25/y26`、`regionsYtd` 沿用 `ytd25/ytd26` 以兼容现有 `os.html` 旧契约（语义已为「上年/当年」，在 `meta.phase2` 中有显式年份映射）；Phase 3 写 `region_v2.js` 时一并改为语义化命名。
4. **未来数据滚动时校验脚本的预期行为**：`verify_step3_single_source.py` 内含固定 `2025/2026`、23 个月长度与按钮抽取键（如 `default2026`），属于**响亮失败（fail-closed）**型基线测试——进入 2027 年真实月度数据时若数值/按钮档位变化，它会明确报出差异而非静默通过，届时按当时最新窗口同步更新该基线脚本即可。Phase 2 新增的动态滚动能力已由 `phase2_review_regressions.py` 在临时副本上独立验证。
5. **备份位置**：Phase 2 前完整文件与库备份在 `数据库/data/backups/phase2_20261229_153815/`（含旧 `build_os_view.py`、`os_rule_views.py`、`os.html`、`region.js`、`os_view.js` 与 `al.db`）。Phase 1 前的更早备份在 `phase1_20261229_152005/`。
