# P4 第 2 轮：交叉互驳与答辩

只评审具体设计。P1 即《海外看板改版_02_设计方案草案.md》。只读核实：SQLite 实有 14 个视图；ux_datapoint_fact_key 全表唯一；已填 entity_level 含 region 1110、company 187、country 80、plant 12；scope_basis=physical 为 0；AE/BH/BR/IR/MZ/US 各跨两个 region_code；USGS 产量 period 为 2025，建成产能为 2025-12-31。

## 一、逐家挑错

### P1（02 草案）

1. **国家产能视图把两套来源合写成 `SUM(asset 或最新 plant_cap 数据点.value)`，没有定义互斥选择键。** P1 的 asset 表还保留 `capacity_built/capacity_operating/capacity_idle`，同时又说历史时点进 datapoint、当前值从最新 datapoint 取。若资产快照字段与 datapoint 同时存在，SQL 的“或”不是可执行的唯一选择规则：既可能只加厂表漏掉单独国家统计值，也可能把快照和 datapoint 双算。应明确只有一条事实路径：asset 保存身份/有效期，产能事实只进 datapoint；国家视图选指定期间每资产一条最新合格值，国家级官方汇总另列“国家锚”，绝不与厂级加总合并。

2. **`country` 表把 `region_code`、`iai_col` 当作单值静态属性，历史口径变更没有有效期。** P1 要求修改一行后所有总览和历史区域拆解一起变，这会让过去年度地图在国家归属变更后被重写，且不能解释某期的分区依据。建议拆成当前国家主表与 `country_region_map(country_code, map_scheme, valid_from, valid_to, region_code, iai_col)` 映射；页面当前视图按有效日取值，历史校验锁定映射版本。若 Q 决定映射不追溯，也应把“历史按现行映射重算”写入口径说明。

3. **事件吨数唯一存 `supply_event.tonnage` 与 `datapoint` 既存事实模型之间的测量语义不清。** 同一事件的 150 万吨名义能力、实际停产量、槽数恢复比例可能来自不同来源、期间和单位。单个 `tonnage` 字段不能表达多个度量；把旧 `capImpact` “迁移过去”再保留指标视图，会产生一份事实两张表。替代方案是 event 只存事件身份/分类/日期，定量事实继续存 datapoint，通过 `event_datapoint(event_id, datapoint_id, role)` 关联，并在视图按 measure_kind 和加总状态筛选。若坚持事件表存唯一吨数，须限制为一事件一度量并证明旧 52 行均满足，否则不宜迁移。

4. **P1 的 SQL 只说取“最新期”，没有保证产能和产量同年。** 已有数据恰好显示 USGS output 的 `period='2025'`，builtCap 的 `period='2025-12-31'`。`v_os_country_latest` 若各自取最新，未来 output 进入 2026、cap 仍是 2025，就会展示跨年比值却像同年对照。替代做法是导出契约带 `comparison_year`，产量和产能均按同一年度键关联；缺一方就明确空缺，另开“最新可用”表，不能默默混期。


### P2（Workbuddy）

1. **视图基线不实。** P2 多处把“现有 11 个视图”当作事实，并建议保留 11 个旧视图名。只读 `sqlite_master` 返回 14 个，含 3 个通用视图和 `v_os_region_metric_summary` 等。若以错误清单安排兼容，可能遗漏 `v_os_quality_gate` 或把 `v_os_*` 数误当总数。替代做法是迁移前从 sqlite_master 生成真实对象清册，按名字和列契约对拍，不用手写视图计数。

2. **v_os_country_safe 会把现有国家序列筛空。** P2 需要 rollup_policy=include_in_country，但库没有该列；scope_basis=physical 为 0；已填 entity_level 中 region 有 1110 行、country/plant 合计仅 92 行。因此照抄视图，USGS usgs_est/usgs_myb_reported 也不会通过 physical 筛选。先用显式兼容映射分别承接 USGS 估计、终值和 plant_100，不伪标 physical；审查回填后再逐步收紧。

3. **`series_key` 的最新值排序逻辑不能区分估计与终值优先。** 方案窗口按 `series_key, period` 分区，排序 `scope_basis LIKE '%reported%'`，但现有值 `usgs_myb_reported` 可以匹配，`usgs_est` 不匹配；却没有校验同一 series_key 是否确为同国、同指标、同单位、同产品口径，且 edition 字符串倒序不是发布日期/官方终值优先的稳定排序。最坏会把错误国家的不同版本合成同序列或按文本选错。用显式 `series_key` 约束唯一组合 `(country_code, metric_id, product_form, period)`，并以 `estimate_flag`, publication date、source rank 三项排序；年份比较另外受 comparison_year 限定。

4. **“28 组小计逐字符串完全相等才可切”可能把修正错误语义当回归。** 当前 `v_os_cap_impact_summary` 是按 region_code/additivity_group 汇总 52 行，numeric_count 仅说明有值，不自动证明组内同一计量含义。若把闲置存量、当期兑现拆开，原小计理应变化；逼着 28/28 字符串不变，会诱导把旧混算复制进新视图。应逐行出映射审计表，针对真正等价的组做数值等价门禁；对有意纠正的组提供批准的差异清单，并验证新分类后各自口径，不用旧错误数值作硬目标。


### P3（DeepSeek）

1. **国家汇总 SQL 的 `v_os_country_cap` 口径自相矛盾且存在国家维表字段错。** SQL 从 `country c LEFT JOIN datapoint d` 只按国家连，没限定 `metric_id`、期间或 source version 的唯一记录；同国多期产能会被 SUM 成多年累计。虽然 CASE 只对 builtCap 赋值，但仍须按国家、指标、asof 选一条基准事实，而不是 SUM 全历史。并且表字段 `iso2/name_cn` 与 P3 前文使用的 `country_iso2` 体系要统一。替代是先做 `v_country_cap_asof` 选定对照时点，再聚合不重叠厂级事实；国家官方锚和资产加总分列。

2. **`v_os_usgs_compare` 子查询只把 output 取到该国 MAX(period)，没把产能年度绑定到产量年度。** 现库产量是 `2025`、cap 是 `2025-12-31`，将来 2026 output 到库后，此 SQL 仍会把 2025 cap 与 2026 output 拼成一行，造成跨年比较。修法是统一 comparison_year 后显式归一化产能 asof 年份再等值连接；或者分开呈现各自 latest，不输出伪同年差异。

3. **同 fact_key 追加 USGS 终值会被现有唯一索引拒绝。** P3 明确说终值“沿用同一 fact_key 追加终值行”，但 `ux_datapoint_fact_key` 是对所有非空 fact_key 的全表唯一索引，INSERT 会直接报 UNIQUE constraint failed。不能靠改触发器放开；事实版本各用唯一事实键，另设共享 `series_key` 串联同国同年估计/终值，并用 `supersedes_id` 或版本视图表达替代关系。


5. **事件状态把 `realized` 和 `ongoing` 放进同一组加总，仍会把名义量当兑现量。** P3 的定义中 `ongoing` 是进行中，不是实际已兑现供给变化；同组相加时 20 万吨已兑现减产 + 50 万吨计划/复产推进，会形成无物理含义的净数。应只对同一期间的 `realized_delta` 汇总，ongoing/stock/conditional 分开列示；运行比例和槽数不允许转成万吨，除非另有可核产量转换事实。

## 二、捍卫己方并补强

**薄弱点一：我提的 8 张新表首期偏多。** P1/P2/P3 的 3—5 张表更轻。补强为第一期只建 country 映射、asset、supply_event、datapoint_source；event_datapoint 仅在多度量关联时使用，company 与 asset_operator 延后，运营方先用别名字段。

**薄弱点二：我的 D8 把 locator/quote/check 状态分表，容易让用户以为所有记录都得填满。** 改成分级门禁：新增的一手关键数字要求定位、短摘录和核对日；已存在 65 条 `v_untraced` 进入待治理队列，不阻断无关数据构建；链接巡检的 403/重定向只标“需人工看”，不等于断链或事实失效。

**薄弱点三：我说“最新可用值”，但若未指定同年就会复现 P1/P3 的跨年 join 风险。** 补强为两个接口：`comparison_year` 页面参数（默认最新同时有产量与产能的共同年份）和 `latest_available` 独立字段。主对照表只比较共同年度，年度不齐时显式显示缺项，绝不以各自最新拼接。

**薄弱点四：我以为 14 视图实测覆盖已足够，未充分揭示现存国家错配。** 接受 P3 提醒的六国跨区事实属实：helper 以自由文本优先匹配公司/厂名，区域值确实有重复映射。修补顺序：先只读导出六国每行 `id/fact_key/country_code/region_code/extra_json` 审核表；新 country 映射采用生效期；触发器只约束新增/修改后的符合新契约行，历史行先由迁移报告逐笔确认，禁止直接加硬触发器锁死旧数据。

**薄弱点五：我的事件视图按 event_id 去重，但一事件可能有多度量。** 补成事件身份与量化事实分离：一个事件可以关联多 datapoint，但同一事件同一 `measure_kind + period + scope_basis` 只取一个指定事实；视图不得对 event_id 粗粒度 distinct 后丢掉另一个合法度量。影响总和仅允许同单位同期间同口径、且明示 `realized_delta` 的事实。

## 三、关键分歧定性清单

1. **事件吨数放 event 还是 datapoint：需要 Q 拍板。** 放 event 单字段简单、易读，但一事件多指标/多期间会被压扁；放 datapoint 并以事件外键关联保留版本与来源，但旧影响行迁移较复杂。推荐 event 管身份、日期、分类、状态，datapoint 管可量化事实；影响账由关联视图算。
2. **事件中进行中量是否可与已兑现量同加：需 Q 拍板口径边界，推荐不可。** 可合加会把名义进度误读为真实变化；拆开后总数较少但物理含义可靠。页面分组并列、只有 realized_delta 出“当期净影响”。
3. **资产明细到厂还是国家/项目：需 Q 拍板工作量与覆盖边界，推荐分批到厂。** 国家级公开值不能伪装成厂级；早期可保留国家锚，不强拆，已核一手厂逐步入 asset。选择项目级省工但只能解释规划，不能支持在产国家合计。
5. **旧小计等价门禁：工程细节可合并，但需 Q 批准语义修正差异。** 对语义未变分组要求精确等价；对拆出存量、条件规划而修正的组，提供逐行差异与新口径解释，经确认后建立新基线，不能为了数字一致继续旧混算。

最尖锐的三点是：P1 的“latest”若不绑定共同年份会把 2025 产能和 2026 产量伪装成同年对照；P2 的安全视图按当前不存在的 rollup_policy 和零行 physical scope 筛选，照抄即把国家序列筛空；P3 沿用唯一 fact_key 追加 USGS 终值会被 SQLite 唯一索引当场拒绝，而 ongoing 与 realized 合计仍会把计划规模伪装成实绩。
