# P4 第 3 轮：终辩、收敛定稿与互评

## 一、回应对 P4 的批评，并作终轮补刀

P1 的第 2 轮没有直接批评 P4，以下针对 P4 的意见来自 P2、P3。P2 提出五项，P3 提出五项；同类项合并回应，不能因为 round1 的乱码而把意见当作无效。P4 round1 的 B/C 有若干段因编码损坏无法审阅，这是交付缺陷，本稿第二部分完整替换。

| 谁批我什么 | 终轮答复 |
|---|---|
| P2、P3：八张新表过度设计；company 与 asset_operator 越过“集团视角暂不做”；P3 还指出 asset 国家有效期是厂址搬迁伪需求。 | **接受修正。** 首期不建 company、asset_operator、source_locator、datapoint_source、source_check 五张表，也不对厂址做 SCD。最终只加 country、country_region_map、asset、supply_event、region_module 五张表；asset 是稳定厂址主数据，一厂址一行，中文名必填、国家必填，数值留 datapoint；公司名只作 asset.operator_label。国家归属变更属于数据修正或国家映射版本，不假设工厂搬迁。 |
| P2、P3：datapoint_source 多对多破坏 datapoint.source_id 单源语义；secondary 关联源绕过现有 trg_dp_block_untraced；source locator 不能粗暴变来源级单字段。 | **接受前半并修补后半。** 不建多对多来源表，datapoint.source_id 继续是唯一主来源，既有二手拦截不变。不同数据点引用同一 PDF 时页码和摘录可能不同，因此不用 source 单列共用 locator；在 datapoint 增 locator、quote、traced_at 三个文本元数据列，source 继续保存 URL/发布日/机构，链接巡检只更新 source 的最近状态并输出临时 JSON。新增关键事实要求定位，历史 65 条 v_untraced 列治理队列，不因其阻塞整库重建。 |
| P2：事件主体国与受影响国被压进同一 country_code，现存 81 行跨区记录不是国家归属错误。P2/P3：country_code 非空约束会撞到 8 行 country 级 powerPrice（含 EU27）。 | **接受并改触发器粒度。** asset 的 country_code 是厂址国，国家级事实的 country_code 是被统计国家；事件表分别有 subject_country_code、affected_country_code，jurisdiction_scope 可为 country/region/eu/cross_border。不能要求每一条 datapoint 的 country_code 与 region_code 机械对应，因为跨境政策是事件维度，不是国家产能事实。新建/更新的 entity_level=country 且 measure_kind 属 output/capacity 的点必须有国码；powerPrice 按 geo 回填 7 个国家码，EU27 是 region/eu scope、country_code 为空，保留豁免。现有 6 国跨区记录逐行审计分类为事件/政策还是实际国家事实，审完再启用相应约束，不能直接全表硬拦。 |
| P2、P3：我把 state 写成五态，D6 又说四态；closed 与 realized 混成一个字段，无法既表示加总资格又表示生命周期。 | **接受修正。** 分拆两个正交概念：datapoint.delta_kind 只表示 realized_delta / ongoing_nominal / stock_base / conditional_plan / none；event.lifecycle 只表示 active / historical / expired / cancelled / review。加总白名单仅允许同一期间、单位、产品形态、scope_basis 下的 realized_delta。ongoing、stock、conditional 各列数量和状态，不再与实绩混加；政策到期也不改变吨数状态。 |
| P2、P3：比较年份未绑定会把 2025 cap 和 2026 output 拼一起；round1 只说 latest。 | **接受修正。** 视图保留全年度明细不硬编码年份；生成器选择共同可用的 comparison_year（默认产量与产能都有值的最新共同年），按国家、metric、产品形态、规范年度键关联。最新产量与最新产能另字段展示，不产生跨年差值。USGS 不同版本用唯一 fact_key，series_key 只用于串联同国同指标同产品形态同统计年的 MCS e、MYB estimate、MYB reported；排序按终值优先、发布日、来源等级，不按字符串猜。 |
| P2：月度累计与年度基线比对逻辑不清，2026 YTD 不能要求等于 2025 全年；P2、P3：跨境 81 行使“每国恰属一个区”门禁不成立。 | **接受修正。** IAI 2025 2705.9 是完整年度基线；YTD 对账必须比较同长度月份，并单独检查当前年实际已存在月份的和。新增月缺失或去年同期缺月时同比为 NULL 并标明缺月，不伪造完整区间。国家唯一地区门禁只覆盖国家/厂址物理事实，不覆盖政策事件；事件地理范围由主体国、受影响国和 jurisdiction_scope 解释。 |
| P2、P3：按物理量语义加 country_code 非空会挡 8 条电价；P2 说 81 行错配应拆事件国。 | **接受按 measure_kind 分规则。** country_code 不是所有国家层展示行的强制列。国家产量/产能事实、厂级事实分别受约束；电价是观察对象国家的价格，回填国家代码后校验；EU27 区域均价不伪造国家；跨境事件通过事件范围字段。触发器需有 INSERT 与 UPDATE 成对版本，并在历史审计清零或明确豁免名单后启用，不能把“以后再启用”当作没有门槛的拖延。 |
| P2：原子切 current 与逐 slug 灰度不一致；P3：部署目录切换和静态双击打开路径不合。 | **接受修正。** 不引入 current 目录，不改相对路径。生成器写临时文件，再对既有 os_view.js 单文件替换并保留带时间戳备份；若灰度必要，一个契约对象含 schemaVersion 与 slug 白名单，旧、新结构并存于同一文件，页面开关按 slug 选分支。完成逐页核验后删旧分支。不能用目录原子改名替代项目现有静态文件路径。 |
| P3：country/IAI 映射可能改变历史区域归属；P2：P4 未写清怎么解决 6 国误映射。 | **接受映射审计；不接受过度 SCD。** country 主表保存稳定 ISO 码与名称，另设 country_region_map 仅用于明确需要历史回溯的映射规则，字段为 country_code、scheme、valid_from、valid_to、region_code、iai_column。它不记录厂址变化；未来确有口径修订时，旧数据按发布时的 scheme 复核。先输出 6 国逐行清单；跨境事件改事件双国字段，纯国家事实按所在地更正。 |
| P3：事件身份去重不能按 event_id 粗略丢掉同一事件的多度量；P2：一个事件可能有多种吨数性质，单一吨数列表达不了。 | **接受修正。** event 仅有身份、分类、日期、影响范围、生命周期和来源；可量化事实仍在 datapoint，关联用 datapoint.event_id。事件视图按 event_id + measure_kind + period + scope_basis + unit 展开，不对 event_id 单独 DISTINCT。相同事件下的槽数百分比与吨数保留为两个指标，只有明确且互斥的 realized_delta 吨数进入净影响小计。 |

### 对其他三方仍成立的终轮反击

1. **P1 把事件吨数迁出 datapoint 仍是最大迁移风险。** 52 条 capImpact 与 28 个旧分组、既有质量门禁都绑定 datapoint.value。先改变数值真源再改定义和页面，任何差异都难辨是事实重录还是口径变化。最终应保留这些事实行及 fact_key，只加 event_id 和 delta_kind；确需改组时输出逐行映射，批准后变更新基线。
2. **P2 的“28 组逐字符串相等”不能做永久门禁。** 它适合检查纯结构迁移，却会把闲置基数与当期兑现混加的旧结果固化。对语义不变的组做数值等价；对语义修正的组守住源行、来源与归类完整性，给出经 Q 确认的新旧差异单，然后建立新口径基线。
3. **P3 用“国家产能之和 / IAI 年产量”当覆盖率，维度不一致。** 万吨/年除万吨是倍率，不是覆盖率；覆盖率应以同年同口径 USGS 国家能力作分母，同时报告有值国家数/目标国家数。P3 的事件 ongoing 与 realized 同组加总也仍把名义规模写成实绩，应禁止。
4. **四方都曾低估加总白名单的先决性。** 当前 280 行海外相关数据包含不同指标、期间、层级和产品形态，不能将 country_code 非空或 entity_level=country 当作自动可加。迁移前按 measure_kind × entity_level × scope_basis × product_form × period 输出纳入/排除清单；每一类明确目标视图，随后才回填并建索引。

## 二、P4 最终收敛方案（替代受损 round1）

### 2.1 D1—D9 立场

| 方向 | 最终结论 |
|---|---|
| D1 国家统计主语 | 海外默认按厂址国 100% 物理量，不按总部国或持股比例。集团全球值 country_code 为空，只作披露参考；权益口径单独标识且不进入国家物理视图。事件主体国与受影响国分开。 |
| D2 IAI 与 USGS | IAI 是月度区域锚，绝不拆成国家值；USGS/国家统计部门是年度分国对照。2025e 保留 estimated 标识，终值新增版本而不覆盖；地图缺国家明确显示缺失，覆盖率用同年同口径分母。 |
| D3 工厂信息 | 国家是主行，工厂是展开明细。资产表只存身份、厂址国、运营方显示名、中文名、状态和背景；产能/产量不放资产快照列，统一走 datapoint。 |
| D4 子页骨架 | 7 页固定同一数据契约与主槽位：摘要、国家容量、区域月度锚、年度国别对照、项目/事件、能源、来源。地区特色以 region_module 配置挂载；无数据显示原因，不拿别的指标填槽。 |
| D5 电价 | 不做跨能源结构的国家单柱排名。Eurostat 同消费档/税费口径可在欧洲内部比较；企业 PPA/自备电是案例卡，电力供应约束是事件。三者分区、不同轴。 |
| D6 事件与加总 | 事件表只存事件元数据，吨数事实仍在 datapoint。仅同单位、同期间、同 scope、同 measure 的 realized_delta 净影响可加；ongoing、stock、conditional 不混加。重复展示以 event_id 引用，不复制事实行。 |
| D7 文案判断 | 期间、同比、增减量、覆盖提示由 SQL/生成模板产生；可写算术上的“增加/减少”，不自动写“冲击/主因/维持低位”。主观观点仍是独立内容，带适用窗、支持点、失效条件与 review 状态；本轮只预留字段，不实现结构层。 |
| D8 来源闭环 | datapoint.source_id 保持一个主来源，避免改坏二手拦截。datapoint 的 locator/quote/traced_at 对应某个数字，source 保存 URL、发布日、机构与链接最近状态；新关键事实强制定位，旧记录分批治理。 |
| D9 实施 | 加兼容表/列/视图，不重构六张旧表；逐条审计国家/事件与计量归类，先建契约再切页面。先试点和单文件回滚，2025 IAI 2705.9 及同长度窗口为基线，语义修正另走批准差异表。 |

### 2.2 底层模型、数据事实与关键 SQL

现库实测为 6 张表、14 个视图，不是 11 或 13。保留 node、metric、source、datapoint、estimate、viewpoint；增加 5 张表：country、country_region_map、asset、supply_event、region_module。country_region_map 是映射审计表，不给工厂做 SCD。追溯不建多对多表；避免拆散 datapoint.source_id 的现有约束。

country(code PK, name_zh NOT NULL, name_en, usgs_alias, is_overseas, iai_status)。资产表 asset(id PK, asset_key UNIQUE, name_zh NOT NULL, name_original, country_code NOT NULL FK country, operator_label, power_type, status, brief_zh, source_id FK source)。资产主表一地一行，不放建成/运行/闲置吨数。country_region_map(country_code FK, scheme, valid_from, valid_to, region_code, iai_column, PRIMARY KEY(country_code,scheme,valid_from))，只管理国家归区口径。supply_event(id PK, event_key UNIQUE, category CHECK physical/policy/power/ownership, subject_country_code FK, affected_country_code FK, jurisdiction_scope CHECK country/region/eu/cross_border, region_code, asset_id FK nullable, event_date, period_start, period_end, date_precision, direction CHECK increase/decrease/mixed/neutral, lifecycle CHECK active/historical/expired/cancelled/review, source_id NOT NULL FK source)。region_module(region_code,slot,module_key,enabled,sort, PRIMARY KEY(region_code,slot))。

以下为约束和视图的精简 SQL 示意，重点是写入时防止语义错配、读取时防止跨层加总。旧库迁移先加可空列并出审计报告；只有新行和完成回填的行启用强约束。任何触发器都成对定义 INSERT/UPDATE，避免数据修复通过 UPDATE 绕过：

    ALTER TABLE datapoint ADD COLUMN asset_id INTEGER REFERENCES asset(id);
    ALTER TABLE datapoint ADD COLUMN event_id INTEGER REFERENCES supply_event(id);
    ALTER TABLE datapoint ADD COLUMN delta_kind TEXT;
    ALTER TABLE datapoint ADD COLUMN series_key TEXT;
    ALTER TABLE datapoint ADD COLUMN edition TEXT;
    ALTER TABLE datapoint ADD COLUMN estimate_flag INTEGER;
    ALTER TABLE datapoint ADD COLUMN locator TEXT;
    ALTER TABLE datapoint ADD COLUMN quote TEXT;
    ALTER TABLE datapoint ADD COLUMN traced_at TEXT;

触发器不是“填了国码就等于可加总”。它分别验证资产国别、单位、期间和事件类型；跨境政策不从国家产能视图过筛。示意逻辑如下：

    BEFORE INSERT ON datapoint
      WHEN entity_level IN ('country','plant')
       AND measure_kind IN ('output','cap_nameplate','cap_operating')
       AND country_code IS NULL
      RAISE ABORT 'country physical fact requires country_code';
    BEFORE INSERT ON datapoint
      WHEN asset_id IS NOT NULL
       AND datapoint.country_code <> asset.country_code
      RAISE ABORT 'asset location mismatch';
    BEFORE INSERT ON datapoint
      WHEN metric_id='os.supply.region.capImpact'
       AND value IS NOT NULL AND delta_kind IS NULL
      RAISE ABORT 'impact number requires delta_kind';

旧表的 source_id 非空并继续引用 source。二手来源是否可用继续由现有 trigger 按 source.tier/usable 检查，不能只检查新 locator 字段；新触发器增加检查也必须在 source_id 这一条主来源上做。数据导入先写主来源和事实，再补 locator/quote/traced_at；没有具体页码时允许写章节、表名或官方 API 指标键，不能虚构页码。现有 65 条待追溯不参与阻断性规则，但质量视图持续报告数量。

datapoint 只加必要列：asset_id INTEGER REFERENCES asset(id)；event_id INTEGER REFERENCES supply_event(id)；delta_kind TEXT；series_key TEXT；edition TEXT；estimate_flag INTEGER；locator TEXT；quote TEXT；traced_at TEXT。旧 fact_key 全局唯一保持不变。跨版本事实使用不同 fact_key，series_key 将同国、同指标、同产品形态、同统计年度的 USGS 估计和终值配为一个序列。约束另加成 INSERT/UPDATE 双触发器：①国家/厂级的 output、cap_nameplate、cap_operating 需 country_code；asset_id 有值时 datapoint.country_code 必须等于 asset.country_code；②global/company 口径 country_code 必须为空；equity 不得进入主物理白名单；③capImpact 有数字时 delta_kind 必填，且 source_id 指向的来源 tier/usable 继续受现有二手拦截；④asset country 不参与跨境事件映射，事件用主体/受影响国字段。

证据定位放 datapoint 的列，是一条事实对应一个主来源内不同页码/表格的轻量补充；现有 source_id 仍唯一决定主链接。quote 建议限制短摘录（例如 300 字以内）；链接巡检状态放 source 的 last_checked_on/http_status，HEAD 失败与 403 只发待核报告，不自动把来源判死。现有 v_untraced 65 行保留，新增数据必须有源链接；新增关键一手事实要求 locator/quote/traced_at，逐批补齐旧行。

视图按职责分层：v_os_fact_candidate 列出可进入国家桶的候选和排除原因；v_os_country_physical 按白名单聚合国家事实；v_os_country_asset/detail 用于资产明细，绝不将国家级合计与其下厂级行再相加；v_os_iai_* 保持区域锚；v_os_usgs_by_year 输出同年度分国产量/产能版本；v_os_event_ledger 联接事件元数据与 datapoint；v_os_impact_summary 只聚合可加总事实；v_os_review_due 输出到期项。国家数值准入白名单按指标分别明示：output 允许 country 或 plant、primary_aluminium、scope_basis 为 usgs_est/usgs_myb_est/usgs_myb_reported/plant_100 等经审映射值；cap_nameplate 允许 country 官方汇总锚或 plant_100，但同一国家某期必须选一个来源层级；price 不进入产能/产量合计；equity、公司全球量和 IAI region 行都排除。严禁用单列 include flag 代替 measure、scope、层级和期间四项检查。

白名单审计输出必须保留原始 datapoint.id 和排除理由，不能只给总行数。国家产能按某一基准年度的规则是：若国家有完整厂级覆盖，选 plant 事实并按 asset.country_code 汇总；否则选国家官方/USGS 国家锚，两种来源永不叠加。缺厂数据不等于国家产能为零；视图另给 covered_asset_count、covered_country_count、missing_country_codes、asof_min/asof_max。国家产量则同国同年同产品同来源等级只取一条合格版本；国家国别估计和 IAI 区域值各自成视图，不用一条 country GROUP BY 混在一起。比率和电价不进入吨数 SUM，运行负荷、槽数恢复率也不换算成吨数。

回填采用可复核映射批次，不在 build_db.py 里继续依赖公司名子串猜国家。每批记输入 ID、旧字段、拟映射国家/资产/事件、证据 source_id、审核人和决策；未确认项保留 NULL 并进入缺口清单，不影响已确认国家正常展示。重复事实先按 fact_key 和指标期间检查，不能用插入第二行的方法修订来源或估计终值。

版本择优的关键键应为 country_code + metric_id + product_form + 规范年度 + series_key；series_key 不唯一代表行，只用于归并不同发布版。代表性 SQL 可写为：

    SELECT * FROM (
      SELECT d.*,
        ROW_NUMBER() OVER (
          PARTITION BY country_code, metric_id, product_form, period, series_key
          ORDER BY CASE scope_basis
            WHEN 'usgs_myb_reported' THEN 1
            WHEN 'usgs_myb_est' THEN 2
            WHEN 'usgs_est' THEN 3 ELSE 9 END,
            source.pub_date DESC, d.id DESC
        ) AS version_rank
      FROM datapoint d JOIN source ON source.id=d.source_id
      WHERE d.usable=1 AND d.series_key IS NOT NULL
    ) WHERE version_rank=1;

此查询不能拿产能行和产量行互相排名，因为 metric_id 在分区键中。comparison_year 由生成器先查询共同年份，随后两个 metric 各以相同规范年过滤。产能 period 例如 2025-12-31，产量 period 例如 2025，需在视图提供 year_key=substr(period,1,4) 后比对；不是以原始 period 字符串直接相等。若新终值没有相同年份产能，输出“该年产能缺项”，不退回分别取最新导致错年。

比较年度不得写进永久视图。build_os_view.py 先用只读 SQL 找 output 与 cap 均有值的最大共同 comparison_year，再以参数查询：JOIN 条件 country_code 相同、规范年度相同、metric 分别为 output/capacity，版本择优限定 usable=1，MYB reported 优先于 MYB estimate，再优先 MCS estimate。current_latest 可另查但不与 comparison 同列计算。IAI 月度视图不带参数；生成器计算当前最新月，检查当年和去年同期月份完整性，只有同长度且完整时才导出同比。

### 2.3 看板契约、迁移、回归门禁

al.db → 规则视图 → build_os_view.py → os_view.js → region.js/os.html 是单向只读契约。SQL 负责口径、过滤、窗口、加总和缺失标记；Python 只序列化视图、做 schema 检查和展示排序，不另算业务量；前端渲染，不硬编码年份、标题归因、阈值坐标或业务数组。契约至少含 schemaVersion、generatedAt、dataAsOf、comparisonYear、region、period、unit、sourceId、coverage、missingCountries、events、viewpoints。缺必需字段构建失败；未知可选字段忽略。

总览 00 继续使用既有 IAI 区域气泡 + 中国 + 年度时间轴，保留中国饼图与既定交互。子页默认国家横条/排序表：容量条显示建成值、已披露状态段及灰色未拆部分，旁列覆盖国家数、国家名单与时点范围；缺值国家斜线/“未核”，不当零。国家产量表默认同一个 comparisonYear 的 USGS/官方年度值，显示 e/终值和来源；需要地图时作为分国产量可选视图，不替代总览 IAI 地图。IAI unrep 只从 IAI 区域序列读，不把国别估计求和冒充同一个数。大洋洲可以紧凑卡片。

事件一处存储身份，数量在 datapoint；事件主语与受影响国家分开。时间线、KPI、capPolicy 和 overview 03 都引用 event_id + datapoint_id，不复制吨数。生命周期到期、政策到期、项目季度到达、观点 review_due、来源失联由只读扫描列待办；人工核对后更新数据库，跑重建和门禁。源事件若无吨数也能在事件表保存来源、日期、范围和状态。

期 0 只冻结现状：导出现有 14 个视图、280 条海外相关 datapoint 的完整清单，按指标/层级/口径/时期标定加总白名单；只读复核 6 个跨区国码、8 个 country 级空国码电价、52 条 capImpact 和 32 条 curCap。期 1 加表加列并做候选回填，先不改页面；迁移脚本产生逐行 old→new 映射与差异，不能自动猜公司所在地。期 2 新视图与契约并行，v2 输出至临时文件并按国家、区域、期间、来源逐列对拍。期 3 先总览再两子页试点，按 slug 白名单切换，静态相对路径不变；其余子页通过后统一清理旧渲染分支。发布写临时文件、校验成功后替换单个 os_view.js，并保存上一版；失败恢复备份。数据库先对副本迁移，不能把目录切换或数据库替换当灰度开关。

兼容期保留现有 14 个视图名称及列名，必要时让旧视图包装新视图；对外的 os_view.js 旧字段先继续输出，新字段只增不改，避免所有 HTML 一次性重写。总览与子页按 slug 灰度时，页面只切换渲染分支，不让一套数组既来自旧 regions.js 又来自新 SQL。完成一批后将页面数字、SQL 行及来源 ID 导出成对拍报告，确认静态网页双击路径仍可打开。直到七页全部通过，才删除兼容字段和旧模板读取代码；每次发布都能用上一份 os_view.js 原地恢复。

回归必须分“数值不变”与“语义修正”。不变项：2025 七个 IAI 报告区域之和 2705.9 万吨；总览与七子页相同期间区域锚一一一致；国内快照、IAI 月度/累计/同比视图不变；单源校验继续通过。YTD 比较按相同月份，不拿 2026 一至十一月和 2025 全年硬比。语义修正项：旧 28 组影响小计不可一律逐字符串锁死；对每一条 capImpact 行要求 id/fact_key/value/source 不丢、只归入一个经审核的新 delta_kind，列出旧组与新组的差异解释，经 Q 批准后建立新基线。变异测试在临时库副本改事件国家、加 USGS 终值、移除来源定位、改吨数阶段、缺月，确认质量门禁或页面状态分别响应；正式库不做写试验。

### 2.4 对 02 草案的直接修改清单

**可保留：**厂址国 100% 物理量主语；IAI 区域月度与 USGS 年度分工；国家主表下展开工厂；子页同骨架、能源信息分型；事件与观点分开；维护 2025 IAI 2705.9 基线；事件日期保存精度；验证在临时库副本执行。

**应删除或替换：**删除 asset 上 capacity_built/operating/idle 等 REAL 快照；删除把 capImpact 吨数迁出 datapoint、只存 supply_event.tonnage 的默认方案；删除 country.iai_col=unrep；删除“分别取最新年度”的 USGS 对照，改共同 comparison_year；删除用前端对月度序列重算业务增减的做法；删除旧 28 组永久逐字符串相等门禁；删除按厂址国家有效期做 SCD；删除同一 country_code 同时表示资产国和事件主体国；删掉“产能地图覆盖率 = 分国吨数/IAI 年产量”的不可比口径。

**应新增：**事件 subject_country/affected_country/jurisdiction_scope；事件生命周期与吨数 delta_kind 分列；单位/期间/产品/scope/层级白名单；USGS 版本行不同 fact_key + 共享 series_key；country_region_map 审计与六国映射审核；8 条国家级电价回填/EU27 豁免；数据点级 locator/quote/traced_at；总览保留中国与 IAI 时间轴，子页国别 USGS 另开可选视图；变更差异审批表；单文件相对路径发布、备份与逐页回滚流程。

## 三、互评打分与最佳方案票选

- **P1（K3.2 Flash / 02 草案）：64/100。** 对国家主语、IAI/USGS 分工和子页结构描述完整，适合作为讨论底稿；但事件吨数迁移、asset 数值快照、共同年度 join 和国家气泡地图均需实质返工。第 2 轮能明确认错并给出 5 项修订，修复诚意加分，但基本模型方向仍有多处高风险。
- **P2（Workbuddy）：93/100。** P2 第 2 轮批评最扎实，逐条抓到事件迁移、物理 scope 过滤、跨区事件和窗口门禁问题，并对自身 13 列和来源日志做收缩修正；“白名单先跑过现库”是最强的工程主线。其自身方案仍需避免把 28 组旧值锁成永久口径，并保持来源定位的事实粒度。
- **P3（DeepSeek）：78/100。** 识别 P1 数据双写、IAI unrep 误导、日期假精度和 P2 过度加列，技术点抓得准；但 round1 的同 fact_key 追加终值违反真实唯一索引、ongoing 与 realized 混加、覆盖率维度错误，以及触发器 INSERT-only 等硬问题，导致方案不能直接落地。第 2 轮主动自曝并改正部分错误值得认可。

**全场最佳票：P2。** 最值得并入最终方案的三点是：①先对现库各类 datapoint 跑加总白名单和行数守恒，不以空泛“安全视图”假设现有数据符合新枚举；②事件吨数留在 datapoint、event 只存身份并由 event_id 关联，保住 fact_key 与旧指标路径；③把事件主体国、受影响国、jurisdiction_scope 分开处理跨境记录。P2 提出的 28 组字符串门禁则只适合纯兼容迁移，不能阻止后续经过批准的语义修正。

## 四、给 Q 的最终拍板清单

1. **事件吨数唯一真源。** 选项是沿用 datapoint 事实并 event_id 关联，保住既有唯一键和审计；或迁到 event 表，需要重写 52 行影响链路与 28 组校验。**推荐吨数留 datapoint，event 只管事件身份和生命周期。**
2. **进行中规模是否计入当期净影响。** 合加可让数看似完整，却把计划名义值当已发生；分列会降低“总量”，但语义诚实。**推荐只有 realized_delta 进入当期净影响，ongoing/stock/conditional 各自展示。**
3. **国家产量地图。** 选项为把 USGS 同年分国数据做可选地图，或只做国家表/横条；前者直观但 11 国缺口和估计值易造成空白误读。**推荐子页默认国家横条和覆盖名单，USGS 地图仅为明确标注年度/估计状态的可选模式，总览继续 IAI 区域与中国时间轴。**
4. **来源定位粒度。** 选项为来源级 locator、数据点级 locator，或多对多来源表；前者无法表达同一 PDF 不同页，多对多会削弱当前单源触发器。**推荐 datapoint 保持单一主来源，locator/quote/traced_at 存数据点级列。**
5. **历史国家归区是否追溯。** 现行映射重算容易，但会重写历史页；带有效期映射能解释旧口径但需要明确发布版本。**推荐只对确有历史改区的国家维护 country_region_map 有效期，其他映射简单稳定，不给 asset 做 SCD。**
