# P2（Workbuddy）第 2 轮：交叉互驳与答辩

以下批评全部针对四份 `round1.md` 的具体设计与 `al.db` 只读实测，不评价风格，只算工程账。凡涉及数字均可用 `mode=ro` 复核。

## 一、逐家攻击与挑错

### 1. 对 P1（02 草案）的 5 条批评

**（1）把事件吨数从 `datapoint.capImpact` 迁出、只存 `supply_event.tonnage`（§10.2），会直接击穿现有规则层与第三门禁。** 现库 `os.supply.region.capImpact` 有 52 行、28 个 `additivity_group`，`v_os_cap_impact_summary` 输出 28 个 `display_subtotal`，`region.js:409` 直读该视图，`verify_step3_single_source.py` 把 28 组小计与页面逐字符串对拍（28/28），`v_os_quality_gate` 还有 `impact_group_missing_or_in_period_type` 规则。一旦 `capImpact` 清空，这些视图和指标（`metric_stats.js`、架构树叶子计数）全部归零，P1 自己在 §9 基线表也承认「datapoint 1718 会调整」——这不是兼容迁移，是破坏已对齐基线。**替代做法**：保留 `datapoint.capImpact` 作为唯一吨数事实行，新建 `supply_event` 只存事件身份/日期/分类/来源，`datapoint.event_id` 1:1 外键，吨数与原 `additivity_group` 仍在 `datapoint`，视图 JOIN `event` 输出；这样 28 组小计零改动。

**（2）`supply_event.tonnage_kind` 四态 + 单 `tonnage` 无法表达现库 28 组语义，且 §5.1.1 自相矛盾。** 实测 28 组中带数字的 12 组包含「3月减产冲击时点规模 −206.76」「装机内新线爬坡（已含于现有产能）141.5」「远期概念/意向扩产 400.0」「已动工/已公告扩建 97.4」「存量停产闲置基数 −18.5」「永久退出 −25.2」等，四种 `tonnage_kind` 无法区分「已含于现有装机」与「未计入现有装机」（现 `in_current_cap` 19 行），也没有 `realization_status` 表达从公告到兑现的状态迁移。更关键的是 §5.1.1 写「纯前端在已导出的月度 SQL 序列上筛选重算」，这直接违反 §1.2「页面只显示、不自算业务数值」，且 `v_os_iai_period` 是 VIEW，**SQL 视图不能带参数**，所谓「按年/窗口汇总」必须新增参数化表函数或前端重算二选一，草案没有落地路径。**替代做法**：`delta_kind + realization_status + base_reference` 三正交字段，窗口由 `v_os_iai_period` 的 `grids` 与 `upto` 派生后导出多窗口数组，前端只做选择不做加总。

**（3）`country` 表 `region_code NOT NULL` 要求「全量核对」，会误杀 81 行合法跨境事件。** 实测 `os.supply.region.*` 中 6 个国家跨 2 个 `region_code`：AE(gcc,northAmerica)、BH(europe,gcc)、BR(europe,southAmerica)、IR(gcc,asiaExCn)、MZ(southAmerica,africa)、US(northAmerica,southAmerica)，合计 81 行。逐行核查根因不是厂址归属错误，而是 `country_code_of` 把**政策发起国/交易主体国**当成了受影响国：例如 `US / southAmerica` 是「美国对铝加征 50% 关税影响南美出口」，`BH / europe` 是「Alba 收购法国 Dunkerque 获欧委会批准」，`AE / northAmerica` 是「EGA 与 Century 合建俄克拉荷马 Inola」。草案 §3.3 为 `supply_event` 设计了 `jurisdiction_scope`，却没把这一区分传导到 `datapoint` 与国家映射核对，**替代做法**：`asset.country_code` 严格厂址国唯一；事件表拆 `subject_country_code` / `affected_country_code` / `jurisdiction_scope`，跨境事件不做 `country.region_code` 相等校验。

**（4）把 `locator` / `quote` 塞进 `datapoint.extra_json`（§6）违反已生效的数据纪律。** 第二步记录明确 `extra_json`「只保留文字/标签/附注，不作为数值或分组的规则依据」，现库 279 行 `extra_json` 已有 60+ 键（含 `_orig_idx`、`capNum`、`tone` 等展示键），无一行有 locator/quote。同一份 USGS PDF 支撑 11 个产量 + 11 个产能 = 22 行，按 §6 会把同一页码和摘录复制 22 份，改一次摘录要改 22 行；且 `source` 已有 `traced_on`、`upstream_url`，追溯是**来源级**属性而非事实级属性。**替代做法**：`source` 加 `locator`/`quote`/`last_checked_on`/`http_status`，或建 `source_locator(source_id, locator, quote)` 归一，前端按 `datapoint.source_id` 直连。

**（5）Phase 1（§9）仍要求 `migrate_country_model.py` 读 `regions.js`，与 §10.1「退役 regions.js」及现有 `build_os_view.py:67-89` 的 Node `eval` 双源残留冲突。** 只要迁移脚本和导出器还需要读 JS 模板，就仍是「模板在 JS、数值在库」的混合态，无法宣称单源。**替代做法**：先把非数值标签/来源墙分组/口径文字一次性迁入 `metric` 或 `region_module.payload_ref`，迁移脚本只读 `al.db`；`regions.js` 归档后 `load_templates()` 删除。

### 2. 对 P3（DeepSeek）的 5 条批评

**（1）`trg_dp_impact_state` 会把 100% 的 `capImpact` 行挡在库外。** 该触发器要求 `metric_id='os.supply.region.capImpact' AND value IS NOT NULL` 时 `additivity_group IS NOT NULL AND in_current_cap IS NOT NULL`。实测 `capImpact` 52 行中 `in_current_cap` 非空 **0 行**（全库 19 行都在其他指标上）。按此触发器，第一条受影响数据点 INSERT 即 `RAISE(ABORT)`，一期迁移直接锁死，且 P3 没有给出回填 `in_current_cap` 的映射规则。**替代做法**：用 `delta_kind` + `realization_status` 取代 `in_current_cap` 作为加总准入，触发器只强制 `delta_kind IS NOT NULL`，并对 28 组做显式映射回填。

**（2）`trg_dp_country_region` 与 `country(iso2,region_code)` 唯一约束会误杀 81 行跨境事件。** 如上所证，这 81 行不是脏数据而是跨境政策/并购事实，P3 把 `country_code_of` 的子串误判当成「国家→区域多对多」病根，但真正的病根是**单列 `country_code` 同时承担「厂址国」与「主体国」两个语义**。此外 `entity_level='country'` 与新增触发器只做 INSERT 无 UPDATE 版本（P3 三条触发器全部只有 `BEFORE INSERT`），现有行 UPDATE 仍可绕过约束。**替代做法**：事件表拆主/受影响国；触发器补 `BEFORE UPDATE`。

**（3）D2「沿用同一 `fact_key` 追加终值行并翻转状态」在现库物理上不可能。** `schema.sql:122` 的 `ux_datapoint_fact_key` 是 `fact_key IS NOT NULL` 全表唯一索引，同一个 `fact_key` 只能有一行；「历史估计值保留不删」与「同一 fact_key」互斥。P3 自己的一期又要求「用 `fact_key` 精确锚」，此处自相矛盾。**替代做法**：`series_key='usgs_out:<ISO2>:<year>'` 配对多个版本行，`fact_key` 保持全局唯一（如 `usgs_out:2025:NO:MYB2026`），`v_os_country_latest` 按 `reported > est` 择优。另外 P3 的覆盖率公式「有吨数国家产能之和 / 该区 IAI 年度产量」分子是万吨/年、分母是万吨，算出的是产能/产量倍数（约 1.2—1.4），不是覆盖率；覆盖率应为「有吨数国家产能之和 / 该区同口径 USGS 年末产能之和」并附国家数比。

**（4）重写后的 `v_os_usgs_compare` 埋下跨年错配。** P3 的 SQL 用 `o.period = (SELECT MAX(period) ...)` 取该国最新 `usgs_est` 期间，却**不再把产量年份与 `b.period` 配对**。实测 `usgsCompare` 11 行产能 `period='2025-12-31'`，`output` 11 行 `period='2025'`；一旦 2027 年入库 2026e 产量，`MAX(period)='2026'`，该视图会把 2025 年末产能配到 2026 产量上，图表标题仍写「USGS 2025e」时数据已错年。**替代做法**：以 `v_os_country_latest` 按 `o.period = b.period`（或 `substr(b.period,1,4)`）同年配对，并输出 `edition_year`。

**（5）`v_os_country_cap` 与 `asset` 主数据脱节，且 `company_id` 外键悬空。** P3 的 `v_os_country_cap` 只 `SUM` `entity_level='country'` 的 `builtCap`/`operatingCap`，完全不 JOIN `asset`；但现库 32 行 `curCap` 的 `company` 字段写的是「国家汇总（RUSAL 俄境内 9 家并表厂官网产能加总）」「国家汇总（Hydro 118.9 + Alcoa 两厂 29.5）」——这些是国家级合成行，不是厂级原子，照此加总无法产出 P3 承诺的「已核厂数/缺失国名单」。更硬的错误是 `ALTER TABLE datapoint ADD COLUMN company_id INTEGER REFERENCES company(id)`，P3 的 B 节根本没建 `company` 表（仅 country/asset/event/region_config），PRAGMA foreign_keys=ON 下这是悬空外键。此外 D6「只有 `realized` 与 `ongoing` 同组可加」仍允许把**已兑现流量与进行中名义规模**相加，与 P3 自己在 D6 批评的「−18.5 与 +8.9 混加」是同一类错误。

### 3. 对 P4（GPT-6-Luna）的 5 条批评

**（1）8 张新表过度设计且越界触碰 01 清单边界。** 新增 `country`/`company`/`asset`/`asset_operator`/`source_locator`/`supply_event`/`event_datapoint`/`datapoint_source` 八表，只为 280 行 `os.supply.region.*` 服务。其中 `asset_operator` 按有效期记录运营方变更、`asset` 按 `valid_from/valid_to` 记录「国家归属按有效期存档，避免搬迁/公司更名重写历史」——电解槽厂址物理不可搬迁，这是为不存在的场景建模；`company` + `asset_operator` 事实上铺了集团视角的路，与 01 清单「集团视角暂不做」冲突。**替代做法**：`asset` + `event` + `region_module` + `energy_context` 四表足够，公司只做 `asset.operator` 文本标签。

**（2）`datapoint_source` 多对多设计反而破坏「数字→来源」唯一性。** 该表 `PRIMARY KEY(datapoint_id, source_id, role)` 且 `role IN ('primary','corroborating','method')` 允许同一数据点有多条 `primary` 来源，`checked_at NOT NULL` 要求 1718 行全部补建关联行；但现库 `datapoint.source_id` 已是单值非空外键，186 条 `source.url` 100% 非空。为追溯而建多对多连接表既制造 1718 行冗余，又让「这个数对应哪个链接」重新变模糊。**替代做法**：继续用 `datapoint.source_id` 单值，定位/摘录挂在 `source` 层。

**（3）「国家级行必须有 `country_code`」触发器与现库 8 行直接冲突。** 实测 `entity_level='country' AND country_code IS NULL` 共 8 行，全是欧洲 `powerPrice`（`extra_json.geo` 明确为 `DE`/`RO`/`IT`/`NL`/`ES`/`FR`/`NO` 与区域均值 `EU27_2020`），是 `country_code_of` 漏映射而非设计意图。P4 把「先质量视图审计、迁移后再启用强约束」写成无固定阈值的条件，等于该约束可无限期不启用。**替代做法**：按 `extra_json.geo` 回填 7 行 ISO-2，`EU27_2020` 标 `jurisdiction_scope='eu'` 并豁免国家级约束，随后立即启用。

**（4）§D 两条门禁在现库逻辑上不成立。** 「月度累计与年度值相符」：2026 年 1—11 月累计（七区 2315.8、海外 2567.8）与 2025 全年（2705.9 / 2981.3）本来就不相等，必须按同长度区间比对；「国家映射每国恰属一个区域」：如上 6 国 81 行跨境事件分布在两区，按此门禁会全部报错。P4 的第 0 期「保持数据不变」只清理生成脚本常量，却未说明 `v_os_usgs_compare` 年份滚动后导出契约如何保持逐字段不变。

**（5）灰度机制自相矛盾。** §D 要求「将构建目录原子改名为 current」，§E 第 2 期又要求「灰度期间保留旧生成器输出，页面开关指向旧/新数据对象，逐地区发布」。一个 `current` 目录只能放一份 `os_view.js`；若按地区逐页切换，必须让同一 `OS_VIEW_DATA` 内含 `schemaVersion` 与按 slug 的新旧双结构（或按地区分文件），而不是目录原子切换。**替代做法**：单文件双结构 + `schemaVersion` + slug 白名单灰度，全部通过后删除旧分支再原子发布。

## 二、捍卫己方：预判攻击与补强

1. **「`datapoint` 一次加 12 列，列轰炸」——部分成立，接受压缩。** 12 列确实偏多。我把可派生的 4 列移出：`base_reference` 并入 `delta_kind` 描述、`equity_ratio` 仅 5 行放 `asset`/`extra_json`、`comparator_scope` 移入 `energy_context`、`review_due_on` 由 `event`/`viewpoint` 派生，`legacy_group` 放映射表而非每行。保留 8 列：`asset_id`、`event_id`、`rollup_policy`、`delta_kind`、`realization_status`、`series_key`、`edition`、`estimate_flag`。比 P3 的 3 列多 5 列，但换来的是「加总准入显式化」而非「靠描述性字段猜」。

2. **「`v_os_country_safe` 筛选条件会把现有数据筛空」——这是第 1 轮的真实硬伤，必须修。** 我原写 `AND d.product_form='primary_aluminium'`，但 `product_form` 在现库只对 48 行 output 类填充；实测满足 `entity_level IN ('country','plant') AND scope_basis<>'equity'` 的 86 行中，56 行 `product_form IS NULL`，其中 **43 行 `cap_nameplate` + 5 行 `cap_operating` = 48 行产能会被误筛掉**，另 8 行 `price` 本就该排除。修正为：
```sql
WHERE d.usable=1 AND d.rollup_policy='include_in_country'
  AND d.measure_kind IN ('output','cap_nameplate','cap_operating')
  AND (d.product_form IS NULL OR d.product_form='primary_aluminium')
  AND d.scope_basis <> 'equity'
```
并把「产能」与「产量」分视图输出，不把 `cap_nameplate` 和 `output` 混进同一 SUM。

3. **「`rollup_policy` 与 `entity_level`/`scope_basis` 冗余」——故意冗余，但改为字典派生。** `entity_level`/`scope_basis` 是**描述性**的，`rollup_policy` 是**规范性准入**（deny-by-default），新增维度组合默认不进加总，必须由 `rollup_rule(entity_level, scope_basis, measure_kind) → rollup_policy` 显式授权，避免 P3 那种「枚举漏一项就静默重算」。这比靠 WHERE 白名单更防漏。

4. **「28 组旧小计逐字符串相等会固化旧混算」——只对一期迁移生效。** 那是**迁移等价锁**，不是永久语义锁：一期证明「改结构没改数」，之后永久门禁换成 `v_os_impact_safe`（按 `delta_kind`/`realization_status` 分组）。若 Q 决定修正 −18.5 存量闲置与 +8.9 当期兑现混列，走「基线差异审批单」显式更新新基线，而不是被旧字符串绑架。

5. **「`source_check` 日志膨胀 + D8 新入库硬约束卡历史补录」——接受合并。** 186 个来源不需要单独日志表，改为 `source.last_checked_on/http_status` + `data/link_check_report.json`（吸收 P1/P3 做法）；D8 硬约束改为**只约束新增 `source` 行或新引用的 `source_id`**，现有来源被自动月度脚本复用时豁免并挂 `legacy_trace=1`，避免为了补 38 个缺 `pub_date` 的来源而卡住 IAI 月度更新。

6. **主动承认并向 P1 让步一点**：第 1 轮我在 `capImpact`/`event` 上也只留了单一 `country_code`，未区分「发起国/受影响国」，会重演 81 行跨境事件的语义混淆。正式合并 P1 的 `jurisdiction_scope`，并补 `subject_country_code` / `affected_country_code` 两列，物理资产仍严格按 `asset.country_code` 厂址国唯一。

## 三、分歧定性清单

| # | 真分歧 | 定性 | 后果与推荐 |
|---|---|---|---|
| 1 | 事件吨数真源：`datapoint.capImpact`（P2）vs `supply_event.tonnage`（P1） | **需 Q 拍板** | P1 方案须重写 28 组小计视图、28/28 回归与指标计数；P2 方案保留基线但多一层 `event_id` 关联。推荐 **P2**：保留 `capImpact` 行 + `event_id` 1:1 外键，零基线破坏 |
| 2 | `country_code` 单列语义：厂址国严格唯一映射（P3/P4 门禁）vs 区分事件主体/受影响国（P1/P2） | **需 Q 拍板** | 现库 81 行跨境事件决定成败；若按 P3/P4 严格「每国一区」必须重标 81 行且丢失政策发起国信息。推荐 **物理资产厂址国唯一 + 事件双国 + jurisdiction_scope** |
| 3 | USGS 分国年度产量能否上「国家产量地图」 | **需 Q 拍板** | P3 明确「不画国家产量气泡」，P1/P4 允许 USGS 分国地图。若画，必须 `e` 值斜纹角标、IAI 区域锚单列、绝不按比例拆分；推荐 **允许分国模式但默认产能视图** |
| 4 | 客观文案边界：符号自动写「增/减」词汇（P2/P1）vs 完全中性禁用推断（P4） | **需 Q 拍板** | 允许「同比 −5.8%」「减少 X 万吨」等纯算术描述可显著提升可读性；禁止「主因/冲击/维持低位」等归因。推荐 **算术符号词允许、归因词进 viewpoint** |
| 5 | 追溯元数据落点：`source` 单值（P2/P3）vs `datapoint.extra_json`（P1）vs `datapoint_source` 多对多（P4） | **纯工程细节，可直接合并** | 合并写法：`source` 增 `locator/quote/last_checked_on/http_status`，`datapoint.source_id` 保持单值，巡检结果写 `data/link_check_report.json` |
| 6 | 7 子页骨架与灰度机制：`region_module` 槽位表 + `schemaVersion` 单文件双结构（P2/P4 配置表）vs 目录原子切换（P4） | **纯工程细节，可直接合并** | 统一为「6 槽固定骨架 + `region_module(region_code,slot,module_key)` 挂特色 + `os_view.js` 内 `schemaVersion` 与 slug 白名单灰度」，全部通过后删旧分支再原子发布 |

## 四、三家共同盲区：加总准入白名单没人算过

三方都写了「按国家加总」「禁止跨口径混算」，但没有一家把**加总准入条件带回现库跑一遍**：P1 的 `v_os_country_cap` 类聚合未说明 32 行 `curCap` 其实是「国家汇总」而非厂级原子；P3 的 `v_os_country_cap` 只取 `entity_level='country'` 且完全不 JOIN `asset`；P4 的 `v_os_country_physical` 只写「仅 physical」却没给出 `scope_basis`/`measure_kind` 的准入枚举。我第 1 轮同样犯过一次：`product_form='primary_aluminium'` 会把 48 行产能筛空（已在上文自曝并给出修正 SQL）。

因此本场真正该先拍板的不是「要不要加 `country` 表」，而是**把「哪些行允许进入哪个加总桶」写成一条可执行 SQL 白名单，并在迁移前对 280 行逐个跑出覆盖/排除清单**：`cap_nameplate` 48 行、`cap_operating` 5 行、`output` 28 行、`price` 8 行、`equity` 5 行、`outputOtherForm` 8 行，各自去向明确、行数守恒。谁都可以在此基础上加表加视图，但跳过这一步，任何「国家加总」都可能像审计里 3297.1 万吨那样，把 2705.9 万吨虚高 21.8%。
