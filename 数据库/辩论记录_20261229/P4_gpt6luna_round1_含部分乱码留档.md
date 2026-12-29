# P4（GPT-6-Luna）第 1 轮：海外供给看板改版方案

**设计基线与结论摘要**

??????????SQLite ???????????????????????????????????????? 6 ???14 ????? asset ??datapoint ? 1718 ??country_code 228 ??region_code 1390?entity_level 1389?scope_basis 1284?additivity_group 52?in_current_cap 19?source_id ???v_untraced ? 65 ????????????????????????????

## A. D1—D9 立场

| 议题 | 明确立场与理由 |
|---|---|
| D1 国家主语 | 默认按**厂址国的 100% 物理量**，包括建成产能、实际产量、停复产影响；不按持股比例折算。国家归属由实体经营地点决定，股权国只作为公司元数据。跨国集团全球披露存为 `entity_level='company'`、`scope_basis='global'`，不可进入国家汇总。合资厂也先记厂址国 100% 物理量；权益值如确有需要，另记 `scope_basis='equity'` 并在视图排除。国家代码、地区映射必须来源于受版本控制的关系表，俄罗斯、墨西哥及 `**` 采用单一映射表。 |
| D2 IAI / USGS | IAI 是月度区域原铝主序列和海外总量时间锚；不拆分到未披露国家。USGS 是年度国家对照/覆盖补充，注明 MCS 2026 的 2025e 为年初估计，不伪装成终值；有国家官方终值时并列保留来源与版本，显示“最新可用值”但不覆盖历史快照。表格列明统计年度、估计/终值、来源和产品口径。国家地图只绘有可用国家值的数，并显示已覆盖国家数/目标国家数及产能覆盖率（未知量不当零）；IAI 区域锚另列，严禁按比例摊国家。 |
| D3 工厂与公司 | 国家卡/地图是主界面；点国家后展开按厂址归属的工厂列表，支持搜索/折叠，不以集团总量代替国家量。工厂卡统一有中文短名、原名、国家、名义产能、状态、截至日、一句话背景和证据链接。企业作为运营方关系，不构成默认汇总层。 |
| D4 七子页 | 统一固定骨架：地区摘要与覆盖提示、国家产能/产量、月度区域锚、规划与产能事件、能源约束、口径/来源。特色模块用数据库中的 `module_slot/module_key` 声明挂载到标准槽位；缺数据显示“暂无可比数据”及原因，不靠 `chartPower` 二选一造成结构漂移。大洋洲可用紧凑国家卡替代大地图，但字段和指标契约一致。 |
| D5 电力 | 不再用单一跨国柱图比较“电价”。分三类并列呈现：官方终端电价（注明税费、消费档、币种、时期）、企业披露的合同/自备电成本锚点（单案例、不得冒充国家均价）、供电约束事件（限电、燃料供应、合同到期）。没有可比方法和共同单位的值不排名、不求均值；只做同来源同口径的地区内时间比较，脚注明显说明电价不是冶炼厂全成本。 |
| D6 事件 | 建立一处事件记录、多处引用。分类为物理供给、政策法规、电力能源、经营/股权；影响阶段分别为已兑现、进行中、存量状态、远期条件。只有同一物理口径、互斥且同期间的“已兑现变化”可加总；政策框架、股权变化、负荷比例、槽数比例不进入吨数小计。计划/存量只显示区间或状态，不能与流量相加。时间存 ISO 日期或明确年月/季度字段，季度用起止日期排序。 |
| D7 文案生命周期 | SQL/生成器只生成可复算客观描述（期间、值、同比、覆盖率、正负变化），不自动推断“冲击/主因/维持低位”。观点保留在 `viewpoint`，补 `valid_from/to`、状态、失效条件和支持 datapoint 关系；这是结构层预留接口，本期不做观点推理。到期或支持数据更新触发“待复核”提示，人工确认后才能发布判断。页面默认中性措辞，主观判断带作者/日期/适用窗。 |
| D8 追溯 | 来源元数据补充 `locator`（页码/章节/表号）、短 `quote`、`checked_at`、`url_status/checked_at`。不下载大 PDF；保存短摘录和定位。每条 datapoint 经关系表连接来源，界面数字旁可展开证据。定期 HEAD/GET 只标记链接状态，重定向/403 进入人工队列，不自动判定数据失效。 |
| D9 实施 | 先增表、兼容视图和新生成物，不重构六张核心表；逐地区灰度切换，再清理旧字段。所有页面从发布目录原子切换到同一版本 `os_view.js`。以 2025 七区域 2705.9 万吨等基线作硬门禁；失败不发布，可恢复上一版静态产物与数据库备份。 |

## B. 底层模型与 SQL

第一期保留六表及已有唯一索引/触发器。新增 `country`、`company`、`asset`、`asset_operator`、`source_locator`、`supply_event`、`event_datapoint`、`datapoint_source`，同时给 `datapoint` 加可空 `asset_id`、`event_id` 外键（SQLite 需确认每个连接启用 `PRAGMA foreign_keys=ON`）。`datapoint.asset_id` 仅用于实体级事实；国家统计值可以没有 asset。资产国别按有效期存档，避免搬迁/公司更名重写历史。

```sql
CREATE TABLE country(
 code TEXT PRIMARY KEY, name_zh TEXT NOT NULL, region_code TEXT NOT NULL,
 map_group TEXT, active INTEGER NOT NULL DEFAULT 1 CHECK(active IN (0,1))
);
CREATE TABLE asset(
 id INTEGER PRIMARY KEY, asset_key TEXT NOT NULL UNIQUE,
 name_zh TEXT, name_original TEXT NOT NULL, country_code TEXT NOT NULL REFERENCES country(code),
 capacity_unit TEXT, status TEXT, valid_from TEXT, valid_to TEXT, description TEXT
);
CREATE TABLE datapoint_source(
 datapoint_id INTEGER NOT NULL REFERENCES datapoint(id), source_id INTEGER NOT NULL REFERENCES source(id),
 role TEXT NOT NULL CHECK(role IN ('primary','corroborating','method')),
 locator TEXT, quote TEXT, checked_at TEXT NOT NULL,
 PRIMARY KEY(datapoint_id,source_id,role)
);
CREATE TABLE supply_event(
 id INTEGER PRIMARY KEY, event_key TEXT NOT NULL UNIQUE, category TEXT NOT NULL,
 event_date TEXT, period_start TEXT, period_end TEXT, state TEXT NOT NULL,
 impact_kind TEXT, title TEXT NOT NULL, description TEXT, review_due TEXT,
 CHECK(category IN ('physical','policy','power','ownership')),
 CHECK(state IN ('realized','ongoing','stock','conditional','closed'))
);
```

asset_operator ????????????????event_datapoint ???????source_locator ????/?????????????????datapoint_source ???????? source_id ????????/??????????????? extra_json.country?USGS ???????????????????????????????????????? IAI ?????asset_id ? regions.js ????????

`datapoint` 现有 19 维列继续作为事实粒度/口径标签，不再用 `period_type` 承担加总分组。新增 CHECK/触发器：国家级行必须有 `country_code`；asset 事实的国家必须等于资产有效期归属；`scope_basis='equity'/'global'` 禁止进入国家物理视图；有效事件吨数必须有单位、影响阶段和加总组；期间格式须规范。为防触发器挡住历史修复，先以质量视图审计，迁移后再启用强约束。

??????v_os_fact_validated ???????v_os_country_physical ?????? physical?v_os_region_country_rollup ????????v_os_page_* ???????IAI ????????????????? USGS ????????????????????????????fact_key ???????

v_os_usgs_compare ??????????????????????? USGS ??????????????????????? ROW_NUMBER ? country_code ????????????? rn=1????????????????????? event_id?measure_kind?additivity_group?period ????? SUM(NULL) ?????

## C. 看板与生成管线

???? al.db ? SQL ?? ? build_os_view.py ? data/os_view.js ? ???SQL ???????Python ??????????????????????? schemaVersion?generatedAt?dbRevision?asOf?????????????????HTML/JS ????????????????????

总览时间窗口从最新完整月和比较策略计算，标题写“YYYY 年 1—N 月”，同比窗口同长度；如果最新月不齐，页面明示截至期。叙事文案由“某区域产量较同期增加/减少 X”模板生成，禁止从正负变化推出原因。地图在有分国值时以分级色/点面积表达，缺值国家用斜线或灰色“未覆盖”，工具提示显示值、年份、来源和覆盖标记；不得把缺失当零。产量地图默认 USGS 年度国家数据，旁侧单列 IAI 区域锚，绝不按区域比例拆分。产能地图为国家建成能力快照，状态色块分段需与国家合计来源闭合并显示覆盖率。

地区工厂信息一份事实多处引用：`asset` 卡由资产表驱动，事件列表由 `supply_event` 驱动，KPI/表格/时间线通过 ID 引同一事件或 datapoint，不手抄重复数字。页面按 `event_id` 去重并显示不同视图标签。七子页共用 `region.js` 骨架，地区差异来自注册配置表而非各自硬编码数组。电力模块区分三种信息类型，只有同一统计口径的官方序列绘趋势，不给跨国排序。

到期复核采用每日/每周只读扫描生成 review queue：政策有效期到期、项目目标季度到达、观点 `review_due` 到期、来源链接失败、数据超过频率阈值未更新。队列列出原值、来源、责任状态；人工核对后通过受控导入更新 SQLite，再运行构建与门禁。链接巡检只写临时报告或 review 表，不直接改 datapoint；网页发布必须由审核后的数据库版本产生。

## D. 验证与发布门禁

保留现有 `v_os_quality_gate`、`verify_step3_single_source.py`、`verify_os_rule_layer.py` 检查，并增加独立只读审计。关键基线：IAI 2025 七区域全年合计 2705.9 万吨；总览年度/子页区域锚逐地区一致；国内月度快照及同比不变；月度累计与年度值相符；国家映射每国恰属一个区域；事件表展示与 SQL 汇总同值。对浮点显示使用源精度容差（当前 IAI 一位小数按 0.05 万吨），底层事实比对精确到存储精度。

?????? fact_key??????????/???????USGS join ????????????????????????????????????????v_untraced 65 ??????????????????????????????????????????????????????? equity????????

发布过程：构建到临时版本目录，运行只读校验并产出基线差异报告；检查 JSON schema 与浏览器快照后，将构建目录原子改名为 current。失败即保留旧目录，不触碰现网产物。数据库改表先备份到独立版本文件，迁移脚本只对副本演练；降级通过旧页面仍能读旧视图或恢复旧库副本完成。

## E. 分期路线与取舍

**第 0 期：契约与语义止血。** 不迁移既有核心表；抽离 `build_os_view.py` 中 2026 年常量、固定文案、坐标轴、事件位置与 `os.html` 静态标题，改由最新可用期和事实数据生成。修复 USGS 硬编码连接，补比较年度/估计标识。输出版本化契约，保持数据不变。主要文件：`os_rules.sql`、`os_rule_views.py`、`build_os_view.py`、`os.html`。

**第 1 期：关系底座。** 新增 country/company/asset 与来源定位表，迁入地区模板中工厂元数据；回填可核实的 datapoint 外键和国家维度，先报告未匹配、不强猜。以兼容视图供页面读取。主要文件：`schema.sql`、`build_db.py` 的导入映射、规则视图与校验脚本。

**第 2 期：事件和子页灰度。** 建立事件中心，先欧洲和 GCC 两页使用新契约，比较旧新截图及数字；之后按北美、南美、亚洲、非洲、大洋洲顺序切换。无可比数据的模块统一显示原因。灰度期间保留旧生成器输出，页面开关指向旧/新数据对象，逐地区发布。

**第 3 期：追溯和半自动复核。** 建 `source_locator` 与待复核队列，先对关键 USGS、IAI、事件数字补定位；部署链接状态巡检和到期提醒，不自动确认结论。观点生命周期字段仅用于标记待复核，不做结构层分析功能。

**主要风险**是历史公司/项目记录无法可靠映射到资产或国家，导致“覆盖率变好”其实是把未知硬填；次要风险是页面既有事件分类与数量口径无法一一对应。用未知保留、批次审计和新旧并行化解。最坚持的三条原则：①国家默认是厂址国 100% 物理量，权益/global 不得混入；②数据缺失显式呈现，不插值拆分、不把未知当零；③结论、事件及数字都能追到来源和有效时间，页面不私藏事实。愿意妥协两点：①大洋洲可以用紧凑卡片替代地图；②到期提醒初期可以人工审核、按周跑批，不要求实时自动更新。
