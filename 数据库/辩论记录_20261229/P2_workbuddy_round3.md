# P2（Workbuddy）第 3 轮：终辩交锋、收敛定稿与互评

## 一、正面回应别人打在我身上的批评

### 1.1 逐条回应（接受修正 / 坚持反驳）

**A1｜P1、P4 批「`v_os_country_safe` 会把国家序列筛空，只剩 28 行、0 产能、0 影响」——接受修正。** 我第 1 轮要求 `product_form='primary_aluminium'`，第 2 轮已自曝这会误筛 48 行产能；P1 的实测把后果钉死：乐观假设回填后仍只剩 28 行、产能 0 行。P4 另称「`scope_basis=physical` 为 0 行」，这条属误读——我从未要求 `physical`，但「照抄即筛空」的警告成立。**最终改法**：拆成 `v_os_country_cap`（只收 `measure_kind IN ('cap_nameplate','cap_operating')`，且 `product_form IS NULL OR ='primary_aluminium'`）与 `v_os_country_output`（只收 `measure_kind='output'`），**不再用一个通用视图包打产能、产量、影响三类**；并加「行数守恒门禁」：迁移后 `cap_nameplate` 不得从 43 行变 0、`cap_operating` 不得从 5 行变 0、`output primary` 不得从 28 行变 0（P1 的下限门禁建议采纳）。

**A2｜P1 批「`v_os_usgs_compare` 用 `o.period=b.period` 实跑 0 行，且 `series_key` 会把产能与产量互相吞掉」——完全接受，这是第 2 轮修正引入的新硬伤。** 现库 `usgsCompare` 产能 `period='2025-12-31'`，`usgs_mcs2026` 产量 `period='2025'`，等值连接确实 0 行；把产能期间改成 `'2025'` 又会让同 `series_key='usgs_out:2025:<ISO2>'` 的产能与产量落进 `v_os_country_latest` 的同一 `(series_key,period)` 分区被 `rn=1` 删掉一行。**最终改法**：① 系列键带指标前缀，产能 `usgs_cap:<ISO2>:<year>`、产量 `usgs_out:<ISO2>:<year>`，`v_os_country_latest` 分区键固定为 `(country_code, metric_id, product_form, period)`；② 连接按 `CAST(substr(b.period,1,4) AS INTEGER)=CAST(o.period AS INTEGER)` 绑定 `comparison_year`，输出 `comparison_year` 而非把时点日期别名成年份。

**A3｜P1、P3、P4 批「28 组小计逐字符串相等会固化旧混算」——接受修正。** 三方都指出：真按 `delta_kind` 拆开存量 −18.5 与当期 +8.9，正确小计必变，28/28 字符串门禁会逼着复制错账。**最终改法**：该校验降级为**一期迁移等价锁**，门禁改为「52 行行数守恒、原 `value` 与 `source_id` 不变、28 组输出新旧小计差异清单」；语义未变的组要求精确等价，语义有意修正的组由 Q 签批《基线差异单》后建立新基线，永久门禁只查 `v_os_impact_safe` 单类加总。

**A4｜P1 批「集团行 `country_code` 填总部国埋雷；缺 `country` 维表；权益触发器只禁国家级行，5 行权益全是公司/厂级所以一条拦不到」——全部接受，这是第 1 轮最严重的纪律漏洞。** 现库北美 `AE / northAmerica` 的 Inola 75 万吨行就是股东国串入厂址国的活证据。P3、P4 也一致要求集团行 `country_code=NULL`。**最终改法**：① 新增 `country` 维表作 `asset.country_code` 外键目标；② 集团/公司口径行 `country_code IS NULL`，总部国另设 `hq_country_code` 文本列，INSERT/UPDATE 双触发器强制；③ 权益拦截触发器去 `entity_level` 限制，凡 `scope_basis='equity'` 均不得进 `os.supply.region.output` 与国家产量视图。

**A5｜P1 批「`v_os_impact_safe` 把 `realized_cut`/`realized_restart`/`in_progress` 放同一加总清单，违背自家 D6」——接受。** 我第 1 轮把「当期已兑现」与「进行中名义规模」写进同一可加集合，等于重演 01 清单要根治的混算。**最终改法**：`v_os_impact_safe` 仅对 `delta_kind IN ('realized_cut','realized_restart')` 求「当期已兑现净影响」；`in_progress`、`stock_idle_base`、`conditional_plan`、`capacity_in_shell` 各自单独列小计与中文口径说明，禁止跨类求净合计；海湾 `-206.76`（3 月时点名义退出）、亚洲除中 `141.5`（装机内爬坡）不再并入当期兑现。

**A6｜P3 批「13 列列轰炸、三正交组合无约束、`legacy_group` 双轨无清理期限」——接受压缩并补约束。** 第 2 轮已从 12 列压到 8 列，本轮再删 `rollup_policy`（见 A11）与 `legacy_group`（改存迁移映射表），最终 `datapoint` 只加 **8 列**：`asset_id`、`event_id`、`locator_id`、`delta_kind`、`realization_status`、`series_key`、`edition`、`estimate_flag`。补 CHECK/触发器：`delta_kind='stock_idle_base'` 时 `realization_status` 不得为 `'realized'`，`delta_kind='conditional_plan'` 时不得为 `'completed'`；迁移映射表设 `drop_after_version='v2-final'`，删除旧 `additivity_group` 依赖后一并退役。

**A7｜P3 批「`energy_context` 与 `datapoint.powerPrice` 形成第二套电力数据源」——接受删除。** 现库 8 行 Eurostat 电价已在 `datapoint.powerPrice`，三类电力信息应各归其位：官方数值序列留 `datapoint.powerPrice`，企业自备/合同锚点作 `asset.power_type` + 文字标签，供电约束进 `event(category='power'/'energy_cost')`。整表删除 `energy_context`，`comparator_scope` 作为 `datapoint.powerPrice` 的一个可空列即可。

**A8｜P3 批「`source_check` 日志膨胀、D8 硬约束卡历史补录」；P1 批「单值 `source` 存 locator/quote 会被多事实覆盖」——全部接受并升级设计。** 实测 1 个 IAI 来源挂 1110 条数据点、1 份 USGS MCS PDF 挂 22 行且各国页码不同，`source` 单值列必互相覆盖；但 P1 把 locator/quote 塞 `datapoint.extra_json` 又违反第二步「extra_json 只放展示标签」纪律。**三方之外的正解**：建 `source_locator(locator_id, source_id, locator, quote, UNIQUE(source_id, locator))` 共享定位表，`datapoint.locator_id`、`event.locator_id` 可空外键指向它，同一页码/摘录只存一份、不同页码各有行；`source` 只存文档级元数据 + `last_checked_on/http_status`，巡检写 `data/link_check_report.json`，不建日志表。D8 硬约束仅约束**新增 source 行或新引用的 source_id**，已存在的 1126 行缺 `pub_date` 历史数据豁免并标 `legacy_trace=1`。

**A9｜P3 批「`v_os_country_latest` 用 `scope_basis LIKE '%reported%'` 择优脆弱」——接受。** 我第 1 轮已加 `estimate_flag` 却仍写 LIKE，属自相矛盾。改为 `ORDER BY estimate_flag ASC, pub_date DESC, id DESC`，并给 `series_key` 加格式 CHECK 与 `(country_code, metric_id, product_form, period, edition)` 唯一约束（回应 P4 的「同国同指标同单位校验」）。

**A10｜P4 批「『现有 11 视图』计数不实，实为 14」——接受事实更正。** 实测 `sqlite_master` 有 14 个视图：`v_os_*` 11 个 + 通用 3 个（`v_caliber_conflict`、`v_estimate_gap`、`v_untraced`）。定稿统一表述为「保留全部 14 视图（含 11 个 `v_os_*` 规则视图）」，迁移前从 `sqlite_master` 自动生成对象与列契约清册对拍，不手写计数。

**A11｜P3 批「`rollup_policy` 与 `entity_level`/`scope_basis` 重复」——本轮彻底收敛。** 不再在 `datapoint` 上存 `rollup_policy` 列，改为独立字典 `rollup_rule(entity_level, scope_basis, measure_kind) → allowed_bucket`，由 `v_os_country_safe` / `v_os_country_cap` / `v_os_country_output` 三视图 JOIN 该字典决定准入；行本身只需如实标注维度，准入规则集中一张表、可审计可回滚，同时消除 P1 担心的「漏加过滤条件裸 SUM」风险（配合 A4 集团行 `country_code=NULL`）。

### 1.2 对其他三方的终轮反击与补刀

1. **对 P1（02 草案）**：round2 认错迁吨数、删快照是最大进步，但 §二.2 仍保留 `asset` 的「只读初始铭牌说明」REAL 数值列，且「厂级明细完备取厂级、否则取国家级汇总」的 `COALESCE` 二选一在现库是**死分支**——32 行 `curCap` 全是「国家汇总（RUSAL 9 厂加总、Hydro+Alcoa 加总）」级行，没有任何一个国家的逐厂明细完备，实际永远走国家级，留着双路径只会给未来双算开口。应彻底删掉 `asset` 全部数值列，国家产能统一走 `datapoint` + `color_seg_json`。另 §二.3 保留 `country.iai_col` 即使删了 `unrep`，仍诱导 `GROUP BY iai_col` 把国家挂到 IAI 报告列上，建议一并删除，只留 `region_code + iai_reported + 覆盖四态`。

2. **对 P3（DeepSeek）**：round2 自曝 `trg_dp_impact_state` 必炸值得肯定，但修补只给「回填 `in_current_cap` 或放宽触发器」二选一，未定死；更矛盾的是 §二.2 自认「`tonnage_state` 是 datapoint 行的标签」，却把该列建在 `event` 表上——这自己就把「单一标签归属」弄成了双表语义。此外 §1.2 重写的 `v_os_usgs_compare` 仍只连 `usgs_est`，与自家 D2「终值优先」冲突；`v_os_due_review` 的 `tonnage_state<>'realized'` 三值逻辑漏报无吨数政策、季度字符串比较失效两处硬伤在 round2 未给修正 SQL。

3. **对 P4（GPT-6-Luna）**：round2 首期收缩到 4 表、补 `comparison_year` 是对的，但 `datapoint_source` 仍保留，与 `source_locator` 的页码/摘录重叠未解决；其 §一.2 自己实测 `scope_basis='physical'` 为 0 行，却仍把 `v_os_country_physical` 当核心视图，且承认「14 视图」后仍未给出 11 个 `v_os_*` 的列契约对拍方案。第 0 期「保持数据不变」与 `comparison_year` 引入新导出字段之间的契约兼容也没写清。

---

## 二、你方最终收敛方案（面向 Q 的定稿建议）

### 2.1 D1–D9 最终立场表

| 编号 | 最终明确结论 |
|---|---|
| **D1** | 厂址国唯一归属、默认 100% 物理原铝量。集团/公司跨国行 `country_code` 强制 NULL，总部国另存 `hq_country_code`；权益量（`scope_basis='equity'`）与非原铝形态物理隔离，触发器对全部 `entity_level` 生效，不再只拦国家级行。 |
| **D2** | IAI 月度区域锚是当期流量唯一真源，绝不拆分到国；USGS 年度分国是交叉核对与年末产能锚。MCS `e` 与年鉴终值按 `series_key` 共存、`estimate_flag` 择优，不覆盖历史；覆盖率 = 已核吨数国家产能 / 同口径 USGS 区域年末产能，附国家数比与未覆盖国名单，缺数不填 0、不插值。 |
| **D3** | 建 `country` + `asset` 维表，工厂只存稳定元数据（中文短名、英文名、厂址国、运营方、电源类型、状态、一句话背景、来源），**零数值列**；一切产能/产量/色段走 `datapoint`。国家视图下以「国家行 + 展开厂明细」呈现，不做集团视图、不默认画厂点散点图。 |
| **D4** | 7 子页统一 6 槽骨架 + `region_module(region_code,slot,module_key,payload_ref,enabled,sort)` 挂载特色模块。默认国家产能堆叠横条 + 覆盖率条 + 未覆盖国名单，气泡地图降为可选切换，取消部分覆盖的产能占比饼图；大洋洲等小地区用紧凑卡片，字段契约不变。 |
| **D5** | 彻底放弃跨国电价横向柱图。官方同口径电价（Eurostat IG 档，欧盟区内可比）留 `datapoint.powerPrice`；企业合同/自备电锚点作 `asset.power_type` + 文字卡，不排名不取均值；供电约束进 `event` 时间线。三类各自标明口径与可比范围。 |
| **D6** | 事件身份存 `event`，**吨数唯一真源仍是 `datapoint.capImpact.value`**，以 `datapoint.event_id` 关联，不迁出、不双写。`delta_kind` + `realization_status` 两正交字段取代 28 个自由文本分组；只有 `realized_cut`/`realized_restart` 进入「当期已兑现净影响」，`in_progress`/`stock_idle_base`/`conditional_plan` 分组单列、永不跨类求净。事件分类四枚举，股权经营类 `affects_physical_supply=0`。 |
| **D7** | 客观描述由 SQL 数值与符号模板生成（期间、`is_partial`、同比正负、增减量、覆盖率），允许「增/减 X 万吨」等算术词，禁止「冲击/主因/维持低位」等归因；主观判断进 `viewpoint` 并带时间窗、失效条件、状态、`support_dp` 实时取数，到期软下架提醒。结构层/模型层只留接口不开发。 |
| **D8** | `source` 存文档级元数据 + `last_checked_on/http_status`，页码/章节/摘录存 `source_locator` 共享定位表，`datapoint.locator_id` / `event.locator_id` 外键引用，单值 `source_id` 不变；巡检写 `data/link_check_report.json`，不建日志表、不存大 PDF。新入库一手强制定位，历史不回溯卡构建。 |
| **D9** | 增量加表加列、保留 6 表与全部 14 视图；一期「结构+回填+兼容视图」、二期「导出层去硬编码」、三期「`region_v2.js` 独立文件按页切换」、四期「复核闭环」。每期以 `sqlite_master` 契约清册、280 行分流守恒、2025 七区 2705.9 等基线为门禁；回滚恢复备份文件。 |

### 2.2 最终数据模型与规则层清单

**保留**：`node`、`metric`、`source`、`datapoint`、`estimate`、`viewpoint` 六表；全部 14 视图（11 个 `v_os_*` + 3 通用）。**最终新增 5 表**（删去第 1 轮的 `energy_context`、`source_check`，不建 `company`/`asset_operator`/`event_datapoint`）：

```sql
country(code TEXT PRIMARY KEY, name_zh TEXT NOT NULL, name_en TEXT,
        region_code TEXT NOT NULL CHECK(region_code IN ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania','cn')),
        iai_reported INTEGER NOT NULL DEFAULT 0, coverage_state TEXT, usgs_name TEXT);
asset(id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE, name_zh TEXT NOT NULL, name_en TEXT,
      country_code TEXT NOT NULL REFERENCES country(code), region_code TEXT NOT NULL,
      operator TEXT, power_type TEXT, status TEXT, brief_zh TEXT, source_id INTEGER REFERENCES source(id));
event(id INTEGER PRIMARY KEY, event_date TEXT NOT NULL, date_precision TEXT NOT NULL,
      period_start TEXT NOT NULL, period_end_excl TEXT NOT NULL,   -- 闭开区间，不补 -01 假日期
      category TEXT NOT NULL CHECK(category IN ('physical_supply','policy_regulatory','energy_cost','corporate_finance')),
      jurisdiction_scope TEXT NOT NULL CHECK(jurisdiction_scope IN ('country','region','eu','company_crossborder')),
      subject_country_code TEXT REFERENCES country(code), affected_country_code TEXT REFERENCES country(code),
      asset_id TEXT REFERENCES asset(code), source_id INTEGER NOT NULL REFERENCES source(id),
      locator_id INTEGER REFERENCES source_locator(locator_id), valid_to TEXT, review_due_on TEXT,
      status TEXT DEFAULT 'active', affects_physical_supply INTEGER NOT NULL DEFAULT 1);
region_module(region_code TEXT NOT NULL, slot TEXT NOT NULL, module_key TEXT NOT NULL,
              payload_ref TEXT, enabled INTEGER NOT NULL DEFAULT 1, sort INTEGER NOT NULL DEFAULT 0,
              PRIMARY KEY(region_code, slot));
source_locator(locator_id INTEGER PRIMARY KEY, source_id INTEGER NOT NULL REFERENCES source(id),
               locator TEXT NOT NULL, quote TEXT, UNIQUE(source_id, locator));
rollup_rule(entity_level TEXT, scope_basis TEXT, measure_kind TEXT, allowed_bucket TEXT NOT NULL,
            PRIMARY KEY(entity_level, scope_basis, measure_kind));
```

**`datapoint` 最终 8 个可空列与约束**：`asset_id REFERENCES asset(code)`、`event_id REFERENCES event(id)`、`locator_id REFERENCES source_locator(locator_id)`、`delta_kind`、`realization_status`、`series_key`、`edition`、`estimate_flag`；另加 `hq_country_code TEXT`（集团行总部国）。新增 INSERT/UPDATE 成对触发器：asset 国别一致、集团行 `country_code IS NULL`、全层级 equity 禁入产量主表、ratio 必填 `ratio_kind`、`delta_kind` 与 `realization_status` 组合合法、`country_code`/`region_code` 一致性**只对 `entity_level IN ('country','plant')` 生效**（避免误杀 81 行跨境事件）。

**加总准入白名单与实测覆盖/排除行数**（`os.supply.region.*` 共 280 行，行数守恒）：

| 去向 | 行数 | 明细与规则 |
|---|---:|---|
| 国家产能视图 `v_os_country_cap` | **48** | `cap_nameplate` 43（curCap 32 + usgsCompare 11）+ `cap_operating` 5；两度量分列不混加，按 `comparison_year` 同年绑定并附时点范围 |
| 国家产量视图 `v_os_country_output` | **28** | `entity_level IN ('country','plant')` 且 `product_form='primary_aluminium'` 的非权益产量 |
| 异口径隔离（不进国家桶） | **20** | `outputEquity` 5 + `outputOtherForm` 8 + `company_total` 7（另存核对锚） |
| 电价同口径区 | **8** | `powerPrice` 8（仅 Eurostat IG 区内展示，不进产能/产量） |
| 影响账 / 规划账（不进国家桶） | **69** | `capImpact` 52 + `planCap` 14 + `guidanceOutput` 3 |
| 纯元数据 / 比例 / 事件 | **107** | `qualitative` 89（含 event 78）+ `recoveryProgress` 18 |
| **合计** | **280** | 每行恰属一个去向，迁移前后逐行守恒 |

**跨年绑定与版本择优**：`v_os_usgs_compare` 用 `CAST(substr(b.period,1,4) AS INTEGER)=CAST(o.period AS INTEGER)` 且 `o.series_key LIKE 'usgs_out:%'` 配对，导出 `comparison_year`（默认最新产量与产能共同年）；`v_os_country_latest` 按 `(country_code, metric_id, product_form, period)` 分区、`ORDER BY estimate_flag, pub_date DESC, id DESC`，`series_key` 前缀区分 `usgs_cap:` / `usgs_out:`。`v_os_impact_safe` 只加 `realized_cut`/`realized_restart`；`v_os_review_due` 合并政策闭开区间到期、计划投产、判断失效、来源巡检四类，删除 `tonnage_state<>'realized'` 过滤。

### 2.3 对《海外看板改版_02_设计方案草案.md》（P1 方案）的具体修改清单

**可保留**：
- §一 五条设计原则与 §〇 边界表述；§1.1 厂址国 100% 物理量、集团视角不做。
- §3.3 `supply_event` 的 `jurisdiction_scope`、日期精度与客观方向 `direction` 设计；§4.2 对 `e` 值的解释与「不拆分 IAI 区域量」纪律；§4.3 电力三类受控形态。
- §5.1 参数化客观增减拆解（标题按 `SUM(delta)` 正负自动选词、动态轴/事件竖线）与 §5.2 固定 KPI 语义槽、政策日历提醒条、三泳道时间轴、就近来源 ⓘ 折叠块。
- §8 `viewpoint` 5 可空列与 `support_dp` 实时取值、模型层不动。

**应删除或替换**：
- §3.2 `asset` 表 `capacity_built`/`capacity_operating`/`capacity_idle` 三个 REAL 快照列与 `cap_source_id` 快照语义 → **全删**，数值统一回 `datapoint` + `color_seg_json`。
- §3.3 `supply_event.tonnage`/`tonnage_kind` 与 §十.2「事件吨数迁出 datapoint」推荐项 → **删除并反转**，改为 `datapoint.capImpact.value` 唯一真源 + `datapoint.event_id` 外键；`tonnage_kind` 四态改存 `datapoint.delta_kind + realization_status`。
- §3.1 `country.iai_col`（含 `unrep`）→ **整列删除**，只留 `region_code + iai_reported + coverage_state`；§3.1 `lon/lat` 与 §5.2 00 国家气泡地图 → 默认改国家产能横条+覆盖率条，地图降为可选切换，取消产能占比饼图。
- §3.3「月精度补 -01、季精度补季首 -01」→ **替换为闭开区间 `[period_start, period_end_excl)` + `date_precision`**。
- §3.4 集团/公司口径 `country_code=NULL` 保留，但**补 `hq_country_code`** 与全层级 equity 拦截触发器；§6 `extra_json.locator/quote` → 替换为 `source_locator` 共享表 + `datapoint.locator_id`/`event.locator_id`。
- §9 Phase 1 从 `regions.js` 抽取候选 → 改为从 `al.db` 正式列 + `asset_alias` 人工对照表回填；§5.1.1「纯前端筛选重算」→ 改为导出层预生成多窗口数组；§9 基线表「datapoint 1718 会调整」→ 改为「280 行分流守恒、基线 2705.9 与 28 组等价或审批差异」。

**应新增**：
- `country` 维表（`iai_reported` 四态覆盖状态、`usgs_name`）、`source_locator`、`rollup_rule`、`region_module`（采纳 P2 字段结构）、`asset_alias` 迁移对照表。
- §4.2 增加「统一参考年 + 当年/上年完整月数校验」；§4.1 增加「已核产能覆盖率 = 已核国家产能 / 同口径 USGS 区域年末产能」与未覆盖国名单。
- §4.1 加总规则改为「厂级明细与国家级汇总二选一且现库无厂级完备国，统一取国家级汇总行，禁止 COALESCE 双路径」。
- §7 增加 `v_os_impact_safe` 单类加总门禁与「迁移等价锁 + 审批差异清单」；§9 增加 `sqlite_master` 契约清册、`datapoint` 8 列覆盖/排除行数守恒表。
- §十.3 灰度改为 `region_v2.js` 独立渲染器按页切换；来源巡检写 `data/link_check_report.json`。

---

## 三、互评打分与最佳方案票选

| 辩手 | 分数 | 理由 |
|---|---:|---|
| **P1（K3.2 Flash / 02 草案）** | **86** | 整体完成度最高、页面骨架最贴合 Q 的四层愿景；第 2 轮修正诚意最强，公开认错事件吨数迁出、删资产快照、剥离 `unrep`、改闭开区间与统一参考年，并给出可执行的修订条款。扣在 02 原稿硬伤多、部分修补仍留 `iai_col` 与死分支等尾巴。 |
| **P3（DeepSeek）** | **78** | 库情实测最扎实，最先自曝 `trg_dp_impact_state` 在 52 行全 NULL 上必炸，并精准定位 6 国错配根因在 `capPolicy`/`event` 行；字段最克制。扣分在 round1 触发器只写 INSERT、`company` 悬空外键、同 `fact_key` 补终值撞唯一索引，round2 未给完整修正 SQL。 |
| **P4（GPT-6-Luna）** | **58** | 第 0 期先止血、8 表收缩到 4 表、`comparison_year` 补强方向正确；但 round1 关键段落编码乱码导致可执行部分不可评审，round2 仍保留 `datapoint_source` 与来源定位重叠、`scope_basis='physical'` 零行视图，落地性明显弱于另两家。 |

**全场最佳方案票：投给 P1（K3.2 Flash / 02 草案辩护方）。** 最值得并入最终方案的三项具体设计：① `jurisdiction_scope` + 主体国/受影响国分离与闭开区间 `[start, end_excl)` 日期精度（根治 81 行跨境事件与季度字符串排序）；② 子页固定 KPI 语义槽 + 政策日历提醒条 + 三泳道事件时间轴 + 就近来源 ⓘ 折叠块（页面治理最完整）；③ 统一参考年 + 完整月数校验，以及 `region_v2.js` 独立文件按页灰度（规避同一 JS 双分支契约分叉）。

---

## 四、给 Q 的最终拍板清单

1. **事件吨数真源放哪？** 选项 A：迁至 `supply_event.tonnage`（须重写 28 组小计视图、28/28 回归与指标计数，复活双轨）；选项 B：留在 `datapoint.capImpact.value` + `event_id` 关联（零基线破坏）。**唯一推荐：B。**
2. **集团/公司口径行能否填总部国 `country_code`？** 选项 A：填总部国靠 `anchor_only` 过滤（现库 Inola 75 万吨已误填 AE，裸 SUM 必串国）；选项 B：强制 NULL，总部国另存 `hq_country_code`。**唯一推荐：B，定为全局纪律。**
3. **子页默认国家产能图用什么？** 选项 A：国家气泡地图/占比饼图（欧洲几十国重叠、部分覆盖画闭合圆误导）；选项 B：国家产能堆叠横条 + 覆盖率条 + 未覆盖国名单，气泡降为可选切换。**唯一推荐：B。**
4. **USGS 分国年度产量是否允许上子页「国家产量图」？** 选项 A：不画分国产量气泡（P3，最保守）；选项 B：在统一参考年下绘制，仅 USGS 口径、`e` 值斜纹角标、IAI 区域锚单列，总览地图仍走 IAI 区域+中国+时间轴。**唯一推荐：B，并在图题写明「USGS 年度国家对照，非 IAI 拆分」。**
5. **7 子页灰度方式？** 选项 A：同一 `region.js` 内新旧双分支（两套 DOM 契约同文件分叉）；选项 B：`region_v2.js` 独立渲染器，各子页 HTML 按页替换 script 引用，七页切完删旧文件。**唯一推荐：B。**
