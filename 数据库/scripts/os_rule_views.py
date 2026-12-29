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

    # 6) USGS MCS 2026 国家对照视图（out 从主产量表唯一 USGS 行 JOIN 取得，不再重复存储 out）
    v_usgs_compare = """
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

    parts = [
        '-- 自动生成：scripts/os_rule_views.py，勿手改。由 build_db.py 自动执行。\n',
        '-- 海外底层规则视图 v2（2026-12-29 第三步切页面前置：补上年同长度区间 prev_/delta_ 与逐月累计视图）\n\n',
        v_iai_monthly, '\n', v_iai_monthly_yoy, '\n', v_iai_monthly_cum, '\n', v_iai_period, '\n',
        v_period_check, '\n', v_yoy_check, '\n', v_cap_impact, '\n',
        v_cap_stack, '\n', v_usgs_compare, '\n', v_quality_gate, '\n', v_region_summary, '\n',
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
