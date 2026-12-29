# 海外看板改版 Phase 3 实施报告（7 子页切换 `region_v2.js`）

> 实施日期：2026-12-29。实施方式：1 人主实施 + 2 个独立只读审核 Agent（不做方案辩论）。
> 方案依据：《海外看板改版_02_设计方案草案.md》v2 定稿及四项默认决策：**Q1=A**（国家横条为默认产能主图）、**Q2=B**（USGS 用同年分国产量+年末产能双细条横条并标 `e`）、**Q3=A**（独立 `region_v2.js` 按页替换 `<script>` 灰度，旧 `region.js` 原封保留、一行切回）、**Q4=A**（`source_locator` 共享定位与摘录表）。
> 审核员：A = DeepSeek（`dsh`），审数据契约与口径安全；B = Kimi CLI（`kimi`），审真实 Edge 渲染、回滚演练与门禁强度。两位均经历「初审 → 实施者修复 → 独立只读复审」，**复审正式结论均为「通过」**；B 复审附带指出的 1 条测试断言残留 LOW（Edge 回滚小计成员包含掩盖）由实施者改为逐行精确断言后，B 又经独立只读变异复核确认闭环，最终结论为「通过，H1/M1/M2 及其残留全部关闭」。
> 配套材料：《Phase3独立审核/审核报告A_口径与契约_DeepSeek_初审.md》《Phase3独立审核/审核报告B_浏览器与回滚_Kimi_初审.md》《Phase3独立审核/复审结论与闭环记录.md》，截图与验证 JSON 见 `data/phase3_screenshots/` 与 `data/phase3_*_verification.json`。

---

## 一、Phase 3 做了什么

### 1. 独立新渲染器 `web/os/region_v2.js`，按页切换 `<script>` 灰度
- 7 个海外子页（`europe`、`gcc`、`asiaExCn`、`northAmerica`、`southAmerica`、`africa`、`oceania`）HTML 的 `<script src="region.js">` 均改为 `<script src="region_v2.js">`，静态占位「骨架待填」全部移除。
- `region_v2.js` 为独立 IIFE，**复用旧页面既有 DOM ID 容器**（如 `rName`、`rKpis`、`tblCurCap`、`chartMonthly`、`tblCapPolicy`、`rEventsTimeline` 等），因此不破坏公共页头页脚与 `verify_web.js` 的容器契约；加载后设置 `window.__REGION_RENDERER__='region_v2'` 与 `document.body.dataset.renderer='region_v2'`。
- 旧 `web/os/region.js` 原封保留；`build_region_pages.py` 加注历史脚本勿直接重跑注释并同步 script 标签说明。
- **回滚方法**：把任一子页 HTML 中的 `<script src="region_v2.js"></script>` 改回 `<script src="region.js"></script>` 即完成单页原地回滚，无需改数据库或重新导出 `os_view.js`。

### 2. 增量数据契约 `REG.v2` 与 `overview.contribEvents`（只增不改旧键）
- 新增模块 `scripts/build_region_v2_data.py`，由 `build_os_view.py` 调用，把 `v2` 对象挂到每个 `regions[slug].v2`，把区域贡献台账事件列表挂到 `overview.contribEvents`。
- 全部聚合 SQL 直接查 `datapoint` / `supply_event` / `country` / `source_locator` 与既有白名单视图（`v_os_country_cap`、`v_os_usgs_compare` 等），不修改任何 Phase 1/2 已有字段含义与数值。Phase 2 基线验证中除新增 `meta.kpiBoundCount` 等诊断披露键外，旧数值零变化。

### 3. 四个决策项落地细节
- **Q1=A 国家横条主图**：默认渲染「各国已核一手产能横条」（绿=在产、蓝=重启/爬坡、橙=闲置、灰=未细分余量），悬停 `<title>` 显示时点与构成；国家×口径明细矩阵放在 `<details>` 折叠表中展开。横条下方给同国交集对照比值（`same_cov_n` / `same_cov_ratio`），明示「仅作两套来源量级对照，非覆盖率也非产能利用率」。
- **Q2=B USGS 同年对照与 MYB 补充**：
  - 有 USGS MCS 对照国家时，画「USGS 同年分国产量与年末产能对照」双细条横条，标题标统一参考年（当前 2025），国名带 `e` 初值标识（如 `俄罗斯 2025e`），来源与 `e` 含义说明卡同步展示。
  - 非洲等 MCS 未单列本区国家的页面自动切为 **MYB 年鉴补充模式**：按各国自身最新年鉴年画年度产量横条，每条自带年份与 `e` 标注，图例只有「年度产量」一项、无产能条、无跨年拼接暗示。
  - 国家产能矩阵的「USGS 年末产能参考」列在格内标明参考时点（如 `408（2025-12-31）`），并在 `capCaliber` 说明样本国数与产能合计（欧洲 3 国 642.0 万吨/年），绝不与一手 `curCap` 相加。
- **Q4=A 真实来源摘录 `source_locator`**：
  - Phase 1 迁移播种改为按地区打标签的 `locator`（如 `信源台账已核要点（非洲）`），保留全部去重 `key_facts`（不再只取前 2 条），播种前先清理旧的未分地区行保证幂等；补齐全部 38 个 `datapoint.country_code` 到 `country` 表；事件 `title` 兜底纳入 `project` 字段，消除把指标 ID 当事件标题的情况。当前 `source_locator` 共 **182 行**，`quote` 全部非空。
  - 子页来源卡的 `excerpts` 优先取本区标签行，无本区专属行时只回退通用非地区标签行，修掉「非洲 IAI 卡摘录南美 `South America Includes`」串源问题。页面明示摘录来自信源台账已核要点，不作逐行页码承诺。

### 4. 六类安全加总、卡 4 与三泳道时间轴
- **六类影响账表 `<tbody>` 恰好 6 行**（固定顺序：`realized_delta` / `ongoing_nominal` / `stock_base` / `snapshot_shock` / `in_shell` / `conditional_future`），每行给带数值行数、组内小计（万吨/年，空组显示 `—`）与可折叠逐条明细，**刻意不提供跨组混合总计**。`v_os_event_impact_by_kind.row_count` 统一为 `COUNT(value)`，明细 SQL 带 `AND d.value IS NOT NULL`，保证行数与明细条数恒等。
- **卡 4 双子格**：并列展示「当前已兑现净子集」（`realized_delta` 小计）与「时点冲击规模」（`snapshot_shock` 绝对值/规模），标注「网格各异不同性质，禁止相加；`—` 表示本区该类暂无带吨数行」，不搞混合净平衡。
- **到期与复核提醒**：优先展示未来 30 天内的到期/复核紧急节点，再排最近过期与远期项，避免未来紧急节点被排到折叠线之外不可见。
- **三泳道时间轴**：物理供给收缩、物理供给恢复、政策与框架三类泳道，方向色（收缩绿/恢复青/混合橙/框架灰）注明不代表价格涨跌；日期精度非日的画区间带并标原精度；比例尺主区间限制在距最早日期约 1100 天内的密集事件区，远期框架合同节点收入折叠「远期框架节点」提示并另存 `fullSpanMax`，避免一条远期电力合同把近年事件全挤在左端。股权与商业归属事件单列 `<details>` 折叠区，不进物理三泳道。
- **总览 `os.html` 03 节**：新增 `tblContrib` 区域供给贡献台账表（14 行 `contribEvents`），标题改为涵盖全区域的中性表述「区域供给贡献台账与复产一手核验」。

---

## 二、文件变更清单（全部在 `数据库/` 内）

**新增**
- `web/os/region_v2.js`：Phase 3 子页独立渲染器。
- `scripts/build_region_v2_data.py`：`REG.v2` 与 `contribEvents` SQL 契约构建模块。
- `scripts/verify_phase3_contract.py`：Phase 3 契约、基表独立核算与双渲染回滚门禁（已接入一键流水线第 5 步）。
- `scripts/verify_edge_headless.py`：真实 Edge headless 渲染、截图、单页切回 `region.js` 与混合灰度状态验证脚本。
- `data/phase3_contract_verification.json`、`data/phase3_edge_headless_verification.json`、`data/phase3_screenshots/`（4 张全页截图：非洲 MYB、欧洲、GCC、总览）。
- `Phase3独立审核/` 三份审核与闭环记录文档；本实施报告。

**修改**
- `scripts/build_os_view.py`：调用 `build_region_v2_data` 输出增量 `REG.v2` 与 `overview.contribEvents`（纯只读 DB 不变）。
- `scripts/phase1_migration.py`：38 国 `country` 补齐、事件标题兜底、`source_locator` 分地区标签与全量要点幂等播种及 `>=100` 行门禁；`os_rules.sql`、`al.db` 与 `web/data/os_view.js` 随之重建。
- `scripts/os_rule_views.py`：`v_os_event_impact_by_kind.row_count` 改 `COUNT(value)`；`v_os_review_due` 增 `region_code` 列供按区分组核对。
- `web/os.html`：03 节新增 `tblContrib` 并更新标题。
- `web/os/{europe,gcc,asiaExCn,northAmerica,southAmerica,africa,oceania}.html` 与 `scripts/build_region_pages.py`：切到 `region_v2.js`。
- `scripts/rebuild_overseas_pipeline.py`：纳入 `verify_phase3_contract.py`。
- `scripts/verify_step3_single_source.py`：适配新渲染器并保留/加强硬断言（恢复 USGS SVG `<title>` 原始数值精确列表比对与非 IAI `curOut`「旁证 ·」行精确断言，去掉恒真兜底）。
- `data/phase1_migration_report.json`、`data/os_rule_layer_verification.json`、`data/step3_single_source_verification.json`：流水线重新生成的验证记录。

---

## 三、测试与验收矩阵

| 验证项 | 结果 | 说明 |
|---|---|---|
| 一键流水线 `rebuild_overseas_pipeline.py` | 通过 | 全新 `build_db.py` 重建 + 只读导出 + `verify_web.js` 13 页 + `verify_phase2_rules.py`（含 Phase 2 全部回归/变异测试）+ `verify_phase3_contract.py` 全绿 |
| `verify_step3_single_source.py` | 通过 | 2025 七子页加总 = 2705.9 == 总览 2705.9；本年 YTD 2315.8 == SQL 2315.8；变异测试生效且正式库与导出 JS 哈希不变 |
| `verify_os_rule_layer.py` | 通过 | 28 组旧小计三方一致，规则层检查全过 |
| `verify_phase3_contract.py`（Node 双 DOM） | 通过 | 6 行影响账行数/小计对 `datapoint` 基表 SUM 独立核算（容差 0.06）、明细条数一致；国家矩阵行数一致；回滚 `region.js` 小计 `(grp, display_subtotal)` 与 SQL 视图逐行精确相等；未来 30 天紧急节点断言；非洲 IAI 不串南美断言；`source_locator` 182 行全非空 |
| 真实 Edge headless（`verify_edge_headless.py`） | 通过 | 7 子页 `data-renderer=region_v2`、0 JS 报错、6 行影响账、无骨架残留；7 页逐一改回 `region.js` 后 Edge 渲染均通过且旧小计精确核对；欧洲 v2 + GCC 旧版混合灰度正常；总览 `tblContrib` 正常渲染 |
| 人工截图审阅 | 通过 | `africa_v2_myb.png`（MYB 图例纯净、年份/e 标注齐全）、`europe_v2.png`（同年双细条与 `e`、卡 4 两小格、矩阵时点）版面无越界堆叠 |

---

## 四、已知边界与 Phase 4 待办

1. **`source_locator` 定位粒度**：当前是信源台账已核要点摘录（182 行），`datapoint.locator_id` 仍保持 NULL，未伪造逐点页码绑定；页码级精确定位留待后续数据治理专项。
2. **字段命名兼容债**：`os_view.js` 月度序列键名 `y25`/`y26` 为历史命名，内部已按动态年份取值，留待后续统一改语义键名。
3. **ETL 种子仍读历史 JS 数据文件**：`build_db.py` 的初始数据播种仍从历史结构化数据文件构建 `al.db`（一次性 ETL），但页面导出 `build_os_view.py` 已零读取 JS 模板；`verify_step3` 总览个别基线检查按当前年按钮值 fail-closed 设计，跨年滚动时已在 Phase 2 回归测试覆盖。
4. **`region.js` 退役时机**：按方案 A 保守保留旧 `region.js` 作为线上回滚兜底，不急于删除；待 Phase 4 稳定运行观察期结束后再归档。
5. **Phase 4 范围**：外链 HTTP 巡检脚本（`check_source_links.py`，401/403 只标需人工复核）、更多极端数据变异测试、README 与改版总记录更新。
