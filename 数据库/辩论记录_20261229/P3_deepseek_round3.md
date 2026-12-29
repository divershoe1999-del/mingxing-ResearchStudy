# 第 3 轮：终辩交锋、收敛定稿与互评（P3 · DeepSeek）

> 声明：本轮所有反驳与修正均已用 `mode=ro` 回库复核（`cap_nameplate` 实测 43 行、`region.output` 35 行、6 国跨境 81 行、`capImpact` 的 `in_current_cap` 全 NULL 等），并对 P1/P2/P4 的 round2 逐条核对。承认：第 1 轮我给的是一份「原型级 SQL 草案」，P1/P2/P4 打出的多数是**真 bug**，我逐条认领修正，不嘴硬。

**本轮总姿态**：第 2 轮我攻击别人「维表带数值、列轰炸、迁吨数复活双轨」，第 3 轮别人反手把我自己的「三把锁写错、fact_key 撞唯一索引、触发器挡死 52 行、悬空外键、跨境事件误杀」全部坐实——这些攻击**九成成立，我全部接受**。辩论的价值正在于此：四份方案经过两轮互踩，最后收敛出的公共结论（事件吨数留在 `datapoint`、只 `realized` 可加、双国区分、源级追溯、加总准入白名单）已经高度一致，剩下的只是「谁来写最终定稿」。下面第一部分认领全部 9 类攻击并给出改法，第二部分给收敛后的可落地定稿，第三部分打分投票，第四部分把真正需要 Q 拍板的决策压缩到 5 个。

## 一、正面回应别人打在 P3 身上的批评

以下按「谁批我什么 → 接受/坚持 → 改法」合并同类项，覆盖三方全部 9 类攻击。

1. **三把锁第 3 条「curOut 之和 = 总览区域列」错（P1）** → **接受**。P1 实测 output 指标下 24 行 `curOut` 合计 1553.94 万吨，与 2705.9 差 1151.96，因为这 24 行混了 `2024/FY2024/FY2025-26/2026-Q3` 与厂级/公司级/国家级。我的错是把「跨页同源」偷换成「跨期异口径求和」。**改法**：硬闭合锁改为「7 子页 `curOut` 中 **IAI 3 行**之和 = `v_os_iai_period.overseas_ex_unrep`」，其余 `curOut` 行只校验「页面值 = 所引 datapoint.id 库值」，严禁跨期求和当门禁。

2. **D2「沿用同一 fact_key 追加终值」撞唯一索引 + `v_os_usgs_compare` 写死 `usgs_est` 取不到终值 + `MAX(period)` 漏 `usable=1`（P1/P2/P4 三方）** → **接受**。`ux_datapoint_fact_key` 是事实级唯一，同键插终值行必报错；我的视图 JOIN 还锁死 `scope_basis='usgs_est'`，终值（`usgs_myb_reported`，库内已有 6 行）永远进不来。**改法**：`fact_key` 含发布版次保证唯一（如 `usgs_out:2025:NO:MCS2026`），另加一个不含版次的 `series_key='usgs_out:NO:2025'` 配对同国同年各版本；视图在 `usable=1` 行内按「`usgs_myb_reported` > `usgs_myb_est` > `usgs_est`」择优，历史版本保留不删。

3. **`trg_dp_impact_state` 挡死全部 52 行 capImpact + 注释写 `tonnage_state`、SQL 查 `in_current_cap` 列错位（P1/P2）** → **接受**（round2 已自曝，P1/P2 独立证实）。实测 52 行 `in_current_cap` 全 NULL，我的触发器要求 `in_current_cap IS NOT NULL`，一启用 23 行带值行 100% 被拒。**改法**：触发器只强制 `additivity_group IS NOT NULL`（已 100% 填），四态改由 `event.tonnage_state` 承载、经 `event_id` 关联；`in_current_cap` 先回填（判定「已兑现/进行中」是否已含现有装机）再决定是否纳入约束。

4. **触发器只写 INSERT 无 UPDATE + `company_id` 悬空外键（company 表未建）+ `region_config` 只声明无字段 + `country` 字段名 `iso2/name_cn` 与 `country_iso2` 不统一（P1/P2/P4）** → **接受**。**改法**：三组触发器全部补 `BEFORE UPDATE` 成对；**删掉 `datapoint.company_id` 外键**（D3 已定公司只是 `asset.company` 文本标签）；`region_config` 直接采纳 P2 的 `region_module(region_code, slot, module_key, payload_ref, enabled, sort)`；`country` 字段统一为 `iso2/name_zh`，`asset.country_iso2` 与之一致。

5. **`trg_dp_country_region` + `country(iso2,region_code)` 唯一约束会误杀 81 行跨境事件（P1/P2）** → **部分接受、部分坚持**。接受：81 行（实测 union=81）不是脏数据，是「美国关税影响南美」「Alba 收购 Dunkerque」「EGA 建 Inola」这类跨境政策/并购事实，根因是 `country_code_of` 把**发起国/主体国**当成了受影响国，单列 `country_code` 承担了两个语义。坚持：这些行确实是「country_code 被错误自动推导」的结果，修复不是「加一列 jurisdiction_scope」就完，而是要**停止用子串自动推导跨境行的 country_code**。**改法**：`asset.country_code` 严格厂址国唯一（唯一约束只留在这里）；`event` 拆 `subject_country_iso2`（发起/主体国）+ `affected_country_iso2`（受影响国）+ `jurisdiction_scope`；`datapoint.country_code` 只表物理事实国，跨境政策/事件行置 NULL；触发器只约束 `entity_level IN ('country','plant')`，并去掉 `country(iso2,region_code)` 的 UNIQUE。

6. **D6「realized 与 ongoing 同组可加」混加已兑现流量与进行中名义规模（P1/P2/P4 三方一致）** → **接受**。这是我 round1 直接抄了「四态」却沿用「可加组」的口误，正是 01 清单要根治的「−18.5 与 +8.9 混加」同一类错误。**改法**：**只有 `tonnage_state='realized'` 同组可加**，`ongoing/stock_base/conditional` 各自单列小计并标「名义/存量/条件性，不与当期兑现混加」。三方已收敛，无分歧。

7. **`v_os_due_review` 三值逻辑滤掉无吨数政策到期 + `'2026Q3'<=date('now')` 字符串比较恒假 + 股权事件禁吨数触发器判据错位（P1）** → **接受**。`tonnage_state<>'realized'` 在 NULL 下为未知→不成立，无吨数政策到期被静默滤掉；`'Q'` 编码大于 `'-'` 使季度字符串永不报到期；`trg_event_no_equity_tonnage` 拦的是 event.tonnage_state（event 表无吨数值列），拦不住 datapoint 层给股权事件填值。**改法**：`due_date` 一律存规范化 `period_end`（真实日期），到期比较 `period_end <= date('now')`，删掉与吨数状态无关的过滤；股权事件禁吨数移到 datapoint 层（`capImpact.value IS NOT NULL` 且其 `event.kind='equity'` 时 ABORT）。

8. **覆盖率公式分子「万吨/年」÷ 分母「万吨」算出 1.2–1.4 倍不是覆盖率（P2）** → **接受**。单位错。**改法**：覆盖率 = 「有吨数国家产能之和 / 该区同口径 USGS 年末产能之和」（同单位），或并排「已核国家数 / 目标国家数」，绝不再用 IAI 年度产量当分母。

9. **`v_os_country_cap` 不 JOIN asset、同国多期 SUM 累计、32 行 curCap 是国家汇总非厂级原子、无法产出「已核厂数/缺失国名单」（P2/P4）** → **接受**。实测 32 行 `curCap` 的 company 字段是「国家加总：Vedanta 284.37+Hindalco 134+NALCO 46」「四家电解厂：SALCO 30+…」这类**国家级合成行**，只有部分小国是单厂行；我的 `SUM(entity_level='country')` 能出国家总数但出不了厂数，且未限定单一 asof。**改法**：国家产能 = `COALESCE(厂级 asset 明细加总, 该国国家级锚行)`，同国取最新 `asof` 单期（`v_country_cap_asof` 先选时点再聚合），JOIN `asset` 输出 `已核厂数` 与 `缺失国名单`；「国家锚」与「厂级加总」绝不混加。

**终轮反击（对三方 round2 未解决的硬伤）**：
- **P2 自称「只有我先跑了加总准入白名单」，但其行数本身对不上库**：P2 §四 写 `cap_nameplate 48 行、output 28 行`，实测 `cap_nameplate=43`（32 `curCap` + 11 `usgsCompare`）、`region.output=35`；且 `48=43 builtCap+5 operatingCap`，等于把 `cap_operating` 重复算进 `cap_nameplate`。说明 P2 的「跑一遍」是手写估计非实测，其最引以为傲的结论不能当迁移依据。
- **P1 round2 §二.1 已把事件吨数落点改成「吨数只存 datapoint」，等于全盘接受我 round2 第一条攻击、02 草案核心设计被推翻**；但其新增的「区域汇总吨数行 vs 分厂吨数行互斥」父子双算门禁，仍未给出承载字段与触发器，需再修一轮。
- **P4 round2 自认「8 表减到 4 表」，但保留 `datapoint_source` 多对多**（P1/P2 均已指出它制造 1718 行冗余、让「数字→来源」重新变模糊），且 round2 编号从 3 直接跳 5，未回应「company 表越界 01 清单」。
- **三方共同盲区**：USGS 版本择优都没有校验「同一 `series_key` 是否同国同指标同单位」。P2 的 `LIKE '%reported%'`、P4 的 `estimate_flag` 排序，都可能把不同国家/不同指标的不同版本塞进同一分区按文本选错。补一条唯一约束 `(series_key, country_code, metric_id, product_form, period)`。

---

## 二、你方最终收敛方案（面向 Q 的定稿建议）

### 1. D1–D9 最终立场表

| # | 最终结论 |
|---|---|
| **D1** | 厂址国 100% 物理量为唯一国家加总口径；权益（`outputEquity` 5 行）、集团全球（`company_total`）物理隔离、`country_code` 强制 NULL，永不相加。公司只是 `asset.company` 文本标签，不建维度表。 |
| **D2** | IAI 月度区域锚不可拆分；USGS 分国年度对照，`e` 值显式角标、终值版本共存不覆盖；`v_os_usgs_compare` 同年配对 + `reported>est` 择优 + `usable=1`；覆盖率 = 有吨数产能 / 同口径 USGS 年末产能（或国家数比）。跨年比较一律经 `series_key` 同年配对，绝不各自取 `MAX(period)` 拼伪同年。 |
| **D3** | 工厂只作 `asset` 行，国家柱下展开明细（中文短名/国家/规模/状态/一句话背景/链接），不单独成页、不成主语。 |
| **D4** | 7 子页统一「6 槽骨架 + `region_module` 槽位挂载」；特色模块（CBAM/气电/水电煤电）以 `module_key` 插件注册，空态显示「暂无可比数据」，不靠 `chartPower` 二选一。 |
| **D5** | 彻底放弃跨国电价单轴横比；三类信息（官方同口径电价序列 / 企业合同与自备电锚点 / 供电约束事件）分槽并列，只做同来源同口径时间比。 |
| **D6** | 事件四分类（physical/policy/power/equity）+ 吨数四态（realized/ongoing/stock/conditional）+ 双国（subject/affected）+ jurisdiction_scope；**只有 realized 同组可加**；equity 类禁吨数。特别警惕「区域汇总吨数行」与「厂级吨数行」父子双算：如海湾「3 月减产冲击时点规模 −206.76」是区域汇总，EGA 槽数 75% 是厂级比例，二者若同时计入当期吨数必重算，需用 `event_id` 分组互斥校验。 |
| **D7** | 客观文案由 SQL 符号模板生成（同比/增减/占比/覆盖）；判断进 `viewpoint` + `window_start/end/status/invalidation_cond`，到期自动软下架。`estimate` 不动。 |
| **D8** | `source` 增 `page_section/quote/checked_on/link_status`，`datapoint.source_id` 保持单值；巡检写 JSON 报告不建日志表；新一手强制 pub_date+locator+quote，历史不回溯卡。 |
| **D9** | 增量加表加视图，不改 6 表语义与 13 视图名；基线锁修正为「IAI 月度宽表 2705.9 + 国内快照 + 28 组小计行数守恒」；先欧洲+GCC 灰度，新渲染器独立成 `region_v2.js`、各子页按页换脚本引用，旧页零改动，七页切完删旧文件（不在同一 JS 里写条件分叉，避免两套 DOM 契约）。 |

### 2. 最终数据模型与规则层清单

- **保留 6 表**：`node/metric/source/datapoint/estimate/viewpoint`；`source` 增 4 列 `page_section/quote/checked_on/link_status`。
- **新增 4 表**：
  - `country(iso2 PK, name_zh NOT NULL, region_code NOT NULL CHECK(含 'cn'), iai_reported INT, usgs_name TEXT)`——**无 `UNIQUE(iso2,region_code)`**。
  - `asset(id PK, code UNIQUE, country_iso2 FK, name_zh NOT NULL, name_en, company, power_type, status, brief_zh, source_id)`——**零数值列**。
  - `event(id PK, fact_key UNIQUE, kind CHECK, subject_country_iso2 FK, affected_country_iso2 FK, jurisdiction_scope, impact_dir, tonnage_state CHECK(realized/ongoing/stock/conditional/none), event_date, period_start, period_end, date_precision, title, source_id NOT NULL)`——**无 tonnage 数值列**。
  - `region_module(region_code, slot, module_key, payload_ref, enabled, sort, PK(region_code,slot))`。
- **`datapoint` 只加 3 个可空列**：`asset_id FK`、`event_id FK`、`series_key`（USGS 版本配对）；**删掉 company_id 悬空外键**。
- **触发器（INSERT+UPDATE 全部成对）**：① `entity_level IN ('country','plant')` 且 `country_code` 非空时校验 country 存在，跨境行 NULL 豁免；② `capImpact` 带值强制 `additivity_group` 非空；③ `capImpact.value` 非空且其 `event.kind='equity'` 时 ABORT（禁股权带吨数）；④ `asset.country_code` 唯一（厂址国）。
- **SQL 视图**：`v_os_usgs_compare`（同年配对 + 版本择优 + `usable=1`）、`v_os_country_cap`（`v_country_cap_asof` 先选时点，`COALESCE(厂级加总, 国家锚)`，JOIN asset 出厂数/缺失国）、`v_os_impact_safe`（只 `realized` 同组加总，实测 52 行）、`v_os_due_review`（`period_end <= date('now')`，无吨数政策不再被滤）。
- **事件吨数存哪**：**数值唯一真源 = `datapoint.capImpact.value`（52 行）**；`event` 只存身份/分类/方向/四态/日期/来源；`datapoint.event_id` 1:1 关联。28 组小计视图零改动。
- **加总准入白名单（实测行数，迁移前强制核对）**：可进国家产能加总的只有 `cap_nameplate` 的 `entity_level='country'` 32 行（curCap）；可进国家产量对照的只有 `region.output` 的 `usgs_est` 11 行 + `usgs_myb_*` 行；`outputEquity` 5、`outputOtherForm` 8、`price` 8、`ratio` 19、`guidance` 5、`plan_cap` 19、`qualitative` 89 各归其位、行数守恒。
- **跨年绑定**：`comparison_year` 页面参数 + `series_key` 同年配对，缺一方显式空缺，绝不各自取 latest 拼伪同年。
- **主体国 vs 受影响国**：`event.subject_country_iso2`（发起/主体国）、`affected_country_iso2`（受影响国）、`jurisdiction_scope`；`datapoint.country_code` 只表物理事实国，跨境政策行 NULL。

收敛后的关键 SQL（修正版，INSERT+UPDATE 成对、外键无悬空）：

```sql
-- country：region_code 单值（含 cn），无 UNIQUE(iso2,region_code)
CREATE TABLE country (
  iso2 TEXT PRIMARY KEY, name_zh TEXT NOT NULL,
  region_code TEXT NOT NULL CHECK(region_code IN
    ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania','cn')),
  iai_reported INTEGER NOT NULL DEFAULT 0, usgs_name TEXT
);
-- asset：零数值列，厂址国唯一只落这里
CREATE TABLE asset (
  id INTEGER PRIMARY KEY, code TEXT UNIQUE NOT NULL,
  country_iso2 TEXT NOT NULL REFERENCES country(iso2),
  name_zh TEXT NOT NULL, name_en TEXT, company TEXT,
  power_type TEXT, status TEXT, brief_zh TEXT, source_id INTEGER REFERENCES source(id)
);
-- event：双国 + jurisdiction_scope，无 tonnage 数值列
CREATE TABLE event (
  id INTEGER PRIMARY KEY, fact_key TEXT UNIQUE NOT NULL,
  kind TEXT NOT NULL CHECK(kind IN ('physical','policy','power','equity')),
  subject_country_iso2 TEXT REFERENCES country(iso2),
  affected_country_iso2 TEXT REFERENCES country(iso2),
  jurisdiction_scope TEXT CHECK(jurisdiction_scope IN ('country','region','eu','company_crossborder')),
  impact_dir TEXT,
  tonnage_state TEXT CHECK(tonnage_state IN ('realized','ongoing','stock_base','conditional','none')),
  event_date TEXT, period_start TEXT, period_end TEXT, date_precision TEXT,
  title TEXT NOT NULL, source_id INTEGER NOT NULL REFERENCES source(id)
);
ALTER TABLE datapoint ADD COLUMN asset_id INTEGER REFERENCES asset(id);
ALTER TABLE datapoint ADD COLUMN event_id INTEGER REFERENCES event(id);
ALTER TABLE datapoint ADD COLUMN series_key TEXT;   -- USGS 版本配对，fact_key 仍含版次唯一

-- 影响表带吨数只强制 additivity_group（in_current_cap 先回填，不再挡死 52 行）
CREATE TRIGGER trg_dp_impact_ins BEFORE INSERT ON datapoint
WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND NEW.additivity_group IS NULL
BEGIN SELECT RAISE(ABORT,'影响表带吨数必须填 additivity_group'); END;
CREATE TRIGGER trg_dp_impact_upd BEFORE UPDATE ON datapoint
WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND NEW.additivity_group IS NULL
BEGIN SELECT RAISE(ABORT,'影响表带吨数必须填 additivity_group'); END;

-- 股权事件禁吨数：移到 datapoint 层（经 event_id 回查 kind）
CREATE TRIGGER trg_dp_equity_ton_ins BEFORE INSERT ON datapoint
WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND NEW.event_id IS NOT NULL
 AND (SELECT kind FROM event WHERE id=NEW.event_id)='equity'
BEGIN SELECT RAISE(ABORT,'股权经营事件不改变物理产能，不得带吨数'); END;
CREATE TRIGGER trg_dp_equity_ton_upd BEFORE UPDATE ON datapoint
WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND NEW.event_id IS NOT NULL
 AND (SELECT kind FROM event WHERE id=NEW.event_id)='equity'
BEGIN SELECT RAISE(ABORT,'股权经营事件不改变物理产能，不得带吨数'); END;

-- v_os_usgs_compare：同年配对 + 版本择优 + usable=1
CREATE VIEW v_os_usgs_compare AS
SELECT b.region_code, b.country_code, b.id cap_dp_id,
       json_extract(b.extra_json,'$.country') country, o.value out_value,
       o.scope_basis out_scope, b.value cap_value, o.period out_period
FROM datapoint b
JOIN v_os_country_latest o
  ON o.country_code=b.country_code AND substr(o.period,1,4)=substr(b.period,1,4)
WHERE b.metric_id='os.supply.region.builtCap' AND b.record_type='usgsCompare' AND b.usable=1;
-- v_os_country_latest：同 (country, metric, product_form, period) 内按 scope_basis 优先级择优
--   (usgs_myb_reported > usgs_myb_est > usgs_est)，且一律 usable=1

-- v_os_due_review：到期只比规范化 period_end，不再带 tonnage_state 过滤
CREATE VIEW v_os_due_review AS
SELECT 'policy_due' typ, fact_key, title, period_end FROM event
  WHERE kind='policy' AND period_end IS NOT NULL AND period_end <= date('now')
UNION ALL SELECT 'plan_startup', NULL, name_zh, period_end FROM event
  WHERE kind='physical' AND period_end IS NOT NULL AND period_end <= date('now');
```

### 3. 对《海外看板改版_02_设计方案草案.md》（P1）的具体修改清单

**可保留**（直接沿用）：
- §4.2 的 USGS `e` 值解释（「年初 MCS 标 e = 发布方尚未定稿」），表述精确可照抄。
- §4.3 电力三形态（A 官方序列 / B 企业锚点 / C 供电约束事件卡）。
- §5.1 的「参数化客观增减拆解 + 历史冲击复盘卡」。
- §5.2 的 KPI 四卡固定语义 + 政策日历提醒条 + 三泳道时间轴。
- §6.3 死链巡检脚本 `check_source_links.py`。
- §八 `viewpoint` 加 5 列（`window_start/window_end/scope_key/invalid_if/status`）。

**应删除或替换**：
- §3.3 `supply_event.tonnage` 数值列 → **删**，吨数只存 `datapoint.capImpact.value`（P1 自己 round2 已认）。
- §3.2 `asset.capacity_built/operating/idle` 三个 REAL 快照 → **删**，维表零数值。
- §3.1 `country.iai_col` 枚举到 `unrep` → **删 unrep**，拆成 `iai_reported` 布尔 + 覆盖状态列。
- §3.3 `date_precision`「补 -01」→ **替换为** `period_start/period_end` 真实区间 + `date_precision` 仅作显示。
- §十.2「事件吨数双写/迁走」→ **替换为** `datapoint.event_id` 1:1 关联。

**应新增**：
- `country` 加 `usgs_name`，`region_code` CHECK 补 `'cn'`。
- `event` 加 `subject_country_iso2/affected_country_iso2`（P1 已有 `jurisdiction_scope`，补双国）。
- `datapoint` 加 `series_key` 列。
- 新增 `region_module` 表（P1 原无，地区特色挂载缺承载）。
- 新增 `v_os_impact_safe`（只 realized 加总）+ `v_os_due_review` 改用 `period_end` 比较。
- 触发器全部补 `BEFORE UPDATE` 成对 + 股权事件禁吨数移到 datapoint 层。
- 迁移前强制输出「加总准入白名单实测行数清单」（见上）。

---

## 三、互评打分与最佳方案票选

| 辩手 | 分数 | 理由 |
|---|---|---|
| **P1（K3.2 Flash / 02 草案）** | **82** | 02 草案最完整、§4.2/§4.3/§5.2 可直接落地；round2 自纠极扎实，实测揪出我「curOut 1553.94≠2705.9」「fact_key 唯一冲突」「81 行跨境」「`'2026Q3'` 字符串比较假」四个真 bug，且「认错修订」五条条条有落点。扣分：round1 迁吨数/asset 快照/补 -01 三处硬伤需自改，事件吨数最终等于向我投降。 |
| **P2（Workbuddy）** | **72** | 思路有亮点（`rollup_policy` deny-by-default、`region_module`、源级 locator/quote、迁移等价锁 vs 语义锁的区分）；round2 自曝 `product_form` 误筛 48 行产能、自认 12 列压缩到 8 列，有修正诚意。扣分：`datapoint` 13 列轰炸、`energy_context`/`source_check` 冗余表；最致命是 §四「白名单行数」实测对不上（cap_nameplate 48≠43、output 28≠35），自称「只有我算了白名单」不成立。 |
| **P4（GPT-6-Luna）** | **58** | round1 的 B/C 两段字面 `?` 乱码、8 表越界（company 触碰「集团视角不做」）、`datapoint_source` 多对多、`asset` SCD 为伪需求建模；round2 方向对（comparison_year、事件身份与量化事实分离）但偏薄且编号跳号，未回应 company 越界与乱码交付。最低分。 |

**投 P1 而非 P2 的一句话说清**：P2 的 `rollup_policy` deny-by-default 与「迁移等价锁 vs 语义锁」区分确有洞见，但它把精力投在「再多一列、再多一表」上，最终连自己的「白名单行数」都算错（48/28 对不上库），属于「机制精巧、落地失准」；P1 恰恰相反，02 草案有可执行骨架、round2 用实测把三方都打疼且逐条自改，是「有错但改得最快最准」的那个。定稿最怕的是半成品机制堆叠，而不是一份能持续自修的草案。

**最佳方案票：投 P1（K3.2 Flash / 02 草案）**。最值得并入最终方案的 3 个具体设计：① `supply_event.jurisdiction_scope` + 事件「发起国/受影响国」区分（我 round2 已承认并采纳）；② §5.2 的「政策日历提醒条 + 三泳道真实时间轴」展示结构；③ §4.2 的 USGS `e` 值「版本共存、终值优先、显式角标」的精确更新规则。

---

## 四、给 Q 的最终拍板清单

1. **事件吨数的唯一真源放哪？** 候选：`datapoint.capImpact`（我/P2，零基线破坏、fact_key 幂等保留）vs `supply_event.tonnage`（P1 原案，需重写 28 组小计与三套校验）。**推荐：`datapoint.capImpact` 唯一数值 + `event` 存身份/四态 + `event_id` 1:1 关联。**
2. **「进行中（ongoing）」能否与「已兑现（realized）」同组加总？** 候选：允许（旧口径，混算名义与实绩）vs 禁止（我/P1/P2/P4 三方已收敛）。**推荐：只 `realized` 同组可加，其余单列小计。**
3. **跨境政策/并购事件的国家归属怎么标？** 候选：单列 `country_code` 填发起国再靠视图排除（P2 原案）vs `subject/affected` 双国 + 跨境行 `country_code=NULL`（我/P1/P2 收敛）。**推荐：双国字段 + 物理事实国 NULL，厂址国唯一约束只落在 `asset`。**
4. **USGS 分国产量能否上「国家产量地图」？** 候选：允许（P1/P4，须 `e` 斜纹角标 + IAI 区域锚单列）vs 默认不画、只画产能横条（我）。**推荐：允许分国模式但默认产能视图，绝不按区域比例拆分。**
5. **追溯元数据放哪层？** 候选：`datapoint.extra_json`（P1 原案，同 PDF 复制 22 份）vs `source` 增列（我/P2）vs `datapoint_source` 多对多（P4）。**推荐：`source` 增列 `page_section/quote/checked_on/link_status`，`datapoint.source_id` 保持单值。**

---

## 附：收敛后我最坚持的 3 条结论

1. **事件吨数唯一真源留在 `datapoint.capImpact`（52 行），`event` 只存身份/分类/方向/四态/双国/日期，经 `event_id` 1:1 关联**——这是对第一步 fact_key 幂等去重与三套校验脚本的零破坏前提，任何「迁到 event」或「双写」都不接受。
2. **「只有 `realized` 同组可加，`ongoing/stock_base/conditional` 单列小计」**——三方已在此收敛，这是 01 清单要根治的「存量与流量混算」的最终答案。
3. **「加总准入白名单必须在迁移前对 280 行逐个跑出覆盖/排除清单、行数守恒」**——`cap_nameplate` 43、`cap_operating` 5、`region.output` 35、`outputEquity` 5、`outputOtherForm` 8、`price` 8、`ratio` 19、`guidance` 5、`plan_cap` 19、`impact_delta` 52、`qualitative` 89，各自去向明确；跳过这一步，任何「国家加总」都可能重演审计里 2705.9 被虚高 21.8% 的 3297.1 万吨事故。
