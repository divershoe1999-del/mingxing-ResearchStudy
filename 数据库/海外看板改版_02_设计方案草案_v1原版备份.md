# 海外供给看板改版讨论稿（二）：设计方案草案

> 配套文件：《海外看板改版_01_问题与方向清单.md》（问题定义与已确认前提）。
> 用途：供 Q 与多 Agent 评审、挑错、提替代方案。**本方案尚未落地执行**，所有表结构、SQL、模块名为设计草案。
> 日期：2026-12-29。

---

## 一、设计原则（不可妥协的约束）

1. **国家是展示主语，工厂是存储原子，公司是厂的一个标签**：
   - 国家归属一律按**厂址物理所在国 `country_code`**（一座厂只属于一个国家），不按母公司总部国。
   - 国家口径默认 **100% 物理量**（权益比例不拆国家；如 Qatalum 64.8 万吨/年全算卡塔尔物理产能，股东持股比例存起来备用但本次不做集团权益视图）。
   - **集团视角不做**：不在页面提供「按集团汇总全球产能/产量」的视图；集团级数据仅作为带 `entity_level` 标识的原始披露记录保存在库里供核对，**绝不进入任何国家桶加总**。
2. **页面只显示，数值单源**：所有数值、加总小计、方向词（增产/减产/净增/净减）、图例分段来自 SQLite 规则视图 → `build_os_view.py` → `window.OS_VIEW_DATA` → HTML/JS 渲染。HTML 与 JS 中不手写业务数值，也不手写「减产冲击」这类随时间失效的定性词。
3. **客观描述与主观判断分离**：
   - 客观描述（如「2026 年 1—11 月海外产量同比 +X%」）由 SQL 数值计算生成，永远不过期；
   - 主观/基本面归因（如「本次下滑主要由 GCC 某事件驱动」）作为独立记录存库，带**适用时间窗、证据 datapoint id、失效条件、状态**，过期自动归档，不污染客观图表。
4. **公开权威 + 轻量链接追溯**：优先官方统计（IAI、USGS、Eurostat、各国统计局/能源部）与公司一手文件（年报、季报、交易所公告）。本地不保存大体积原始 PDF，追溯依靠 `URL + 发布日期 + 页码/表号定位 + 原文关键句摘录 + 核对日期`。二手转引一律 `tier=secondary` 且 `usable=0`，不进任何加总（沿用并扩展现有触发器）。
5. **跨口径禁混算**：IAI 区域月度序列是「区域锚」，不可拆分到国；USGS 年度分国序列是「国家对照锚」，不可与 IAI 月度加总或互相替代填充。两套口径在同一页面分区展示并显式标注差异。

---

## 二、总体分层架构（本次做到哪、预留到哪）

```
【数据底座 SQLite: 数据库/al.db】
  现有 6 表：node / metric / source / datapoint / viewpoint / estimate   （全部保留，不推倒）
  新增 3 表：country（国家维表） / asset（厂与项目表） / supply_event（统一供给与政策事件表）
  datapoint 增补外键列：asset_id（可空）、event_id（可空）               （ALTER TABLE 向后兼容）
        │
        ▼  SQL 规则层（os_rules.sql / os_rule_views.py，只写确定性规则与加总口径）
  现有 11 个 v_os_* 视图保留（去掉其中写死年份处）
  新增 v_os_country_* 国家聚合视图、v_os_event_* 事件账视图、v_os_review_due 到期复核视图
        │
        ▼  视图导出层（scripts/build_os_view.py，消除所有写死年份/窗口）
  data/os_view.js → window.OS_VIEW_DATA = { overview, regions: { slug: ... } }
        │
        ▼  看板层（web/os.html、web/os/*.html、web/os/region.js —— 纯只读渲染）
  总览页参数化模块 + 7 子页统一国家主轴骨架

【未来接口，本次只留字段不建上层系统】
  结构层 → viewpoint 表补充时间窗/失效条件/状态列（或独立 thesis 表，见 §8 开放议题）
  模型层 → 沿用独立 estimate 表（value/low/high/formula/assumptions/inputs），与 datapoint 事实表物理隔离
```

---

## 三、底层数据模型设计

### 3.1 `country` 国家维表（展示主语的字典与口径映射）

| 字段 | 类型 | 说明 |
|---|---|---|
| `code` | TEXT PK | ISO 3166-1 alpha-2（如 `RU`, `AE`, `IS`, `CN`） |
| `name_zh` | TEXT NOT NULL | 中文短名（如「俄罗斯」「阿联酋」「冰岛」） |
| `name_en` | TEXT | 英文名 |
| `region_code` | TEXT NOT NULL | 所属页面子页区域：`europe` / `gcc` / `asiaExCn` / `northAmerica` / `southAmerica` / `africa` / `oceania` |
| `iai_col` | TEXT | 对应 IAI 报告列键（`europe` / `gcc` / `asiaExCn` / … / `unrep` / `NULL`）；**仅用于标示覆盖关系与对账，不代表该国数值等于该列** |
| `iai_reported` | INTEGER | 该国是否在 IAI 中单独报告（1/0）；未单独报告国（`**`）标 0 |
| `in_eu` | INTEGER | 是否欧盟成员（用于 EU27 层面政策标注） |
| `usgs_name` | TEXT | USGS 年鉴/MCS 中的国家名（关联 USGS 数据用） |
| `lon` / `lat` | REAL | 国家代表点经纬度（供国家气泡图定位） |
| `sort` | INTEGER | 展示顺序 |

**映射纪律**：`country.region_code` 与 `country.iai_col` 集中维护这一张表，页面区域划分（如俄罗斯归 `europe`、海湾六国归 `gcc`、IAI `unrep` 未报告列涉及哪些国家）全部由此表决定。改归属只改这一行，总览地图、饼图、子页、区域拆解同步生效。库内现有 `datapoint.region_code` 与新表做一次全量核对。

### 3.2 `asset` 厂与项目表（存储原子）

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | INTEGER PK | 内部主键 |
| `code` | TEXT UNIQUE | 稳定编码（如 `AE_ALTAweelah`、`IS_GRUNDARTANGI`，不随改名变） |
| `country_code` | TEXT NOT NULL FK→country.code | **厂址所在国（唯一国家归属）** |
| `name_zh` | TEXT NOT NULL | 中文短名（如「Al Taweelah 铝厂」），给外行看的第一标签 |
| `name_en` | TEXT | 官方英文名（如 `Al Taweelah`） |
| `company_label` | TEXT | 运营/控股股东标签字符串（仅作展示标签，不作为聚合键） |
| `asset_type` | TEXT | `operating_smelter`（在营铝厂）/ `project`（规划/在建项目）/ `curtailment_unit`（独立核算的停产线，可省并并入主厂） |
| `power_type` | TEXT | `gas`（气电）/ `coal`（煤电）/ `hydro`（水电）/ `grid`（网电）/ `mixed` / `unknown`——驱动电力约束口径提示 |
| `lon` / `lat` | REAL | 厂址经纬度（可选，用于地图放大查看明细点） |
| `brief_zh` | TEXT | **一句话背景**（如「阿联酋最大铝厂之一，2026 年受冲击后分阶段重启」），解决外行不认识厂名的问题 |
| `capacity_built` | REAL | 建成产能（万吨/年，100% 物理口径）；空值表示未核到一手吨数 |
| `capacity_operating` | REAL | 在产/运行产能（万吨/年，可空，注明时点于 `asof`） |
| `capacity_idle` | REAL | 闲置/停产产能（万吨/年，可空） |
| `cap_asof` | TEXT | 产能时点（`YYYY-MM` 或 `YYYY`） |
| `cap_source_id` | INTEGER FK→source.id | 产能数据来源 |
| `status` | TEXT | `operating` / `partial_restart` / `curtailed` / `ramping` / `planned` / `closed_permanent` / `unknown` |
| `note` | TEXT | 口径补充说明 |

> 说明：如果某厂的不同时期状态变化需要留痕（如 2026-03 停 50%、2026-09 恢复到 75%），**不覆盖 `asset` 当前状态字段了事**——历史时点状态作为 `datapoint`（`measure_kind='operating_cap'`、`asset_id=...`、`period=...`）保存，`asset.capacity_operating` 只是最新时点的冗余快照（由 SQL 从最新 `datapoint` 刷新或视图直接取最新期，避免两处不一致）。**推荐直接用视图取最新期，快照字段仅作缓存。**

### 3.3 `supply_event` 统一供给与政策事件表（消除 4 处重复手填）

把现在散在 `capPolicy`、`planBars`、`events`、KPI 卡里的同一事件合并为**一次录入**：

| 字段 | 类型 | 说明 |
|---|---|---|
| `id` | INTEGER PK | 事件主键 |
| `region_code` | TEXT NOT NULL | 所属子页区域（用于跨国家检索） |
| `country_code` | TEXT FK→country.code | 单国事件填国家码；**区域级/跨国政策（如欧盟 CBAM、欧盟钢铁行动计划）留 NULL**，用 `jurisdiction_scope` 说明，绝不人为拆成各国份数 |
| `jurisdiction_scope` | TEXT NOT NULL | `country`（单国）/ `region`（区域）/ `eu`（欧盟）/ `company_crossborder`（跨多国公司行为） |
| `asset_id` | INTEGER FK→asset.id | 若明确对应某厂则关联，否则 NULL |
| `category` | TEXT NOT NULL | `capacity_change`（物理产能增减/停复产/新建投产）/ `policy_regulation`（政策法规、关税、CBAM）/ `power_cost`（电力供应与成本事件）/ `ownership_business`（股权收购、集团收入结构等非物理供给事件） |
| `title` | TEXT NOT NULL | 客观事实标题（不带「利好/利空」立场） |
| `event_date` | TEXT NOT NULL | **ISO 规范化起始日期**（`YYYY-MM-DD`；月精度补 `-01`，季精度补季首月 `-01`）——排序只用它 |
| `date_precision` | TEXT NOT NULL | `day` / `month` / `quarter` / `year`——显示时还原为「2026Q3」「2026-04」「2026 年」，既不丢精度又排序正确 |
| `date_end` | TEXT | 事件结束/生效截止日（政策到期日填这里，如 `2026-12-31`；无则 NULL） |
| `direction` | TEXT | `cut`（收缩/减产/限制）/ `restore`（恢复/增产/放松）/ `mixed` / `neutral`——**客观物理方向，替代 `good/warn` 立场色** |
| `tonnage` | REAL | 名义影响吨数（万吨；无明确吨数填 NULL，**没有吨数的事件不进吨数加总**） |
| `tonnage_kind` | TEXT | 吨数性质（决定能否加总）：`realized_delta`（当期已兑现增减，带正负号）/ `in_progress_nominal`（进行中名义规模）/ `stock_base`（存量基数，如现有闲置 18.5）/ `conditional_future`（远期条件性规划）/ `none`（无量化吨数） |
| `status` | TEXT | `announced` / `in_progress` / `completed` / `expired` / `cancelled`（到期状态可由日期与核对记录半自动刷新） |
| `asof` | TEXT | 该状态/吨数的核对时点 |
| `source_id` | INTEGER NOT NULL FK→source.id | 一手来源 |

**兼容与加总规则**：
- `datapoint` 继续存时间序列数值与已核产能/产量事实；`supply_event` 存离散事件。`capImpact` 指标对应的 `datapoint` 行增加 `event_id` 关联到 `supply_event.id`，或改由视图直接从 `supply_event` 汇总（推荐后者：**事件吨数以 `supply_event` 为唯一真源**，不再在 `datapoint` 重复存一份事件吨数，现有 `os.supply.region.capImpact` 行迁移过去或做映射视图）。
- 前端「影响小计」由 SQL 视图输出，默认只加总 `tonnage_kind='realized_delta'`；其余三类在各自分组内单独显示小计并写明「名义/存量/条件性，不与当期兑现混加」。

### 3.4 `datapoint` 增补列与防错约束

- `ALTER TABLE datapoint ADD COLUMN asset_id INTEGER REFERENCES asset(id);`
- 保留现有 `entity_level` 并明确取值枚举：
  - `country`：国家尺度事实（`country_code` 必填）；
  - `plant`：单厂事实（`asset_id` 必填，`country_code` 由 `asset` 派生一致）；
  - `region_iai`：IAI 区域列（`country_code` 必须为 NULL）；
  - `group_global` / `company_scope`：公司集团或跨多国产能口径（`country_code` 必须为 NULL，`asset_id` 必须为 NULL——**用触发器强制：集团口径行不得填 `country_code`**，从根上防止 Alcoa 全球/集团产能混进美国或欧洲加总）。
- 唯一索引 `ux_datapoint_fact_key` 与现有二手拦截、时间边界、产品形态触发器全部保留，并为 `asset_id` 维度扩展 `fact_key` 生成规则（如 `plant_cap:<asset_code>:<period>`）。

---

## 四、核心口径问题的处理规则

### 4.1 国家产能怎么加总（确定性规则）

- 国家建成/在产产能 = `SUM(asset 或最新 plant_cap 数据点.value)`，`GROUP BY asset.country_code`（仅限 `country_code IS NOT NULL` 的厂级记录）。
- **覆盖率透明**：凡存在「缺一手吨数未计入」的国家，视图同时输出：
  - `covered_countries`（有数值的国家数）与 `missing_countries`（已知名单但缺一手吨数的国家名，如波黑、黑山）；
  - 卡片和矩阵脚注自动生成：「已核到一手吨数的 N 国合计 X 万吨/年；M 国（名单）因缺一手披露未计入合计」——**不用局部加总冒充「欧洲总产能」**。
- 国家状态堆叠段：`在产 / 重启中 / 闲置停产` 三段之和 ≤ 建成；无分段一手数据的厂只进「建成合计」，不硬拆三段，堆叠图注明「分段仅覆盖有官方状态披露的厂」。

### 4.2 国家产量：IAI 与 USGS 各归其位（回答 Q 对 USGS 的两个疑问）

1. **IAI 是月度趋势的主锚（权威行业组织官方月度统计）**：
   - 来自国际铝业协会（IAI）官方月度报告，与总览页 2025 年七区域之和 2705.9 万吨、2026 年 1—11 月 `overseas_ex_unrep` 2315.8 万吨完全同源；
   - 局限：只到 IAI 区域列粒度，未单列国家不可拆。**页面只展示区域月度曲线，不画 IAI 分国产量地图。**
2. **USGS 是「分国年度对照锚」，不是 IAI 的替代品**：
   - 为什么用 USGS：对 IAI 未单列或未覆盖的国家，公开、免费、可在线核对且全球覆盖统一口径的官方/准官方分国年度统计极少，USGS（美国地质调查局）年鉴与 MCS 是国际可比性最强的公开分国基准；有条件时优先并列该国国家统计局/能源部官方值（若口径一致则标明来源，不一致并列展示不强行合并）。
   - 为什么写 `2025e`：`e` 是 USGS 官方标注的 **estimated（初步估计值）**。USGS《Mineral Commodity Summaries》（MCS）通常在次年 1—2 月发布，此时上一年的最终统计尚未收齐，故 2026 年初版 MCS 中的 2025 年产量标为 `2025e`。这不代表「2025 没结束」，而代表「发布方尚未定稿」。USGS 后续年鉴（Minerals Yearbook，滞后约 1.5—2 年）或次年 MCS 修订值才会给 `r`（修订）或去 `e` 终值。
   - **展示与更新规则**：
     - 凡 `e` 值，图例、表头、悬停必须显式显示「2025e（USGS 初步估计）」，并在说明里用一句话解释 `e` 的含义；
     - SQL 视图不硬编码 `period='2025'`（改掉 `v_os_usgs_compare` 里的写死年份），改为取该国最新可用年度，同时保留历史年份序列供切换；
     - 每次更新检查是否有去 `e` 终值或修订版，若有则新增一行新来源版本、旧行标记历史版本，不静默覆盖留痕。
3. **分国地图与饼图的口径**：子页国家产量图若启用，**只用同一年的 USGS（或各国官方同口径）年度数据**画国家气泡/饼图，标题直接写「2025e 各国原铝产量（USGS 口径）」，旁挂 IAI 区域合计作参照框，二者绝不相加。

### 4.3 电价与电力约束：放弃「一张零售电价柱状图比天下」

各国电力成本结构差异大（GCC 自备气电、印度自备煤电、印尼/马来西亚水电），直接比「非居民零售电价」对 GCC/印度没有代表性。建议「电力与成本约束」作为**独立固定模块**（不再与运行进度抢 `chartPower` 一个槽位），内部允许三种受控形态，**标题显式标明本页用的是哪一种**：

- **形态 A：官方电价序列/地区对比**——仅在统计口径一致时画折线/柱状（如欧洲 Eurostat 非居民工业电价，注明税前/税后 `xTaxKwh`、EUR/MWh、半年度频率；可补 Eurostat 其他可比国，但标题写「欧盟官方统计非居民电价」而非「电力成本」）。
- **形态 B：企业披露电力成本/长协锚点**——用散点卡或带数值标签的独立标记展示（如某公司年报披露的电价或电力成本占比、某国气电长协价区间），**不连线、不取均值、不画成连续排名柱**，标注「合同/自备电口径，不可直接与零售电价比较」。
- **形态 C：电力供应约束事件卡**——对没有公开可比电价的国家（多数 GCC、部分亚洲/非洲国家），展示电力侧客观事实：自备电比例、水电来水/枯水期约束、限电公告、气价机制（数据来自 `supply_event` 中 `category='power_cost'` 的记录 + 电力结构占比数据点）。

运行进度/负荷比例另设独立模块或并入国家矩阵的「运行率」列，不再借电价图槽位出现。

---

## 五、页面设计方案

### 5.1 总览页 `web/os.html`

#### 02 区域拆解：拆成「参数化客观增减拆解」+「历史冲击事件复盘」两块

1. **参数化客观区域增减拆解（自动滚动，无 AI 定性词）**
   - 数据源：改造 `v_os_iai_period`，不再只算「1 月到 MAX(月)」一种窗口，支持按年/窗口汇总；`build_os_view.py` 从 `SELECT MAX(period) FROM v_os_iai_monthly` 推出：
     - 最新年度 `Y_max` 与已出月份 `upto`；若 `upto=12` 则显示「2026 年全年」否则「2026 年 1—{upto} 月」；
     - 同比基期自动取 `Y_max-1` 同月区间（`prev_*` 与 `delta_*` 由 SQL 算好）。
   - 标题模板：`{display_period} 海外各区域原铝产量同比{净增/净减/增减分化}分解（IAI 区域口径，万吨）`——**「净增/净减」由海外总增减 `SUM(delta)` 的正负号自动选择**，不再写死「减产」。
   - 前端坐标轴与表头全部动态：纵轴根据数据 min/max 加 10% 余量自适应；X 轴月份范围用 `period_start`—`period_end` 生成；事件竖线不再钉死在「3 月」，改为引用带 `event_date` 的事件（落在所选窗口内才画，标签用序号+折叠注释）。
   - 月度对比折线（原「实线 2026、虚线 2025」）改为「实线 `{Y_max}`（截至 `{upto}` 月）、虚线 `{Y_max-1}` 同期」，窗口取最近 24 个月或所选区间，随最新月份自动平移。
   - 若保留手动交互，可在该模块加「年度下拉 / 自定义起止月」选择器（纯前端在已导出的月度 SQL 序列上筛选重算，不改库），默认停在最新 YTD。

2. **历史冲击事件复盘区（如「2026 年海湾与莫桑比克供给冲击复盘」）**
   - 把现在写死的「GCC 1 月→4 月降至…」「Mozal 停产后维持低位」等内容从 Python 字符串里拿出来，作为**带时间窗的历史事件复盘卡**存储（见 §8 `viewpoint` 扩展），每张卡包含：
     - 标题与自定义观察窗口（如 `2026-01` 至 `2026-11`）；
     - 支撑数据点 `support_dp`（明确的 `datapoint.id` 列表，如 GCC 1 月、4 月、11 月产量行 id）——**展示数字由这些 id 从库里实时取值填入模板**，改库数字卡片同步变；
     - 失效/归档条件与状态（`active` 当前有效 / `archived` 历史归档）。
   - 以后 2027 年有新冲击，新增一张复盘卡；2026 这张可归档保留作历史复盘，不被覆盖，也不会冒充「当前最新趋势」。当前仍处事件窗口内的显示为「进行中冲击跟踪」，窗口结束满一定时间后转「历史复盘」。

#### 03 减产与复产：拆成三类受控子块，按贡献选样

不再混排 4 张 EGA 进度卡，改为：

- **A. 连续恢复进度跟踪**（只放有固定分母、多期可比官方序列的对象，如 EGA 电解槽重启进度：分母 1,262 台，227/631/766/987 台 → 18%/50%/61%/75%；每次更新追加新 `datapoint` 行即可自动延长折线/进度条）。副标明确「电解槽重启比例 ≠ 实际产量恢复率」。
- **B. 区域增减主要贡献事件台账**（从 `supply_event` 自动选取：默认取所选时间窗内 `category='capacity_change'` 且 `|tonnage|` 最大的前 N 条，或人工精选但注明选取依据）。选样规则与 02 节区域增减贡献挂钩——GCC 减幅大则海湾核心事件优先，美洲/非洲贡献大则相应事件进列表，不再全由 EGA 占满。
- **C. 企业/区域定期产量披露对照**（公司季报产量或区域月度产量），单列一类，标明 `period` 与口径（集团口径仅作公司披露参考、不进国家加总）。

### 5.2 地区子页统一骨架（国家为主语，7 子页同构）

所有 7 个子页共用以下从上到下的模块顺序与槽位语义（无数据的模块显示「暂无该口径一手公开数据」空态，不用别的指标顶替槽位）：

```
【页面标题区】区域中文名 + IAI 口径说明（如欧洲含俄罗斯及 2025-01 列拼接说明）+ 核对日期
【政策日历提醒条】（自动扫描 supply_event.date_end / 计划投产月，列出未来 6 个月与已过期未核实的节点：
                   例「Slovalco 政策节点 2026-12-31 到期 → 状态：待核实是否延期」，纯规则判断，不写死文案）

【顶部 4 张固定语义 KPI 卡】（槽位语义固定，频率与时点写在副标，月度更新只动该动的卡）
  卡1「区域月度流量锚」：IAI 该区域最新月产量 + 同比（自动月度更新；附 YTD 累计与同比）
  卡2「国家产能合计（一手已核）」：SQL 按国家加总建成/在产产能 + 覆盖国数（副标标时点与缺失国提示）
  卡3「闲置与重启弹性」：已核闲置产能合计 + 重启中产能合计（副标标时点与口径）
  卡4「当期已兑现增减 / 净影响」：当前窗口内 capImpact 中 realized_delta 加总（无则显示「在建+条件性规划 X 万吨/年（不计入当期）」并明确标类型）
  → 政策到期日移出 KPI 卡进提醒条；单集团产能、单厂规划不再冒充区域指标占卡位。

00 国家分布与占比（国家主语的直观总览）
  - 左：区域国家气泡地图（复用总览地图技术与 world_outline.js；气泡面积=建成或在产产能，闲置部分用内环/半透明区分）
        可切换「产能口径（100% 物理，时点 X）」与「产量口径（USGS YYYY 或 YYYYe 年度）」；
        产量模式下未报告/无数据国家显示为灰色并说明，绝不把 IAI 区域总量摊给各国。
        大洋洲等 ≤2 个产国：自动退化为紧凑型国家卡片对比，不硬画稀疏大图。
  - 右上：国家产能/产量排序条形图（国家中文名为主标签，悬停显示主要厂标签）。
  - 右下：区域内国家占比饼图（分母为该口径下已核国家合计，标题写明「占已核合计比重」，避免被误解为占全球比重）。

01 国家产能矩阵（替代现在的公司罗列主表）
  每行 = 一个国家：
    国家中文名 | 已核厂数 | 建成产能(100%加总) | 在产 | 重启中 | 闲置 | USGS 产能对照(同年) | IAI 覆盖标识(单列/**) | 展开按钮
  点击「展开」→ 展开该国旗下厂/项目明细小表：中文短名（英文名）、公司标签、电源类型、产能/在产、状态、时点、
               一句话背景 brief_zh、直达来源链接（带页码/摘录弹层）。
  → 公司只是行内标签；Rio Tinto 不同国家的厂各自出现在对应国家行下，自然解决跨国归属问题。

02 产量双锚（左右分区，明确不同口径）
  - 左：IAI 区域月度产量与同比曲线（v_os_iai_monthly + v_os_iai_monthly_yoy 自动滚动最新月，带累计/同比切换）。
  - 右：USGS 分国年度产量表/条形图（最新年度 + 上年修订对照；标 `e`/`r` 与口径注释；有官方终值的国家并列官方值并分别标来源）。

03 规划与新建弹性（按国家聚合，吨数分级）
  - 按国家 GROUP BY 汇总 supply_event / 项目类 asset 中 category='capacity_change' 且为规划新建的记录，分三档展示：
      ① 已投产/已实现（仅作对照，不重复计入未来增量） ② 在建/进行中名义规模 ③ 远期/条件性规划（高不确定性，虚线或斜纹柱）
  - 每个国家条上可展开项目清单（项目中文名、国家、吨数、预计投产时间精度、来源链接）。

04 电力与成本约束（独立固定模块，按 §4.3 三种受控形态展示，标题写明形态）
  - 运行进度/负荷比例若存在官方连续序列（如某国/某厂官方负荷），以小型独立进度列表放在本模块下方或国家矩阵运行率列，不与电价混图。

05 供给与政策事件：「影响账 + 三泳道时间轴」双视图（同一 supply_event 表渲染，不再重复手填）
  - 上半「产能影响账（SQL 加总）」：
      只列带吨数的 capacity_change 行，按 tonnage_kind 分组显示小计（默认突出「当期已兑现净影响」，其余组折叠或并列小计且注明不可跨组加总）；
      无吨数政策法规（CBAM、钢铁行动计划）不进此表，避免占行。
  - 下半「真实日期定位的三泳道时间轴」：
      泳道 1 政策法规（jurisdiction_scope 标识 EU27 还是单国，不拆吨数）
      泳道 2 产能物理增减（点大小映射 |tonnage|，颜色仅表示客观方向：收缩=蓝/橙、恢复=青/绿、混合=灰，顶部固定图例「颜色仅代表产能增减方向，不代表价格利好/利空」）
      泳道 3 电力与成本事件
      横轴按 event_date 真实时间比例定位；同日期碰撞做纵向错位堆叠；点悬停显示标题、吨数性质、状态、来源链接。
      date_precision='quarter' 的画成该季度的浅色区间带 + 日期文字「2026Q3」，不再靠字符串排序。
  - 底部默认折叠「经营与股权动态（不改变物理产能）」：category='ownership_business' 的记录（如股权收购、集团收入占比）收在这里备查，不占主时间轴。

06 口径要点与来源核对（口径说明就近放在对应模块标题旁的 ⓘ 折叠块内，不集中堆在页面开头——呼应 Q 此前要求）
  - 来源展示改为「按指标/模块就近挂链接 + 页底完整来源清单」：每个图/表右上「来源 N 条」展开直接看到：
      机构名 | 文件标题 | 发布日期 | 原文链接（新窗口打开） | 页码/表号定位 | 原文关键句摘录（中文注释可选） | 核对日期。
```

---

## 六、信息来源追溯的轻量落地方案（不存大 PDF）

1. **复用 `source` 表现有列**：`org`（机构）、`title`（原文标题）、`pub_date`（发布日期）、`url`（原文链接）、`tier`（现有枚举为 `primary` 一手 173 条 / `secondary` 二手 13 条，继续保持，区分官方统计还是公司披露用 `source_type` 字段）、`source_type`（来源类型细分）、`upstream` / `upstream_url`（若为转载二手页，标明上游原始出处与上游链接）、`traced_on`（核对日期）、`access_way`（在线 HTML / PDF 直链 / 交互查询页）。
2. **页码与原文摘录放哪**：利用 `datapoint.extra_json`（已存在）存：
   ```json
   {"locator": "Annual Report 2025, p.118, Primary aluminium production table",
    "quote": "Total smelter production ... 1,234 kt",
    "quote_zh": "原铝总产量……123.4 万吨（译者注）"}
   ```
   前端「来源弹层」直接从 `datapoint` JOIN `source` 读出这三样。**这样即使半年后网页改版或 PDF 打开慢，用户也能凭摘录和页码快速定位核对，而无需在本地囤积几十个 30MB 的 PDF。**
3. **死链巡检（半自动）**：新增轻量脚本 `scripts/check_source_links.py`，对库内海外 `source.url` 发 HTTP HEAD/GET（限速、失败重试一次），把状态码与检查日期记入一张小表或 `data/link_check_report.json`；链接失效只提示「待补新链接」，不自动删数据。权威域名白名单优先（`international-aluminium.org`、`usgs.gov`、`ec.europa.eu/eurostat`、各国官方统计局与交易所披露平台）。

---

## 七、自动化/半自动更新闭环（让底座能滚起来）

把「更新」分成四级频率，各自有明确触发方式与落库入口，更新后统一走一键流水线：

| 频率 | 数据类别 | 更新方式 | 自动化程度 |
|---|---|---|---|
| 月度 | IAI 各区域月度产量、中国产量（NBS） | `fetch_iai.py` / `fetch_nbs_monthly.py` 抓取 → 写 `datapoint`（幂等 `fact_key` 去重，已存在则跳过或核对） | 可全自动 + 异常门禁人工确认 |
| 事件驱动（周/双周人工触发半自动） | 停复产进度、新建项目投产、政策延期/到期 | 固定核查清单（跟踪来源 RSS/公告页清单 + 公司季报日历）→ AI 辅助提取候选事件与原文摘录 → **写入前校验吨数性质、来源 tier、厂-国映射** → 入 `supply_event` / `datapoint` | 半自动（机器找候选、规则校验，入库留核对记录） |
| 季度 | 公司季报产量、运营负荷、电力成本披露 | 季报发布日历提醒 → 提取 → 按 `asset_id` 与 `period` 入库 | 半自动 |
| 年度 | USGS MCS（次年 1—2 月，`e` 值）、USGS 年鉴终值、各国官方年鉴 | 年度脚本/流程拉取或结构化录入，自动滚动 `v_os_usgs_compare` 年份 | 半自动 |

**一键流水线扩展**（在现有 `rebuild_overseas_pipeline.py` 的 `build_db.py → build_os_view.py → verify_web.js` 之后追加）：
1. `verify_os_rule_layer.py`（库内规则、触发器、二手拦截、IAI 加总门禁）；
2. `verify_step3_single_source.py`（页面只读单源验证，需适配新的 `OS_VIEW_DATA` 字段）；
3. 新增 `verify_country_closure.py`：
   - 每个厂 `asset` 恰好属于 1 个 `country`；所有 `entity_level='plant'` 的产能数据点 `country_code` 与 `asset.country_code` 一致；
   - 集团/公司口径行 `country_code IS NULL`（触发器已强制，这里再查一次历史数据）；
   - 国家矩阵加总 = 顶部卡 2 加总 = SQL `v_os_country_cap` 结果；
   - 事件影响账各组小计 = 页面显示小计，且不同 `tonnage_kind` 之间零混加；
   - 无 `NaN`、`undefined`、残留「骨架待填」（无头 Edge `--dump-dom` 剥 `<script>` 后检查）；
   - 关键基线回归（见 §九）。

---

## 八、结构层与模型层：本次只留最小接口（不越界实现）

Q 明确结构层（控制主观/基本面分析）与模型层（盈利预测/估值）以后慢慢讨论、现在不实现。为避免下次又推倒，本次只做两件低成本的事：

1. **`viewpoint` 表补 5 个可空列（向后兼容 `ALTER TABLE`）**，用于承接总览「历史冲击复盘卡」和子页「口径/趋势注记」中属于判断的部分：
   - `window_start` TEXT（如 `'2026-01'`）、`window_end` TEXT（如 `'2026-11'` 或 NULL 表开放）；
   - `scope_key` TEXT（如 `'overview'`、`'europe'`、国家码 `'RU'`——标明判断适用空间范围）；
   - `invalid_if` TEXT（自然语言失效条件，如「GCC 月度产量连续 2 个月回到 1 月的 95% 以上」）；
   - `status` TEXT DEFAULT `'active'`（`active` 当前有效 / `review` 待复核 / `archived` 历史归档）。
   - 现有 `claim`（判断文本，可用 `{dp:1421}` 占位符引用 `datapoint.id`）、`support_dp`（JSON id 数组，如 `'[1421,426]'`）、`my_comment` 继续用。
   - **规则**：看板渲染 `viewpoint` 时，`status='active'` 且当前观察窗口落在 `window_start`—`window_end`（或允许展示复盘）内才显示为「当前判断」；窗口外自动标「历史观点（{window_start}—{window_end}）」并降低视觉权重；`support_dp` 里的数字永远实时从库取值。这样即使不做完整结构层，AI 写的叙事也不会在 2027 年伪装成当期事实。
2. **模型层不动**：盈利预测/估值继续走独立的 `estimate` 表（已有 `formula`、`assumptions`、`inputs` 字段），任何预测值不得写入 `datapoint` 事实表（`origin`/`record_type` 已可区分，继续保持）。

---

## 九、迁移实施步骤与对账基线（供评审工作量与风险）

### 阶段划分建议

- **Phase 1：库结构与数据结构化（不改页面外观）**
  - 备份 `al.db` 与现有 `web/` 文件到系统 Temp；
  - `schema.sql` / `build_db.py` 增加 `country`、`asset`、`supply_event` 三表与 `datapoint.asset_id`（及事件迁移映射）、`viewpoint` 5 个可空列、集团口径触发器；
  - 编写一次性迁移脚本 `scripts/migrate_country_model.py`：读取现有 `web/os/data/regions.js`（`curCap`、`planCap`、`capPolicy`、`events` 等）+ `os_rules.sql` 现有视图，抽取厂/项目清单生成候选 `asset` 行与 `supply_event` 行，**人工核对厂-国映射表（重点核对跨国企：BALCO 股东与厂址分离、INALUM/Press Metal 水电归属、Rio Tinto/Alcoa/Norsk Hydro 多国厂）**，回填 `country_code`；
  - 把 `regions.js` 中的 `capPolicy`/`planBars`/`events`/`kpis` 中的事件性重复项收敛为 `supply_event` 单一录入（`regions.js` 此后只保留非数值标签模板或彻底退役由库生成，二选一需定——**推荐让 `build_os_view.py` 完全从库生成，不再回头读 `regions.js` 的数值结构**，终结目前「模板在 JS、数值在库」的混合态）。
- **Phase 2：规则视图与导出层去硬编码**
  - `os_rule_views.py` 新增 `v_os_country_cap_summary`、`v_os_country_output_usgs`、`v_os_event_ledger`、`v_os_review_due` 等视图；
  - 清理所有写死时间：`build_os_view.py` 的 `2026`/`2025`/`2026-11`/`'2025-01'` 以及 `v_os_usgs_compare` 的 `o.period='2025'`；
  - `build_os_view.py` 输出新版 `OS_VIEW_DATA`（overview 参数化拆解 + 历史复盘卡 + 三类复产数据；regions[slug] 国家主轴全套数据与就近来源数组）。
- **Phase 3：前端切换**
  - 重写/重构 `web/os/region.js` 与 7 个子页 HTML 骨架（7 子页共用同一 `region.js` 渲染器，**建议同版本一次性切换骨架**，避免新旧两套 DOM 协议在一个 JS 里分叉；如需灰度，可按 `slug` 白名单逐页放量但保持旧渲染分支独立文件，完成后立即删旧分支）；
  - 改 `web/os.html` 的 02、03 节为参数化容器。
- **Phase 4：验证与文档**
  - 跑 `python 数据库/scripts/rebuild_overseas_pipeline.py` + 三个 Python/Node 校验脚本；
  - 在 `al.db` 的 Temp 副本上做变异测试（改某国某厂产能、把 IAI 最新月加一个月、把某政策日期改到过去），验证页面国家矩阵、饼图、小计、到期提醒、标题方向词全部自动变化，且正式库与正式 `os_view.js` SHA-256 不变；
  - 无头 Edge 渲染 8 个海外页面截图人工审阅；
  - 更新 README 与改版记录文档。

### 任何改版不得破坏的对账基线（当前已实证）

| 对账项 | 当前基线值 | 改版后允许的变化 |
|---|---|---|
| 库表计数基线 | `node` 37 / `metric` 105 / `source` 186（新增来源会增）/ `datapoint` 1718（迁移去重事件吨数会调整，需给出迁移前后差异清单） | `metric` 与 `source` 只增不减（除非明确合并重复项并记录） |
| 二手纪律 | `tier='secondary' AND usable=1` = **0**；二手拦截触发器生效 | 恒为 0 |
| 7 子页 IAI 2025 年之和 | **2705.9 万吨** = 总览 IAI 区域列加总 | 完全相等（IAI 历史数据不因前端改版而变） |
| 2026 1—11 月海外合计 | `overseas_ex_unrep` = **2315.8 万吨**（截至当前最新月；若后续月度更新则按新窗口对账） | 页面任一处引用该窗口值必须与 SQL `v_os_iai_period` 一致 |
| 液态非权益产量 `os.supply.region.output` | 35 行（24 非 IAI `curOut` + 11 国 USGS MCS `2025e` 每国唯一一行） | 迁移到国家/厂模型时**不得把权益产量或其他形态产量混入该口径**；国家产量视图与 `os.supply.region.output` 对得上 |
| 地图气泡与 SQL | 原 64 个气泡与 SQL 一致 | 改为国家气泡后，气泡值与国家维表 + SQL 加总逐国一致 |

---

## 十、留给多 Agent 重点讨论/拍板的开放决策点

以下是我给出推荐方案的争议点，建议多 Agent 讨论时重点挑战：

1. **`regions.js` 的去留**
   - 推荐：迁移完成后，页面数值、国家名、厂名、事件、链接全部从 SQLite 生成 `OS_VIEW_DATA`，`build_os_view.py` 不再用 Node `eval` 去读 `regions.js` 模板（目前 `load_templates()` 还要读它拿非数值标签，是双源隐患）。`regions.js` 归档为历史文件。
   - 备选：保留 `regions.js` 仅存文案模板——缺点是文案与事件/国家名仍会两处维护。
2. **事件吨数是否继续双写进 `datapoint`**
   - 推荐：事件吨数只存 `supply_event.tonnage`（配 `tonnage_kind`），影响账 SQL 直接汇总 `supply_event`；`datapoint` 只存真正的观测/披露数值序列与产能存量（`plant_cap`、`output` 等），不再为每个新闻事件在 `datapoint` 造一行 `capImpact`。
   - 需要讨论的代价：现有 `os.supply.region.capImpact` 指标和 `ux_datapoint_fact_key` 测试都围绕 `datapoint` 建，改动要同步更新 `verify_os_rule_layer.py` 与第三步校验脚本；若评审认为保留 `datapoint` 统一度量更好，备选是保留 `datapoint` 行但通过 `event_id` 外键与 `supply_event` 1:1 绑定，由触发器保证数值一致（复杂度更高，不太推荐）。
3. **`viewpoint` 加列 vs 新建独立 `thesis`（论点）表**
   - 推荐先用 `viewpoint` 加 5 列（改动最小，现有 `support_dp` 机制直接复用）。
   - 备选：新建 `thesis` 表并把 `viewpoint` 定位退回「外部机构观点记录」（`viewpoint` 本义是来源机构观点，Q 自己的判断叫 `thesis` 语义更纯）。若多 Agent 认为概念洁癖重要，可选后者。
4. **无一手吨数小国的处理**
   - 推荐：国家矩阵照列国名但产能留「—（未核到一手吨数）」，国家加总注明覆盖国数；严禁用二手媒体数填入合计（二手只可写在脚注且标 `usable=0`）。
   - 备选：对某些确实无官方披露的国家允许引用 IAI/USGS 国家级估算值，但必须单列「估算口径」不与「厂级加总」混在一个数字里。
5. **国家产能地图与「厂点地图」的层级**
   - 推荐：默认国家气泡（国家主语），点击国家或「展开」后看该国厂列表（厂列表给经纬度小点或纯表格）。不建议默认画 200+ 厂点散点图（又乱又违背国家主语初衷）。
6. **历史复盘卡的数字更新策略**
   - 推荐：复盘卡内的描述数字绑定 `support_dp`（固定引用历史时点的 `datapoint.id`），因此 2026 年 1 月数值永远是 2026 年 1 月实际值（除非 IAI 官方修订该月历史值，修订后卡片自动反映最新修订值并注明口径）；而复盘卡的「是否仍是当前主因」由 `status` + `window_end` 控制。需讨论：IAI 修订历史月份时，历史复盘卡文案里的定性描述是否需要提示「数据已修订」——建议加一个简单的「`support_dp` 最后修订时间晚于观点 `added_on` 则显示小标记『基础数据有更新，建议复核表述』」。
7. **中国在内/海外口径边界**
   - 总览地图和饼图含中国（已定），子页不含中国。`country` 表应把中国也录进去（`region_code='cn'` 或 `is_overseas=0` 标记），保证总览地图的国家映射同样走 `country` 表一张字典，不再在 `os.html` 单独维护一套国家→坐标/名称映射。

---

以上两份文档均已写入 `数据库/` 目录，可直接作为多 Agent 讨论的输入材料。
