-- ============================================================
-- 电解铝行业研究数据库 · SQLite schema  v0.2（2026-12-23）
-- 定位：数据源认知的外部化，服务于「自主估算对照」练习
-- 硬规则：
--   1. 每条数据点必须带出处四件套：机构 / 口径 / 时点 / 获取方式，且来源必须有链接
--   2. 「工具返回的」(datapoint) 与「我算出来的」(estimate) 物理分表
--   3. 研报原文、页图不入库；入库的是「数值 + 出处指针 + 链接」
--   4. ★ 券商研报不可直接引用 —— 研报/媒体转述属「二手来源」，
--      必须追溯到原始数据源（Wind / iFinD / 统计局 / 交易所 / 公司公告 /
--      SMM / ALD 等数据商原始序列）之后，才允许标记为可引用（usable=1）。
--      未追溯的数据点可以入库留痕，但 usable 强制为 0，不进图表、不进结论。
-- ============================================================

PRAGMA foreign_keys = ON;

-- ------------------------------------------------------------
-- 1. node —— 架构树（骨架，不含数字）
--    L0 全球 → L1 区域 → L2 供需 → L3 主题
--    region / side 是节点自带的两个正交标签，
--    因此同一份数据可以按「区域优先」或「供需优先」两种顺序展示。
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS node (
  id          TEXT PRIMARY KEY,          -- 'cn.supply.capacity'
  parent_id   TEXT REFERENCES node(id),
  level       INTEGER NOT NULL,          -- 0 全球 / 1 区域 / 2 供需 / 3 主题
  region      TEXT,                      -- cn | overseas | global | NULL(L0)
  side        TEXT,                      -- supply | demand | summary
  chain       TEXT,                      -- 产业链环节：bauxite | alumina | aluminum | price | company（网页产业链视图标签）
  name        TEXT NOT NULL,
  note        TEXT,                      -- 这个节点在论证里承担什么角色
  report_ref  TEXT,                      -- 架构出处（研报 + 页码）—— 架构本身也要有出处
  gap         TEXT,                      -- 若原文该部分未获取，写明缺口
  sort        INTEGER NOT NULL DEFAULT 0
);

-- ------------------------------------------------------------
-- 2. metric —— 指标字典（树的叶子，数据点挂在指标上）
--    这是本库最有价值的部分：把「这个数是什么、为什么看、哪里会打架」写清楚
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS metric (
  id            TEXT PRIMARY KEY,        -- 'cn.supply.capacity.operating'
  node_id       TEXT NOT NULL REFERENCES node(id),
  name          TEXT NOT NULL,
  unit          TEXT,
  definition    TEXT NOT NULL,           -- 是什么
  why           TEXT,                    -- 为什么看
  caliber_risk  TEXT,                    -- 常见口径分歧（不同源为什么对不上）
  common_source TEXT,                    -- 常见来源（机构 / 数据库）
  freq          TEXT,                    -- 更新频率：日 / 周 / 月 / 季 / 年 / 不定期
  report_ref    TEXT,                    -- 原文位置
  sort          INTEGER NOT NULL DEFAULT 0
);

-- ------------------------------------------------------------
-- 3. source —— 来源，一条来源一条记录，url 为硬性要求
--    ★ tier 是本库的核心纪律字段：
--      'primary'   一手来源：官方统计（统计局/工信部/发改委）、交易所、
--                  公司公告、数据商原始序列（SMM/ALD/安泰科官网或终端）、
--                  Wind / iFinD 等数据库
--      'secondary' 二手来源：券商研报、期货公司周报、媒体报道、协会讲话转述
--      二手来源只能当「线索」，不可直接引用其数值。
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS source (
  id           INTEGER PRIMARY KEY,
  org          TEXT NOT NULL,            -- 机构
  title        TEXT NOT NULL,
  pub_date     TEXT,                     -- 发布日期 YYYY-MM-DD
  url          TEXT NOT NULL,            -- 链接（NOT NULL：没有链接的来源不入库）
  access_way   TEXT NOT NULL,            -- 获取方式：广发投研平台 / 官网 / API / 交易所 / Wind / iFinD
  source_type  TEXT,                     -- 研报 / 官方统计 / 第三方数据商 / 交易所 / 行情终端 / 媒体
  tier         TEXT NOT NULL DEFAULT 'secondary'
               CHECK (tier IN ('primary','secondary')),
  upstream     TEXT,                     -- 二手来源声称的原始出处（"引 SMM" / "引 ALD" / "引统计局"）
  upstream_url TEXT,                     -- 追溯到的原始链接（追溯完成后填）
  traced_on    TEXT,                     -- 追溯完成日期
  note         TEXT,
  added_on     TEXT NOT NULL,
  -- ===== Phase 1（2026-12-29）：链接巡检状态列，巡检明细写 data/link_check_report.json =====
  last_checked_on TEXT,
  http_status     TEXT
);

-- ------------------------------------------------------------
-- 4. datapoint —— 工具或文献返回的数值（不是我的产出）
--    ★ usable=1 才会进图表和结论。二手来源且未追溯 → 强制 0。
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS datapoint (
  id          INTEGER PRIMARY KEY,
  metric_id   TEXT NOT NULL REFERENCES metric(id),
  source_id   INTEGER NOT NULL REFERENCES source(id),
  value       REAL,
  value_text  TEXT,                      -- 非数值型（政策表述、进度描述）
  unit        TEXT,
  period      TEXT NOT NULL,             -- 时点 / 区间：'2026-10' / '2027E' / '2026Q3' / '2026-11-19'
  period_type TEXT,                      -- 时点 | 年度 | 累计 | 预测
  caliber     TEXT NOT NULL,             -- 这一条数据的口径（怎么定义的）
  origin      TEXT NOT NULL CHECK (origin IN ('tool','report','official')),
  usable      INTEGER NOT NULL DEFAULT 0 CHECK (usable IN (0,1)),
  unverified  TEXT,                      -- usable=0 的原因（如"研报转引，未追溯到 SMM 原始序列"）
  confidence  TEXT,                      -- 高 / 中 / 低 + 理由
  added_on    TEXT NOT NULL,
  -- ===== 2026-12-29 第二步规则层：可空维度列（国内旧数据保持 NULL，完全兼容） =====
  region_code TEXT,                      -- IAI 区域/列键（europe/gcc/.../unrep/cn_iai/overseas），筛选不再靠 caliber 前缀
  country_code TEXT,                     -- 国家 ISO-2（US/CA/BR/ZA...）
  entity_level TEXT CHECK (entity_level IS NULL OR entity_level IN ('region','country','company','plant')),
  scope_basis TEXT,                      -- 口径基础：ia_reported / usgs_est / usgs_reported / plant_100 / equity / company_total ...
  product_form TEXT CHECK (product_form IS NULL OR product_form IN ('primary_aluminium','cast_metal','net_finished','shipments','finished_aluminium')),
  time_kind TEXT CHECK (time_kind IS NULL OR time_kind IN ('month','ytd','half_year','quarter','calendar_year','fiscal_year','as_of','unspecified')),
  is_partial INTEGER CHECK (is_partial IS NULL OR is_partial IN (0,1)),  -- 1=非完整周期（如 1—11 月 YTD），0=完整周期
  period_start TEXT,                     -- 规范起始 YYYY-MM（或 YYYY-MM-DD）
  period_end TEXT,                       -- 规范结束 YYYY-MM（或 YYYY-MM-DD）
  display_period TEXT,                   -- 页面展示用期间原文（如 '2026 年 1—11 月'），与规范 period 分离
  measure_kind TEXT CHECK (measure_kind IS NULL OR measure_kind IN ('output','output_yoy','cap_nameplate','cap_operating','plan_cap','guidance','impact_delta','ratio','price','qualitative')),
  ratio_kind TEXT,                       -- 比例物理类型（pots_restart / capacity_load / output_to_cap / guidance_achievement / unlimited_share / yoy_retention）
  additivity_group TEXT,                 -- 影响表互斥加总分组名（替代 period_type 里混存分组名）
  record_type TEXT,                      -- 记录子类型（curOut / usgsCompare / 事件记录 / 产能说明 等，供导出还原与筛选）
  in_current_cap INTEGER CHECK (in_current_cap IS NULL OR in_current_cap IN (0,1)),  -- 规划项是否已计入现有装机
  value_high REAL,                       -- 区间指引上限（如 Ma'aden 95—102 的上限 102）
  fact_key TEXT,                         -- ★ 事实全局唯一键：同一事实跨指标只允许存在一行
  color_seg_json TEXT,                   -- 产能国家柱色段键值 JSON（配合 json_each 在 SQL 视图里校验加总闭合）
  extra_json TEXT,                       -- 原展示行小字典 JSON（仅保留文字/标签/附注，供导出器无损还原展示结构；规则数值一律读正式列）
  -- ===== Phase 1（2026-12-29）：国家/厂/事件/版本/定位关联，全部可空，由 build_db.py 后置回填统一写入 =====
  asset_id     INTEGER REFERENCES asset(id),
  event_id     INTEGER REFERENCES supply_event(id),
  tonnage_kind TEXT,                     -- 仅 capImpact 带数值行填六类之一；planCap 与无吨数行保持 NULL，绝不与 capImpact 混加
  series_key   TEXT,                     -- USGS 同国同指标同规范年跨版本配对键（usgs_out:<cc>:<yr> / usgs_cap:<cc>:<yr>）
  locator_id   INTEGER REFERENCES source_locator(id)
);

-- ★ 事实唯一约束：只要填了 fact_key，就全表唯一（跨 metric_id 也唯一，根治双轨重复存储）
CREATE UNIQUE INDEX IF NOT EXISTS ux_datapoint_fact_key
ON datapoint(fact_key) WHERE fact_key IS NOT NULL;

-- ★ 规则触发器 1：主产量指标只收纯液态原铝形态，禁止铸金属/净成品/出货混入
CREATE TRIGGER IF NOT EXISTS trg_dp_os_output_form_ins
BEFORE INSERT ON datapoint
WHEN NEW.metric_id = 'os.supply.region.output'
 AND NEW.product_form IS NOT NULL
 AND NEW.product_form <> 'primary_aluminium'
BEGIN
  SELECT RAISE(ABORT, '规则约束：主产量指标 os.supply.region.output 仅允许液态原铝（product_form=primary_aluminium），铸金属/净成品/出货等须入 outputOtherForm');
END;

CREATE TRIGGER IF NOT EXISTS trg_dp_os_output_form_upd
BEFORE UPDATE ON datapoint
WHEN NEW.metric_id = 'os.supply.region.output'
 AND NEW.product_form IS NOT NULL
 AND NEW.product_form <> 'primary_aluminium'
BEGIN
  SELECT RAISE(ABORT, '规则约束：主产量指标 os.supply.region.output 仅允许液态原铝（product_form=primary_aluminium），铸金属/净成品/出货等须入 outputOtherForm');
END;

-- ★ 规则触发器 2：声明了规范 time_kind 的记录必须配齐区间边界与非完整标记
CREATE TRIGGER IF NOT EXISTS trg_dp_time_dims_ins
BEFORE INSERT ON datapoint
WHEN NEW.time_kind IS NOT NULL AND NEW.time_kind <> 'unspecified'
 AND (NEW.period_start IS NULL OR NEW.period_end IS NULL OR NEW.is_partial IS NULL)
BEGIN
  SELECT RAISE(ABORT, '规则约束：声明了 time_kind 的数据点必须同时填写 period_start、period_end 与 is_partial');
END;

CREATE TRIGGER IF NOT EXISTS trg_dp_time_dims_upd
BEFORE UPDATE ON datapoint
WHEN NEW.time_kind IS NOT NULL AND NEW.time_kind <> 'unspecified'
 AND (NEW.period_start IS NULL OR NEW.period_end IS NULL OR NEW.is_partial IS NULL)
BEGIN
  SELECT RAISE(ABORT, '规则约束：声明了 time_kind 的数据点必须同时填写 period_start、period_end 与 is_partial');
END;

-- ★ 规则触发器 3：年内累计（ytd）强制 is_partial=1，禁止伪装完整年度
CREATE TRIGGER IF NOT EXISTS trg_dp_ytd_guard_ins
BEFORE INSERT ON datapoint
WHEN NEW.time_kind = 'ytd' AND NEW.is_partial IS NOT 1
BEGIN
  SELECT RAISE(ABORT, '规则约束：time_kind=ytd（年内累计未完整）必须 is_partial=1，禁止标为完整年度');
END;

CREATE TRIGGER IF NOT EXISTS trg_dp_ytd_guard_upd
BEFORE UPDATE ON datapoint
WHEN NEW.time_kind = 'ytd' AND NEW.is_partial IS NOT 1
BEGIN
  SELECT RAISE(ABORT, '规则约束：time_kind=ytd（年内累计未完整）必须 is_partial=1，禁止标为完整年度');
END;

-- ★ 强制纪律：二手来源未追溯 → usable 不允许为 1
CREATE TRIGGER IF NOT EXISTS trg_dp_block_untraced
BEFORE INSERT ON datapoint
WHEN NEW.usable = 1
 AND (SELECT s.tier FROM source s WHERE s.id = NEW.source_id) = 'secondary'
 AND (SELECT s.upstream_url FROM source s WHERE s.id = NEW.source_id) IS NULL
BEGIN
  SELECT RAISE(ABORT, '违反来源纪律：二手来源（研报/媒体转述）未追溯到原始数据源，不得标记 usable=1');
END;

CREATE TRIGGER IF NOT EXISTS trg_dp_block_untraced_upd
BEFORE UPDATE ON datapoint
WHEN NEW.usable = 1
 AND (SELECT s.tier FROM source s WHERE s.id = NEW.source_id) = 'secondary'
 AND (SELECT s.upstream_url FROM source s WHERE s.id = NEW.source_id) IS NULL
BEGIN
  SELECT RAISE(ABORT, '违反来源纪律：二手来源（研报/媒体转述）未追溯到原始数据源，不得标记 usable=1');
END;

-- ------------------------------------------------------------
-- 5. estimate —— 我自己算的（与 datapoint 物理分开）
--    守住「评估证据只能是亲手产出」的硬规则
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS estimate (
  id           INTEGER PRIMARY KEY,
  metric_id    TEXT NOT NULL REFERENCES metric(id),
  period       TEXT NOT NULL,
  value        REAL,
  low          REAL,                     -- 区间下限
  high         REAL,                     -- 区间上限
  unit         TEXT,
  formula      TEXT NOT NULL,            -- 算式
  assumptions  TEXT NOT NULL,            -- 假设，逐条写
  inputs       TEXT,                     -- 用到的 datapoint id 列表（JSON 数组）
  hint_level   INTEGER,                  -- 用了第几级提示 0-3；NULL = 未用提示
  answered_on  TEXT NOT NULL
);

-- ------------------------------------------------------------
-- 6. viewpoint —— 观点库
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS viewpoint (
  id          INTEGER PRIMARY KEY,
  source_id   INTEGER NOT NULL REFERENCES source(id),
  node_id     TEXT REFERENCES node(id),
  target      TEXT,                      -- 标的 / 主题
  claim       TEXT NOT NULL,
  support_dp  TEXT,                      -- 支撑数据点 id（JSON 数组）
  my_comment  TEXT,                      -- 我的评价
  added_on    TEXT NOT NULL,
  -- ===== Phase 1（2026-12-29）：判断生命周期最小接口（结构层本期只预留字段） =====
  window_start TEXT,
  window_end   TEXT,
  scope_key    TEXT,
  invalid_if   TEXT,
  status       TEXT DEFAULT 'active'
);

-- ------------------------------------------------------------
-- Phase 1 新增维表/事件表/配置表（零吨数数值列，数值一律在 datapoint）
-- ------------------------------------------------------------
CREATE TABLE IF NOT EXISTS country (
  code          TEXT PRIMARY KEY,
  name_zh       TEXT NOT NULL,
  name_en       TEXT,
  region_code   TEXT NOT NULL CHECK (region_code IN ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania','cn')),
  iai_reported  INTEGER NOT NULL DEFAULT 0 CHECK (iai_reported IN (0,1)),
  coverage_state TEXT,
  in_eu         INTEGER NOT NULL DEFAULT 0 CHECK (in_eu IN (0,1)),
  usgs_name     TEXT,
  sort          INTEGER NOT NULL DEFAULT 0,
  note          TEXT
);

CREATE TABLE IF NOT EXISTS asset (
  id            INTEGER PRIMARY KEY,
  code          TEXT NOT NULL UNIQUE,
  country_code  TEXT NOT NULL REFERENCES country(code),
  name_zh       TEXT NOT NULL,
  name_en       TEXT,
  operator_label TEXT,
  asset_type    TEXT,
  power_type    TEXT,
  status        TEXT,
  brief_zh      TEXT,
  source_id     INTEGER REFERENCES source(id),
  note          TEXT
);

CREATE TABLE IF NOT EXISTS source_locator (
  id        INTEGER PRIMARY KEY,
  source_id INTEGER NOT NULL REFERENCES source(id),
  locator   TEXT NOT NULL,
  quote     TEXT,
  quote_zh  TEXT,
  UNIQUE(source_id, locator)
);

CREATE TABLE IF NOT EXISTS supply_event (
  id                     INTEGER PRIMARY KEY,
  event_key              TEXT NOT NULL UNIQUE,
  region_code            TEXT,
  origin_country_code    TEXT REFERENCES country(code),
  affected_country_code  TEXT REFERENCES country(code),
  jurisdiction_scope     TEXT NOT NULL CHECK (jurisdiction_scope IN ('country','region','eu','company_crossborder')),
  asset_id               INTEGER REFERENCES asset(id),
  category               TEXT NOT NULL CHECK (category IN ('physical_supply','policy_regulation','power_cost','ownership_business')),
  direction              TEXT NOT NULL CHECK (direction IN ('cut','restore','mixed','neutral')),
  title                  TEXT NOT NULL,
  start_date             TEXT NOT NULL,
  end_date               TEXT NOT NULL,
  date_precision         TEXT NOT NULL CHECK (date_precision IN ('day','month','quarter','year')),
  status                 TEXT NOT NULL DEFAULT 'active',
  source_id              INTEGER NOT NULL REFERENCES source(id),
  locator_id             INTEGER REFERENCES source_locator(id),
  asof                   TEXT,
  note                   TEXT
);

CREATE TABLE IF NOT EXISTS region_module (
  region_code TEXT NOT NULL,
  slot        TEXT NOT NULL,
  module_key  TEXT NOT NULL,
  payload_ref TEXT,
  enabled     INTEGER NOT NULL DEFAULT 1 CHECK(enabled IN (0,1)),
  sort        INTEGER NOT NULL DEFAULT 0,
  PRIMARY KEY(region_code, slot)
);

CREATE TABLE IF NOT EXISTS asset_alias (
  raw_text           TEXT PRIMARY KEY,
  candidate_asset_id INTEGER REFERENCES asset(id),
  confirmed          INTEGER NOT NULL DEFAULT 0 CHECK(confirmed IN (0,1)),
  reviewed_note      TEXT
);

CREATE INDEX IF NOT EXISTS idx_dp_asset_id    ON datapoint(asset_id);
CREATE INDEX IF NOT EXISTS idx_dp_event_id    ON datapoint(event_id);
CREATE INDEX IF NOT EXISTS idx_dp_locator_id  ON datapoint(locator_id);
CREATE INDEX IF NOT EXISTS idx_dp_series_key  ON datapoint(series_key);
CREATE INDEX IF NOT EXISTS idx_se_region      ON supply_event(region_code);

-- ------------------------------------------------------------
-- 视图 1：口径冲突雷达 —— 同指标同时点，不同机构的数值并排
--        冲突自动暴露，而不是等人工发现
-- ------------------------------------------------------------
CREATE VIEW IF NOT EXISTS v_caliber_conflict AS
SELECT d.metric_id,
       m.name  AS metric,
       d.period,
       s.org,
       d.value,
       d.unit,
       d.caliber,
       s.url
FROM datapoint d
JOIN metric m ON m.id = d.metric_id
JOIN source s ON s.id = d.source_id
ORDER BY d.metric_id, d.period, s.org;

-- ------------------------------------------------------------
-- 视图 2：我的估算 vs 原文对差
-- ------------------------------------------------------------
CREATE VIEW IF NOT EXISTS v_estimate_gap AS
SELECT e.metric_id,
       m.name AS metric,
       e.period,
       e.value  AS my_value,
       e.low, e.high,
       d.value  AS report_value,
       s.org    AS report_org,
       (e.value - d.value) AS gap,
       e.hint_level
FROM estimate e
JOIN metric m   ON m.id = e.metric_id
LEFT JOIN datapoint d ON d.metric_id = e.metric_id
                     AND d.period    = e.period
                     AND d.origin    = 'report'
LEFT JOIN source s    ON s.id = d.source_id;

-- ------------------------------------------------------------
-- 视图 3：待追溯清单 —— 二手来源且未追溯到原始数据源的数据点
--        这是本库的「作业清单」，网页上的「待追溯」区直接读它
-- ------------------------------------------------------------
CREATE VIEW IF NOT EXISTS v_untraced AS
SELECT d.id AS dp_id,
       m.name AS metric,
       d.period, d.value, d.unit,
       s.org, s.title, s.url,
       s.upstream AS claimed_upstream,
       d.unverified
FROM datapoint d
JOIN metric m ON m.id = d.metric_id
JOIN source s ON s.id = d.source_id
WHERE s.tier = 'secondary' AND s.upstream_url IS NULL
ORDER BY m.name, d.period;

-- ------------------------------------------------------------
-- 索引
-- ------------------------------------------------------------
CREATE INDEX IF NOT EXISTS idx_node_parent  ON node(parent_id);
CREATE INDEX IF NOT EXISTS idx_metric_node  ON metric(node_id);
CREATE INDEX IF NOT EXISTS idx_dp_metric    ON datapoint(metric_id, period);
CREATE INDEX IF NOT EXISTS idx_dp_source    ON datapoint(source_id);
CREATE INDEX IF NOT EXISTS idx_est_metric   ON estimate(metric_id, period);
