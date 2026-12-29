# 海外看板改版 Phase 2 新旧口径与基线差异审批单

> 生成时间：2026-12-29。依据 Q 确认的 Phase 2 方案 A（本阶段只做规则视图、导出器去硬编码与文案去叙事化；旧页面结构、旧 28 组小计与卡 1–4 绑定不变，六类新小计只入视图与 `OS_VIEW_DATA` 预留键，待 Phase 3 随 `region_v2.js` 一起切换页面显示）。
> 状态：**待 Q 审阅签批**（独立审核 Agent 审核结果见 Phase 2 实施报告）。

## 一、数值与旧契约零变化核验（已脚本断言通过）

- 子页数值数组核验：7 子页 monthly/curCap/usgsCompare/planCap/planOut/planBars/progressBars/powerPrices/events/capPolicy/capPolicyGroups/curOut 全部深度相等，KPI 主值与单位全等。
- `overview` 地图、年度表、月度表各年数值（含 `china.nbs` 各年回退值）与迁移前完全一致。
- 核心基线：2025 七区域之和 **2705.9 万吨**（`unrep` **275.4**、海外含未报告 **2981.3**）、2026 1—11 月 `overseas_ex_unrep` **2315.8** 全部不变；国内 `cn.html` 与非目标快照零回归。
- `v_os_cap_impact_summary` 28 组旧小计视图未改动：三期校验脚本三方（原渲染/导出渲染/SQL 视图）28/28 一致。

## 二、当前页面上已经生效的「动态化/去叙事化」变化（预期内、不改数值只改标题/刻度/导语）

| 位置 | Phase 2 前（写死） | Phase 2 后（随库滚动） |
|---|---|---|
| 总览 02 标题与导语 | 写死「2026 年海外减产来自哪里」「减产高度集中在海湾和非洲」 | 改为「区域拆解 · {最新年} 年海外各区域同比增减」及中性窗口说明；方向词只按数值正负 |
| 总览 shock 图标题与解读 | 「2026 年减产冲击」「Mozal 停产后维持低位」等固定叙事 | 中性月度走势标题；读数改为当年区间最低/最高及所在月份、最新月与同比、相对首月比例（纯 SQL 月值计算，无归因词） |
| shock 图纵轴刻度 | 焊死 GCC 20—55、非洲 6—16 | 按当前序列 min/max 自适应好看刻度（与数据联动） |
| 事件竖线 ①② 与注释 | 固定在 3 月，静态写两条公告文字 | 取窗口内已兑现/时点冲击吨数最大的前 2 个事件，同月也并列横向错位不丢 ②，按真实 `start_date` 月份定位（当前数据为 ① Mozal 03-15、② EGA 03-28，与原版一致） |
| 同比增减分解刻度与表头 | 刻度 −150～50 固定；表头写死「2025 年 1—11 月 / 2026 年 1—11 月」 | 刻度按差值范围生成；表头/导语用 `prevPeriodLabel`/`curPeriodLabel`（当前数据下文字与旧版相同） |
| 月度图窗口与图例颜色 | `region.js` 以 `indexOf("2026")` 判断当年色 | 按序列最后一期年份判断当年色；月度窗口动态取上年 1 月至最新月（当前恰为 23 个月不变） |
| 时间轴滑块年份按钮与年份标签 | 静态 HTML 写 2019—2026 与 `1—11` 文案 | 由 `regionalAnnual` 年份序列动态生成（当前 8 个档位不变） |
| 子页 `outCaliber[0]` 口径摘要同比 | 拿 1 位小数同比格式化为 2 位（如 `+5.90%`） | 使用 SQL 真实两位精度同比（如 `+5.92%`，与该行主值计算一致）——**纯舍入精度修正，无数值主值变化** |
| 其余动态字符串 | `sec2Lead`、`monthlySub`、`usgsAxisNote`、`monthlyNote` 含写死 `MCS 2026`/`2025e`/`2026` | 从来源标题与 `v_os_usgs_compare_year` 提取动态版次与年份（当前数据下生成文本与原版相同） |
| 月度年份按钮组 `osYearSeg` 与图例 | 静态 HTML `2026/2025/2024` 按钮与 `monthlyTitle`/`monthlyLegend` 写死窗口 | `osYearSeg` 按 `D.monthly.years` 动态重建按钮与 `.on`；`monthlyTitle` 由导出器按窗口生成；`monthlyLegend` 由 `region.js` 动态 `setLegend` 首尾年份（经跨年 DOM 测试验证） |
| KPI 静态回退透明度 | 2 张 KPI 静默回退模板静态值 | 欧洲豁免到期 KPI 改从 SQL `qualitative` 行 `value_text` 提取日期绑定（27/28 绑定）；剩余 1 张 Alcoa 四厂 87.4 模板静态值在 `meta.kpiUnboundList` 显式公开并打 WARN |
| USGS 对照视图部分换年稳定性 | 原版写死 2025 | 改为按**各国各自最近共同年**配对；某国无共同年时仍保留该行并显式标 `out=NULL`（缺同年产量），绝不因他国换年静默丢国或塌缩成单国 |

## 三、52 行 `capImpact` 数值守恒（新旧分类重归属）

- `capImpact` 总行数 **52**（带数值 **23**、无吨数 **29**）；23 行数值总和迁移前后均为 **499.54 万吨/年**（未改任何 `value`、`source_id`、`fact_key`、`additivity_group` 或 `extra_json`）。
- `planCap` 14 行 `tonnage_kind` 全部为 NULL（由触发器强制），不与 `capImpact` 平行加总；在 `v_os_event_ledger` 中，事件加总子查询**强制只取 `metric_id=capImpact`**，实测台账总和 **499.54** = 仅 `capImpact` 总和 **499.54**，排除了 `planCap` 重复项合计 **889.4**。12 对重复项目通过共挂同一 `event_id` 合并展示身份。

## 四、新增六类 `tonnage_kind` 小计（Phase 3 切换页面的候选新口径，Phase 2 暂不替换页面旧表）

| `tonnage_kind` | 行数 | 合计（万吨/年） | 与旧口径的关系及差异原因 |
|---|---:|---:|---|
| `realized_delta` | 2 | -49.1 | 仅收当期已兑现流量（Mozal -58、Alcoa +8.9）；Hawesville 闲置出售 -25.2 移至 stock_base（出售前已闲置，非在产减产）。仅作「已核子集」展示，不与 shock 叠加。 |
| `ongoing_nominal` | 4 | 107.9 | 在建/扩建与存量复产（7.5 Slovalco、3.0 Tiwai）合并名义规模，展示按子标签分行。 |
| `stock_base` | 2 | -43.7 | 原 -18.5 闲置基数 + 原旧组「永久退出」中的 Hawesville 闲置产能永久移除 -25.2（合计 -43.7），不计当期流量。 |
| `snapshot_shock` | 3 | -206.76 | 原旧组「3 月减产冲击时点规模」-206.76 原样归入，单列不加总，与 EGA 槽数恢复进度分开读。 |
| `in_shell` | 5 | 140.5 | 装机内爬坡（BALCO 43.5、KAI 50、HCAI 48）与 AP60/Arvida 项目内置换（+16/-17），显示两腿，不与新增外推相加。 |
| `conditional_future` | 7 | 550.7 | 远期/条件性规划（含 Slovalco 远期 10、Taishet 53.6、Inola 75 等）汇总为 550.7（Inola 国码已修为 US，吨数本身未变）。 |

### 旧 `additivity_group` → 新 `tonnage_kind` 流量对照（带数值 23 行）

| 旧 `additivity_group` | 新 `tonnage_kind` | 行数 | 金额合计（万吨/年） | 涉及 datapoint id |
|---|---|---:|---:|---|
| 远期概念/意向扩产（未计入现有装机，无 FID） | `conditional_future` | 2 | 400.0 | 1469, 1470 |
| 条件性新建规划（未动工） | `conditional_future` | 1 | 75.0 | 1496 |
| 条件性规划 | `conditional_future` | 2 | 63.6 | 1377, 1378 |
| 条件性新增产能规划 | `conditional_future` | 1 | 6.7 | 1427 |
| 条件性规划扩建（未计入现有供给） | `conditional_future` | 1 | 5.4 | 1529 |
| 装机内新线爬坡（已含于现有产能） | `in_shell` | 3 | 141.5 | 1472, 1473, 1474 |
| 置换扩建与配套关停（Complexe Arvida 项目内） | `in_shell` | 2 | -1.0 | 1497, 1498 |
| 已动工/已公告扩建（未计入现有装机） | `ongoing_nominal` | 2 | 97.4 | 1467, 1468 |
| 进行中复产 | `ongoing_nominal` | 1 | 7.5 | 1376 |
| 复产 / 新增产能（已签过渡电力协议） | `ongoing_nominal` | 1 | 3.0 | 1593 |
| 已兑现净增在产 | `realized_delta` | 1 | 8.9 | 1379 |
| 已执行停产维护保养（退出当期供给） | `realized_delta` | 1 | -58.0 | 1570 |
| 3月减产冲击时点规模 | `snapshot_shock` | 3 | -206.76 | 1424, 1425, 1426 |
| 存量停产闲置基数 | `stock_base` | 1 | -18.5 | 1380 |
| 永久退出铝冶炼（铭牌移除） | `stock_base` | 1 | -25.2 | 1500 |

## 五、旧 28 组小计（页面当前显示）与新六类小计按区域对照

旧 28 组视图原样保留，完整 28 组数值可用 `SELECT * FROM v_os_cap_impact_summary` 查询或查看 Phase 0 基线 JSON `baseline_cap_impact_28groups.json`；下表列各区域新六类分组小计供 Phase 3 切页前审阅：

| 区域 `region_code` | realized_delta | ongoing_nominal | stock_base | snapshot_shock | in_shell | conditional_future |
|---|---:|---:|---:|---:|---:|---:|
| europe | 8.9 | 7.5 | -18.5 | — | — | 63.6 |
| gcc | — | — | — | -206.76 | — | 6.7 |
| asiaExCn | — | 97.4 | — | — | 141.5 | 400.0 |
| northAmerica | — | — | -25.2 | — | -1.0 | 75.0 |
| southAmerica | — | — | — | — | — | 5.4 |
| africa | -58.0 | — | — | — | — | — |
| oceania | — | 3.0 | — | — | — | — |

## 六、签批意见（留给 Q）

- [ ] 同意上述「Phase 2 页面已生效动态化改动」与「数值零变化核验」结论；
- [ ] 原则同意 Phase 3 采用第四节六类小计结构替换页面旧影响小计（卡 4 按子集两小格展示），Phase 3 上线前再基于最新月份跑一次差异对拍；
- [ ] 备注/修改意见：____________________________________
