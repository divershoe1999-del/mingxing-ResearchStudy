-- 自动生成：scripts/os_rule_views.py，勿手改。由 build_db.py 自动执行。
-- 海外底层规则视图 v2（2026-12-29 第三步切页面前置：补上年同长度区间 prev_/delta_ 与逐月累计视图）

CREATE VIEW v_os_iai_monthly AS
SELECT d.period AS period, CAST(substr(d.period,1,4) AS INTEGER) AS y, CAST(substr(d.period,6,2) AS INTEGER) AS mm,
       ROUND(SUM(CASE WHEN d.region_code='europe' THEN d.value END), 4) AS europe,
       ROUND(SUM(CASE WHEN d.region_code='gcc' THEN d.value END), 4) AS gcc,
       ROUND(SUM(CASE WHEN d.region_code='asiaExCn' THEN d.value END), 4) AS asiaExCn,
       ROUND(SUM(CASE WHEN d.region_code='northAmerica' THEN d.value END), 4) AS northAmerica,
       ROUND(SUM(CASE WHEN d.region_code='southAmerica' THEN d.value END), 4) AS southAmerica,
       ROUND(SUM(CASE WHEN d.region_code='africa' THEN d.value END), 4) AS africa,
       ROUND(SUM(CASE WHEN d.region_code='oceania' THEN d.value END), 4) AS oceania,
       ROUND(SUM(CASE WHEN d.region_code='unrep' THEN d.value END), 4) AS unrep,
       ROUND(SUM(CASE WHEN d.region_code='cn_iai' THEN d.value END), 4) AS cn_iai,
       ROUND(SUM(CASE WHEN d.region_code IN ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania') THEN d.value END), 4) AS overseas_ex_unrep,
       ROUND(SUM(CASE WHEN d.region_code IN ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania','unrep') THEN d.value END), 4) AS overseas_total,
       ROUND(SUM(CASE WHEN d.region_code IN ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania','unrep','cn_iai') THEN d.value END), 4) AS world_total
FROM datapoint d
WHERE d.usable=1 AND d.measure_kind='output' AND d.time_kind='month'
  AND d.region_code IN ('europe','gcc','asiaExCn','northAmerica','southAmerica','africa','oceania','unrep','cn_iai')
GROUP BY d.period
ORDER BY d.period;

CREATE VIEW v_os_iai_monthly_yoy AS
SELECT m.period, m.y, m.mm,
       m.europe AS europe,
       ROUND((m.europe/p.europe - 1)*100, 1) AS yoy_europe,
       m.gcc AS gcc,
       ROUND((m.gcc/p.gcc - 1)*100, 1) AS yoy_gcc,
       m.asiaExCn AS asiaExCn,
       ROUND((m.asiaExCn/p.asiaExCn - 1)*100, 1) AS yoy_asiaExCn,
       m.northAmerica AS northAmerica,
       ROUND((m.northAmerica/p.northAmerica - 1)*100, 1) AS yoy_northAmerica,
       m.southAmerica AS southAmerica,
       ROUND((m.southAmerica/p.southAmerica - 1)*100, 1) AS yoy_southAmerica,
       m.africa AS africa,
       ROUND((m.africa/p.africa - 1)*100, 1) AS yoy_africa,
       m.oceania AS oceania,
       ROUND((m.oceania/p.oceania - 1)*100, 1) AS yoy_oceania,
       m.unrep AS unrep,
       ROUND((m.unrep/p.unrep - 1)*100, 1) AS yoy_unrep,
       m.cn_iai AS cn_iai,
       ROUND((m.cn_iai/p.cn_iai - 1)*100, 1) AS yoy_cn_iai,
       m.overseas_ex_unrep AS overseas_ex_unrep,
       ROUND((m.overseas_ex_unrep/p.overseas_ex_unrep - 1)*100, 1) AS yoy_overseas_ex_unrep,
       m.overseas_total AS overseas_total,
       ROUND((m.overseas_total/p.overseas_total - 1)*100, 1) AS yoy_overseas_total,
       m.world_total AS world_total,
       ROUND((m.world_total/p.world_total - 1)*100, 1) AS yoy_world_total
FROM v_os_iai_monthly m
LEFT JOIN v_os_iai_monthly p ON p.y = m.y - 1 AND p.mm = m.mm
WHERE p.period IS NOT NULL
ORDER BY m.period;

CREATE VIEW v_os_iai_monthly_cum AS
SELECT m.period, m.y, m.mm, m.overseas_total AS v_month,
       (SELECT ROUND(SUM(m2.europe), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_europe,
       (SELECT ROUND(SUM(p2.europe), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_europe,
       (SELECT ROUND(SUM(m2.gcc), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_gcc,
       (SELECT ROUND(SUM(p2.gcc), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_gcc,
       (SELECT ROUND(SUM(m2.asiaExCn), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_asiaExCn,
       (SELECT ROUND(SUM(p2.asiaExCn), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_asiaExCn,
       (SELECT ROUND(SUM(m2.northAmerica), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_northAmerica,
       (SELECT ROUND(SUM(p2.northAmerica), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_northAmerica,
       (SELECT ROUND(SUM(m2.southAmerica), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_southAmerica,
       (SELECT ROUND(SUM(p2.southAmerica), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_southAmerica,
       (SELECT ROUND(SUM(m2.africa), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_africa,
       (SELECT ROUND(SUM(p2.africa), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_africa,
       (SELECT ROUND(SUM(m2.oceania), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_oceania,
       (SELECT ROUND(SUM(p2.oceania), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_oceania,
       (SELECT ROUND(SUM(m2.unrep), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_unrep,
       (SELECT ROUND(SUM(p2.unrep), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_unrep,
       (SELECT ROUND(SUM(m2.cn_iai), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_cn_iai,
       (SELECT ROUND(SUM(p2.cn_iai), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_cn_iai,
       (SELECT ROUND(SUM(m2.overseas_ex_unrep), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_overseas_ex_unrep,
       (SELECT ROUND(SUM(p2.overseas_ex_unrep), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_overseas_ex_unrep,
       (SELECT ROUND(SUM(m2.overseas_total), 6) FROM v_os_iai_monthly m2 WHERE m2.y=m.y AND m2.mm<=m.mm) AS cum_overseas_total,
       (SELECT ROUND(SUM(p2.overseas_total), 6) FROM v_os_iai_monthly p2 WHERE p2.y=m.y-1 AND p2.mm<=m.mm) AS prev_cum_overseas_total
FROM v_os_iai_monthly m
ORDER BY m.period;


CREATE VIEW v_os_iai_period AS
WITH yrs AS (
    SELECT y, MAX(mm) AS upto FROM v_os_iai_monthly GROUP BY y
),
grids AS (
    SELECT y.y AS y, u.upto AS upto FROM yrs y CROSS JOIN (SELECT DISTINCT upto FROM yrs) u
),
agg AS (
    SELECT g.y AS y, g.upto AS upto,
       ROUND(SUM(b.europe), 4) AS europe,
       ROUND(SUM(b.gcc), 4) AS gcc,
       ROUND(SUM(b.asiaExCn), 4) AS asiaExCn,
       ROUND(SUM(b.northAmerica), 4) AS northAmerica,
       ROUND(SUM(b.southAmerica), 4) AS southAmerica,
       ROUND(SUM(b.africa), 4) AS africa,
       ROUND(SUM(b.oceania), 4) AS oceania,
       ROUND(SUM(b.unrep), 4) AS unrep,
       ROUND(SUM(b.cn_iai), 4) AS cn_iai,
       ROUND(SUM(b.overseas_ex_unrep), 4) AS overseas_ex_unrep,
       ROUND(SUM(b.overseas_total), 4) AS overseas_total,
       ROUND(SUM(b.world_total), 4) AS world_total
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
       c.europe AS europe,
       c.gcc AS gcc,
       c.asiaExCn AS asiaExCn,
       c.northAmerica AS northAmerica,
       c.southAmerica AS southAmerica,
       c.africa AS africa,
       c.oceania AS oceania,
       c.unrep AS unrep,
       c.cn_iai AS cn_iai,
       c.overseas_ex_unrep AS overseas_ex_unrep,
       c.overseas_total AS overseas_total,
       c.world_total AS world_total,
       p.europe AS prev_europe,
       p.gcc AS prev_gcc,
       p.asiaExCn AS prev_asiaExCn,
       p.northAmerica AS prev_northAmerica,
       p.southAmerica AS prev_southAmerica,
       p.africa AS prev_africa,
       p.oceania AS prev_oceania,
       p.unrep AS prev_unrep,
       p.cn_iai AS prev_cn_iai,
       p.overseas_ex_unrep AS prev_overseas_ex_unrep,
       p.overseas_total AS prev_overseas_total,
       p.world_total AS prev_world_total,
       ROUND(c.europe - p.europe, 4) AS delta_europe,
       ROUND(c.gcc - p.gcc, 4) AS delta_gcc,
       ROUND(c.asiaExCn - p.asiaExCn, 4) AS delta_asiaExCn,
       ROUND(c.northAmerica - p.northAmerica, 4) AS delta_northAmerica,
       ROUND(c.southAmerica - p.southAmerica, 4) AS delta_southAmerica,
       ROUND(c.africa - p.africa, 4) AS delta_africa,
       ROUND(c.oceania - p.oceania, 4) AS delta_oceania,
       ROUND(c.unrep - p.unrep, 4) AS delta_unrep,
       ROUND(c.cn_iai - p.cn_iai, 4) AS delta_cn_iai,
       ROUND(c.overseas_ex_unrep - p.overseas_ex_unrep, 4) AS delta_overseas_ex_unrep,
       ROUND(c.overseas_total - p.overseas_total, 4) AS delta_overseas_total,
       ROUND(c.world_total - p.world_total, 4) AS delta_world_total,
       ROUND((c.europe/p.europe - 1)*100, 1) AS yoy_europe,
       ROUND((c.gcc/p.gcc - 1)*100, 1) AS yoy_gcc,
       ROUND((c.asiaExCn/p.asiaExCn - 1)*100, 1) AS yoy_asiaExCn,
       ROUND((c.northAmerica/p.northAmerica - 1)*100, 1) AS yoy_northAmerica,
       ROUND((c.southAmerica/p.southAmerica - 1)*100, 1) AS yoy_southAmerica,
       ROUND((c.africa/p.africa - 1)*100, 1) AS yoy_africa,
       ROUND((c.oceania/p.oceania - 1)*100, 1) AS yoy_oceania,
       ROUND((c.unrep/p.unrep - 1)*100, 1) AS yoy_unrep,
       ROUND((c.cn_iai/p.cn_iai - 1)*100, 1) AS yoy_cn_iai,
       ROUND((c.overseas_ex_unrep/p.overseas_ex_unrep - 1)*100, 1) AS yoy_overseas_ex_unrep,
       ROUND((c.overseas_total/p.overseas_total - 1)*100, 1) AS yoy_overseas_total,
       ROUND((c.world_total/p.world_total - 1)*100, 1) AS yoy_world_total,
       ROUND((c.europe/p.europe - 1)*100, 2) AS yoy_europe_2dp,
       ROUND((c.gcc/p.gcc - 1)*100, 2) AS yoy_gcc_2dp,
       ROUND((c.asiaExCn/p.asiaExCn - 1)*100, 2) AS yoy_asiaExCn_2dp,
       ROUND((c.northAmerica/p.northAmerica - 1)*100, 2) AS yoy_northAmerica_2dp,
       ROUND((c.southAmerica/p.southAmerica - 1)*100, 2) AS yoy_southAmerica_2dp,
       ROUND((c.africa/p.africa - 1)*100, 2) AS yoy_africa_2dp,
       ROUND((c.oceania/p.oceania - 1)*100, 2) AS yoy_oceania_2dp,
       ROUND((c.unrep/p.unrep - 1)*100, 2) AS yoy_unrep_2dp,
       ROUND((c.cn_iai/p.cn_iai - 1)*100, 2) AS yoy_cn_iai_2dp,
       ROUND((c.overseas_ex_unrep/p.overseas_ex_unrep - 1)*100, 2) AS yoy_overseas_ex_unrep_2dp,
       ROUND((c.overseas_total/p.overseas_total - 1)*100, 2) AS yoy_overseas_total_2dp,
       ROUND((c.world_total/p.world_total - 1)*100, 2) AS yoy_world_total_2dp
FROM yrs y
JOIN agg c ON c.y = y.y AND c.upto = y.upto
LEFT JOIN agg p ON p.y = c.y - 1 AND p.upto = c.upto
ORDER BY c.y;


CREATE VIEW v_os_iai_vs_datapoint_check AS
SELECT d.id AS dp_id, d.metric_id, d.region_code, d.period AS stored_period,
       d.value AS stored_value, t.calc_value AS view_value, ROUND(d.value - t.calc_value, 4) AS diff
FROM datapoint d
JOIN (
    SELECT d_inner.id AS id, p.period_key AS pkey,
           CASE
                WHEN d_inner.region_code='europe' THEN p.europe
                WHEN d_inner.region_code='gcc' THEN p.gcc
                WHEN d_inner.region_code='asiaExCn' THEN p.asiaExCn
                WHEN d_inner.region_code='northAmerica' THEN p.northAmerica
                WHEN d_inner.region_code='southAmerica' THEN p.southAmerica
                WHEN d_inner.region_code='africa' THEN p.africa
                WHEN d_inner.region_code='oceania' THEN p.oceania
                WHEN d_inner.region_code='unrep' THEN p.unrep
                WHEN d_inner.region_code='cn_iai' THEN p.cn_iai
                WHEN d_inner.region_code='overseas' THEN p.overseas_total
           END AS calc_value
    FROM datapoint d_inner
    JOIN v_os_iai_period p ON p.period_key = d_inner.period
    WHERE d_inner.fact_key LIKE 'iai\_p:%' ESCAPE '\'
      AND d_inner.usable=1 AND d_inner.measure_kind='output'
      AND d_inner.unit='万吨'
) t ON t.id = d.id
WHERE t.calc_value IS NULL OR ABS(d.value - t.calc_value) > 0.051;


CREATE VIEW v_os_iai_yoy_vs_datapoint_check AS
SELECT d.id AS dp_id, d.metric_id, d.region_code, d.period AS stored_period,
       d.value AS stored_value, t.calc_yoy AS view_yoy, ROUND(d.value - t.calc_yoy, 4) AS diff
FROM datapoint d
JOIN (
    SELECT d_inner.id AS id,
           CASE
                WHEN d_inner.region_code='europe' THEN p.yoy_europe_2dp
                WHEN d_inner.region_code='gcc' THEN p.yoy_gcc_2dp
                WHEN d_inner.region_code='asiaExCn' THEN p.yoy_asiaExCn_2dp
                WHEN d_inner.region_code='northAmerica' THEN p.yoy_northAmerica_2dp
                WHEN d_inner.region_code='southAmerica' THEN p.yoy_southAmerica_2dp
                WHEN d_inner.region_code='africa' THEN p.yoy_africa_2dp
                WHEN d_inner.region_code='oceania' THEN p.yoy_oceania_2dp
                WHEN d_inner.region_code='unrep' THEN p.yoy_unrep_2dp
                WHEN d_inner.region_code='cn_iai' THEN p.yoy_cn_iai_2dp
                WHEN d_inner.region_code='overseas' THEN p.yoy_overseas_total_2dp
           END AS calc_yoy
    FROM datapoint d_inner
    JOIN v_os_iai_period p ON p.period_key = d_inner.period
    WHERE d_inner.fact_key LIKE 'iai\_yoy:%' ESCAPE '\'
      AND d_inner.usable=1 AND d_inner.measure_kind='output_yoy' AND d_inner.unit='%'
) t ON t.id = d.id
WHERE t.calc_yoy IS NOT NULL AND ABS(d.value - t.calc_yoy) > 0.06;
-- 注：2019 年同比基期为 2018 年，而 monthlyLong 自 2019-01 起，故 2019 的 9 个同比取自 IAI 源导出值（落库保留）；
-- 2020—2026 共 63 个区间同比（基期月度在库）由本门禁强制与 SQL 实时重算值比对（容差 0.06 对应 1 位小数舍入差）。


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


CREATE VIEW v_os_usgs_compare AS
SELECT b.region_code, b.country_code, b.id AS cap_dp_id,
       json_extract(b.extra_json, '$.country') AS country,
       o.value AS out_value, b.value AS cap_value,
       json_extract(b.extra_json, '$.note') AS note,
       b.source_id AS cap_source_id,
       CAST(json_extract(o.extra_json, '$.u_orig_idx') AS INTEGER) AS u_orig_idx
FROM datapoint b
JOIN datapoint o
  ON o.metric_id='os.supply.region.output' AND o.region_code=b.region_code
 AND o.country_code=b.country_code AND o.scope_basis='usgs_est' AND o.period='2025'
 AND o.measure_kind='output' AND o.usable=1
WHERE b.metric_id='os.supply.region.builtCap' AND b.record_type='usgsCompare' AND b.usable=1
ORDER BY b.id;


CREATE VIEW v_os_quality_gate AS
SELECT id AS dp_id, 'non_primary_in_main_output' AS rule_code, metric_id, product_form AS detail
FROM datapoint WHERE metric_id='os.supply.region.output' AND product_form IS NOT NULL AND product_form <> 'primary_aluminium'
UNION ALL
SELECT id, 'equity_in_main_output', metric_id, scope_basis
FROM datapoint WHERE metric_id='os.supply.region.output' AND scope_basis = 'equity'
UNION ALL
SELECT id, 'iai_row_in_subpage_main_output', metric_id, fact_key
FROM datapoint WHERE metric_id='os.supply.region.output' AND (fact_key LIKE 'iai\_%' ESCAPE '\' OR scope_basis LIKE 'ia\_%' ESCAPE '\')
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
FROM datapoint WHERE fact_key LIKE 'iai\_%' ESCAPE '\' AND origin <> 'tool'
UNION ALL
SELECT id, 'metric_unit_mismatch_wan_dun', metric_id, unit
FROM datapoint WHERE (fact_key LIKE 'iai\_m:%' OR fact_key LIKE 'iai\_p:%') AND unit <> '万吨';


CREATE VIEW v_os_region_metric_summary AS
SELECT COALESCE(region_code, 'untagged') AS region_code, metric_id, measure_kind, scope_basis, time_kind, unit,
       COUNT(*) AS n_rows, COUNT(value) AS numeric_rows, ROUND(SUM(value), 4) AS sum_value
FROM datapoint
WHERE region_code IS NOT NULL
GROUP BY region_code, metric_id, measure_kind, scope_basis, time_kind, unit
ORDER BY region_code, metric_id, scope_basis;

