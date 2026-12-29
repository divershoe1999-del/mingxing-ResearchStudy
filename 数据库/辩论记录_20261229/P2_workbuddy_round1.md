# P2（Workbuddy）第 1 轮独立方案：电解铝数据库与海外供给看板改版

## 0. 设计前提与实测基线

本方案完全接受《海外看板改版_01_问题与方向清单.md》第〇节的系统定位与边界：四层体系、国家为主语、集团视角暂不做、第一～三步「跨页同源、单源只读」不推翻。改版目标是**在既有单源架构上补齐语义、关系与生命周期**，不是另起炉灶。

本人以只读连接（`mode=ro`）核对了 `al.db` 现状，关键证据如下（作为全部设计依据）：

| 实测项 | 数字 | 对设计的约束 |
|---|---:|---|
| 6 表 / 11 视图 / 105 metric / 186 source / 1718 datapoint | 1718 行 | 4 estimate、1 viewpoint，结构层/模型层仅预留 |
| `os.supply.region.*` 行 | 280 | 19 个维度列已建，但 `country_code` 仅 228/280、`entity_level` 279/280、`scope_basis` 174/280、`ratio_kind` 18/280、`additivity_group` 52/280、`fact_key` 276/280 |
| 现有 11 视图门禁 | `v_os_quality_gate` / `iai_vs_datapoint_check` / `iai_yoy_vs_datapoint_check` 均 0 行 | 基线健康，任何改版必须保持 0 行 |
| 2025 IAI 七区之和 | **2705.9** 万吨；`unrep` 275.4、海外合计 2981.3、`cn_iai` 4421.9、全球 7403.2 | 第一期强基线 |
| 2026 1—11 月 | 七区 2315.8、海外合计 2567.8 | 动态窗口基线，不可写死 |
| USGS 对照 | `v_os_usgs_compare` 11 行、`curCap` 32 根、`powerPrice` 8 行 | 已在库内成对，须版本化 |
| `capImpact` / `events` | 52 行分布在 **28 个自由文本分组**（仅 12 组有数字）、78 条事件含 **70+ 种 type 文本**、4 种 tone | 语义治理的主战场 |
| `source` 追溯 | 148/186 有 `pub_date`、174/186 有 `traced_on`；带 `region_code` 的 1390 行中 **1126 行来源无 `pub_date`**；`v_untraced` 65 条 | 需补 locator/quote/巡检但不必大改历史 |
| 已分流异口径 | `outputOtherForm` 8、`outputEquity` 5、`recoveryProgress` 18 行分 6 种 `ratio_kind` | 分流方向正确，需上升为硬约束 |

核心判断：第一～三步已经把「数值」收进库，但**「实体关系」「事件单一身份」「加总语义」「判断生命周期」仍是空的**——`extra_json` 里塞了 97 个 `country`、40 个 `company`、19 个 `project`，`build_os_view.py:470-489` 甚至靠「URL + 数值 ±0.051」反查 `planBars` 绑定。下一阶段的主线应是**把藏在 `extra_json` 与生成脚本里的语义显性化为表、外键与视图**。

---

## A. D1–D9 逐项明确结论

| 编号 | 立场（明确结论） | 理由与落地要点 |
|---|---|---|
| **D1** | **厂址国唯一归属；默认 100% 物理原铝量；权益/集团全球口径物理隔离，永不进国家加总。** | IAI 区域列与 USGS 分国产量均为厂址国 100% 物理量，只有这一口径能与区域锚闭合。权益量继续存 `outputEquity`（现有 5 行）并补 `equity_ratio`；集团多国口径标 `entity_level='company'` + `rollup_policy='anchor_only'`，`country_code` 仅填总部国但被安全视图排除。触发器禁止 `entity_level='country'` 且 `rollup_policy='include_in_country'` 的重复 `(country_code, period, scope_basis, product_form)`。 |
| **D2** | **IAI 月度区域锚＝当期供给速度唯一真源；USGS 年度分国＝国家尺度交叉核对锚点，绝非 IAI 的拆分；`e` 值按版本共存、终值优先、强制角标。** | USGS MCS 是年初估计（三位有效数字舍入，标 `e`），MYB/各国官方终值发布后应新增 `scope_basis='usgs_myb_reported'` 与 `edition` 行，以 `series_key` 配对，由 `v_os_country_latest` 选终值优先，**不覆盖旧行**。无一手吨数小国（如波黑、黑山）列「未核到一手吨数」名单并给出覆盖率百分比，绝不填 0 或按区域比例插值；`unrep` 在分国地图/排序中始终作灰色单列。 |
| **D3** | **新建 `asset` 主数据，工厂只作为国家视图下的可展开明细，不单独成页、不成为主语。** | 每个 `asset` 给「中文短名 + 英文名 + 厂址国 + 运营方 + 规模 + 状态 + 一句话背景 + 原文链接」，`datapoint.asset_id` 可空外键。现有 280 行通过显式 `asset_alias` 对照表分批人工确认回填，禁止从散文正则自动猜工厂归属；国家柱/地图点开抽屉看资产清单，主视图仍按国家整合。 |
| **D4** | **7 子页统一固定 6 槽骨架 + `region_module` 挂载表注入地区特色；大洋洲等小地区用紧凑布局而非删模块。** | 统一 KPI 四卡语义：K0=IAI 区域产量、K1=国家产能覆盖/最大国、K2=事件或政策到期、K3=口径/覆盖率提示（根治欧洲「Alcoa 87.4 + Slovalco + 政策日期」四类主体并排）。特色模块（欧洲 CBAM、GCC 气价、亚洲水电/煤电）以 `module_key` 插件注册，终结 `region.js:288` 中 `chartPower` 一个槽二选一的历史错位。 |
| **D5** | **彻底放弃「各国电价横向单柱对比」作为通用画法，三类信息分模块共存。** | ①官方同口径电价（仅 Eurostat IG 档，欧盟区内可比，含税/不含税并列）；②企业电力成本/自备气电煤电 PPA 锚点（按国家卡片文字，不进数值轴）；③电力供应约束事件（进事件表，带有效期与是否改变物理供给）。新增 `comparator_scope` 字段，导出器强制不同 `comparator_scope` 不得同轴。 |
| **D6** | **事件四类一级分类 + 三个正交吨数语义字段取代 28 个自由文本分组；新建 `event` 表实现「一处存储、多处引用」；颜色去立场。** | `event_category` ∈ {physical_supply, policy_regulatory, energy_cost, corporate_finance}；`affects_physical_supply=0` 的股权收购/财报类不进供给加总。吨数拆为 `delta_kind`（realized_cut / realized_restart / in_progress / stock_idle_base / conditional_plan / capacity_in_shell / no_tonnage）+ `realization_status` + `base_reference`，只允许同 `delta_kind` 组内加总，存量闲置与当期净变化永不混算。颜色改按 `supply_direction` + 分类配图例，删除 good/warn 立场色。 |
| **D7** | **客观文案由 SQL 视图数值模板自动生成；主观判断留在 `viewpoint` 并补最小生命周期字段；不越界开发结构层。** | 客观：`is_partial=1` 自动写「1—11 月」、按 `delta` 正负自动生成「减产/增产/分化」标题，禁止 `build_os_view.py` 出现 `2026`、`'2026-11'`、`p_all[2026]`、GCC/非洲固定叙事。主观：`viewpoint` 仅加 `valid_from/valid_to/status/invalidation_condition/review_due_on`，页面独立「判断与前提」区显示时间窗与失效条件；到期自动软下架进待复核清单。`estimate` 只校验 `inputs` ID 存在性，不新增模型功能。 |
| **D8** | **`URL + 发布日期 + 页码/章节 + 摘录 + 核对日期` 足够支撑事后核对；不存大 PDF，改为「数字→来源」直连 + 定期巡检。** | `source` 增 `locator`、`quote`、`last_checked_on`、`http_status`、`check_due_on`；来源墙由当前页 `datapoint.source_id` 反查生成，点击具体数字直达原文定位。`check_source_links.py` 定期 HEAD/GET 巡检，只标「待复核」不自动删数。历史 65 条 `v_untraced` 维持留痕，新入库强制 `pub_date + locator + quote`。 |
| **D9** | **增量加表加列、保留 6 表与 11 视图名；试点→分批灰度；每期以 2705.9 与 28 组小计为硬门禁。** | 不重构：所有新列可空，旧 11 视图名保留（可改写内部实现），`os_view.js` 加 `schemaVersion` 做双字段兼容。先切总览+1 个试点子页，再 2+2+3 分批切换；每期先备份 `al.db` 与 `os_view.js`，门禁不过不覆盖导出文件，回滚只还原前端与导出文件。 |

---

## B. 底层数据模型设计

### B.1 保留与新增表

保留 `node`、`metric`、`source`、`datapoint`、`estimate`、`viewpoint` 六表及表名；新增 5 张轻量表：

```sql
CREATE TABLE asset (
  asset_id TEXT PRIMARY KEY,              -- 'AE_EGA_AL_TAWEELAH'
  name_zh TEXT NOT NULL, name_en TEXT,
  country_code TEXT NOT NULL,             -- 厂址国 ISO-2，国家主语依据
  region_code TEXT NOT NULL,
  operator TEXT, status TEXT,
  design_cap REAL, unit TEXT DEFAULT '万吨/年',
  one_liner TEXT,                         -- 一句话背景（给非行业读者）
  source_id INTEGER REFERENCES source(id),
  created_on TEXT NOT NULL
);
CREATE UNIQUE INDEX ux_asset_name_country ON asset(name_en, country_code);

CREATE TABLE event (
  event_id INTEGER PRIMARY KEY,
  event_date TEXT NOT NULL,               -- 规范日期/月/季，排序用
  date_precision TEXT CHECK (date_precision IN ('day','month','quarter','year','unspecified')),
  event_category TEXT NOT NULL CHECK (event_category IN
    ('physical_supply','policy_regulatory','energy_cost','corporate_finance')),
  supply_direction TEXT CHECK (supply_direction IN ('supply_increase','supply_decrease','neutral','unknown')),
  affects_physical_supply INTEGER NOT NULL DEFAULT 1 CHECK (affects_physical_supply IN (0,1)),
  title_zh TEXT NOT NULL, country_code TEXT, region_code TEXT,
  asset_id TEXT REFERENCES asset(asset_id),
  source_id INTEGER NOT NULL REFERENCES source(id),
  quote TEXT, valid_from TEXT, valid_to TEXT,
  review_due_on TEXT, status TEXT DEFAULT 'active'
    CHECK (status IN ('active','historical','expired','review')),
  created_on TEXT NOT NULL
);
CREATE INDEX ix_event_date ON event(event_date, event_category);

CREATE TABLE region_module (              -- 7 子页统一骨架 + 地区特色挂载
  region_code TEXT NOT NULL, slot TEXT NOT NULL, module_key TEXT NOT NULL,
  payload_ref TEXT, enabled INTEGER NOT NULL DEFAULT 1, sort INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY (region_code, slot)
);

CREATE TABLE energy_context (             -- 电力/成本三类不可比信息分存
  id INTEGER PRIMARY KEY, country_code TEXT, region_code TEXT,
  energy_type TEXT NOT NULL,              -- grid_tariff | ppa | captive_gas | captive_coal | hydro
  price_value REAL, price_unit TEXT, price_basis TEXT,
  comparator_scope TEXT NOT NULL,         -- 仅同 scope 可同轴展示
  source_id INTEGER NOT NULL REFERENCES source(id), period TEXT, note TEXT
);

CREATE TABLE source_check (
  source_id INTEGER NOT NULL REFERENCES source(id), checked_on TEXT NOT NULL,
  http_status INTEGER, ok INTEGER NOT NULL, note TEXT,
  PRIMARY KEY (source_id, checked_on)
);
```

`source` 增列：`locator TEXT`（页码/章节/表号）、`quote TEXT`（≤300 字关键摘录）、`last_checked_on TEXT`、`http_status INTEGER`、`check_due_on TEXT`。`viewpoint` 增列：`valid_from TEXT`、`valid_to TEXT`、`status TEXT CHECK(... IN ('active','historical','expired','review'))`、`invalidation_condition TEXT`、`review_due_on TEXT`。

### B.2 `datapoint` 新增可空外键与语义列

```sql
ALTER TABLE datapoint ADD COLUMN asset_id TEXT REFERENCES asset(asset_id);
ALTER TABLE datapoint ADD COLUMN event_id INTEGER REFERENCES event(event_id);
ALTER TABLE datapoint ADD COLUMN rollup_policy TEXT
  CHECK (rollup_policy IS NULL OR rollup_policy IN ('include_in_country','anchor_only','excluded'));
ALTER TABLE datapoint ADD COLUMN delta_kind TEXT
  CHECK (delta_kind IS NULL OR delta_kind IN
    ('realized_cut','realized_restart','in_progress','stock_idle_base',
     'conditional_plan','capacity_in_shell','no_tonnage'));
ALTER TABLE datapoint ADD COLUMN realization_status TEXT;
ALTER TABLE datapoint ADD COLUMN base_reference TEXT;
ALTER TABLE datapoint ADD COLUMN equity_ratio REAL;
ALTER TABLE datapoint ADD COLUMN estimate_flag INTEGER CHECK (estimate_flag IN (0,1));
ALTER TABLE datapoint ADD COLUMN edition TEXT;       -- 'MCS2026' / 'MYB2025'
ALTER TABLE datapoint ADD COLUMN series_key TEXT;    -- 同事实跨版本配对键
ALTER TABLE datapoint ADD COLUMN comparator_scope TEXT;
ALTER TABLE datapoint ADD COLUMN review_due_on TEXT;
ALTER TABLE datapoint ADD COLUMN legacy_group TEXT;  -- 保留原 additivity_group 供回归
```

把现有 `ratio_kind` 从自由文本升级为 CHECK 枚举（现有实测 6 类 18 行：`pots_restart` 1、`capacity_load` 4、`output_to_cap` 8、`guidance_achievement` 1、`unlimited_share` 3、`yoy_retention` 1），新增触发器：**`measure_kind='ratio'` 且 `usable=1` 时 `ratio_kind` 不得为空**；**`asset_id` 非空时 `asset.country_code = datapoint.country_code`**，否则 `RAISE(ABORT)`；**`entity_level='country'` 且 `rollup_policy='include_in_country'` 不得出现 `scope_basis='equity'`**。

**回填策略（ explicit mapping，不靠猜）**：① 280 行 `os.supply.region.*` 先补齐 4 行缺 `fact_key`、1 行缺 `entity_level`；② 228 行已有 `country_code` 直接映射 `asset.country_code`，52 行缺国别的公司/定性行通过 `asset_alias` 人工对照表回填，未确认者 `rollup_policy='anchor_only'`；③ 28 个 `additivity_group` 逐组写入显式映射表拆成 `delta_kind + realization_status + base_reference`，原文存 `legacy_group`，**要求新旧小计逐字符串 28/28 相等才允许切换**；④ 52 行 `capImpact` 与 78 条 `event` 按 `(region_code, source_id, 日期, 关键短语)` 生成对照清单，人工确认后写 `event_id`；⑤ 11 对 USGS 行设 `series_key='usgs_out:<ISO2>:<year>'`、`edition='MCS2026'`、`estimate_flag=1`。

### B.3 视图层组织：消除硬编码与防漏算重算

保留 11 个旧视图名与列契约，在其上加 5 个 v2 视图。`v_os_usgs_compare` 的去硬编码改法如下（年份从数据来，不写 `'2025'`）：

```sql
CREATE VIEW v_os_usgs_compare AS
SELECT b.region_code, b.country_code, b.id AS cap_dp_id, b.period AS edition_year,
       json_extract(b.extra_json, '$.country') AS country,
       o.value AS out_value, o.estimate_flag, b.value AS cap_value,
       json_extract(b.extra_json, '$.note') AS note, b.source_id AS cap_source_id,
       CAST(json_extract(o.extra_json, '$.u_orig_idx') AS INTEGER) AS u_orig_idx
FROM datapoint b
JOIN v_os_country_latest o
  ON o.country_code = b.country_code AND o.period = b.period
WHERE b.metric_id='os.supply.region.builtCap' AND b.record_type='usgsCompare'
  AND b.usable=1 AND o.series_key LIKE 'usgs_out:%';
```

核心安全视图与版本择优：

```sql
CREATE VIEW v_os_country_safe AS
SELECT d.*, a.name_zh AS asset_name_zh
FROM datapoint d
LEFT JOIN asset a ON a.asset_id = d.asset_id
WHERE d.usable=1 AND d.rollup_policy='include_in_country'
  AND d.entity_level IN ('country','plant')
  AND d.product_form='primary_aluminium'
  AND d.scope_basis <> 'equity'
  AND (d.asset_id IS NULL OR a.country_code = d.country_code);

CREATE VIEW v_os_country_latest AS
SELECT * FROM (
  SELECT s.*, ROW_NUMBER() OVER (
    PARTITION BY s.series_key, s.period
    ORDER BY CASE WHEN s.scope_basis LIKE '%reported%' THEN 0 ELSE 1 END,
             s.edition DESC, s.id DESC) AS rn
  FROM v_os_country_safe s WHERE s.series_key IS NOT NULL
) WHERE rn = 1;
```

`v_os_country_latest` 保证「同国同年同系列只出一行」，从结构上杜绝漏算与重算；所有分国加总只查它。另增 `v_os_country_coverage`（按区统计已核吨数国家数、占 USGS 年末产能比例、未覆盖国 `json_group_array`）、`v_os_event_fact`（`event` LEFT JOIN `capImpact`，按 `event_id` 去重）、`v_os_impact_safe`（只加 `delta_kind IN ('realized_cut','realized_restart','in_progress')` 的同组行，存量基数与条件规划分列）。`v_os_review_due` 合并四类到期：政策 `event.valid_to`、计划投产 `event.review_due_on`、判断 `viewpoint.valid_to`、来源 `source.check_due_on`。

`v_os_quality_gate` 扩展 5 条门禁（均须 0 行）：`country_safe` 内 `series_key` 重复、`asset` 国别冲突、`capImpact` 缺 `event_id` 或缺 `delta_kind`、`ratio` 缺 `ratio_kind`、`equity` 行标 `include_in_country`。

---

## C. 看板与生成管线改造

**职责契约（严格单向）**：`al.db`（事实 + 规则视图，唯一真源）→ `build_os_view.py`（只读 `mode=ro`，只做视图读取、模板拼接、展示排序与契约校验；**禁止计算业务数值、禁止硬编码年份与叙事**）→ `web/data/os_view.js`（`schemaVersion:2`、`dataAsOf`、`coverage`、`events`、`viewpoints`、`reviewDue`、`sourceIndex`）→ `os.html` / `region.js`（纯渲染，零业务数值常量）。`os.js` / `regions.js` 完成回填与模板迁移后退场，不再参与导出器输入。

**国家产能/产量地图怎么画才不误导**：总览 00 保持现有 IAI 区域气泡图（八列 + 中国，全球闭合，不表示国界说明保留）。子页 01 采用「国家产能堆叠横条 + 覆盖率条（已核 X 国 / 覆盖 Y% 区域产能）+ 未覆盖国名单」；新增「USGS 分国年度产量」切换模式，仅在该模式画分国地图，`estimate_flag=1` 的 `e` 值用斜纹填充与角标，`unrep` 与未覆盖国留灰并单列说明，**严禁把 IAI 区域月度量按任何比例拆给国家**。各省/各国色块与图例由 `region_module` 注入。

**事件「一处存储、多处引用」**：`v_os_event_fact` 生成唯一 `events` 数组，每条带 `event_id` 与 `usedIn` 标签；KPI 卡、planBars、capPolicy、时间线、总览 03 全部按 `event_id` 引用同一对象，删除 `build_os_view.py` 中 URL+数值模糊反查与 `extra_json` 标题/吨数副本。

**到期复核半自动闭环**：`v_os_review_due` → 导出 `reviewDue` 并在页面顶部显示「N 项待复核」→ 维护脚本按 `review_due_on` 输出待办（含 `source.url`、`locator`、`quote`、上次值）→ 人工/AI 核读一手原文后更新 `event.status`、`datapoint.value/edition`、`viewpoint.status` → `rebuild_overseas_pipeline.py` 一键重建并跑门禁。**政策到期不自动改数值，只改状态与提醒**，避免机器臆断延期或终止。

---

## D. 验证与回归门禁

1. **基线锁定**：生成 `data/baseline/v1_baseline.json`，固化 2025 七区 2705.9、`unrep` 275.4、海外合计 2981.3、2026 1—11 月七区 2315.8 / 海外 2567.8、28 组 `display_subtotal` 字符串、32 根 `v_os_cap_stack` 残差、11 对 USGS 值、国内 `cn.*` 324 行内容哈希。每期 CI 式对拍，差异 > 0.05 即失败。
2. **SQL 门禁**：旧 3 个 0 行门禁 + 新增 5 条保持 0 行；`v_os_iai_period` 8 个区间均满足 `sum(GEO7)+unrep=overseas_total`、`+cn_iai=world_total`；`v_os_country_latest` 满足 `COUNT(DISTINCT series_key, period)=COUNT(*)`；`v_os_impact_safe` 不跨 `delta_kind` 求和。
3. **导出契约门禁**：校验 `schemaVersion`、`dataAsOf` 与库内 `MAX(period)` 一致、所有数值字段类型、无 `2026` 等年份字面量残留在生成脚本叙事模板中、每条 `event` 的 `source_id` 可解析到 URL+locator。
4. **渲染回归**：沿用 `verify_web.js`（13 页 + 单源断言）与 `verify_step3_single_source.py`（DOM/SVG 对拍 SQL）；新增 7 子页 6 槽骨架完整性与 `module_key` 挂载断言。
5. **变异测试升级**：在临时库副本上做 6 类变异——改 IAI 月值（验证传导到 6 处）、新增 USGS MYB 终值行（验证自动切换且不留重算）、把 `capImpact` 改为 `stock_idle_base`（验证不进当期小计）、把 equity 行改 `include_in_country`（验证门禁拦截）、把 `event.date` 改季度精度（验证排序不错乱）、把 `viewpoint.valid_to` 设为过期（验证下架提醒）。正式库与 `os_view.js` 的 SHA-256 前后不变。

---

## E. 分期路线图与核心取舍

| 期 | 改动范围 | 灰度与回滚 |
|---|---|---|
| **期 0 冻结基线** | 仅新增基线快照与只读门禁脚本，不动表/视图/页面 | 无风险，纯只读 |
| **期 1 模型扩展与回填** | `schema.sql` 加列加 5 表；显式映射表回填 `asset_id/event_id/delta_kind/rollup_policy`；重写 `v_os_usgs_compare` 等视图，旧 11 视图名保留；`build_os_view.py` 仍输出 v1 结构 | 新旧列并存双轨，28 组小计逐字符串相等才进入下一期；备份 `al.db` |
| **期 2 总览去硬编码** | `build_os_view.py` 动态窗口与正负叙事、去 `p_all[2026]`；`os.html` 轴范围/事件竖线/表头模板化；导出 `schemaVersion:2` | 先切总览 + GCC 试点子页；失败仅还原 `os_view.js` |
| **期 3 七子页骨架统一** | `region.js` 统一 6 槽与 `region_module` 插件、事件按 `event_id` 引用、覆盖率与 USGS 分国地图模式 | 按 2+2+3 分批切换；每批跑 13 页回归；末期清理旧字段 |
| **期 4 复核闭环** | `source_check` 巡检 + `reviewDue` 待办 + 与 `fetch_iai.py` 联动 | 巡检只标待复核、不改数值 |

**最大风险点**：28 个自由文本 `additivity_group` 与 78 条事件的语义回填一旦误判，会静默改变小计与页面叙事。对策是期 1 双轨并行 + 逐条人工确认映射表 + 28/28 字符串级等价校验，绝不让正则自动重组加总语义。

**最坚持的 3 条原则**：
1. **厂址国 100% 物理量为唯一国家加总口径**：权益、集团全球、非原铝形态通过 `rollup_policy` 与 `scope_basis` 物理隔离，任何安全视图不得跨 `rollup_policy` 求和。
2. **客观数值与主观判断分离**：时间敏感文案一律由 SQL 视图数值 + 模板生成，禁止在生成脚本/HTML 硬编码年份与「减产」定性；判断进 `viewpoint` 并带时间窗、失效条件与状态。
3. **单源只读 + 基线门禁不可破**：任何改表/改视图必须先保证 2025 七区 2705.9、28 组小计、11 对 USGS、13 页 DOM 逐项闭合，先门禁后切页，永远可一键回滚。

**愿意妥协的 2 个点**：
1. **资产主数据粒度**：若一手资料不足，接受先建「国家 + 项目级」轻量 `asset`（不逐厂逐槽展开），允许 `asset_id` 分批回填、未确认行暂列 `anchor_only`。
2. **电价与结构层深度**：保留欧洲 Eurostat 同口径区内对比图，但跨区一律改为国家卡片/合同锚点，不做跨区单轴柱状对比；本期只扩 `viewpoint` 最小生命周期字段，不新建独立结构层表，也不碰模型层。
