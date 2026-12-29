# P1（02草案立场）第3轮：终辩交锋、收敛定稿与互评

以下事实均用只读连接查询 `al.db` 复核，仓库文件零改动。第2轮我方已主动认改事件吨数与日期精度，本轮结合三家交锋稿进一步收敛并做终轮补刀。

## 一、正面回应别人打在你方身上的批评

### （一）对8类集中批评的回应

**1. 事件吨数迁 `supply_event.tonnage` 击穿规则层与第三门禁，单字段也压扁多度量（P2、P3、P4）。**
回应：**接受修正**（第2轮已改回，本轮定稿锁死）。吨数数值只留 `datapoint` 的 `capImpact` 行，保留 `fact_key` 唯一索引与 `usable` 纪律；`supply_event` 只存事件身份、分类、方向、日期、状态与来源，**删除 `tonnage` 列**。关联不用 P4 的 `event_datapoint` 多对多桥表，直接在 `datapoint` 加可空 `event_id` 外键——一条事实行只属一个事件，桥表只会带来重复挂接与旁路风险。一事件多度量（名义产能、实际停产量、槽数比例）由 `datapoint` 多行各自带 `metric_id/measure_kind/unit/period` 表达，视图绝不按 `event_id` 粗暴 `DISTINCT`。对 P2 的28组小计对拍：`v_os_cap_impact_summary` 一期保留 `additivity_group` 兼容列先过旧等价锁，二期切按新 `tonnage_kind` 分组的视图，旧小计归档留痕。

**2. 四态吨数分不清「已含现有装机」，§5.1.1「前端筛选重算」违背页面只显示（P2）。**
回应：**接受修正**。①删掉前端重算说法：不用 SQLite 没有的参数化表函数，而是扩展现有 `v_os_iai_period` 的 `grids` 网格，在 SQL 里预生成「最新YTD及上年同期、最近完整年、近四季滚动」等预设窗口数组导出，前端下拉只切换渲染、不做 `SUM` 或同比计算。②吨数性质改为 `datapoint.tonnage_kind` 单列六类 CHECK 枚举：`realized_delta`（当期已兑现）、`ongoing_nominal`（进行中名义）、`stock_base`（存量基数）、`snapshot_shock`（时点冲击规模，收纳海湾 `-206.76`）、`in_shell`（装机内爬坡，对应3行 `141.5`）、`conditional_future`（远期条件）。不采 P2 的三列组合（P3 已批其组合无约束），「当期净影响」只加总 `tonnage_kind='realized_delta'` 且同单位同期间行，其余五类各组独立小计。`in_current_cap` 实测在 `capImpact` 52行全NULL（仅 `planCap` 等19行有值），不再作准入依赖。

**3. `asset` 三个 REAL 快照双写漂移，`SUM(asset 或…)` 的「或」不可执行（P3、P4）。**
回应：**接受修正，比第2轮更彻底——`asset` 零产能数值列**。删 `capacity_built/operating/idle`（时点由数据点 `period` 表达），产能与三段色段只存 `datapoint`（`color_seg_json` 继续走 `v_os_cap_stack` 残差校验）。国家加总去掉「或」字：在 `v_os_country_cap_fact` 里用 `ROW_NUMBER() OVER (PARTITION BY country_code ORDER BY 来源优先级, 时点 DESC)` 每国只选一条主基准（优先已核完备厂级加总，否则国家 `curCap` 汇总行），并 `WHERE record_type<>'usgsCompare'` 排除对照行。实测32行 `curCap` 是国家汇总行，保持 `entity_level='country'`，不伪造成单厂 `asset`；国家锚与厂明细在展开区并列展示但不同时进同一 `SUM`。

**4. `country.iai_col` 诱导归入 `unrep`；`region_code` 静态单值改写历史（P3、P4）。**
回应：`iai_col` **接受修正并比第2轮更进一步**——直接删整列。实测 `v_os_iai_monthly` 8个数据列全是区域列加 `cn_iai`，没有任何单一外国独占一列，`iai_col` 留着只会与 `region_code` 重复并诱导 `GROUP BY`。`country` 只留 `region_code`、`iai_reported`、`usgs_name`；`unrep` 只读 IAI 视图。对 P4 的 `country_region_map` 有效期映射表：**坚持反驳，本期不建**。`country.region_code` 是当前展示归属，IAI 历史数存在固定报告列里不会被它改写；给展示归属套 `valid_from/valid_to` 与 P4 给 `asset` 厂址国套有效期的过度建模同质。采纳 P4 自己给的备选：在 `country.note` 与页面口径注记写明「分国历史对照按当前展示归属重述，IAI 区域历史列按原报告列不变」。

**5. 补 `-01` 伪造日期，绕过精度字段就钉死季首（P3）。**
回应：**接受修正**（第2轮已改区间，本轮统一命名）。`supply_event` 存 `start_date`（起日）与 `end_date`（**含尾日**，如 `2026Q3` 为 `2026-09-30`）加 `date_precision`；触发器校验起止跨度与精度匹配。排序用 `start_date, end_date`；时间轴 `day` 精度画点，其余画区间带并标「2026Q3」；到期统一判 `date('now') > end_date`（含尾日已过才算过期），既无假发生日，也根治字符串比季度。

**6. `locator/quote` 塞 `extra_json` 违反纪律且重复复制（P2、P3）。**
回应：**部分接受、部分反驳**。接受移出 `extra_json`：改在 `datapoint` 加真实可空文本列 `locator/quote`（纯展示文本，规则SQL从不引用，避开「不作规则依据」争议）。不同数据点本就在不同页码/表行，摘录不同各存各的并非冗余。**坚持反驳** P2/P3 分歧清单里坚持的「`source` 加单值 `locator/quote`」：实测 `source_id=35` 一个源挂1110条跨月数据点，单值列只能存一页一句话、更新即覆盖。折中：`source` 只加 `last_checked_on/http_status`（采纳 P2 弃用巡检日志表的修正）；`locator/quote` 放 `datapoint` 列，无数据点行的纯政策事件在 `supply_event` 自带 `locator/quote` 两列兜底，不建定位表或来源桥表。

**7. `region_code` 核对误杀「81行跨境事件」（P2）。**
回应：**接受边界划分，但纠正数字并澄清原意**。02草案 §3.1 只写「做一次全量核对」，从未设 `datapoint.region_code=country.region_code` 触发器（设该触发器的是 P3，我方同样反对）。实测「81行」是6个国家在 `os.supply.region.*` 下的**全部行数之和**；真正跨区的只有 **14行**（4行 `capPolicy`+10行 `event`），产能/产量/USGS 正式列跨区为 **0**。且14行里 id `1541/1542/1547` 讲的是委内瑞拉与巴西产量，仅因发布机构叫「美国地质调查局」被打上 `'US'`，是机构名误匹配而非合法主体国。落地：`datapoint` 只校验厂级国别一致（`asset_id` 非空则国家码等于 `asset.country_code`）；`supply_event.country_code` 明确为受影响物理国（可空）+ 已有 `jurisdiction_scope`，另加一列可空 `origin_country_code` 记政策发起国；14行逐笔清洗，机构误配行置 NULL。

**8. Phase 1 迁移脚本读 `regions.js` 与退役它冲突（P2）。**
回应：**接受收紧运行边界，区分离线导数与稳态管线**。Phase 1 迁移脚本读旧 `regions.js` 导出中文标签与候选行是一次性 ETL——P3 在 round2 补强6也承认这步合理。真正破坏单源的是稳态 `build_os_view.py` 的 `load_templates()` 每次构建仍 Node `eval` 读 JS。定稿写死：非数值文案入 `metric.name/definition/caliber` 或 `region_module.payload_ref`，Phase 2 起 `build_os_view.py` **删除 `load_templates()` 只读库**，迁移脚本归档、不进 `rebuild_overseas_pipeline.py`。

### （二）对其他三方 round2 的终轮补刀

**1. 对 P2：自称算清白名单，修正后的安全视图仍让11国产能双算，且0行视图与81行数字未闭环。**
P2 round2 末节以「唯一把白名单带回现库跑过」自居，但其修正后安全视图 `measure_kind IN ('output','cap_nameplate','cap_operating')` 不排除 `usgsCompare` 也不按国择优。实测按它这段 `WHERE` 过滤 `builtCap` 放行43行、32国中 **11国各2行**：若 `SUM` 产能，印度成 `884.37`、美国成 `262.0`、澳大利亚成 `345.7`，几乎翻倍。我方 round2 实锤的问题它**零回应**：`v_os_usgs_compare` 用 `o.period=b.period`（`'2025'` 对 `'2025-12-31'`）实跑 **0行**、一对产能产量共用 `series_key` 会被行号去重互吞；`source` 单值 `locator/quote` 仍留在分歧#5，未回应一源挂1110行的证据；「81行跨境」实为6国全部行数（真实跨区14行且含3行 USGS 机构名误配），却被用来支撑 `country_code` 填总部国。

**2. 对 P3：选择性认错，4个已SQL复现的硬伤零撤回零改。**
P3 round2 认了 `trg_dp_impact_state` 会炸、采纳 `asset_alias` 和 `region_module` 字段，值得肯定；但对以下硬伤全部回避：①「三把锁」仍锁 `curOut` 之和=总览区域列（实测 **1553.94** 对2705.9，差1151.96万吨）；② `v_os_due_review` 的 `tonnage_state<>'realized'` 三值逻辑滤光无吨数政策、`'2026Q3'<=date('now')` 为假漏报季度到期，未给新 SQL；③ D6「`realized` 与 `ongoing` 同组可加」未撤回（P4 round2 也再攻此点）；④ `company_id` 仍外键引用未建表的 `company`（非空写入报 `no such table: main.company`），同 `fact_key` 撞唯一索引、`v_os_usgs_compare` 写死 `usgs_est` 取不到终值及跨年错配旧产能（P2/P4 同攻）均无修订 SQL。只改好改的、不碰核心立场错误，是其 round2 最大短板。

**3. 对 P4：两处事实误读别人，来源桥表绕过二手触发器的冲突未解。**
P4 round2 补强有诚意，但仍有三处硬伤：①批 P2「按零行的 `physical` scope 筛选」是误读，P2 原文写的是 `scope_basis <> 'equity'`，从无 `='physical'` 条件；②批 P2「11个视图不实、会漏 `v_os_quality_gate`」不成立——`v_os_quality_gate` 本身就在11个 `v_os_*` 内，另3个是 `v_caliber_conflict/v_estimate_gap/v_untraced`，合计14个，01清单 D9 写的就是「11视图」；③P4 一面承认事件多度量不能粗去重，一面一期仍留 `datapoint_source` 桥表——P3 抓到的要害它没回应：现有 `trg_dp_block_untraced`（INSERT与UPDATE版）只查 `datapoint.source_id` 的 `tier`，前端若从桥表取来源，挂二手行完全绕过拦截。故必须坚持 `datapoint.source_id` 单主来源 + `event_id` 直连，删来源桥表。

## 二、你方最终收敛方案（面向 Q 的定稿建议）

### 1. D1–D9 最终立场表

| 议题 | 最终明确结论 |
|---|---|
| **D1 国家统计规则** | 按厂址物理国与100%物理原铝量加总，不拆权益、不做集团视图。`asset` 零产能数值，公司只作 `operator_label` 标签。集团跨国汇总行不进国家加总白名单；权益量只留 `outputEquity`/`scope_basis='equity'` 作旁证。 |
| **D2 IAI与USGS分工** | IAI 月度区域列是月度趋势唯一锚、绝不拆国；USGS 年度分国作年度对照，标 `e` 估计并解释。版本共存各用唯一 `fact_key`，按统一 `comparison_year` 优先取年鉴终值，缺同年国家留灰单列不硬拼。覆盖率给「已核国数比」与「已核国家产能占 USGS 同口径区域产能比」（产能除产量是倍数不是覆盖率）；小国缺吨数列名不填0。 |
| **D3 工厂与公司定位** | 厂/项目存 `asset` 并在国家行下展开（中文名、英文名、国、公司标签、电源、状态、产能与 `brief_zh`、来源链接）。公司不建表。回填走人工确认 `asset_alias` 对照表，禁正则猜厂。 |
| **D4 子页骨架与KPI** | 7子页统一：顶部到期提醒条 + 固定4卡（卡1 IAI区域月产及同比、卡2 已核国家产能合计及覆盖国数、卡3 闲置与重启产能、卡4 `realized_delta` 净影响）+ 国家产能横条 + 产量双锚 + 规划弹性 + 电力约束 + 事件双视图。特色用 `region_module` 挂载，废除 `chartPower` 二选一；小地区用紧凑卡；政策日期与单集团产能不占KPI。 |
| **D5 电力与成本** | 放弃跨国电价单柱排名。官方同口径电价只存 `datapoint`（现有 `powerPrice` 8行），欧洲同档区内可画、跨区不画；企业合同/自备电成本锚点作文字卡（也存 `datapoint` 用口径标签区分，不建 `energy_context` 双源表），不连线不求均值；供电约束事件进 `supply_event`。运行负荷比例放矩阵列或独立进度表，不抢电价槽。 |
| **D6 事件与吨数加总** | `supply_event` 存事件身份，四分类 `category`、客观方向 `direction` 取代 `good/warn`；股权类折叠且不进物理加总。吨数只在 `datapoint`，必填 `tonnage_kind` 六类之一；**只有 `realized_delta` 同单位同期间可加出当期净影响**，其余五类分组列示不混加。日期用 `start_date/end_date`（含尾日）+`date_precision` 区间定位。 |
| **D7 文案与判断** | 客观文案由 SQL 数值符号模板生成，允许「同比增/减 X」算术词（采纳 P2 折中），禁自动生成「冲击/主因」归因词，标题表头随最新期间滚动。判断进 `viewpoint` 补5个生命周期列，`support_dp` 实时取数，过期标归档/待复核；`estimate` 不动。 |
| **D8 来源追溯** | 不存大 PDF；保 `datapoint.source_id` 单主来源让二手拦截触发器继续生效，不建来源桥表。`source` 加 `last_checked_on/http_status`，巡检写 `data/link_check_report.json` 只提示不删数。`locator/quote` 存 `datapoint` 文本列（政策在 `supply_event` 兜底）；新一手必填，历史65条 `v_untraced` 进队列不卡月度自动更新。 |
| **D9 实施与兼容** | 增量加表加可空列，保6表与14视图名。一期做行数守恒与28组旧小计迁移等价锁，语义修正走差异审批单；先人工回填对照再开触发器。Phase 2 起导出器只读库。门禁锁 IAI 2705.9、`unrep` 275.4、海外2981.3、二手可用=0、国内快照不变、USGS 同年配对与核心行数守恒，不锁错误的 `curOut` 总和。 |

### 2. 最终数据模型与规则层清单

**新增 4 张正式表 + 1 张迁移审计表**（均保留现有6表与14视图名）：
- `country`：`code` PK、`name_zh NOT NULL`、`name_en`、`region_code NOT NULL`（CHECK含7子页slug及 `'cn'`）、`iai_reported`、`in_eu`、`usgs_name`、`sort`、`note`。无 `iai_col`，`lon/lat` 非必需。
- `asset`：`id` PK、`code UNIQUE`、`country_code NOT NULL FK→country`、`name_zh NOT NULL`、`name_en`、`operator_label`、`power_type`、`status`、`brief_zh`、`source_id FK`。**零产能 REAL 列**。
- `supply_event`：`id` PK、`event_key UNIQUE`、`region_code`、`country_code`（可空，受影响国）、`origin_country_code`（可空，发起国）、`jurisdiction_scope`、`asset_id`（可空 FK）、`category`（CHECK四类）、`direction`（CHECK）、`title`、`start_date`、`end_date`（含尾日）、`date_precision`、`status`、`asof`、`source_id NOT NULL FK`、`locator`、`quote`。**无 `tonnage` 列**。
- `region_module(region_code, slot, module_key, payload_ref, enabled, sort)`：`PRIMARY KEY(region_code, slot)`。
- `asset_alias`：`raw_company/raw_country` 原文 → 候选 `asset_id` + `confirmed` 人工确认标志，仅迁移与审计用，运行页面不读。

**现有表加列**：`datapoint` 只加 **5列**（`asset_id`、`event_id` 两个外键，`tonnage_kind` 六类CHECK，`locator`、`quote` 文本）；`viewpoint` 加5列（`window_start/window_end/scope_key/invalid_if/status`）；`source` 加2列（`last_checked_on/http_status`）。不加 `rollup_policy`、`estimate_flag`、`company_id` 或 `energy_context` 表。

**核心触发器（全部 INSERT+UPDATE 成对，先回填后启用）**：①`asset_id` 非空时 `datapoint.country_code = asset.country_code`；②`capImpact` 带数值行新写入必带合法 `tonnage_kind`；③事件表 `asset_id` 与 `country_code` 同填时国家一致、`end_date>=start_date` 且跨度符合 `date_precision`。不建区域相等触发器；对 `entity_level='company'` 不一刀切抹掉 `country_code`——实测现有7行 `company_total` 全带具体 `country_code`（如美国 Century 两厂37.8），它们是单国公司旁证，只需被加总白名单排除，不必抹国别。

**加总准入白名单（写进视图 WHERE）**：国家产能桶只取 `builtCap` 且 `record_type='curCap'` 且 `usable=1` 行（排除 `usgsCompare`、权益与规划行），再每国窗口择一；USGS 产量只在 `comparison_year` 下按国用「MYB报告>MYB估计>MCS估计」择一，`is_estimate` 由 `scope_basis` 派生；IAI 列永不进国家桶。事件影响账按 `tonnage_kind` 单值分组求和，`realized_delta` 单列突出。

**跨年绑定与最终视图**：所有对照契约带 `comparison_year`。改造 `v_os_usgs_compare`（去 `'2025'`、按同年产量行与同年年末产能行配对，缺一侧置 NULL 标缺项；另设「最新可用」独立列表标各自年份，不混算比值）、`v_os_iai_period`（当年上年同区间月数均等于 `upto` 才算同比，否则置 NULL 提示缺月；扩窗口网格）、`v_os_cap_impact_summary`（一期兼容旧组）、`v_os_quality_gate`（新增检查0行门禁）。新增 `v_os_country_cap_fact`、`v_os_country_output_usgs`（`comparison_year` 每国唯一行）、`v_os_event_ledger`（保留无吨数政策行与一事件多行，按 `tonnage_kind` 分组）、`v_os_review_due`（规范化 `end_date` 比日期，`COALESCE` 防 NULL 漏报，合并政策/投产/观点到期）。

### 3. 对《海外看板改版_02_设计方案草案.md》的具体修改清单

**保留原则**：①国家主语、厂址100%物理量、集团不做；②页面只显示数值单源、去硬编码年份与方向词；③IAI 与 USGS 双锚分区不互摊及 `e` 值解释；④`viewpoint` 最小5列生命周期接口、`support_dp` 实时取数、结构/模型层不越界；⑤顶部提醒条与固定4张KPI卡框架、就近来源弹层、四期迁移顺序与 Temp 副本变异测试/SHA-256 不变验证。

**删除或替换（按节号执行）**：
- **§3.2 与 §4.1**：删 `asset` 五个产能、时点与产能来源列，只留元数据与 `brief_zh`；删「`SUM(asset 或…)`」与「快照作缓存」，替换为 `v_os_country_cap_fact` 白名单加每国唯一基准规则，并注明国家汇总 `curCap` 行不转 `asset`。
- **§3.3 与 §十.2**：反转推荐项——吨数只存 `datapoint`；删 `supply_event.tonnage`；`tonnage_kind` 移入 `datapoint` 并扩为六类（补 `snapshot_shock`、`in_shell`）；卡4与影响账只加 `realized_delta`。
- **§3.3 日期归属**：`event_date` 补 `-01` 改为 `start_date/end_date`（含尾日）+`date_precision`；增 `origin_country_code` 与 `locator/quote`；定义 `country_code` 为受影响物理国（跨国政策可空）。
- **§3.1 与 §十.7**：删 `country.iai_col`；`region_code` CHECK 补 `'cn'`（中国行统一 `region_code='cn'`）；`lon/lat` 改非必需。
- **§3.4**：`group_global` 行 `country_code IS NULL` 保留；`company_scope` 改为「跨多国集团口径 NULL，单国公司披露保留国别但排除于加总白名单」。
- **§4.2 与 §5.2 产量图**：删「取该国最新可用年度」，改统一 `comparison_year` 同年择优、缺年留灰不进分母；产能与产量对照同年配对。
- **§5.1.1**：删「纯前端筛选重算」，改 SQL 网格预生成窗口数组、前端只切换；加月数完整性判断。
- **§5.2 `00` 与 §4.3**：`00` 默认改为国家产能堆叠横条+覆盖率条+未覆盖名单，删产能饼图与子页默认气泡地图（地图列后续可选）；电力企业成本锚点明确存 `datapoint` 不建 `energy_context`。
- **§六.2**：`locator/quote` 改存 `datapoint` 独立文本列与 `supply_event` 兜底，新一手必填、历史分级治理；`source` 只加巡检状态列。
- **§九**：Phase 1 加 `asset_alias` 人工确认与行数守恒清单，28组小计定位为「一期迁移等价锁」、语义修正走差异审批单；Phase 2 明确删 `load_templates()`、文案入 `metric`/`region_module`；Phase 3 改为独立 `region_v2.js` 验证后按拍板方式切换并删旧文件。

## 三、互评打分与最佳方案票选

- **P2（Workbuddy）：84 分。** 工程骨架最完整，回填映射表与基线门禁思路可落地，第2轮抓 P1 前端重算、P3 同键冲突与覆盖率单位错误都很准，且肯认 `product_form` 筛空并收敛列数、提出「等价锁+差异审批单」。扣分在未修自己的0行 USGS 视图与修正后仍11国双算的安全视图，且用虚高的「81行」撑总部国填国家码、坚持来源单值摘录。
- **P4（GPT-6-Luna）：79 分。** 第1轮受乱码和8表SCD/多对多拖累，但第2轮补强诚意三家最强：主动砍一期表数、推迟 `company`、给出干净的 `comparison_year` 接口，对跨年错配与多度量的批评切中要害。扣分在保留会绕过二手触发器的来源桥表，且批评 P2 时出现 `physical` 条件误读和11视图计数误判。
- **P3（DeepSeek）：65 分。** 批评别人很锋利（抓到 P2 `energy_context` 双电力源、巡检日志膨胀与 P4 桥表绕过触发器），也肯自认 `in_current_cap` 触发器会炸。但自身第1轮 SQL 硬伤太密集，且对 `curOut` 伪基线锁、悬空 `company_id`、`due_review` 双漏报、`realized+ongoing` 混加在 round2 全部回避不改，修正闭环明显弱于前两家，故拉开档次。

**全场最佳方案票：投给 P2（Workbuddy）。**
最值得并入最终方案的3个设计：
1. **`asset_alias` 人工确认对照表 + 行数守恒门禁**：历史自由文本归属逐条人工核对、未命中不静默猜厂，是四家回填里风险最低的落地件。
2. **迁移等价锁与「差异审批单」分离**：一期用旧小计验证不改数，二期凭审批修正旧混算并更新基线（其 round2 补强4）。
3. **`region_module` 槽位表 + `source` 巡检列配 JSON 报告**：前者统一挂地区模块终结 `chartPower` 二选一，后者用状态列加 `link_check_report.json` 代替膨胀日志表（其 round2 补强5 的收敛版）。

## 四、给 Q 的最终拍板清单（4项）

1. **子页国家尺度默认图形式**
   - 候选与后果：A「国家产能堆叠横条+覆盖率条+缺数名单」——准确无重叠、缺国不误读为0，但视觉不如地图抢眼；B「国家气泡地图为主」——直观好看，但需维护几十国坐标、欧洲小国重叠、部分覆盖易误导。均不动总览 IAI 气泡地图。
   - 唯一推荐：选 A，子页默认横条加覆盖率条，不建子页气泡地图、取消产能饼图。

2. **USGS 分国年度产量是否单独成图**
   - 候选与后果：A「只做对照表不画图」——最保守不易误读为月度现状，但国家尺度不直观；B「在统一 `comparison_year` 下画国家横条，强制标 `YYYYe（USGS初步估计）`、缺年留灰、IAI 锚旁列不加总」——直观且守住口径边界，但须严格执行同年约束。
   - 唯一推荐：选 B，允许同年 USGS 国家横条图并强制 `e` 角标与 IAI 分区。

3. **是否授权修正旧分组里的混算小计**
   - 候选与后果：A「永久锁死28组旧数字」——旧对拍永远绿，但存量闲置与时点冲击继续混在组内误导加总；B「一期先过28组等价锁，二期按六类 `tonnage_kind` 重分组，旧值归档并附逐行差异审批」——当期净影响真实，代价是部分新小计数字与旧页不同。
   - 唯一推荐：选 B，授权凭差异审批单修正旧混算并留新旧对照。

4. **7子页切换发布节奏**
   - 候选与后果：A「7子页同版本一次切换，旧文件整组备份回滚」——快、无双分支负担，回归压力集中在上线前测试；B「slug 白名单分批灰度、新旧 DOM 并存」——单页风险小，但灰度期导出契约与渲染要兼容两套（若选 B，也应独立 `region_v2.js` 按页换引用，不在同一JS写 `if` 分叉）。
   - 唯一推荐：选 A，Temp 副本变异测试与8页无头浏览器对拍全绿后一次切换、备份回滚。
