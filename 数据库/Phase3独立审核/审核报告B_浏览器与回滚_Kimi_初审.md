# Phase 3 改版独立审核报告（审核员 B：真实浏览器渲染 / DOM 交互 / 回滚灰度 / 测试强度）

- 审核人：独立只读审核员 B
- 日期：2026-12-29
- 审核方式：把 `数据库/web/` 完整复制到 `C:\Users\diver\AppData\Local\Temp\phase3_reviews\b_work\web\`，在副本上用真实 Microsoft Edge 159.0.4402.78（`--headless=new --disable-gpu --no-first-run --virtual-time-budget=4000`）逐页 `--dump-dom` 与 `--screenshot` 亲测；正式库仅用 `mode=ro` + `PRAGMA query_only=ON` 抽查。仓库全程未做任何写操作（报告与截图均在 Temp 下）。

## 总体结论：通过

产品在真实 Edge 中渲染、数值、链接、回滚与混合灰度均实测正常。发现的问题全部集中在「测试脚本强度」与一处死代码提示文字，建议补硬测试但不构成上线阻断。无 BLOCKER、无 HIGH（按产品正确性口径）；若把「回归测试无法再发现 USGS 数值错误」视为测试门禁问题，可将其视作 HIGH 级测试债，见 H1。

---

## 一、核查无问题项（附实测证据）

### 1. 真实 Edge 渲染：7 子页 + 总览全部正常

命令（每页独立全新 profile，避免缓存）：

```
msedge --headless=new --disable-gpu --no-first-run --user-data-dir=.../profile_<slug> \
  --virtual-time-budget=4000 --enable-logging --v=0 --dump-dom file:///.../web/os/<slug>.html
```

- 7 个子页渲染后 `<body data-renderer="region_v2">` 全部存在；`--enable-logging` stderr 仅有浏览器基础设施噪音（named pipe 占用、QQBrowser importer），无任何页面 JS 报错（`Uncaught`/`CONSOLE.*ERROR` 为 0 行）。
- `rName` 全部正确填充（欧洲（含俄罗斯，可比拼接）/ GCC 海湾六国 / 亚洲（除中国，不含 GCC）/ 北美洲 / 南美洲 / 非洲 / 大洋洲），4 张 KPI 卡齐全。
- 6 张表（tblCurCap/tblCurOut/tblPlanCap/tblPlanOut/tblCapPolicy/tblEvents）每页均有真实行（如 europe：11/7/4/2/7/22 个 `<tr>`）；5 个 SVG（chartCurCap/chartMonthly/chartUsgs/chartPlanCap/chartPower）每页均非空。
- **SVG 出界扫描（8 页全量）**：解析每个 `<svg>` 的 width/height 与全部 `<text x y>`、`<rect x y w h>`，越界数 = 0。
- **链接检查**：7 页共 650 个 href，http(s) 外链 521 个全部以 http 开头，相对链接 15 种全部指向副本中存在的文件（`../os.html`、`europe.html` 等逐一 EXISTS 验证）；无 `undefined`/`null`/`NaN`/`[object Object]` 文本泄漏。
- **`<details>` 明细**：7 页共 227 个 details 块，内含 224 个外链全部 http(s)。抽样 europe 产能明细含真实项目文字（「Taishet 冶炼厂二期…参考值 53.6（待定（未批动工））」+ HKEX 披露易 PDF 链接）。
- **图例一致性**：capLegend 四色（绿 #0d9488=在产段 / 蓝 #0284c7=重启爬坡段 / 橙 #d97706=闲置段 / 灰 #94a3b8=未细分余量）与 `region_v2.js` 中 `seg_run→#0d9488、seg_restart→#0284c7、seg_idle→#d97706` 映射一致；数据侧 `seg_restart` 直接取自 `color_seg_json.capRestart`（`scripts/build_region_v2_data.py:76-77`），映射链路无错位。月度图例（柱 #0d9488=月产量、线 #d97706=同比）与 SVG 实际 fill/stroke 完全一致；USGS 图例（#a7ded8 产能 / #0d9488 产量）与图内 rect 一致。
- **截图目测**（b_work/shots/europe.png 等）：国家产能横条图国名、色段、数值标签无相互压盖，无跑出面板；截图中「国家覆盖」说明行完整。

### 2. 数值与契约一致性（DOM vs 数据 vs 库）

- **总览 tblContrib**：DOM 14 行与 `OS_VIEW_DATA.overview.contribEvents`（14 条）逐字段全等（place/item/tonnage_label/value/display_period，float 精确比较 0 失配），14 个原文链接全部 http(s)。
- **USGS 图与 tblCurOut 的 USGS 行**：europe（comparison，3 国 75/130/390）、gcc（2 国 160/270）、africa（myb_supplement，5 行）SVG `<title>` 数值与 `v2.usgsChartRows` 完全一致；tblCurOut 的 USGS 行与 `usgsAnnual+usgsMybExtra` 条数一致、数值在 1 位小数显示精度内一致（51.18→51.2、2.86→2.9 为 `fmt(v,1)` 正常舍入）。
- **六类影响账**：gcc 的 v2 表 6 行 + 表头共 7 `<tr>`；只读库抽查 `v_os_event_impact_by_kind`：gcc 仅 snapshot_shock（3 行，-206.76）与 conditional_future（1 行，6.7）有值，与页面行数/小计一致。

### 3. 逐页回滚与混合灰度（真实 Edge，副本上操作）

- 把 gcc/northAmerica/africa/oceania 改回 `<script src="region.js">`，其余 3 页保持 v2：
  - v2 三页仍带 `data-renderer="region_v2"`；旧版四页无该属性、0 JS 错误、rName 正常、5 张旧结构表全部有行（如 gcc：6/14/5/3/13）、无坏链接、无泄漏。
  - 旧渲染器 tblCapPolicy 数值与库一致：Alba -30.84 + EGA -150 + Qatalum -25.92 = -206.76 = SQL snapshot_shock 小计；底部小计行存在（截图 b_work/shots/gcc_old_renderer.png 版式完整无压盖）。
- **单页往返（africa）**：v2 → region.js → 再改回 region_v2.js。先以**同一 profile**（已有磁盘缓存）重渲染：DOM 与最初 v2 渲染逐字节等大（72322 B）且 `data-renderer="region_v2"` 在；再用全新 profile 渲染同样结果。结论：`file://` 下普通 `<script src>` 无强缓存问题，改标签即生效。
- 混合状态下页间互跳链接（15 种相对 href）逐一验证目标文件存在；`os.html` 不引用任一 region 脚本，混合状态对它无影响（os.dom.html 渲染正常，238 KB）。

### 4. 总览页 03 节

- 结构实测（DOM 位置 + 截图 os_full.png）：03 节 = 4 张 EGA 进度卡（18%/50%/61%/75%，987/1262 台）→ 新增 tblContrib「区域供给贡献事件台账」14 行 → 「口径提示」框 → 原 South32/EGA 事件表 → 04 节。版式无重叠、无溢出。
- tblContrib 行数、数值与契约全等（见上）。

---

## 二、发现清单

### HIGH

**H1.（测试债）`verify_step3_single_source.py` 的 USGS 断言被放宽为「存在即通过」，curOut 非 IAI 行核对被删除**
- 证据：新版第 351-353 行 `out_vals_svg = [...]; assert out_vals_svg or '暂无 USGS' in r['usgsSvg'] or '未单列' in r['usgsSvg']`——只断言「图里有数值或占位文案」，**不与 SQL 比较**。对比备份 `data/backups/phase3_20261229_163623/verify_step3_single_source.py`：旧版有 `usgs_sql`（v_os_usgs_compare 逐国 out_value/cap_value）精确比对与 `curout_expected_non_iai`（非 IAI 行按 `_orig_idx` 逐值核对），两处均已删除。
- 影响：USGS 数值若接错列/错位，回归测试无法发现；tblCurOut 第 4 行起的 USGS 行（v2 渲染器追加）完全无断言覆盖。当前渲染数值经我亲测正确（见一.2），所以这是测试强度问题而非产品 bug，但它削弱了方案 A「可回滚、可回归」的保障。
- 建议：恢复对 `v2.usgsChartRows`/`usgsAnnual`/`usgsMybExtra` 的逐值断言（对 `v_os_usgs_compare_year` 或 datapoint 正式列，容差按 `fmt(·,1)` 显示精度 0.05）。

### MEDIUM

**M1. `verify_edge_headless.py` 回滚测试无法发现「region.js 缺失/损坏」**
- 证据：`scripts/verify_edge_headless.py:83-86` 的回滚断言为「无 data-renderer + 无 NaN/undefined/骨架待填 + `'小计' in dom_rb`」。实测静态 `web/os/europe.html` 正文已含「小计，不跨组混加。」字样（grep 1 处），且静态表格是空壳（各表 innerHTML 长度 0）——若 `region.js` 文件丢失或运行即抛错，页面空白表格同样满足全部断言，测试照样绿。
- 附注：`.replace(...)` 未匹配时静默通过的风险在本脚本里**已被兜底**——若第 80 行替换失败，页面仍由 v2 渲染，第 83 行 `'data-renderer="region_v2"' not in dom_rb` 会失败。真正缺口是「旧渲染器根本没跑起来」这一形态。
- 建议：回滚断言加一条硬条件，如 tblCurCap `<tbody>` 至少有 1 个 `<tr>`，或断言某已知小计文案/数值出现（与 `v_os_cap_impact_summary` 对拍）。

**M2. `verify_phase3_contract.py` 回滚断言 `capPolicyRows > old_sub_cnt` 为粗粒度代理**
- 证据：`scripts/verify_phase3_contract.py:145-146` 只比行数不等式。旧渲染器 tblCapPolicy 结构 = 明细行 + 分组小计行，行数 > 组数在数值全错时也成立。
- 影响：能发现「region.js 完全没渲染」（0 行），但发现不了小计数值错误。
- 建议（指出即可，不阻断）：更强的直接比对——解析旧渲染器输出中「小计」行的分组名与小计值，对 `v_os_cap_impact_summary.display_subtotal` 逐组精确断言（旧版 verify_step3 的 `cap_sub_sql` 逻辑可直接搬用）。

### LOW

**L1. `region_v2.js:174-179` 死字符串：一段提示文案永远不会渲染**
- 证据：第 173 行 `$('capChartNote').innerHTML = '国家覆盖：…'` 之后，第 179 行是一个裸字符串字面量语句 `'提示：缺一手吨数国家未计入合计、不当 0；时点差异见矩阵"时点 asof"列…'`，未赋给任何变量。实测渲染后 DOM 全文检索「超过 18 个月偏旧时点」「缺一手吨数国家未计入」均不出现。另有第 173 行 `var covPct` 与第 108 行重复声明（JS 下无害）。
- 建议：把该提示拼进 `capChartNote`（如其本意）或删除死代码。

**L2. 总览 03 节内容三重覆盖 EGA，属方案 A 可接受范围，建议后续轻度整理**
- 证据：03 节内 EGA 同时出现在 4 张进度卡、tblContrib 第 2 行（「EGA Al Taweelah 遇袭受损 -150」）与底部原事件表 3 行；节标题仍是「减产与复产 · 公司一手公告核验 EGA / South32 官网原文」，而 tblContrib 覆盖全部区域与公司（印度 Vedanta、印尼 KAI 等），与标题语义不符。
- 评估：方案 A 明确「只新增不调整」，版式实测无堆叠破损，数值无矛盾，故判定可接受；建议在后续迭代把 03 节标题改为涵盖「区域供给贡献台账」的中性表述，或把 tblContrib 上移为独立小节，降低口径混杂感（01 清单的原始批评点）。

---

## 三、过程合规性

- 仓库零写入：所有测试在 `C:\Users\diver\AppData\Local\Temp\phase3_reviews\b_work\` 副本与 profile 下完成；`git status` 中显示的 `M` 改动均为实施者 Phase 3 工作产物（相对上次 Phase 2 提交），非本次审核产生。
- 正式库仅 `mode=ro` + `PRAGMA query_only=ON` 抽查一次（v_os_event_impact_by_kind/gcc）。
- 未运行 `build_db.py`、`rebuild_overseas_pipeline.py`、`verify_phase3_contract.py`、`verify_phase2_rules.py`、默认参数 `verify_step3_single_source.py` 与 `verify_edge_headless.py`；以上脚本均为静态阅读审查。
