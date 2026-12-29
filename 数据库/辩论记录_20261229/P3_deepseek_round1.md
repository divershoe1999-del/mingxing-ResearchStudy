# 海外看板改版方案（P3 · DeepSeek · 第 1 轮独立设计）

> **立场总纲**：本次改版不是推翻单源架构，而是把「散落在 regions.js 自由文本、Python 脚本字符串、HTML 静态文案里的语义」下沉为**数据库可执行规则**。国家是唯一展示主语；`asset`（工厂/项目）与 `event`（事件）是仅有的两个新维度实体；其余问题一律靠「维度外键 + 规则视图 + 触发器 + 生成管线」解决，**增量加表加视图，绝不重构现有 6 表 + 13 视图**。
>
> 判断依据（只读实测）：`datapoint` 1718 行（usable=1 共 1652，`secondary&usable=1=0`，`v_untraced=65`）；19 个维度列填充率里 `country_code` 仅 13.3%（228 行）、`ratio_kind` 1.0%、`additivity_group` 3.0%、`in_current_cap` 1.1%、`value_high` 0.1%、`extra_json` 16.2%；`entity_level` 分布 region 1110 / company 187 / country 80 / plant 12；2025 七区报告列之和 `overseas_ex_unrep=2705.9`、含未报告 `overseas_total=2981.3`（unrep 275.4）、`cn_iai=4421.9`、全球 `world_total=7403.2`。这说明「列已建、关系未立」的缺口是真实的：19 个维度列里真正承载实体归属的 `country_code`/`ratio_kind`/`additivity_group` 填充率都极低，语义主要仍压在 `caliber` 长文本与 `extra_json` 上——这正是本方案要解决的核心。

---

## A. D1–D9 逐项结论

**D1 国家主语统计规则 —— 厂址国 + 100% 物理量，权益/集团永不相加。**
归集口径以**厂址所在国（physical location）**为准，非股权注册国或集团总部国。默认展示与加总口径为 **100% 厂级/国家级物理量**（`plant_100`、国家 100% 口径）；权益产量（`scope_basis='equity'`）与集团全球合计（`company_total`）只作旁证、物理隔离、永不进国家加总。实测 `region.output` 已有 `outputEquity` 5 行、`company_total` 7 行分流，说明隔离机制已就位，本方案只需把它**上提为数据库触发器**而非重造数据。跨国集团全球口径数据落 `company_total` + `entity_level='company'`，并强制 `country_code=NULL`，保证任何 `WHERE country_code IS NOT NULL` 的聚合都不可能被污染。理由：电解铝供给的物理真相是「某国的电解槽出了多少吨」，股权口径是财务视角，两者一旦同列相加就会复现审计里「2025 年 SUM 出 3297.1 万吨、虚高 21.8%」的灾难。

**D2 国家产能/产量口径分工 —— IAI 月度锚 vs USGS 分国补充，`e` 值与覆盖率显式表达。**
IAI 月度区域序列是唯一「流动产量锚」，**绝不做国家拆分**（部分国家合并报告或 `**` 未报告，无法客观拆）。USGS MCS 年初 `2025e` 是「分国年度补充 + 年末产能对照锚」，用 `scope_basis` 区分 `usgs_est`（MCS 估计值）与 `usgs_myb_reported`（次年矿产年鉴终值）。`e` 值的处理：MCS 年初发布即落库并标 `e`；待次年矿产年鉴出终值时，**沿用同一 `fact_key` 追加终值行并翻转状态**，历史估计值保留不删，页面对比展示「e → 终值」差异，绝不「用终值覆盖掉估计值」导致历史口径漂移。无一手吨数的小国（波黑、黑山、尼日利亚等）：**不画柱**，以「定性行 + 覆盖缺口徽标」呈现；覆盖率用「该区有吨数国家产能之和 / 该区 IAI 年度产量」表达，绝不把 IAI 区域总量按比例主观摊分。理由：IAI 与 USGS 是两个不能混的统计体系，前者是月度流量权威、后者是年度分国/产能权威，各自独立存放、只做对照。

**D3 工厂/公司信息定位 —— 工厂只作「asset 维表行」，展示收进国家柱下展开。**
国家视图下单个铝厂/项目以 `asset` 维表行存在，展示层做成**国家产能柱下的明细展开（`<details>`/悬停弹窗）**，每条资产携带五字段：中文短名、所在国、规模（万吨/年）、状态（在产/停产/闲置/在建/规划）、一句话背景。公司仅作 `asset.company` 归属字段，**不组织成公司视图**（守住「集团视角暂不做」的边界）。理由：外行看不懂英文厂名的根因是「没有中文短名 + 国家 + 规模 + 状态 + 一句话」的元信息，而这些信息天然属于 `asset` 维表，不该靠页面硬写。

**D4 子页标准化与灵活性 —— 统一「七槽骨架」+ 可插拔模块配置。**
7 子页统一固定骨架：KPI 卡 / 国家产能图 / IAI 月度 / USGS 对照 / 规划图 / 影响表 / 事件时间线 / 来源墙。地区特色（欧洲 CBAM、中东自备气电、亚洲水电/煤电）以「可插拔子模块 + 槽位开关」挂载，用新增 `region_config` 表登记每区挂哪个模块与文案，`region.js` 按配置渲染，**彻底消除 `if slug==='europe'` 与 `chartPower` 二选一的硬编码**。理由：七页同构是「数据契约一致」而非「物理布局完全一样」，配置驱动的槽位既能保骨架稳定，又能让每区特色有归属，避免历史路径依赖式的半对齐。

**D5 电力与成本口径 —— 放弃「各国电价横向柱状对比」单一画法。**
三类不可比信息（官方电价序列 / 企业合同与自发电成本锚点 / 电力供应约束事件）分三个槽、各带口径说明。电价只做**同国时间序列 + 与合同锚点对照**，跨国仅列「定性标签」（自备气电 / 水电 / 煤电 / 购网电），不画可横向比柱高的对比图。结论：**彻底放弃跨国横比**。理由：GCC 自备气电、印度煤电自备、印尼/马来水电、欧洲购网电的结构差异，使任何「柱高横比」都在传达错误结论；保留「每国自身成本结构」比「多国比价」更有认知价值。

**D6 事件与政策治理 —— 四分类 + 吨数四态 + 一处存储多处引用。**
事件按 `kind` 四分类：`physical`（物理产能）/ `policy`（政策法规）/ `power`（电力成本）/ `equity`（股权经营）。吨数按 `tonnage_state` 四态：`realized`（当期已兑现）/ `ongoing`（进行中）/ `stock_base`（存量闲置基数）/ `conditional`（远期条件）；**只有 `realized` 与 `ongoing` 同组可加，`equity` 类永不带吨数**。事件进独立 `event` 表，子页时间线与总览事件竖线通过同一 `fact_key` 引用。理由：实测欧洲 `capImpact` 里「存量停产闲置基数 −18.5」与「已兑现净增 +8.9」同列，一键求和得 −9.6 看似有物理意义实则全错；事件 `type` 现有约 75 种自由文本、`tone` 混用 good/warn（「复产」对铝价利空、对就业利好），必须用枚举与影响方向（`impact_dir`）替掉立场色。

**D7 时间敏感文案与判断生命周期 —— 客观文案由 SQL 符号自动生成，判断进观点表。**
客观描述（同比正负、月度高低、区间增减、最新单月占比）一律由 SQL 数值符号模板生成，不在脚本/HTML 写死「减产」结论。基本面判断（「2026 是减产年」「Mozal 后维持低位」）进 `viewpoint` 表并扩字段（`valid_from`/`valid_until`/`status`/`invalidation_cond`），失效条件驱动到期提醒与页面「判断已过期」徽标。`estimate` 表保留雏形不动（模型层 Q 明确暂不做，只留接口）。理由：标题「减产冲击」这种定性一旦焊死在生成脚本里，跨年后必然失效，而「同比 −5.8%」这类客观数永远是真的——把前者交给观点表、后者交给 SQL 模板，就切开了「会过期」与「不过期」的边界。

**D8 来源追溯轻量闭环 —— `URL + 页码/章节 + 原文摘录 + 核对日期` 足够，加失效巡检。**
`source` 表补 `page_section`、`quote`、`checked_on`、`link_status` 四列（现 `url` 覆盖率 100%、`pub_date` 79.6%、`traced_on` 93.5%，缺的是定位与摘录）。巡检脚本定期对 `source.url` 做 HEAD/GET 检查，失效标 `link_status='dead'` 并进待治理清单。不下载大 PDF 前提下，这五元组足以支撑事后核对；页面「来源链接墙」改为**每行数值旁挂具体 source_id 锚点**，不再「一堆链接摆着对不上数」。理由：追溯的价值在于「半年后能快速定位到原文第几页第几行」，URL 只是入口，页码/摘录/核对日期才是闭环。

**D9 实施策略 —— 增量加表加视图，分批灰度，不破坏基线。**
底层先加 4 张维表 + `datapoint` 3 个外键列 + 一批触发器/视图，**不改动现有 6 表字段语义与 13 视图名称**；7 子页用 `region_config` 灰度开关先切欧洲 + 1 个非欧区试点，`region.js` 保留双路径回退，验证通过再一次性切换。理由：第一步到第三步已验证「底层先行、页面后切」的回滚最安全；现有 13 视图与三把锁数字都是对齐好的，重构意味着重跑一遍全部审计与回归，得不偿失。

---

## B. 底层数据模型设计

**新增 4 张维表 + `datapoint` 3 个可空外键列**（其余字段一律复用现有 19 维度列，不搞列轰炸）：

```sql
CREATE TABLE country (
  iso2         TEXT PRIMARY KEY,                 -- 'US'/'CA'/'BR'...
  name_cn      TEXT NOT NULL,
  region_code  TEXT NOT NULL,                    -- 归属 IAI 区域，唯一
  iai_reported INTEGER NOT NULL DEFAULT 0,       -- 是否 IAI 单独报告国（决定画柱还是定性行）
  UNIQUE(iso2, region_code)
);
CREATE TABLE asset (
  id            INTEGER PRIMARY KEY,
  name_cn       TEXT NOT NULL,  name_en TEXT,
  country_iso2  TEXT NOT NULL REFERENCES country(iso2),
  company       TEXT,                            -- 归属公司（仅字段，不做公司视图）
  status        TEXT CHECK(status IN ('operating','idle','curtailed','under_construction','planned')),
  cap_nameplate REAL, cap_operating REAL,        -- 万吨/年
  planned_start TEXT,                            -- 计划投产期（到期复核用）
  source_id     INTEGER REFERENCES source(id),
  UNIQUE(name_en, country_iso2)
);
CREATE TABLE event (
  id                  INTEGER PRIMARY KEY,
  fact_key            TEXT UNIQUE NOT NULL,      -- 跨表复用同一事实键
  kind                TEXT NOT NULL CHECK(kind IN ('physical','policy','power','equity')),
  subject_country_iso2 TEXT REFERENCES country(iso2),
  subject_asset_id    INTEGER REFERENCES asset(id),
  impact_dir          TEXT CHECK(impact_dir IN ('up','down','neutral','n_a')),
  tonnage_state       TEXT CHECK(tonnage_state IN ('realized','ongoing','stock_base','conditional')),
  event_date          TEXT,  due_date TEXT,      -- 政策到期/计划投产/判断失效
  title TEXT, source_id INTEGER REFERENCES source(id)
);
ALTER TABLE datapoint ADD COLUMN asset_id INTEGER REFERENCES asset(id);
ALTER TABLE datapoint ADD COLUMN event_id INTEGER REFERENCES event(id);
ALTER TABLE datapoint ADD COLUMN company_id INTEGER REFERENCES company(id); -- 未来公司层预留
```

**关键触发器**（在现有 3 组之上新增，全部 `BEFORE INSERT/UPDATE`）：

```sql
-- 1. 国家→区域唯一：根治现库 6 国被映射到 2 个 region_code 的现状
CREATE TRIGGER trg_dp_country_region
BEFORE INSERT ON datapoint WHEN NEW.country_code IS NOT NULL AND NEW.region_code IS NOT NULL
BEGIN
  SELECT RAISE(ABORT,'国家 '||NEW.country_code||' 与区域 '||NEW.region_code||' 不符')
  WHERE NOT EXISTS(SELECT 1 FROM country WHERE iso2=NEW.country_code AND region_code=NEW.region_code);
END;
-- 2. 影响表吨数四态：带吨数的 capImpact 必须声明 tonnage_state，杜绝存量/流量混列
CREATE TRIGGER trg_dp_impact_state
BEFORE INSERT ON datapoint WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL
BEGIN
  SELECT RAISE(ABORT,'影响表吨数必须声明 tonnage_state 与互斥分组')
  WHERE NEW.additivity_group IS NULL OR NEW.in_current_cap IS NULL;
END;
-- 3. 事件主体归属：kind 与 tonnage_state 的组合合法性（equity 类禁止带吨数）
CREATE TRIGGER trg_event_no_equity_tonnage
BEFORE INSERT ON event WHEN NEW.kind='equity' AND NEW.tonnage_state IS NOT NULL
BEGIN
  SELECT RAISE(ABORT,'股权经营类事件不改变物理产能，不得带吨数');
END;
```

**`fact_key` 与资产归属回填**：用 `build_db.py` 已生成的 `fact_key`（现 1386 行、12 类前缀）作主键锚，按 `extra_json` 里的 `company`/`country` 半自动回填 `asset_id`；`country_code_of` 的脆弱子串匹配（实测已致 US→northAmerica+southAmerica、MZ→southAmerica+africa、IR→gcc+asiaExCn、BR→europe+southAmerica、BH→europe+gcc、AE→gcc+northAmerica 共 6 国错配）**弃用**，改为显式 `country` 维表精确匹配 + 未命中报错，不静默降级。

**视图层组织 —— 消除硬编码、防国家加总漏算重算**：

```sql
-- 修 v_os_usgs_compare：去掉 o.period='2025' 写死，JOIN 每国最新 usgs_est 期间
CREATE VIEW v_os_usgs_compare AS
SELECT b.region_code, b.country_code, b.id cap_dp_id,
       json_extract(b.extra_json,'$.country') country, o.value out_value,
       b.value cap_value, o.period out_period, b.source_id cap_source_id
FROM datapoint b
JOIN datapoint o ON o.metric_id='os.supply.region.output'
  AND o.region_code=b.region_code AND o.country_code=b.country_code
  AND o.scope_basis='usgs_est' AND o.usable=1
  AND o.period = (SELECT MAX(period) FROM datapoint
                  WHERE country_code=o.country_code AND scope_basis='usgs_est'
                    AND metric_id='os.supply.region.output')
WHERE b.metric_id='os.supply.region.builtCap' AND b.record_type='usgsCompare' AND b.usable=1;

-- 国家产能防重：只聚合 entity_level='country' 且 record_type='curCap' 的正式列
CREATE VIEW v_os_country_cap AS
SELECT c.region_code, c.iso2, c.name_cn,
       SUM(CASE WHEN d.metric_id='os.supply.region.builtCap' AND d.record_type='curCap' THEN d.value END) cap_nameplate,
       SUM(CASE WHEN d.metric_id='os.supply.region.operatingCap' THEN d.value END) cap_operating
FROM country c LEFT JOIN datapoint d
  ON d.country_code=c.iso2 AND d.entity_level='country' AND d.usable=1
GROUP BY c.iso2;
```

「能由 SQL 实时派生的一律派生」原则不变：IAI 月度宽表、区间累计、同比、影响表小计、色段残差全部维持视图；新增 `v_os_due_review`（到期复核清单，见 C）。国家加总防重的根本解是**外键 + 唯一约束**：`country(iso2, region_code)` 唯一 + 触发器，使「漏算/重算」从「靠人记」变成「数据库报错」。

---

## C. 看板与生成管线改造

**数据契约与职责划分**（单向只读，禁止反向写）：

```
al.db(6表+4维表) → v_os_* 规则视图 → build_os_view.py(只读导出) → web/data/os_view.js → os.html / region.js(纯渲染)
```

| 层 | 职责 | 禁止 |
|---|---|---|
| `al.db` | 唯一真源，事实与维度在此；`build_db.py` 只落库、落盘 `os_rules.sql` 与 `metric_stats.js` | 不写业务文案 |
| `v_os_*` | 唯一「能算什么」：加总、同比、占比、分组小计、色段残差、到期清单 | 不写死期间/年份 |
| `build_os_view.py` | 只读导出，只做「SQL 值→展示字段」映射与文案模板拼接 | 不含叙事判断、不含硬编码年份区间 |
| `region.js`/`os.html` | 纯显示：按 SQL 序列动态算轴区间，事件竖线按 `event.event_date` 定位 | 不自算小计、不写死数字 |

具体改动：`build_os_view.py` 里 `'2026'`/`'2025'`/`'2026-11'`/`'2025-01'<=per<='2026-11'` 改为「库内最新期间」派生；`os.html` 轴区间（GCC 20—55、非洲 6—16、增减 −150~50）改为按 SQL 序列 `min/max` 动态算；事件竖线 ①② 由 `event.event_date` 定位而非固定 3 月。

**KPI 卡选数统一规则**（回应子页顶部四卡口径混杂）：KPI 槽位按「区域/国家/公司/政策」四类固定语义模板，第 1 卡恒为 IAI 区域产量（随月度滚动），第 2 卡恒为该区最大产国的国家产能（`v_os_country_cap` 取 `cap_nameplate` 最大者），第 3 卡恒为「该区最新关键事件」，第 4 卡恒为「下一到期事项」（`v_os_due_review` 取最近一条）。这样每张卡的「主体 + 口径 + 更新频率」由模板与视图固定，杜绝欧洲页「区域合计、Alcoa 集团口径、Slovalco 规划、政策日期」四种不同性质并排的现状。

**国家产能/产量地图怎么画才不误导**：
- 产能地图：`v_os_country_cap` 国家柱 + 灰残差段（未拆分吨数）；有吨数国家与缺吨数国家**分色/斜线区分**，图下固定「覆盖率徽标」。
- 产量地图：**只画 IAI 区域气泡（含中国、含未报告灰色扇区），不画国家产量气泡**；USGS 分国产量只在子页 USGS 对照双柱图呈现，并显式标 `e` 估计值，杜绝「把区域总量拆给各国」的误导。
- 大洋洲等 2 国产区：地图降级为「国家柱 + 简要文字卡」，不放放大而空的通栏大地图。

**事件「一处存储、多处引用」落地**：`event` 表 + `datapoint.event_id` 引用，`build_os_view.py` 从 `event` 表统一生成「子页时间线」与「总览 02 事件竖线/03 事件表」两处，Mozal、EGA 等跨区事实只存一行、按 `fact_key` 多处投影。

**到期复核半自动闭环**：政策到期日、计划投产期、判断失效条件统一进 `event.due_date`/`asset.planned_start`/`viewpoint.valid_until`，新增视图：

```sql
CREATE VIEW v_os_due_review AS
SELECT 'policy_due' typ, fact_key, title, due_date FROM event
  WHERE kind='policy' AND due_date <= date('now') AND tonnage_state<>'realized'
UNION ALL SELECT 'plan_startup', NULL, name_cn, planned_start FROM asset
  WHERE status='under_construction' AND planned_start <= date('now')
UNION ALL SELECT 'judgement_expired', NULL, claim, valid_until FROM viewpoint
  WHERE status='active' AND valid_until <= date('now');
```

页面「待复核」区直读此视图；复核后更新库 → 一键 `rebuild_overseas_pipeline.py` 重建。

---

## D. 验证与回归门禁

**三把锁（不可破的已对齐基线）**：
1. **2025 七区之和 = 2705.9 万吨**（=`v_os_iai_period.overseas_ex_unrep`，误差 0）；
2. **国内快照零回归**：`cn.*`/`gl.*` 324 行除自增 id 外逐列一致（现 `verify_os_rule_layer.py` 已实现）；
3. **跨页加总闭合**：7 子页 `curOut` 之和 = 总览区域列；`海外合计 + IAI 中国 = IAI 全球`（容差 ≤0.05）。

**新增自动化校验**：
- 触发器（B 节 3 条 + 事件/资产归属唯一）。
- `v_os_quality_gate` 扩规则：`country_region_mismatch`、`impact_state_missing`、`asset_orphan`、`event_kind_free_text`（事件 `kind` 非四分类即报）、`country_code_not_in_dim`。
- **变异测试扩容**：现 `verify_step3_single_source.py` 3 处变异 → 扩为 10 处（IAI 月度、影响表吨数、比例进度、USGS 产量、资产状态、事件到期日、政策吨数四态、国家映射、文案模板、来源失效），断言「改库即改图改表改小计、页面只显示库」。
- **链接巡检**：新增 `check_sources.py` 对 186 个 `source.url` 做 HEAD/GET 状态检查，输出失效清单（`link_status`）。
- **基线快照回归**：`al.db` 重建前后对三把锁 + 全部视图行数做 `assert`，不一致即构建失败。

---

## E. 分期路线图与核心取舍

| 期 | 改动 | 灰度/回滚 | 最大风险 |
|---|---|---|---|
| **一期（底层层）** | 新增 `country`/`asset`/`event`/`region_config` 4 表 + `datapoint` 3 外键 + 触发器 + `v_os_country_cap`/`v_os_due_review`/修 `v_os_usgs_compare`；`build_db.py` 弃用子串国家匹配、回填 `asset_id` | 库内自检 + 三把锁 + 变异测试全过才合入；`al.db` 可一键重建回滚 | 回填 `asset_id`/`country` 映射错配（用 fact_key 精确锚 + 未命中报错兜底） |
| **二期（导出与文案层）** | `build_os_view.py` 去硬编码年份/轴区间/事件竖线，文案全 SQL 符号模板化；`viewpoint` 扩字段 | 导出文件 `os_view.js` 与旧版逐字段对拍，差异=0 才切 | 文案模板拼接出空值/NaN（模板缺值兜底「待更新」） |
| **三期（页面层）** | 7 子页切 `region_config` 骨架，先欧洲 + 1 非欧区灰度，`region.js` 双路径回退 | 每区单独开关，`verify_web.js` 13 页全绿后一次性切；回滚=关开关 | 七页结构不一致回归（`region.js` 改骨架波及 7 页） |

**最坚持的 3 条原则**：
1. **国家唯一主语 + 厂址国 + 100% 物理量**，权益/集团口径永不相加（D1）。
2. **一处存储、多处引用**：事实靠 `fact_key` 唯一、维度靠外键、文案靠 SQL 符号生成，绝不允许脚本/HTML 各抄一份数字（D6/D7）。
3. **增量不重构 + 三把锁门禁**：不改 6 表 13 视图语义，任何改动以 2705.9/国内快照/跨页闭合为回归底线（D9）。

**愿意妥协的 2 个点**：
1. **放弃「各国电价横向柱状对比」**单一画法，电价只做同国序列与合同锚点对照（D5）。
2. **不追求七页完全同构**：地区特色模块以可插拔配置挂载，允许局部结构差异，只保证「骨架一致 + 数据契约一致」（D4）。

---

## 附：本方案引用的实测证据（可复核）

- `SELECT COUNT(*) FROM datapoint` = 1718；`usable=1` 1652；`secondary&usable=1=0`；`v_untraced=65`。
- 19 维度列填充率：`country_code` 228(13.3%)、`ratio_kind` 18、`additivity_group` 52、`in_current_cap` 19、`value_high` 1、`extra_json` 279(16.2%)。
- 6 国错配多区域：`SELECT country_code, GROUP_CONCAT(DISTINCT region_code) FROM datapoint WHERE metric_id LIKE 'os.supply.region.%' GROUP BY country_code HAVING COUNT(DISTINCT region_code)>1` → US/MZ/IR/BR/BH/AE 各跨 2 区。
- `event.type` 自由文本约 75 种、`tone` 4 值（good 29 / warn 17 / policy 21 / neutral 11）。
- 欧洲 `capImpact` 分组：未给精确吨数 5 行、条件性规划 2(63.6)、进行中复产 1(7.5)、已兑现净增 1(8.9)、存量闲置基数 1(−18.5)——存量与流量混列。
- `v_os_iai_period` 2025：`overseas_ex_unrep=2705.9`、`unrep=275.4`、`cn_iai=4421.9`、`world_total=7403.2`。
- `source.url` 覆盖率 100%、`pub_date` 79.6%、`traced_on` 93.5%、`upstream_url` 0.5%。
