# -*- coding: utf-8 -*-
"""海外 SQL 规则视图生成器（build_db.py 调用，同时落盘 os_rules.sql 备查）。

核心思想：
1. 能由 SQL 实时派生的加总、同比、占比、分组小计、色段残差，一律做成 VIEW，不在 datapoint 里重复手抄；
2. 同一底层事实只存一行（fact_key 跨指标唯一索引保证），页面需要的组合行由视图 JOIN/UNION 生成；
3. v_os_quality_gate 与 v_os_iai_vs_datapoint_check 承担数据库内防呆门禁（正常均为 0 行）。
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_SQL = os.path.join(ROOT, 'os_rules.sql')

GEO7 = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']
PIVOT_COLS = GEO7 + ['unrep', 'cn_iai']
PERIOD_COLS = GEO7 + ['unrep', 'cn_iai', 'overseas']  # 不含 world（world 单独列出）


def build_rules_sql():
    # 1) IAI 月度宽表（fact_key 唯一保证每格至多一行）
    inner_cols = [f"       ROUND(SUM(CASE WHEN d.region_code='{c}' THEN d.value END), 4) AS {c}" for c in PIVOT_COLS]
    inner_cols.append(f"       ROUND(SUM(CASE WHEN d.region_code IN ({','.join(repr(c) for c in GEO7)}) THEN d.value END), 4) AS overseas_ex_unrep")
    inner_cols.append(f"       ROUND(SUM(CASE WHEN d.region_code IN ({','.join(repr(c) for c in GEO7 + ['unrep'])}) THEN d.value END), 4) AS overseas_total")
    inner_cols.append(f"       ROUND(SUM(CASE WHEN d.region_code IN ({','.join(repr(c) for c in GEO7 + ['unrep', 'cn_iai'])}) THEN d.value END), 4) AS world_total")
    v_iai_monthly = (
        "CREATE VIEW v_os_iai_monthly AS\n"
        "SELECT d.period AS period, CAST(substr(d.period,1,4) AS INTEGER) AS y, CAST(substr(d.period,6,2) AS INTEGER) AS mm,\n"
        + ',\n'.join(inner_cols) + "\nFROM datapoint d\n"
        "WHERE d.usable=1 AND d.measure_kind='output' AND d.time_kind='month'\n"
        f"  AND d.region_code IN ({','.join(repr(c) for c in PIVOT_COLS)})\n"
        "GROUP BY d.period\nORDER BY d.period;\n"
    )

    # 1b) IAI 月度同比视图（对 12 个月前同列比较，ROUND 1 位小数）
    yoy_series = PIVOT_COLS + ['overseas_ex_unrep', 'overseas_total', 'world_total']
    yoy_sel = []
    for c in yoy_series:
        yoy_sel.append(f"       m.{c} AS {c}")
        yoy_sel.append(f"       ROUND((m.{c}/p.{c} - 1)*100, 1) AS yoy_{c}")
    v_iai_monthly_yoy = (
        "CREATE VIEW v_os_iai_monthly_yoy AS\n"
        "SELECT m.period, m.y, m.mm,\n" + ',\n'.join(yoy_sel) +
        "\nFROM v_os_iai_monthly m\n"
        "LEFT JOIN v_os_iai_monthly p ON p.y = m.y - 1 AND p.mm = m.mm\n"
        "WHERE p.period IS NOT NULL\nORDER BY m.period;\n"
    )

    # 2) IAI 区间产量与同比（每年 upto 取该年实际最大月份；同比配对上年同 upto 区间；prev_/delta_ 供跨页加总与分解直读）
    series_cols = PIVOT_COLS + ['overseas_ex_unrep', 'overseas_total', 'world_total']
    cur_sum_cols = ',\n'.join(f"       ROUND(SUM(b.{c}), 4) AS {c}" for c in series_cols)
    sel_cur_cols = ',\n       '.join(f"c.{c} AS {c}" for c in series_cols)
    prev_cols = ',\n       '.join(f"p.{c} AS prev_{c}" for c in series_cols)
    delta_cols = ',\n       '.join(f"ROUND(c.{c} - p.{c}, 4) AS delta_{c}" for c in series_cols)
    yoy_1dp_cols = ',\n       '.join(f"ROUND((c.{c}/p.{c} - 1)*100, 1) AS yoy_{c}" for c in series_cols)
    yoy_2dp_cols = ',\n       '.join(f"ROUND((c.{c}/p.{c} - 1)*100, 2) AS yoy_{c}_2dp" for c in series_cols)

    v_iai_period = f"""
CREATE VIEW v_os_iai_period AS
WITH yrs AS (
    SELECT y, MAX(mm) AS upto FROM v_os_iai_monthly GROUP BY y
),
grids AS (
    SELECT y.y AS y, u.upto AS upto FROM yrs y CROSS JOIN (SELECT DISTINCT upto FROM yrs) u
),
agg AS (
    SELECT g.y AS y, g.upto AS upto,
{cur_sum_cols}
    FROM grids g
    JOIN v_os_iai_monthly b ON b.y = g.y AND b.mm <= g.upto
    GROUP BY g.y, g.upto
)
SELECT c.y AS year_int, CAST(c.y AS TEXT) AS year_str, c.upto AS upto,
       CASE WHEN c.upto < 12 THEN 1 ELSE 0 END AS is_partial,
       CASE WHEN c.upto < 12 THEN 'ytd' ELSE 'calendar_year' END AS time_kind,
       CASE WHEN c.upto < 12 THEN CAST(c.y AS TEXT)||'-01/'||CAST(c.y AS TEXT)||'-'||printf('%02d', c.upto) ELSE CAST(c.y AS TEXT) END AS period_key,
       CAST(c.y AS TEXT)||'-01' AS period_start,
       CAST(c.y AS TEXT)||'-'||printf('%02d', c.upto) AS period_end,
       CASE WHEN c.upto < 12 THEN CAST(c.y AS TEXT)||' 年 1—'||CAST(c.upto AS TEXT)||' 月' ELSE CAST(c.y AS TEXT) END AS display_period,
       {sel_cur_cols},
       {prev_cols},
       {delta_cols},
       {yoy_1dp_cols},
       {yoy_2dp_cols}
FROM yrs y
JOIN agg c ON c.y = y.y AND c.upto = y.upto
LEFT JOIN agg p ON p.y = c.y - 1 AND p.upto = c.upto
ORDER BY c.y;
"""

    # 3) 库内 IAI 区间产量落库值 vs SQL 月度加总视图 一致性校验（应返回 0 行）
    #    只校验 fact_key LIKE 'iai_p:%' 的 IAI 区间产量行（非 IAI 国家/公司产量不混入）
    whens = '\n'.join(f"                WHEN d_inner.region_code='{c}' THEN p.{c}" for c in PIVOT_COLS) + \
        "\n                WHEN d_inner.region_code='overseas' THEN p.overseas_total"
    v_period_check = f"""
CREATE VIEW v_os_iai_vs_datapoint_check AS
SELECT d.id AS dp_id, d.metric_id, d.region_code, d.period AS stored_period,
       d.value AS stored_value, t.calc_value AS view_value, ROUND(d.value - t.calc_value, 4) AS diff
FROM datapoint d
JOIN (
    SELECT d_inner.id AS id, p.period_key AS pkey,
           CASE
{whens}
           END AS calc_value
    FROM datapoint d_inner
    JOIN v_os_iai_period p ON p.period_key = d_inner.period
    WHERE d_inner.fact_key LIKE 'iai\\_p:%' ESCAPE '\\'
      AND d_inner.usable=1 AND d_inner.measure_kind='output'
      AND d_inner.unit='万吨'
) t ON t.id = d.id
WHERE t.calc_value IS NULL OR ABS(d.value - t.calc_value) > 0.051;
"""

    # 3b) IAI 区间同比落库值 vs SQL 视图同比（应返回 0 行；容差 0.051 对应页面 1 位小数展示）
    v_yoy_check = f"""
CREATE VIEW v_os_iai_yoy_vs_datapoint_check AS
SELECT d.id AS dp_id, d.metric_id, d.region_code, d.period AS stored_period,
       d.value AS stored_value, t.calc_yoy AS view_yoy, ROUND(d.value - t.calc_yoy, 4) AS diff
FROM datapoint d
JOIN (
    SELECT d_inner.id AS id,
           CASE
{chr(10).join(f"                WHEN d_inner.region_code='{c}' THEN p.yoy_{c}_2dp" for c in PIVOT_COLS)}
                WHEN d_inner.region_code='overseas' THEN p.yoy_overseas_total_2dp
           END AS calc_yoy
    FROM datapoint d_inner
    JOIN v_os_iai_period p ON p.period_key = d_inner.period
    WHERE d_inner.fact_key LIKE 'iai\\_yoy:%' ESCAPE '\\'
      AND d_inner.usable=1 AND d_inner.measure_kind='output_yoy' AND d_inner.unit='%'
) t ON t.id = d.id
WHERE t.calc_yoy IS NOT NULL AND ABS(d.value - t.calc_yoy) > 0.06;
-- 注：2019 年同比基期为 2018 年，而 monthlyLong 自 2019-01 起，故 2019 的 9 个同比取自 IAI 源导出值（落库保留）；
-- 2020—2026 共 63 个区间同比（基期月度在库）由本门禁强制与 SQL 实时重算值比对（容差 0.06 对应 1 位小数舍入差）。
"""

    # 4) 影响表分组小计（与 region.js renderCapPolicy 完全一致：只加非空数值，无数字组显示 —）
    v_cap_impact = """
CREATE VIEW v_os_cap_impact_summary AS
SELECT region_code, additivity_group AS grp,
       MIN(id) AS first_id,
       COUNT(*) AS row_count,
       SUM(CASE WHEN value IS NOT NULL THEN 1 ELSE 0 END) AS numeric_count,
       ROUND(SUM(value), 4) AS sum_value,
       CASE WHEN SUM(value) IS NOT NULL THEN printf('%.10g', ROUND(SUM(value), 4)) ELSE '—' END AS display_subtotal,
       '本组数值行加总（共 ' || CAST(SUM(CASE WHEN value IS NOT NULL THEN 1 ELSE 0 END) AS TEXT) || ' 行带数字）' AS display_caption,
       ROUND(SUM(CASE WHEN value<0 THEN value END), 4) AS neg_sum,
       ROUND(SUM(CASE WHEN value>0 THEN value END), 4) AS pos_sum
FROM datapoint
WHERE metric_id='os.supply.region.capImpact' AND usable=1 AND additivity_group IS NOT NULL
GROUP BY region_code, additivity_group
ORDER BY region_code, first_id;
"""

    # 5) 国家产能柱色段加总与灰残差视图（规则与 region.js drawCapChart 一致）
    v_cap_stack = """
CREATE VIEW v_os_cap_stack AS
SELECT d.id AS dp_id, d.region_code, d.country_code, d.display_period AS asof_display, d.value AS built_value, d.value_text AS built_text,
       ROUND(SUM(CAST(j.value AS REAL)), 4) AS seg_sum,
       ROUND(d.value - SUM(CAST(j.value AS REAL)), 4) AS unsplit_residual,
       CASE WHEN d.value - SUM(CAST(j.value AS REAL)) > 0.05 THEN ROUND(d.value - SUM(CAST(j.value AS REAL)), 2) ELSE 0 END AS grey_segment_value,
       CASE WHEN SUM(CAST(j.value AS REAL)) > d.value + 0.051 THEN 1 ELSE 0 END AS overlap_error
FROM datapoint d
JOIN json_each(d.color_seg_json) j
WHERE d.metric_id='os.supply.region.builtCap' AND d.record_type='curCap'
  AND d.color_seg_json IS NOT NULL AND d.color_seg_json <> '{}'
GROUP BY d.id
UNION ALL
SELECT d.id, d.region_code, d.country_code, d.display_period, d.value, d.value_text,
       0.0, d.value, CASE WHEN d.value > 0.05 THEN ROUND(d.value, 2) ELSE 0 END, 0
FROM datapoint d
WHERE d.metric_id='os.supply.region.builtCap' AND d.record_type='curCap'
  AND (d.color_seg_json IS NULL OR d.color_seg_json = '{}');
"""

    # 6) USGS 国家对照视图（Phase 2 去写死年份：按最近共同 USGS 年份配对；列名与列序保持原契约不变）
    v_usgs_compare = """
CREATE VIEW v_os_usgs_compare AS
WITH cap_src AS (
  SELECT id, region_code, country_code, extra_json, value, source_id, substr(period, 1, 4) AS cap_yk,
         ROW_NUMBER() OVER (PARTITION BY country_code ORDER BY substr(period, 1, 4) DESC, id DESC) AS latest_cap_rn
  FROM datapoint
  WHERE metric_id='os.supply.region.builtCap' AND record_type='usgsCompare' AND usable=1
),
country_common_y AS (
  SELECT c.country_code, MAX(substr(o.period, 1, 4)) AS yk
  FROM cap_src c
  JOIN datapoint o
    ON o.metric_id='os.supply.region.output' AND o.country_code=c.country_code
   AND o.scope_basis IN ('usgs_est','usgs_myb_est','usgs_myb_reported')
   AND o.measure_kind='output' AND o.usable=1
   AND substr(o.period, 1, 4) = c.cap_yk
  GROUP BY c.country_code
),
best_out AS (
  SELECT o.id, o.country_code, substr(o.period, 1, 4) AS yk, o.value, o.extra_json,
         ROW_NUMBER() OVER (
           PARTITION BY o.country_code, substr(o.period, 1, 4)
           ORDER BY CASE o.scope_basis WHEN 'usgs_myb_reported' THEN 1 WHEN 'usgs_myb_est' THEN 2 ELSE 3 END, o.id DESC
         ) AS rn
  FROM datapoint o
  WHERE o.metric_id='os.supply.region.output' AND o.scope_basis IN ('usgs_est','usgs_myb_est','usgs_myb_reported')
    AND o.measure_kind='output' AND o.usable=1
)
SELECT c.region_code, c.country_code, c.id AS cap_dp_id,
       json_extract(c.extra_json, '$.country') AS country,
       bo.value AS out_value, c.value AS cap_value,
       json_extract(c.extra_json, '$.note') AS note,
       c.source_id AS cap_source_id,
       COALESCE(CAST(json_extract(bo.extra_json, '$.u_orig_idx') AS INTEGER), 999) AS u_orig_idx
FROM cap_src c
LEFT JOIN country_common_y py ON py.country_code = c.country_code
LEFT JOIN best_out bo ON bo.country_code = c.country_code AND bo.yk = py.yk AND bo.rn = 1
WHERE (py.yk IS NOT NULL AND c.cap_yk = py.yk) OR (py.yk IS NULL AND c.latest_cap_rn = 1)
ORDER BY c.id;
"""

    # 7) 质量门禁视图（应返回 0 行）
    v_quality_gate = """
CREATE VIEW v_os_quality_gate AS
SELECT id AS dp_id, 'non_primary_in_main_output' AS rule_code, metric_id, product_form AS detail
FROM datapoint WHERE metric_id='os.supply.region.output' AND product_form IS NOT NULL AND product_form <> 'primary_aluminium'
UNION ALL
SELECT id, 'equity_in_main_output', metric_id, scope_basis
FROM datapoint WHERE metric_id='os.supply.region.output' AND scope_basis = 'equity'
UNION ALL
SELECT id, 'iai_row_in_subpage_main_output', metric_id, fact_key
FROM datapoint WHERE metric_id='os.supply.region.output' AND (fact_key LIKE 'iai\\_%' ESCAPE '\\' OR scope_basis LIKE 'ia\\_%' ESCAPE '\\')
UNION ALL
SELECT id, 'ytd_missing_partial_flag', metric_id, CAST(is_partial AS TEXT)
FROM datapoint WHERE time_kind='ytd' AND is_partial <> 1
UNION ALL
SELECT id, 'partial_year_disguised_as_annual', metric_id, period_type
FROM datapoint WHERE time_kind='ytd' AND period_type LIKE '年度%'
UNION ALL
SELECT id, 'impact_group_missing_or_in_period_type', metric_id, COALESCE(additivity_group, '(null)')
FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND (additivity_group IS NULL OR additivity_group = '' OR period_type = additivity_group)
UNION ALL
SELECT id, 'cap_overlap_segments_exceed_bar', metric_id, color_seg_json
FROM datapoint WHERE id IN (SELECT dp_id FROM v_os_cap_stack WHERE overlap_error=1)
UNION ALL
SELECT id, 'iai_row_origin_not_tool', metric_id, origin
FROM datapoint WHERE fact_key LIKE 'iai\\_%' ESCAPE '\\' AND origin <> 'tool'
UNION ALL
SELECT id, 'metric_unit_mismatch_wan_dun', metric_id, unit
FROM datapoint WHERE (fact_key LIKE 'iai\\_m:%' OR fact_key LIKE 'iai\\_p:%') AND unit <> '万吨';
"""

    # 8) 区域维度分布概览视图
    v_region_summary = """
CREATE VIEW v_os_region_metric_summary AS
SELECT COALESCE(region_code, 'untagged') AS region_code, metric_id, measure_kind, scope_basis, time_kind, unit,
       COUNT(*) AS n_rows, COUNT(value) AS numeric_rows, ROUND(SUM(value), 4) AS sum_value
FROM datapoint
WHERE region_code IS NOT NULL
GROUP BY region_code, metric_id, measure_kind, scope_basis, time_kind, unit
ORDER BY region_code, metric_id, scope_basis;
"""

    # 1c) IAI 逐月累计与上年同月累计视图（相关子查询精确求截至当月累计，供总览月度表 cum/cumYoy 直读）
    pairs = []
    for c in PIVOT_COLS + ['overseas_ex_unrep', 'overseas_total']:
        pairs.append(f"       (SELECT ROUND(SUM(m2.{c}), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_{c}")
        pairs.append(f"       (SELECT ROUND(SUM(p2.{c}), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_{c}")
    v_iai_monthly_cum = (
        "CREATE VIEW v_os_iai_monthly_cum AS\n"
        "SELECT m.period, m.y, m.mm, m.overseas_total AS v_month,\n" + ',\n'.join(pairs) +
        "\nFROM v_os_iai_monthly m\nORDER BY m.period;\n"
    )

    # ---- Phase 2 新增规则视图（不改旧视图列名；旧 v_os_* 继续服务当前页面直到 Phase 3 切换） ----

    # P2-1 预设窗口增减与同比（长表；is_complete 同时检查月数完整、非空单元格数与基期非零）
    win_cols = PIVOT_COLS + ['overseas_ex_unrep', 'overseas_total']
    w_blocks = []
    for col in win_cols:
        w_blocks.append(
            f"SELECT w.window_key, '{col}' AS region_code, "
            f"MIN(CASE WHEN m.midx BETWEEN w.cur_min AND w.cur_max THEN m.period END) AS cur_start, "
            f"MAX(CASE WHEN m.midx BETWEEN w.cur_min AND w.cur_max THEN m.period END) AS cur_end, "
            f"MIN(CASE WHEN m.midx BETWEEN w.prev_min AND w.prev_max THEN m.period END) AS prev_start, "
            f"MAX(CASE WHEN m.midx BETWEEN w.prev_min AND w.prev_max THEN m.period END) AS prev_end, "
            f"(w.cur_max - w.cur_min + 1) AS expected_months, "
            f"COUNT(CASE WHEN m.midx BETWEEN w.cur_min AND w.cur_max AND m.{col} IS NOT NULL THEN 1 END) AS cur_months, "
            f"COUNT(CASE WHEN m.midx BETWEEN w.prev_min AND w.prev_max AND m.{col} IS NOT NULL THEN 1 END) AS prev_months, "
            f"ROUND(SUM(CASE WHEN m.midx BETWEEN w.cur_min AND w.cur_max THEN m.{col} END), 4) AS cur_value, "
            f"ROUND(SUM(CASE WHEN m.midx BETWEEN w.prev_min AND w.prev_max THEN m.{col} END), 4) AS prev_value "
            f"FROM base_m m CROSS JOIN wdef w GROUP BY w.window_key"
        )
    v_iai_window_totals = """
CREATE VIEW v_os_iai_window_totals AS
WITH base_m AS (
  SELECT m.*, (m.y*12 + m.mm - 1) AS midx FROM v_os_iai_monthly m
),
lim AS (
  SELECT MAX(y) AS max_y, MAX(midx) AS max_midx FROM base_m
),
full_y AS (
  SELECT MAX(y) AS yf FROM (SELECT y FROM base_m GROUP BY y HAVING MAX(mm)=12 AND COUNT(*)=12)
),
wdef AS (
  SELECT 'cur_ytd' AS window_key, max_y*12 AS cur_min, max_midx AS cur_max,
         (max_y-1)*12 AS prev_min, (max_midx-12) AS prev_max FROM lim
  UNION ALL
  SELECT 'last_full_year', yf*12, yf*12+11, (yf-1)*12, (yf-1)*12+11 FROM full_y WHERE yf IS NOT NULL
  UNION ALL
  SELECT 'last_12m', max_midx-11, max_midx, max_midx-23, max_midx-12 FROM lim
)
SELECT window_key, region_code, cur_start, cur_end, prev_start, prev_end, expected_months,
       cur_months, prev_months, cur_value, prev_value,
       ROUND(cur_value - prev_value, 4) AS delta_value,
       CASE WHEN cur_months=expected_months AND prev_months=expected_months AND cur_value IS NOT NULL AND prev_value NOT IN (0)
            THEN ROUND((cur_value/prev_value - 1)*100, 2) ELSE NULL END AS yoy_pct,
       CASE WHEN cur_months=expected_months AND prev_months=expected_months THEN 1 ELSE 0 END AS is_complete
FROM (
""" + '\nUNION ALL\n'.join(w_blocks) + """
) t
ORDER BY window_key, region_code;
"""

    # P2-2 国家产能白名单基准视图（仅 builtCap + curCap 国家一手基准，排除 usgsCompare / operatingCap / planCap）
    v_country_cap = """
CREATE VIEW v_os_country_cap AS
SELECT d.region_code, d.country_code, c.name_zh AS country_name_zh,
       d.value, d.unit, d.period, d.display_period, d.id AS dp_id
FROM datapoint d
LEFT JOIN country c ON c.code = d.country_code
WHERE d.metric_id='os.supply.region.builtCap' AND d.record_type='curCap' AND d.usable=1
ORDER BY d.region_code, d.country_code;
"""
    v_region_cap_summary = """
CREATE VIEW v_os_region_cap_summary AS
SELECT region_code, COUNT(*) AS covered_country_count, ROUND(SUM(value), 4) AS sum_built_cap,
       MIN(period) AS min_asof_period, MAX(period) AS max_asof_period
FROM v_os_country_cap
GROUP BY region_code
ORDER BY region_code;
"""

    # P2-3 USGS 年度版本择优（out 优先 usgs_myb_reported > usgs_myb_est > usgs_est；cap 用 USGS 年末产能 usgsCompare）
    v_usgs_year_best = """
CREATE VIEW v_os_usgs_year_best AS
WITH u AS (
  SELECT 'out' AS series_kind, d.country_code,
         CASE WHEN d.period LIKE 'FY%' THEN 'FY'||substr(d.period, 3, 4) ELSE substr(d.period, 1, 4) END AS year_key,
         d.value, d.unit, d.period, d.scope_basis, d.id AS dp_id, d.source_id
  FROM datapoint d
  WHERE d.metric_id='os.supply.region.output' AND d.scope_basis IN ('usgs_myb_reported','usgs_myb_est','usgs_est') AND d.usable=1
  UNION ALL
  SELECT 'cap' AS series_kind, d.country_code, substr(d.period, 1, 4) AS year_key,
         d.value, d.unit, d.period, d.scope_basis, d.id AS dp_id, d.source_id
  FROM datapoint d
  WHERE d.metric_id='os.supply.region.builtCap' AND d.record_type='usgsCompare' AND d.usable=1
),
ranked AS (
  SELECT u.*,
         CASE u.scope_basis WHEN 'usgs_myb_reported' THEN 1 WHEN 'usgs_myb_est' THEN 2 WHEN 'usgs_est' THEN 3 ELSE 9 END AS prio,
         ROW_NUMBER() OVER (
           PARTITION BY u.series_kind, u.country_code, u.year_key
           ORDER BY CASE u.scope_basis WHEN 'usgs_myb_reported' THEN 1 WHEN 'usgs_myb_est' THEN 2 WHEN 'usgs_est' THEN 3 ELSE 9 END,
                    u.dp_id DESC
         ) AS rn
  FROM u
)
SELECT series_kind, country_code, year_key, value, unit, period, scope_basis,
       CASE WHEN scope_basis IN ('usgs_est','usgs_myb_est') THEN 1 ELSE 0 END AS is_estimate,
       dp_id, source_id
FROM ranked
WHERE rn=1
ORDER BY country_code, series_kind, year_key;
"""
    v_usgs_compare_year = """
CREATE VIEW v_os_usgs_compare_year AS
WITH common_y AS (
  SELECT country_code, MAX(year_key) AS yk FROM (
    SELECT country_code, year_key FROM v_os_usgs_year_best WHERE series_kind='out'
    INTERSECT
    SELECT country_code, year_key FROM v_os_usgs_year_best WHERE series_kind='cap'
  ) GROUP BY country_code
),
cap_all AS (
  SELECT country_code, year_key, value, unit, period, scope_basis, dp_id, source_id,
         ROW_NUMBER() OVER (PARTITION BY country_code ORDER BY year_key DESC, dp_id DESC) AS latest_cap_rn
  FROM v_os_usgs_year_best WHERE series_kind='cap'
)
SELECT cy.yk AS comparison_year, b.country_code,
       o.value AS out_value, b.value AS cap_value,
       o.is_estimate AS out_is_estimate, o.scope_basis AS out_scope_basis,
       o.period AS out_period, b.period AS cap_period, o.dp_id AS out_dp_id, b.dp_id AS cap_dp_id
FROM cap_all b
LEFT JOIN common_y cy ON cy.country_code = b.country_code
LEFT JOIN v_os_usgs_year_best o
  ON o.country_code = b.country_code AND o.year_key = cy.yk AND o.series_kind='out'
WHERE (cy.yk IS NOT NULL AND b.year_key = cy.yk) OR (cy.yk IS NULL AND b.latest_cap_rn = 1)
ORDER BY b.country_code;
"""

    # P2-4 影响账：严格按 tonnage_kind 单类分组（不跨类求净合计）与事件台账（子查询强制只取 capImpact，防 planCap 双算）
    v_event_impact_by_kind = """
CREATE VIEW v_os_event_impact_by_kind AS
SELECT region_code, tonnage_kind,
       COUNT(value) AS row_count,
       ROUND(SUM(value), 4) AS sum_value,
       ROUND(SUM(CASE WHEN value<0 THEN value END), 4) AS neg_sum,
       ROUND(SUM(CASE WHEN value>0 THEN value END), 4) AS pos_sum
FROM datapoint
WHERE metric_id='os.supply.region.capImpact' AND usable=1 AND tonnage_kind IS NOT NULL
GROUP BY region_code, tonnage_kind
ORDER BY region_code, tonnage_kind;
"""
    v_event_ledger = """
CREATE VIEW v_os_event_ledger AS
WITH ev_t AS (
  SELECT d.event_id, d.tonnage_kind, COUNT(*) AS dp_count, ROUND(SUM(d.value), 4) AS value_sum
  FROM datapoint d
  WHERE d.metric_id='os.supply.region.capImpact' AND d.usable=1 AND d.event_id IS NOT NULL
  GROUP BY d.event_id, d.tonnage_kind
)
SELECT se.id AS event_id, se.event_key, se.category, se.direction, se.start_date, se.end_date, se.date_precision,
       se.status, se.region_code, se.origin_country_code, se.affected_country_code, se.jurisdiction_scope, se.title,
       t.tonnage_kind, COALESCE(t.dp_count, 0) AS cap_dp_count, t.value_sum
FROM supply_event se
LEFT JOIN ev_t t ON t.event_id = se.id
ORDER BY se.start_date, se.id;
"""

    # P2-5 到期复核（政策/项目时间窗按规范化 end_date 比较，无吨数政策不因 NULL 漏报）+ 观点生命周期
    v_review_due = """
CREATE VIEW v_os_review_due AS
SELECT CASE WHEN se.end_date < date('now') THEN 'overdue_event_window'
            WHEN se.category='policy_regulation' THEN 'policy_due_or_check' ELSE 'project_target_window' END AS due_type,
       'supply_event' AS source_table, se.id AS ref_id, se.event_key AS item_key, se.title,
       se.end_date AS due_date, se.date_precision, se.region_code AS region_code,
       CAST(julianday(se.end_date) - julianday(date('now')) AS INTEGER) AS days_delta, se.status
FROM supply_event se
WHERE se.category IN ('policy_regulation','physical_supply') AND se.status IN ('active','review')
  AND se.end_date <= date('now', '+180 day')
UNION ALL
SELECT 'viewpoint_review' AS due_type, 'viewpoint' AS source_table, v.id AS ref_id, CAST(v.id AS TEXT) AS item_key, v.claim AS title,
       v.window_end AS due_date, 'month' AS date_precision, NULL AS region_code, NULL AS days_delta, v.status
FROM viewpoint v
WHERE v.status='review' OR (v.window_end IS NOT NULL AND substr(v.window_end, 1, 7) < strftime('%Y-%m', date('now')))
ORDER BY due_date, ref_id;
"""

    # P2-6 加总白名单审计视图（逐行标定 280 行的去向与是否进入国家产能锚加总）
    v_fact_candidate = """
CREATE VIEW v_os_fact_candidate AS
SELECT d.id AS dp_id, d.fact_key, d.region_code, d.country_code, d.metric_id, d.measure_kind, d.entity_level,
       d.scope_basis, d.record_type, d.value, d.unit, d.tonnage_kind, d.asset_id, d.event_id, d.series_key,
       CASE
         WHEN d.metric_id='os.supply.region.builtCap' AND d.record_type='curCap' THEN 'country_cap_curCap_anchor'
         WHEN d.metric_id='os.supply.region.builtCap' AND d.record_type='usgsCompare' THEN 'usgs_cap_reference'
         WHEN d.metric_id='os.supply.region.operatingCap' THEN 'operating_cap_reference'
         WHEN d.metric_id='os.supply.region.output' AND d.scope_basis LIKE 'usgs_%' THEN 'output_usgs_annual'
         WHEN d.metric_id='os.supply.region.output' THEN 'output_side_evidence'
         WHEN d.metric_id IN ('os.supply.region.outputEquity','os.supply.region.outputOtherForm') THEN 'equity_or_other_form_excluded'
         WHEN d.metric_id='os.supply.region.powerPrice' THEN 'price_eurostat'
         WHEN d.metric_id='os.supply.region.guidanceOutput' OR d.measure_kind='guidance' THEN 'guidance_output'
         WHEN d.metric_id='os.supply.region.capImpact' THEN 'impact_ledger_capImpact'
         WHEN d.metric_id='os.supply.region.planCap' THEN 'plan_detail_no_tonnage_kind'
         WHEN d.measure_kind='ratio' THEN 'ratio_not_summed'
         ELSE 'qualitative_or_note'
       END AS white_list_bucket,
       CASE WHEN d.metric_id='os.supply.region.builtCap' AND d.record_type='curCap' AND d.usable=1 THEN 1 ELSE 0 END AS in_country_cap_sum
FROM datapoint d
WHERE d.metric_id LIKE 'os.supply.region.%'
ORDER BY white_list_bucket, d.id;
"""

    parts = [
        '-- 自动生成：scripts/os_rule_views.py，勿手改。由 build_db.py 自动执行。\n',
        '-- 海外底层规则视图 v3（Phase 2：保留旧视图兼容 + USGS 去写死年份 + 国家/事件/窗口/到期白名单视图）\n\n',
        v_iai_monthly, '\n', v_iai_monthly_yoy, '\n', v_iai_monthly_cum, '\n', v_iai_period, '\n',
        v_period_check, '\n', v_yoy_check, '\n', v_cap_impact, '\n',
        v_cap_stack, '\n', v_usgs_compare, '\n', v_quality_gate, '\n', v_region_summary, '\n',
        v_iai_window_totals, '\n', v_country_cap, '\n', v_region_cap_summary, '\n',
        v_usgs_year_best, '\n', v_usgs_compare_year, '\n',
        v_event_impact_by_kind, '\n', v_event_ledger, '\n', v_review_due, '\n', v_fact_candidate, '\n',
    ]
    return ''.join(parts)


def apply_to(conn, write_file=True):
    sql = build_rules_sql()
    if write_file:
        with open(OUT_SQL, 'w', encoding='utf-8') as f:
            f.write(sql)
    conn.executescript(sql)


if __name__ == '__main__':
    with open(OUT_SQL, 'w', encoding='utf-8') as f:
        f.write(build_rules_sql())
    print('wrote', OUT_SQL)
