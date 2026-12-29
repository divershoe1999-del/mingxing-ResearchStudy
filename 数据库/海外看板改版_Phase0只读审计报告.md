# 海外看板改版 Phase 0 只读审计报告

> 生成时间：2026-12-29T15:09:39。执行脚本：`数据库/scripts/audit_phase0_inventory.py`（`mode=ro` + `PRAGMA query_only=ON`）。
> **零改动确认**：`al.db` 与 6 个核心网页/脚本文件审计前后 SHA-256 全部一致：`True`。
> Q 已确认 §十决策默认值：Q1=A（国家横条+覆盖率条）、Q2=B（USGS 同年国家横条）、Q3=A（`region_v2.js` 按页灰度）、Q4=A（`source_locator` 共享表）。

## 一、契约与行数守恒核验（全部通过）

- 基础表 **6** 张（`node/metric/source/datapoint/viewpoint/estimate`）齐全；现有视图 **14** 个（`v_os_*` **11** 个 + 通用 **3** 个），触发器 **8** 个（4 对 INSERT/UPDATE），`ux_datapoint_fact_key` 存在且为唯一索引。完整 DDL 与列契约已存 `data/phase0_audit/schema_contract.json`。
- `metric_id LIKE 'os.supply.region.%'` 实测 **280 行**（与 v2 预估 280 一致），逐行去向无遗漏、id 无重复（守恒校验通过）。
- `capImpact` 52 行（带数值 **23** 行、无吨数 **29** 行），`in_current_cap` **52/52 全为 NULL**（证实旧触发器/加总不能靠它）。旧 `v_os_cap_impact_summary` **28 组**已导出为 Phase 1 等价锁基线文件。

## 二、Phase 0 新发现的 4 个关键风险（辩论稿未充分展开，直接影响 Phase 1 SQL 正确性）

### 风险 1：`record_type='curCap'` 不能单独当国家建成产能过滤条件
- 库内 `record_type='curCap'` 共 **37 行**，其中 **5 行属于 `os.supply.region.operatingCap`**（RO 8.0、ES 22.8、KZ 25.0、BR 128.9、AR 46.0），且与 `builtCap` 的 `curCap` 在 ES（22.8）、BR（128.9）等国重叠！
- **Phase 1 正确过滤条件**：必须同时写 `metric_id='os.supply.region.builtCap' AND record_type='curCap' AND usable=1`（得 32 行），`usgsCompare` 11 行只进 USGS 对照列；`operatingCap` 5 行只作「在产参考」列。

### 风险 2：`planCap` 14 行与 `capImpact` 大面积重复，且混有存量复产
- 经逐对核实项目名与吨数：**14 行中 12 行与 `capImpact` 是同一项目同吨数**（合计 **675.6 万吨/年**），另有 2 行（`1415` EGA 150.0、`1416` Qatalum 64.8，合计 **214.8 万吨/年**）是**存量复产/恢复满产，根本不是新建增量**。若把 `planCap` 14 行直接求和会得到 **890.4 万吨/年** 的虚假「规划规模」。
- **建议处理（本审计表已按此标注）**：
  1. `tonnage_kind` 只赋给 `capImpact` 52 行，`planCap` 行 `tonnage_kind` 留 NULL，不与 `capImpact` 平行求和；
  2. 12 对重复行通过 `datapoint.event_id` **共挂同一个 `supply_event`**（例：Inola 的 `planCap 1491` + `capImpact 1496` + `qualitative 1511` 三行共挂 `EVT_INOLA`），由事件台账统一展示一次；
  3. `1415` / `1416` 两个存量复产项目在 03 规划弹性里单列为「存量恢复（非新建）」对照或排除出新建扩建合计。
- **意外收获（国码回填线索）**：这 12 对配对直接暴露出 `capImpact` 有 **19 行 `country_code` 为 NULL**（如 `1376` Slovalco 7.5、`1377` 10.0、`1378` Taishet 53.6、`1470` KAI 100、`1497` AP60 16、`1593` Tiwai 3.0 都漏填国码），而对应的 `planCap` 行有正确国码（`SK/SK/RU/ID/CA/NZ`）——Phase 1 可据此高置信回填这些 `capImpact` 行国码（仍需你确认）。
- **另一个重要纪律**：280 行里 `entity_level='company'` 多达 **187 行**（含大量单国政策/事件/公司披露），Phase 1「集团跨国行 `country_code` 必须为 NULL」的触发器**绝不能按 `entity_level='company'` 一刀切**，必须像 v2 §3.6 写的那样按明确 `scope_basis` 白名单判定。

### 风险 3：USGS「同年配对」应配 `usgsCompare` 而非各国时点不一的 `curCap`
- 实测 `curCap` 32 国的 `period` 年份分布：**2010 年 1 国、2024 年 1 国、2025 年仅 7 国、2026 年 23 国**（希腊 `GR` 原文还是 `>19.0` 下限值、埃及 `2010-04` 与伊朗 `2024-03` 时点偏旧）。
- 若按 `substr(period,1,4)` 拿 `curCap` 配 2025 年 USGS 产量，只会有 7 国左右能对上，其余大批国家会变成「缺项」；而 USGS 自己的 `usgsCompare` 产能（`2025-12-31`）与 `usgs_est` 产量（`'2025'`）在 **`comparison_year=2025` 下恰好干净配齐 11 国**（`AE、AU、BH、BR、CA、IN、IS、MY、NO、RU、US`）。
- **建议落地口径**：① `comparison_year` 下的 USGS 同年配对严格用 `usgsCompare`（或未来 MYB 产能）配 USGS 产量，得出真·同口径「产能利用率/供需参照」；② `curCap` 作为「各国最新一手产能时点」独立展示，每格标自己的 `asof`（如 `2026-07`），并单独算「吨数覆盖率 = 已核 curCap 之和 ÷ USGS 区域产能之和」（分子分母同为万吨/年，但需在脚注说明分子含最新时点调整，不与 USGS 同年产能混为一谈）。
- 另外 `output` 的 24 行 `curOut` 里只有 10 行是 USGS MYB（`2024` 年），其余 14 行是公司总量（7）、公司代理国家值（2）、单厂 100% 值（5），期间跨 `2024/2025/2026/FY2025-26`，故这 14 行已标为旁证、不进国家产量加总。

### 风险 4：14 行非主导区域数据内部还混着 `region_code` 错配与「欧盟政策窄化成巴西」
- 已逐行给出清洗建议（见 Excel `04a_14行非主导区详单`），除辩论纪要提到的 `1496`（Inola 75 万吨国码 AE 应改 US）、`1541/1542/1547`（USGS 误配 US）、`1436`（巴林 Alba 误配 IR）外，本次还核出：
  - **`1385` CBAM 正式生效行 `country_code='BR'`**：欧盟 CBAM 适用于所有第三国出口，不能只挂巴西；建议 `jurisdiction_scope='eu'`、`affected_country_code=NULL`，`1389/1397` 两条 CBAM 同理；
  - **`1531` / `1539` 行 `region_code='southAmerica'` 却讲 South32/Alcoa/Mozal**：属于区域码错配（或非主导区域的双区国家行里有跨区复制新闻），建议改归 `africa` 或按交易主体重定区域；
  - `powerPrice` 8 行中 7 国按 `extra_json.geo` 回填国码（`DE/RO/IT/NL/ES/FR/NO`），第 8 行 `1371`（`EU27_2020`）保持 `country_code=NULL`，且建议把它 `entity_level` 从 `'country'` 改为 `'region'`（否则 `entity_level='country'` 的行国码为 NULL 会违反维度语义）。

## 三、`capImpact` 52 行的 `tonnage_kind` 建议分布（Phase 0 预演，未写库）

| 建议 tonnage_kind | 行数 | 带数值行数 | 数值合计(万吨/年) | 含义与是否计入当期净影响 |
|---|---:|---:|---:|---|
| `realized_delta` | 3 | 3 | -74.3 | **唯一计入「当期已兑现净影响」**（当前建议 3 行：Mozal -58、欧洲 Alcoa +8.9、北美永久退出 -25.2；净额 **-74.3**） |
| `ongoing_nominal` | 4 | 4 | 107.9 | 进行中/在建名义（60+37.4 扩建，及建议复核的存量复产 7.5、过渡电力 3.0，合计 107.9），单列小计不加进当期 |
| `stock_base` | 1 | 1 | -18.5 | 存量基数（-18.5 闲置基数），单列不加总 |
| `snapshot_shock` | 3 | 3 | -206.76 | 时点冲击规模（3 行 -30.84/-150/-25.92 = **-206.76**），单列不加总 |
| `in_shell` | 5 | 5 | 140.5 | 装机内爬坡/项目内置换（BALCO 43.5 + KAI 50 + HCAI 48 = 141.5，加上 AP60 置换两腿 +16 与 -17 净额 -1.0，本组合计 140.5；展示时分组内分别列示） |
| `conditional_future` | 7 | 7 | 550.7 | 远期/条件性规划（300/100/10/53.6/6.7/75/5.4，合计 550.7），单列不加总 |
| `NULL（无吨数）` | 29 | 0 | — | 29 行未披露精确吨数（CBAM、电力协议、股权变更、复产剩余量未知等），进时间轴不进吨数小计 |

- **需要你重点拍板的 `tonnage_kind` 归类细节**（Excel `02_capImpact52行` 黄色行已标出）：
  1. `1376` Slovalco 7.5「进行中复产」：我暂归入 `ongoing_nominal`（进行中名义），但它是**恢复既有闲置产能而非新建**，也可归入 `in_shell`（装机/存量内恢复）或单列「存量恢复」。同理 `1593` Tiwai 3.0（2027-12 目标）。
  2. `1497` AP60 +16.0 与 `1498` 配套关停 -17.0（`置换扩建与配套关停`）：两行是一对置换腿，若拆进 `ongoing_nominal` 和 `realized_delta` 会扭曲两边小计；建议归入 `in_shell` 并注明「项目内净置换 -1.0（或 +16 新增同时 -17 关停）」。
  3. `1570` Mozal -58「已执行停产维护保养」与 `1500` 北美 -25.2「永久退出铭牌移除」：单位是**万吨/年（年化产能）**，严格说属于「年化产能退出」而非月度流量减产，但语义上是已兑现退出当期供给，归入 `realized_delta` 时**卡片标签必须写「当期已兑现年化产能净影响（万吨/年）」**，不能写成「累计少产 X 万吨」。

## 四、来源追溯现状与硬编码清理清单

- 280 行核心区域数据中仅 **16 行**来源缺 `pub_date`（清单已列在 Excel `07` 页，可轻松补齐，无需大规模 legacy 豁免）；但放宽到全部 `metric_id LIKE 'os.%'`（如 IAI 历史月度）共 **1394 行**，其中 **1126 行**因复用月度 API 来源缺 `pub_date`——**印证了 v2 的决策正确：新事实强制页码/摘录，月度序列来源用接口键作 locator 并走 legacy_trace 豁免，绝不能一刀切卡死自动更新**。
- 二手纪律健康：`tier='secondary' AND usable=1` = **0**；`v_untraced` 当前 **65** 条（主要为国内或其他旧节点口径提示，Phase 1 会复核不新增）。
- `build_os_view.py` 静态扫描出 **35 行**涉及 `2025/2026` 写死、`减产/Mozal` 叙事或 `regions.js/load_templates` 依赖的代码行（清单存 `build_os_view_hardcode_hits.json` 与 Excel `11` 页），作为 Phase 2 逐行清理销项依据。

## 五、产物清单与下一步

- 核对主入口（推荐 Q 打开）：`数据库/data/phase0_audit/Phase0只读审计核对工作簿.xlsx`（14 个工作表，黄色为需复核行）。
- 机器可读契约与基线：`schema_contract.json`、`baseline_cap_impact_28groups.json`（Phase 1 等价锁直接读取比对）、`region_280_disposition.json` / `.csv`、`phase0_summary.json`。
- **进入 Phase 1 前建议你确认的 3 件事**：
  1. 是否同意本报告的 `capImpact` 六类映射（尤其上面第三节列的 3 个细节：存量复产归属、AP60 置换腿归属、`realized_delta` 卡片标注年化产能口径）？
  2. 是否同意 `14 行非主导区` 的国码/区域修正建议（尤其 `1496` 改 US、`1385/1389/1397` 去掉 BR 改区域级欧盟政策、`1531/1539` 区域改回 africa）与从 `planCap` 回填漏填国码？
  3. 是否同意 USGS `comparison_year` 同年配对只用 `usgsCompare` 产能配 USGS 产量（11 国干净配对），而 `curCap` 作「最新一手时点产能」独立列展示？
- 你确认这三点后，我再开始 Phase 1（先备份 `al.db` → 加表加可空列 → 一次性 ETL 与 `asset_alias` 人工确认回填 → 跑 28 组等价锁 → 再启用 INSERT/UPDATE 成对触发器），全程不动网页外观。

---

## 六、后补：修正定稿与 Phase 1 执行状态（2026-12-29）

> Q 委托协调者审阅本报告后执行。审阅中确认本报告四个风险点全部成立，但对第三部分部分归类与第二部分部分清洗建议做了修正。下文修正已生效并落库；阅读本报告前文时请以本节及修正后的 Excel 工作簿 / JSON 为准。

1. **`tonnage_kind` 与卡 4 修正**：`1500`（Hawesville −25.2）经 `id=1510` 原文核实出售前已是闲置厂，改归 **`stock_base`**（`realized_delta` 剩 `1570`/`1379` 两行合计 **−49.1**）；卡 4 不输出单一净总额冒充全量平衡，改为「已核在产已兑现增减（子集）」与「时点冲击规模」并列小格；`1376/1593` 留 `ongoing_nominal` 按子标签分行展示；`1497/1498` 留 `in_shell` 两腿并列。23 行数值行单位均为万吨/年。
2. **国码/区域修正（纠正前文部分建议）**：`1531` 改国码为 **`BR` 并保持 `region_code='southAmerica'`**（正文「含 Alumar、不含 Mozal」，Alumar 在巴西，**不再改 `africa`**）；`1539` 国码置 `NULL` 保持 `southAmerica`；`1541→VE`、`1542/1547→BR`（不置 NULL）；`1436→BH`；`1496` 与关联 `1511` 改 `US`；`1385/1389/1397` 置 `NULL`（事件 `jurisdiction_scope='eu'`）；11 行带数值漏填国码除 `1379`（ES+NO 跨国合计保持 NULL）外按报告配对回填；电价 7 国按 `geo` 回填（含 `IT`、`NL`），`1371`（EU27）保持 NULL 并改 `entity_level='region'`。
3. **数字笔误更正**：第二节 `planCap` 12 对重复项目吨数之和经 SQL 实测为 **674.6 万吨/年**（前文正文写 675.6、对应 `naive` 求和正文写 890.4 系笔误，以 `phase0_summary.json` 中 `*_verified` 实测值 674.6 为准；14 行 `planCap` 总和以数据库实测 889.4 为准）。
4. **USGS 配对锚（第 3 项请求）**：已同意采纳——`comparison_year` 同年对照只用 `usgsCompare` 配 USGS 产量（11 国），`curCap` 作最新一手时点产能独立展示。
5. **补充 SQL 铁律**：`planCap` 与 `capImpact` 共挂同一 `event_id`，但任何影响账 SUM 必须强制过滤 `metric_id='os.supply.region.capImpact'`，新触发器亦强制 `planCap.tonnage_kind IS NULL`。
6. **Phase 1 已于当日完成**：库内已加 6 表（含 `asset_alias`）与 5+2+5 可空列、回填并通过 28 组等价锁与守恒门禁，10 个新触发器（5 对 INSERT+UPDATE）已启用。`web/` 与 `os_rules.sql` 与 Phase 0 审计时 **SHA-256 完全一致**。完整证据见《海外看板改版_Phase1迁移与验证报告.md》。
