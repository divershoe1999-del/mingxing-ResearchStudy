# 第 2 轮：交叉互驳与答辩（P3 · DeepSeek）

> 说明：以下批评均只读核实过 `al.db` 与四方原文，标注到具体表/字段/SQL/章节，对事不对人。为避免在「哪些是设计分歧、哪些是对方事实性错误」上含糊，每条批评后附我的替代做法。

**本轮交锋主线（我最尖锐的三条）**：① 事件吨数的唯一真源绝不能迁出 `datapoint`——P1 把它迁到 `supply_event` 会亲手复活第二步刚消灭的双轨、并推翻 `fact_key` 与三套校验脚本；② 「维表带数值」是四家里最隐蔽的坏味道——P1 的 `asset` 塞 `capacity_built/operating/idle` 三个 REAL 快照、P2 给 `datapoint` 堆 13 列，本质都是把该由视图派生的量二次落库；③ 我 round1 的 `trg_dp_impact_state` 在现有 52 行 `capImpact`（`in_current_cap` 全 NULL）上会立即炸，这是我自己先揭出来、并已定位 6 国错配根因在 `capPolicy/event` 两类行的真实缺陷。

## 一、逐家攻击与挑错

### 1.1 对 P1（即《海外看板改版_02_设计方案草案.md》）

1. **`supply_event` 把事件吨数迁出 `datapoint`，会亲手复活第二步刚消灭的双轨**。P1 §3.3/§十.2 主张「事件吨数以 `supply_event.tonnage` 为唯一真源，不再在 `datapoint` 重复存一份，现有 `os.supply.region.capImpact` 行迁移过去」。但实测 `capImpact` 的 52 行、跨指标唯一 `fact_key` 索引、`v_os_cap_impact_summary` 视图、以及 `verify_os_rule_layer.py`/`verify_step3_single_source.py` 里「28 组小计三方逐字符串一致」的校验，全部锚定在 `datapoint` 上。把吨数迁到 `supply_event`，等于让「吨数」这一数值从单表事实变成第二张表里的第二份存储，`ux_datapoint_fact_key` 与三套校验脚本全部要重写。正确做法：吨数数值继续只在 `datapoint.capImpact.value`，`supply_event` 只做「分类/方向/日期/四态/来源」的元数据，`datapoint.event_id` 1:1 关联——P1 自己也把这个列为「备选」，说明他知道推荐项的风险，却仍把高风险项写成默认。

2. **`asset` 维表塞了三个数值快照字段，且 P1 自己承认矛盾**。§3.2 的 `capacity_built`/`capacity_operating`/`capacity_idle` 是 REAL 数值列，随后 §3.2 又写「`capacity_operating` 只是最新时点的冗余快照……推荐直接用视图取最新期，快照字段仅作缓存」。维表带数值快照 = 数值双写，必然漂移；更致命的是三个标量列根本无法承载 §4.1 自己要求的「在产/重启中/闲置停产三段堆叠」——现有 `curCap` 用 `color_seg_json` 存三段，32 根产能柱的色段残差由 `v_os_cap_stack` 校验。正确做法：`asset` 只存稳定元数据（code/name_zh/name_en/country_code/company/power_type/status/brief_zh），一切数值（built/operating/idle 及色段）留在 `datapoint`（`record_type='curCap'` + `color_seg_json`），维表零数值。

3. **`country.iai_col` 字段有诱导性语义陷阱**。§3.1 的 `iai_col` 枚举到 `unrep`，注释又说「不代表该国数值等于该列」。但把国家行挂到 `unrep` 这个非地理残差列，就是在库结构上暗示「国家可以按 `iai_col` 归到某个 IAI 报告列」，任何人一旦 `GROUP BY iai_col` 求国家合计，就精确踩中「把 IAI 区域总量摊给国家」的雷。正确做法：`country` 只留 `region_code`（页面归属）+ `iai_reported`（布尔），删 `iai_col`；`unrep` 根本不是国家集合，不进入 country 表。

4. **子页「国家气泡地图」需要凭空新增几十个锚点坐标，且与 P1 自己的判断自相矛盾**。§5.2 的 00 节主张用 `world_outline.js` 画国家气泡图，但现有 `world_outline.js` 只有 8 个**区域**锚点（含中国），不是国家锚点；要画就得给每个国家配经纬度（§3.1 的 `lon/lat` 只写了「国家代表点」）。而 §十.5 又明确「不建议默认画 200+ 厂点散点图（又乱又违背国家主语初衷）」。欧洲几十国挤在一个 SVG 里气泡必然重叠，既乱又新增维护负担。正确做法：子页默认用「国家产能横条/排序图」表达国家尺度，地图降级为可选切页或直接不做。

5. **`date_precision` 靠「补 -01」伪造日期**。§3.3 写「月精度补 -01，季精度补季首月 -01」，等于把 `2026Q3` 存成 `event_date='2026-07-01'`，再靠 `date_precision` 还原显示。一旦有人绕过 `date_precision` 直接读 `event_date` 排序或画图，2026Q3 就被钉死在 7 月 1 日。正确做法（P2/P4 都做对了）：`period_start`/`period_end` 存真实区间 + `date_precision` 只作显示元数据，排序用 `period_start`，绝不补假日期。

### 1.2 对 P2（Workbuddy）

1. **给 `datapoint` 一次性堆 13 个新列，是「列轰炸」且组合合法性无人约束**。§B.2 加了 `asset_id/event_id/rollup_policy/delta_kind/realization_status/base_reference/equity_ratio/estimate_flag/edition/series_key/comparator_scope/review_due_on/legacy_group`。其中 `delta_kind` 已能表达吨数四态，却又拆出 `realization_status + base_reference` 两个字段，而这三个字段的互斥组合（如 `delta_kind='stock_idle_base'` 却配 `realization_status='completed'`）没有任何触发器约束。`legacy_group` 保留旧 `additivity_group` 更是双轨期的隐患，P2 没定义双轨结束后谁来清理、如何保证新旧不冲突。正确做法：只加 `asset_id/event_id` 两个外键，吨数四态用 `event` 表一个 `tonnage_state` 字段承载（我方案），或在 `datapoint` 只加一个 `delta_kind`，其余交给 event 表，不堆 13 列。

2. **`energy_context` 独立表与现有 `datapoint.powerPrice` 形成第二套电力数据源**。实测 `powerPrice` 已有 8 行（`measure_kind='price'`、`scope_basis='eurostat_ig_itax'`），欧洲电价已经在 `datapoint` 里。P2 再建 `energy_context` 表，且其 `comparator_scope` 字段要求「导出器强制不同 scope 不得同轴」，未来欧洲电价会同时存在于 `datapoint` 与 `energy_context` 两处。正确做法：三类电力信息里只有「官方电价序列」是数值事实，继续进 `datapoint.powerPrice`；「企业成本锚点」是 `asset` 字段、「供电约束事件」是 `event` 行，`energy_context` 整表删除。

3. **`source_check` 以 `(source_id, checked_on)` 为主键，巡检日志会无限膨胀；且 D8 的硬约束会卡死历史补录**。§B.1 的 `source_check` 每次巡检插一行，186 个 source 每周一巡就是每年近万行垃圾数据，而巡检结果是可覆盖的临时状态，本应写 `data/link_check_report.json`（P1/P4 都这么主张）。更严重的是 §A D8「新入库强制 `pub_date + locator + quote`」：实测带 `region_code` 的 1390 行里 1126 行来源无 `pub_date`，这条硬约束会让后续任何历史数据点补录被触发器卡死。正确做法：巡检写 JSON 报告不建日志表；`pub_date+locator+quote` 只对「海外新增一手」强制，不回溯卡历史。

4. **`v_os_country_latest` 用 `scope_basis LIKE '%reported%'` 做版本择优，是脆弱字符串排序**。§B.3 的 `ORDER BY CASE WHEN s.scope_basis LIKE '%reported%' THEN 0 ELSE 1 END` 依赖 `scope_basis` 命名约定——一旦有人写 `usgs_official` 或 `usgs_final` 就漏判。而 P2 自己在 §B.2 已加了 `estimate_flag` 列，却不用它排序。正确做法：`ORDER BY estimate_flag, edition DESC, id DESC`，用显式布尔列取代 LIKE。

5. **`rollup_policy` 三值与 `entity_level`/`scope_basis` 语义重复，属过度设计**。`v_os_country_safe` 里 `rollup_policy='include_in_country' AND entity_level IN ('country','plant') AND scope_basis<>'equity'` 是三条过滤链叠加，任何一行填错就漏算/重算，且无法从单一字段判断一行是否可加总。P2 还允许集团行 `country_code=总部国` 再靠 `anchor_only` 排除——这恰恰给「绕过安全视图裸 SUM」留了后门。正确做法：可加总性由一条白名单视图决定（`entity_level IN ('country','plant') AND scope_basis IN (plant_100, usgs_est, usgs_myb_*, company_national_proxy)`），集团行 `country_code` 强制 NULL，不需要 `rollup_policy` 列。

### 1.3 对 P4（GPT-6-Luna）

1. **方案 B/C 两大段是字面 `?` 乱码（实测字节 0x3f），核心 SQL 与回填步骤不可核对**。这是硬伤：§B 的视图定义、`v_os_usgs_compare` 改造、§C 的生成管线契约、事件去重，全部读不出来，无法评审也无法落地。对事不对人地说，一份「方案」若其可执行部分缺失，就只剩方向性表态。

2. **`datapoint_source` 三主键多源关联表破坏 `datapoint.source_id` 的单源语义**。§B 的 `datapoint_source(datapoint_id, source_id, role)` 引入「一数据点多来源」常态，但现有 `source` 表、`v_untraced`、`trg_dp_block_untraced`（按 `SELECT tier FROM source WHERE id=NEW.source_id` 判二手拦截）全部假设一 datapoint 一 source。若一个数据点同时挂 primary 与 secondary 关联行，触发器只查 `datapoint.source_id` 那一条，secondary 关联行被静默漏检。正确做法：保持 `datapoint.source_id` 单源；corroborating 来源不值得为它引入一张破坏既有约束的表。

3. **`supply_event.state` 五态与 P4 自己 A 表的四态自相矛盾，且 `impact_kind` 与 `state` 职责未划清**。§B SQL 的 `CHECK(state IN ('realized','ongoing','stock','conditional','closed'))` 是五态（多了 `closed`），而 A 表 D6 写「影响阶段分别为已兑现、进行中、存量状态、远期条件」是四态。到底哪个字段决定「能否加总」，P4 没写死。正确做法：吨数四态（realized/ongoing/stock/conditional + none）与事件状态（active/historical/expired）两个独立字段，加总只看四态。

4. **`asset.valid_from/valid_to` 引入时变维度（SCD），为极罕见的「厂搬迁」上高复杂度且未定义 JOIN**。铝厂基本不搬迁；引入 SCD 后，历史数据点的 `asset_id` 指向旧版本、新数据点指向新版本，国家聚合视图必须按 `asset.valid_from/valid_to` 与 `datapoint.period` 做区间 JOIN，而 P4 的视图（已乱码）没有给出这个 JOIN。正确做法：`asset.country_code` 是稳定事实，重命名/股权变更只改 `name/company` 字段，不做 SCD。

5. **「构建到临时目录、原子改名 current」违背纯静态双击打开的已定定位，且 `company` 表越界**。README 明确「网页为纯静态、无构建、不发布」，本地静态站没有「发布目录 current」概念。P4 又新增 `company` 表，而 01 清单边界是「集团视角暂不做」，P4 自己 A 表 D1/D3 也反复说「企业作为运营方关系，不构成默认汇总层」——那 company 表存什么、谁填、进不进展示，都没说清。正确做法：保持 `build_os_view.py 写 os_view.js + verify_web.js 13 页回归`，回滚=恢复旧文件；company 只作 `asset.company` 字段或极简字典，不建维度表。

---

## 二、捍卫己方方案（预判攻击 + 回应/补强）

1. **「你的表太少，没有 company/energy_context/source_check」**。回应：表越少越稳，语义靠字段+视图+触发器承载。company 是 `asset.company` 字段（集团视角不做，本就不该有表）；电力三类走「`datapoint.powerPrice` 数值 + `asset.power_type` 标签 + `event` 供电事件」，不需要 `energy_context`；巡检写 JSON 报告不建日志表。这是「克制」而非「缺失」——P2 的 13 列和 5 张表恰恰证明过度设计会让每张表/每列都变成新的漂移点。

2. **「你的 `event` 表没有 `tonnage` 数值列，吨数到底存哪？」**。这是对我方案最可能的攻击，但正是我的单写设计：**吨数数值唯一真源是 `datapoint.capImpact.value`**，`event` 表只存 `kind/impact_dir/tonnage_state/due_date/source_id` 等元数据（`tonnage_state` 是 datapoint 行的标签，不是第二份数值），通过 `datapoint.event_id` 关联。相比 P1「迁走（推翻 fact_key + 三个校验脚本）」和 P2「双写（datapoint 又加 delta_kind 又建 event）」，我的方案数值仍只有一份、校验脚本零改动、事件身份靠外键统一。

3. **「你的 `region_config` 表只有概念，没给字段结构」**。承认，这是我没写细。直接采纳 P2 的 `region_module(region_code, slot, module_key, payload_ref, enabled, sort)` 字段结构，`region.js` 按 `(region, slot)` 查配置渲染，终结 `chartPower` 二选一。

4. **「你的 `country` 表太薄，缺 `usgs_name`/`in_eu`/`lon`/`lat`」**。承认 `usgs_name` 应补——USGS 用国家英文名/别称关联，必须有。但 `in_eu` 可派生（EU27 是固定集合，不必硬编码在 country），`lon/lat` 是「为画国家气泡大图」服务的，而我主张子页不画国家气泡大图（用横条），所以不需要。这是取舍不是缺失。

5. **自我揭短：round1 的 `trg_dp_impact_state` 会在现有数据上立刻炸**。实测 52 行 `capImpact` 的 `in_current_cap` **全部为 NULL**（has_icap=0），而我 round1 的触发器要求 `capImpact` 带吨数必须填 `in_current_cap`——一启用，`build_db.py` 重建这 52 行就全被拦截。修补：① 回填 `in_current_cap`（对「已兑现/进行中」判定其是否已含现有装机）；② 或把触发器放宽为「仅 `tonnage_state IN ('realized','ongoing')` 强制、`stock_base/conditional` 允许 NULL」。同时我进一步定位了 6 国错配的根因：错配**只发生在 `capPolicy` 和 `event` 两类行**（如南美 capPolicy 提及「美国公司收购」→ `country_code_of` 子串命中「美国」→ US 挂到 southAmerica），产能/产量正式列（curCap/curOut/usgs）本身没串区。修复应「跨域事件/政策行 `country_code` 置 NULL + 触发器只对 `entity_level IN ('country','plant')` 生效」，而不是一刀切。

6. **「你的回填只说 fact_key 精确锚，没给可执行的对照表机制」**。承认，回填确实是四家里风险最高的一步，P2 的显式 `asset_alias` 对照表 + P1 的 `migrate_country_model.py` 一次性迁移脚本是对的，我采纳：新建 `asset_alias`（`extra_json 里的 company/国家名 → asset 候选`）由人工逐条确认，未命中一律 `RAISE(ABORT)` 不静默猜；迁移脚本只读 `regions.js` + `al.db` 生成候选，输出差异清单供人审。这与我「未命中报错」的立场一致，只是补上可执行的中间表。

---

## 三、分歧定性清单

| # | 真分歧 | 定性 | 各方选项与后果 | 我的推荐/合并写法 |
|---|---|---|---|---|
| 1 | 事件吨数唯一真源放哪 | **需 Q 拍板** | P1 迁到 `supply_event`（推翻 fact_key+三校验脚本）；P2 双写（datapoint 又加列又建 event）；我/P4 数值留 `datapoint`、event 存元数据 | 推荐我/P4：`datapoint.capImpact.value` 唯一数值，`event` 只存四态/方向/日期，`event_id` 关联。后果：迁走=重写校验且复活双轨；双写=漂移 |
| 2 | 子页是否画「国家气泡地图」 | **需 Q 拍板** | P1 主张画（新增几十个锚点坐标）；我/P2/P4 主张横条/排序图优先、地图不做或可选 | 推荐不做大图：欧洲几十国重叠、坐标维护贵、违背「国家为主语不是散点」；用横条+覆盖率条表达 |
| 3 | 电价跨国对比的彻底程度 | **需 Q 拍板** | P2 保留欧洲区内 Eurostat 对比图；我/P1 只做同国序列+合同锚点；P4 只同来源同口径时间比 | 可折中：欧洲区内同档（Eurostat IG）可比保留，跨区彻底放弃——P2 的折中合理，其余三方同意 |
| 4 | `asset` 表是否带数值快照 | 纯工程合并 | P1 带 `capacity_built/operating/idle`（我反对）；我/P2/P4 不带 | 合并：asset 零数值，数值走 `datapoint` + `color_seg_json`，P1 应删三个 REAL 列 |
| 5 | company 维度 | 纯工程合并 | P4 建 company 表（越界）；我/P1/P2 只作 asset 字段/标签 | 合并：company 只作 `asset.company` 字段（或极简字典），不建维度/关系表 |
| 6 | 来源定位与巡检存哪 | 纯工程合并 | P1 放 `extra_json.locator/quote`；P2 放 `source` 增列+`source_check` 日志表；P4 放 `datapoint_source` 关联表 | 合并：`source` 增列 `page_section/quote/checked_on/link_status`，巡检写 JSON 报告不建日志表；`datapoint.source_id` 保持单源 |
