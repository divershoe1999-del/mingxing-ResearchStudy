# 数据库子项目 · 电解铝

**定位**：数据源认知的外部化 —— 不是资料仓库，是为「自主估算对照」练习服务的指标字典 + 数据点库。
**当前状态**（2026-12-28 更新）：SQLite `al.db` 已建成并落数（七个海外子页 `[reg:xxx]` 标记数据点合计 289 条：欧洲 55、GCC 49、亚洲除中 47、北美洲 32（复核修订）、南美洲 42（复核修订）、非洲 35（复核修订）、大洋洲 29（复核修订），全部 `primary & usable=1`）；国内页已将年度与月度合并为「01 整体层面」（下分「年度」「月度」子标题，各左右并排产能/产量图），主图产能采用 Wind ALD 在产产能连续序列，ALD 官网运行产能作旁证提示；海外模块已用 IAI 官方月度原铝产量（至 2026-11）、**分地区年度产量（2019—2026\*，七地理区域 + 未报告估计列）**与公司一手公告补齐落库；海外七地区子页**欧洲、GCC 海湾六国、亚洲（除中国/GCC）、北美洲、南美洲、非洲、大洋洲已全部按一手公开数据做成国家整合图表＋影响表并落库（链接追溯、不存大原件）**。2026-12-28 起全站改为 **4 入口信息架构**（架构树 / 电解铝 / 上游 / 行业和公司），新增价格页、上游页、行业和公司页的版式骨架（数值全部留空待录入，不填假数）。

## 目录

```
数据库/
  al.db             ★ SQLite 数据库（2026-12-29 第二步规则层后：node 37 / metric 105 / source 186 / datapoint 1718，其中 usable=1 共 1652、secondary & usable=1 为 0、v_untraced 65；estimate 4；viewpoint 1 且 support_dp 已关联真实数据点；海外 19 个可空维度列与 fact_key 跨指标唯一）
  schema.sql        SQLite 建表（node / metric / source / datapoint / estimate / viewpoint；datapoint 新增 19 个可空维度列、ux_datapoint_fact_key 唯一索引与产品形态/时间边界/ytd 三组触发器）
  os_rules.sql      由 scripts/os_rule_views.py 自动生成的 10 个海外 SQL 规则视图与质量门禁视图
  data/raw/         官方接口原始 JSON/CSV、年鉴 JPG 原图、IAI 全量导出 CSV/XLSX、South32 PDF 与世界海陆轮廓 land-110m.json 存档（不入网页直读）
  scripts/
    fetch_nbs_monthly.py     一键从统计局新版官方接口拉原铝月度序列（Python 直连，无需登录）
    fetch_iai.py             一键从 IAI 官方图表导出接口拉全量原铝月度数据并重建 web/data/os.js（含区域同比分解、分地区年度产量与闭合校验；--offline 从本地原始 CSV 重建）
    build_world_outline.py   从自然海陆轮廓 TopoJSON 生成 Robinson 投影（中央经线 155°E，大西洋切割不切南美；1200×620 大画布）SVG 路径常量 web/data/world_outline.js（含 8 个区域锚点含中国）
    build_region_pages.py    生成海外七个地区的子页面骨架 web/os/*.html
    build_gcc_data.py        从 IAI 官方 CSV 与已核一手来源生成 GCC 国家整合数据、影响表并写回 regions.js 的 gcc（同时更新 data/raw/gcc/source_register.json）
    build_asia_data.py       从 IAI 官方 CSV 与已核一手来源生成亚洲除中复核修订数据并写回 regions.js 的 asiaExCn
    build_south_america_data.py 从 IAI 官方 CSV 与已核一手来源生成南美洲数据、影响表与信源台账并写回 regions.js 的 southAmerica
    build_south_america_review.py 南美复核修订版（独立重核原文与 USGS 2024 矿产年鉴，只替换 southAmerica 并更新其台账）
    build_africa_data.py     从 IAI 官方 CSV 与已核一手来源生成非洲数据、影响表与信源台账并写回 regions.js 的 africa
    build_oceania_data.py    从 IAI 官方 CSV 与已核一手来源生成大洋洲数据、影响表与信源台账并写回 regions.js 的 oceania（Hy 初稿，保留未动）
    build_northAmerica_review.py 北美洲独立复核修订版（21 个一手 URL、落库 32 条，只替换 northAmerica 并更新其台账）
    build_africa_review.py     非洲独立复核修订版（19 个一手 URL、落库 35 条，补 Mozal 停保柱与 USGS 五国年鉴产量）
    build_oceania_review.py    大洋洲独立复核修订版（14 个一手 URL、落库 29 条，国家柱补 Boyne、去 USGS 150 重复与全球 338 污染）
    _region_review_common.py  复核脚本公共校验模块（HTML id 子集断言、URL 台账与页面严格相等、图例色段对应、去 Markdown 星号、其余六区逐键不变比对）
    build_xueqiu_cost_audit.py 雪球《电解铝企业成本对比》5 图逐项核查数据生成器（输出 data/raw/xueqiuCost/audit_data.json 与 web/data/cost_audit.js，同源）
    build_db.py              由 schema.sql + 网页 TOPICS + cn.js / os.js + os/data/regions.js + data/raw/xueqiuCost/audit_data.json 重建 al.db（4j 段同源落库分地区子页、4k 段落库雪球核查与一手锚点，含触发器与二手纪律测试）
    audit_overseas_consistency.py 只读跨页同源与口径审计（mode=ro 开库，不改库不改页面；输出 data/overseas_audit_result.json，报告见《海外供给跨页同源与口径审计报告.md》）
    os_rule_helpers.py         第二步规则辅助：curOut 产品形态/权益/USGS MCS 与 MYB 分流、规范时间 period/period_start/end 解析（unspecified 不编日期）
    os_rule_views.py           生成 v_os_iai_monthly(_yoy) / v_os_iai_period / v_os_cap_impact_summary / v_os_cap_stack / v_os_usgs_compare 与质量门禁视图
    build_os_view.py           第三步单源视图导出器（mode=ro 读 al.db 生成 web/data/os_view.js；数值全部来自表正式列与 v_os_* 视图，支持 --db/--out 供变异测试）
    rebuild_overseas_pipeline.py 海外一键构建流水线：build_db.py → build_os_view.py → verify_web.js（顺序固定，改库后必须跑此脚本刷新页面数据）
    verify_step3_single_source.py 第三步单源验证：不加载 os.js/regions.js 渲染页面直接与 SQL 对拍、跨页加总闭合与临时库变异测试
    verify_os_rule_layer.py    第二步独立验证（SQL 门禁、国内快照零回归、真实 region.js 双渲染与 regions.js 逐行比对、临时副本触发器 INSERT/UPDATE 实测）
    verify_web.js            Node 模拟 DOM 校验全部 13 个 HTML 页（含新骨架页三种公司视图、未知 hash 回退、全站 4 入口导航一致性、SVG 边界与年份切换）
    update_cn_js.py       一次性迁移脚本（已执行）
  web/
    index.html      架构树与指标字典（TOPICS 27 主题 / 93 指标，含 4 个成本核查指标；默认「产业链优先」视图，可切区域/供需优先；右侧面板显示 al.db 真实数据点计数与对应页面直达链接；另有 8 个分地区通用指标在库内 metric 表登记，合计 101）
    cn.html         「电解铝」二级页·国内供给（紧凑版）—— 01 整体层面（下分「年度」左年末产能/右年度产量、「月度」左 Wind ALD 在产/右统计局产量两子标题）；02 天花板与政策并排；03 待补齐缺口；04 留痕存档；宽表与二手留痕折叠（含雪球成本拆分逐项核查折叠区）
    os.html         「电解铝」二级页·海外供给（IAI 版）—— 00 分地区年度产量·世界轮廓分布图与排序（2019—2026*，可切换年份）+ 分地区子页入口；01 海外年度/月度产量并排；02 GCC与非洲冲击曲线 + 区域同比增减分解并排；03 公司一手公告与复产进度卡；04 口径与剩余缺口
    os/             海外七个地区子页面（europe / gcc / asiaExCn / northAmerica / southAmerica / africa / oceania）
      region.js     七页共用渲染器（KPI 卡、国家/产能堆叠图、IAI 月度柱线图、事件时间线、来源链接墙 + 折叠核对表）
      data/regions.js 七地区单一数据源（现有产能、现有产量、计划产能、计划产量、新闻事件；欧洲、GCC、亚洲除中、北美洲、南美洲、非洲、大洋洲均已落库）
    price.html      「电解铝」二级页·价格与价差（骨架：期货 / 现货与升贴水 / 内外比价与进口盈亏三组对照 + 口径纪律，图位占位待接 Wind 序列）
    upstream.html   上游轻量支撑页（骨架：01 氧化铝、02 铝土矿各左右双卡 + 折叠口径，03 专题展开触发条件，体现详略分层）
    company.html    行业和公司页（行业格局聚合视图 + 横向对比总表 + 勾选多家并排对比 + hash 路由单公司 7 节档案，如 company.html#hongqiao；支持本地双击与收藏定位）
    style.css       共享样式（含 .grid.cols2、details.fold、.alsub 电解铝二级栏、.ph 图位占位、.co-* 公司页布局）
    data/companies.js 公司档案单一数据源（骨架 8 家候选公司，数值全为 null 待录入；以后加公司只在此追加对象）
    data/metric_stats.js 由 build_db.py 自动生成的 al.db 各指标数据点计数（供架构树右侧显示，勿手改）
    data/os_view.js      ★ 第三步起海外总览 os.html 与 7 个子页唯一数据源（window.OS_VIEW_DATA，由 build_os_view.py 从 al.db 导出；页面不再加载 os.js / regions.js）
    data/cost_audit.js   由 build_xueqiu_cost_audit.py 生成的雪球成本拆分逐项核查展示数据（与 data/raw/xueqiuCost/audit_data.json 同源）
    data/cn.js      国内模块单一数据源
    data/os.js      海外模块单一数据源（由 scripts/fetch_iai.py 自动生成，勿手改数值；regionalAnnual 每行另含 china 字段供世界地图中国气泡）
    data/world_outline.js  世界自然海陆轮廓 SVG 路径与七区域锚点（由 build_world_outline.py 生成，勿手改）
```

网页为纯静态，双击即可打开，**无任何外部依赖**（不用 CDN、不用构建）。
国内数据集中在 `data/cn.js`，海外总览集中在 `data/os.js`（由 `fetch_iai.py` 生成）、世界轮廓在 `data/world_outline.js`（由 `build_world_outline.py` 生成）、七地区子页集中在 `os/data/regions.js`；网页与 `al.db` 通过 `scripts/build_db.py` 保持一致。

## ★ 统计局「国家数据」403 的真相与新版取数方式（2026-12-23 实测）

- **旧链接 403 不是网络/权限问题，而是旧页面被官方下线**：`https://data.stats.gov.cn/easyquery.htm?...` 与 `search.htm` 均返回 403，错误页明确写 **`reason:UrlACL`**（URL 访问控制规则拦截），本机真实浏览器（WebBridge 控制 Chrome/Edge）打开同样返回 403。**不必再让用户去手动试旧链接。**
- **新版入口（实测 HTTP 200）**：
  - 月度页面：`https://data.stats.gov.cn/dg/website/page.html#/pc/national/monthData`
  - 年度页面：`https://data.stats.gov.cn/dg/website/page.html#/pc/national/yearData`
  - 指标树接口：`GET /dg/website/publicrelease/web/external/new/queryIndexTreeAsync?pid={_id}&code=1`（根 `pid=` 返回月度数据根，`_id='fc982599aa684be7969d7b90b1bd0e84'`）
  - 指标列表：`GET /dg/website/publicrelease/web/external/new/queryIndicatorsByCid?cid={目录_id}&dt=&name=`
  - 取数接口：`POST /dg/website/publicrelease/web/external/stream/esData`（JSON body：`cid`、4 个 `indicatorIds`、`das:[{text:'全国',value:'000000000000'}]`、`showType:'1'`、`rootId:'fc982599aa684be7969d7b90b1bd0e84'`、`dts` 为月份代码数组如 `['202501MM',...]`，传 `''` 则默认最近 13 个月）
  - 原铝（电解铝）月度目录 `cid = '15465b9b175846818afa78afc202970a'`，4 个指标 ID 与 `dts` 写法已封装在 `scripts/fetch_nbs_monthly.py`。

## 已补齐与更正的核心结论（2026-12-23）

1. **4,501.55 出处已查明**：《中国统计年鉴 2026》表 13-12 原图原铝 2024=4,400.46、2025=**4,501.55**（华创即取年鉴口径）。2025 年产量三个官方值并存：月报正文整数 **4,502**、月度库累计 **4,501.6**（快报初步口径）、年鉴 **4,501.55**（年度核实口径）。2023 年鉴 4,197.97 vs 月报 4,159.4 差 38.57 亦同因。
2. **月度一位小数序列已升 `primary`**：直接取自统计局新版 `esData` 接口（2023-01—2026-11）。官方 1、2 月当期值返回**空字符串**（仅发 1—2 月累计 731.8 / 753.4），世铝网的 365.9 / 376.7 系第三方均分，已剔除；其余月份与原转引 100% 吻合。
3. **2025 年末生产能力已补**：此前误判「2026 年底看不到 2025 年产能」——《中国统计年鉴 2026》已上线，表 13-15 给出 **2025 = 4,776.24 万吨**（2024 = 4,735.74）。官方年末产能序列现为 2016—2025 共 10 年。
4. **月度产能有了可用一手序列**：从 Wind EDB 提取 **ALD 在产产能**（`S5809465`，上游阿拉丁 ALD，属 `primary`）2025-01—2026-11 共 23 个月，作国内月度产能主图（01 整体层面 · 月度左图）；注意它是「在产产能」，与 SMM「运行产能」不同（2026-09 ALD 在产 4,540.6 vs 中信建投转引 ALD 4,548）。SMM 运行产能与 99.77% 利用率仍未追溯，继续留禁用区。


## IAI 海外模块取数方式与核心结论（2026-12-23）

- **官方接口**：IAI 官网图表插件 `alvis`，API 基址 `https://alvis.international-aluminium.org/api`，请求头 `X-AUTH-TOKEN`（页面公开的读取 token）。
  - 元数据：`GET /publication/?publication=primary-aluminium-production`（单位确认在 `charts.summary.items[].suffix = "kt"`，千吨；除以 10 为万吨）。
  - 全量导出：`GET /publication/primary-aluminium-production/export/?filter={"format":"csv","allData":true}`（URL 编码 JSON），返回 base64 的 CSV/XLSX。
- **海外口径**：海外 = IAI 非中国各区域列之和 + `Estimated Unreported to IAI` 列（IAI 内部等价于全球 − IAI 中国估计）。
  - 区域口径注意：① 2025-01 起 IAI 将西中欧与俄东欧合并为 `Europe (inc Russia)`（两老列归零），跨年用可比拼接；② GCC 自 2010 年起从 `Asia (ex China)` 单列，二者相加不重复；③ IAI `China (Estimated)` 为估计值（2025 年月加总 4,421.9 万吨，比统计局 4,501.6 低 79.7 万吨），**绝不能用 IAI 全球减统计局产量来算海外**。
- **2026 年供给冲击拆解（本库按 IAI 月值计算，闭合）**：2026 年 1—11 月海外产量 **2,567.8 万吨（同比 −5.8%）**，较上年同期少 **159.0 万吨**。分区域：GCC **−170.6 万吨**（−30.3%）、非洲 **−40.0 万吨**（−27.1%），被欧洲可比（+38.2）、亚洲除中/GCC（+11.1）等部分抵消。
- **公司一手出处**：Mozal（莫桑比克）2026-03-15 进入维护停产（South32 2026-03-16 ASX 公告 PDF，电价协议未达成）→ 对应非洲下移；EGA Al Taweelah 2026-03-28 停产（EGA 官方新闻稿），槽数重启比例 18%（8/12）→ 50%（10/21）→ 61%（11/12）→ 75%（12/01，987/1,262 台），公司指引 2027Q1 完成全部重启（已入 `viewpoint` 表，标明槽数重启率 ≠ 产量恢复率）。

## 海外分地区子页面（欧洲、GCC、亚洲除中、北美洲、南美洲、非洲、大洋洲全部落库，2026-12-28）

- **划分**：严格对应 IAI 七个地理区域列 —— 欧洲（含俄罗斯，可比）、GCC 海湾六国、亚洲（除中国，不含 GCC）、北美洲、南美洲、非洲、大洋洲。IAI「未报告产量估计」非地理列、中国属国内模块，均不设子页。
- **每页结构**：KPI 卡 + 现有产能按国家堆叠图 + IAI 月度柱线同比图与 USGS 对照图 + 规划分级图与区域专属成本/进度图 + 规划建设或减少产能影响表（数字列纯数值、按性质小计）+ 事件时间线卡片 + 来源链接墙；行式明细表收进 `<details>` 折叠区供核对；口径要点放在各图正下方，颜色含义用色块图例表示。
- **落库方式**：七页共用 `web/os/data/regions.js` 单一数据源与 `web/os/region.js` 渲染器；每条数据须附机构/口径/时点/链接，并通过 `data/raw/<region>/source_register.json`（欧洲 `europe/`、GCC `gcc/`、亚洲除中 `asiaExCn/`、北美 `northAmerica/`、南美 `southAmerica/`、非洲 `africa/`、大洋洲 `oceania/`）登记来源元数据，由 `build_db.py` 4j 段同源写入 `al.db`。**链接追溯模式**：不保留大体积原始文件副本，保存官方/公司原文链接与关键数值摘录即可核对。
- **GCC 重做与落库（2026-12-25 定稿，重做修正了初版把产量当产能、色段为 0、2025 同比留空等问题）**：① 产能按 5 个有原铝厂的国家整合（科威特无原铝厂，IAI `Gulf Cooperation Council` 列按官网 Includes 表也只含巴林、阿曼、卡塔尔、沙特、阿联酋五国）：阿联酋约 250（Jebel Ali 100 在产 + Al Taweelah 150 复产爬坡中）、巴林 162.3（官方总生产产能 1,623,000 MT/年，L1–3 占 19% 折算 30.84）、沙特 78（MAC 原铝 78 万吨/年）、卡塔尔 64.8（铭牌，约 70% 负荷）、阿曼 39.5（设计基数，官网当前另述 >40）；五国色段加总严格等于柱长（合计约 594.6，口径差异已在图下注明）。② 产量：IAI GCC 2025 年 615.9 万吨（−2.9%）、2026 年 1—11 月 393.2 万吨（−30.3%，少 170.6 万吨）、11 月 36.8 万吨（为 1 月的 73.7%）；月度图补齐 2025 各月同比（−6.7% 至 −1.9%）并支持全负同比右轴；Alba 2026 Q2 净成品 155,469 MT（−61%）、9M 709,395 MT（−41%），说明冲击超出 L1–3；Ma’aden Q3 原铝 250 kmt（+2%），全年产量指引 95—102 万吨维持并趋上半区。③ 复产与影响表：Al Taweelah 槽数重启 75%（987/1,262，指引 2027Q1 全部完成）与 E40 条件性上限 +6.7 万吨/年；Qatalum 约 70%（11-25）；影响表 `3月减产冲击时点规模` 小计 −206.76、`条件性新增产能规划` 小计 +6.7，其余未给精确吨数组小计显示「—」。④ USGS 对照只画 MCS 2026 单列的巴林（162/160）与阿联酋（279/270），其余海湾国在 `Other countries` 不拆算。落库 49 条 GCC 子页数据（`caliber` 带 `[reg:gcc]` 前缀）＋来源墙 25 个唯一 URL 全部在 `source` 表中有 primary 记录；复现见 `数据库/GCC查询结果与信源核对记录.md`。
- **亚洲（除中国/GCC）落库（2026-12-25 复核修订定稿，脚本 `scripts/build_asia_data.py` 可复现）**：① 口径边界：IAI `Asia (ex China)` 现行无 ** 报告国仅印度、印尼、哈萨克斯坦、土耳其四国；马来西亚、伊朗、塔吉克（2020 起）、日本等标 ** 未报告，产量进全球 `Estimated Unreported` 单列（该列实测按天数机械填平：2025 与 2026 年 1—11 月均精确等于 2,520 kt，不随 KAI 爬坡跳升），绝不可把 USGS 马来西亚 110 万吨加回 IAI 485.9 万吨。② 产能五国画柱合计 **805.47 万吨/年**（色块图例绿＝常规在产、蓝＝装机内新建调试/爬坡）：印度 464.37（绿 420.87＋蓝 43.5 BALCO 新线）、印尼 **125.4**（INALUM 技改后约 27.4＋蓝段 KAI 50 与 **HCAI 48**——HCAI 为 LME 2026-11-25 公告 26/285 官方 `Annual plant capacity: 480,000mt`，补入原稿漏计）、马来西亚 108（Press Metal IAR 2025）、伊朗 **82.7**（USGS 2024 Iran 年鉴四厂 257,000e+40,000e+230,000e+300,000e t/年）、哈萨克 25（ERG 官网规范链接）；土耳其（Eti 官网 16 万吨为 cast products 非电解）与塔吉克（USGS 表 2 估 10 万吨 e vs 历史设计 51.7 万吨口径冲突）列定性行不画柱。③ 产量：IAI 2025 年 485.9、2026 1—11 月 455.5 万吨（同比 +2.50%，23 个月逐月与官方 CSV 一致）；USGS 印度 420、马来西亚 110（2025e 估计值）；公司口径分列（Vedanta FY26 245.6、BALCO 59.8、Hindalco 出货 135.0 非产量、NALCO 铸造金属 47.2、INALUM 28.0082、伊朗 FY2024 60.4526）。④ 规划与影响表**消除重复加总**：BALCO 43.5 与 KAI 50 已含现有装机，不再当未来新增计入 `planCap` 数值指标；分级图只画未计入现有装机的未来项目（Mempawah 60 与 Aditya 37.4 为蓝、KAI 远期增量 100 与 Vedanta 绿地 300 为橙）。影响表四组独立小计：已动工/已公告扩建（未计现有装机）**97.4**；远期概念/意向 **400**（另 Mahan 评估中记「—」）；装机内新线爬坡 **141.5**（严格＝01 图全部蓝段之和，含 HCAI 48）；减少/受损恢复未披露吨数 **—**（Press Metal 火灾修复）。Vedanta 300 万吨链接更正为官网 2026-03-31 新闻稿（原稿误挂 Q4FY26 季报演示）；Aditya 取分期 37.4（Q2 演示与集团主席致辞一致）并列 BSE 36 万吨。⑤ 右下面板用 `progressBars` 画真实运行/负荷比例（色块图例）：Press Metal 熔融铝/铭牌 98%、BALCO 含新线利用率 60%（均年报原文）、INALUM 年产量/技改后装机 102.2%（本库按官方值算，橙色，横轴动态至 125%）。⑥ 信源独立归档并链接追溯：25 个唯一一手 URL 全部实测可达、全部 `tier=primary`，登记在独立目录 `data/raw/asiaExCn/source_register.json` 与 `verified_web_excerpts.md`（已从 `europe` 目录移出误放的 23 条亚洲记录，欧洲恢复 64 条）；明确排除 UOB 券商 KAI 产量 24.9 万吨，并按 ADRO 9M26 财报附注 10 原文纠正 SMM 把 69,400 吨套保名义量当实物远期销量的误读。`al.db` 亚洲除中 47 条数据点全部带 `[reg:asiaExCn]` 前缀（含定性行，`build_db.py` 漏标 bug 已修）；核对记录见 `数据库/亚洲除中查询结果与信源核对记录.md`。
- **北美洲复核修订落库（2026-12-28 复核定稿，脚本 `scripts/build_northAmerica_review.py`）**：① 口径边界：IAI `North America` = 美国 + 加拿大，无 `**`，墨西哥自 2004-01 归 `South America`；IAI 2025 全年 **393.8**（−1.1%）、2026 1—11 月 **358.2**（−0.64%，11 月 32.3）万吨，与 USGS 2025e 美加 396.0 万吨（66.0+330.0）差 2.2 并列。② 国家整合产能柱：美国 **131.0** = 4 座有产厂铭牌 **79.5**（Massena 13.0 + Warrick 21.5〔内含闲置 5.4 不重复加〕+ Sebree **22.0**〔21.7 是产量非铭牌〕+ Mt. Holly 23.0）+ 全停厂 **51.5**（Hawesville 25.2 + New Madrid 26.3），与 USGS 131.0 闭合；加拿大 **329.6** 逐厂精确加总（Alcoa 三厂 107.8＋Alouette 63.0＋力拓其余 158.8，Bécancour 只计一次）对比 USGS 331.0 差 1.4；**Alouette 官网股东核实为力拓 40%/AMAG 20%/Hydro 20%/Marubeni 13.33%/QUALIUM 6.67%（无 Alcoa）**；ISED 确认全国 9 厂；`opNum` 不强填推算值。③ `curOut` 去 USGS 66/330 双落库重复与 Century 37.8 子母重复，补加拿大 2024 年鉴报告产量 331.496。④ 最新进展：Arvida 老槽 **2026-06 已全部关闭**（Q3 产量 0 kt）、AP60 Q3 产量 22 kt 且满产目标更新至 **2027 年内**；Inola 75 万吨（EGA 60/Century 40）有 10-Q 三项开工先决条件，主体施工初估 2027Q2—2030Q3、满产 2031Q3；Hawesville 2026-02-02 售予 TeraWulf 关联方退出冶炼。⑤ 影响表 5 组小计 **75 / −1 / — / −25.2 / —**（Mt. Holly 5.75 已兑现存量记「—」不重复算新增）；规划图 3 条柱配 3 个图例；右下自算比例 50.4% / 99.7% / Warrick 未限产 74.9%。21 个 primary URL 与台账严格一致，`al.db` 落库 **32 条**（全部 primary & usable=1）；核对记录见 `数据库/北美查询结果与信源核对记录.md` 与 `data/raw/northAmerica/verified_web_excerpts.md`。
- **南美洲复核修订落库（2026-12-28 复核定稿，复核脚本 `scripts/build_south_america_review.py`；Hy 原脚本 `build_south_america_data.py` 保留未动）**：① 口径边界：IAI `South America` = Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela，现行列无 `**` 未报告国（委内瑞拉在报告列内）；USGS MCS 2026 在南美仅单列巴西，`Other countries` 为全球余项（产量 7,000 kt、产能 11,000 kt，非南美合计）。② 国家整合产能图（绿＝正常在产、橙＝非正常运行，仅 2 个有真实色段的图例色块）：**巴西 128.9 万吨/年全部在产**（Alumar 44.7——Alcoa 2026 Q3 10-Q 确认 **2026Q3 完成 268 kt 权益重启、Curtailed 降至 0**，South32 确认季末全部电解槽运行；Albras 46.6——Hydro AR 2025 PDF **p.302** 电解产能 466 kmt、Hydro 51% 全额合并；CBA Salas Fornos 当前 37.6），与 USGS 2025e 年末产能 **128.0** 差 0.9 并列，并注明 USGS 2024 巴西年鉴设施表 `e` 产能（46.0/44.7/44.0）与 CBA 口径差异；Poços de Caldas 经 10-K 脚注确认是铸造厂非冶炼厂不计入。阿根廷 **46.0** 在产（Aluar 460,000 tpa、FY26 利用率 97.9%）。**委内瑞拉 61.0**（新补 USGS 2024 委内瑞拉年鉴设施表：Alcasa 17.0 标 `1 Inactive` + Venalum 44.0；Bauxilum 氧化铝厂 2024-11 焙烧炉故障中断 Venalum 原料，2024 全国原铝产量估计仅 **0.8 万吨（8,000e t）**，全部归非正常运行段、`opNum` 留空）。③ 产量：IAI 2025 全年 **155.1**、2026 1—11 月 **142.2**（+0.28%，11 月 12.9）；公司分列 Albras 44.8、South32 40% 权益 FY26 **14.4** 与 1Q FY27 **4.0**（40 kt，全部槽运行；FY27 权益指引 **140 kt** 入 `planOut` 定性）、Aluar FY26 液态铝 **45.0677**、CBA 3T26 液态铝 **9.4 万吨（94 kt——区分 p.10 的 73 kt 原铝销量）**、USGS 委内瑞拉 2024 **0.8**（e）；USGS 巴西 120.0 只经 `usgsCompare` 落库一次。④ 规划与影响表：只计 CBA Salas Fornos **376→430 ktpa（+5.4，条件性扩建）**一次（p.26 Sala Forno 1 +50 ktpa 重叠不重复加，p.25 的 +30 ktpa 已于 2022 完成）；影响表 4 组小计 **+5.4 / — / — / —**（7 条数据行：条件性扩建 1、Alumar 已兑现存量复产 1、Alcoa–South32 股权变更 1、CBA 股权变更 1、政策与原料/电力约束 3）。⑤ 右下比例图（3 条色块图例）：Aluar FY26 利用率 **97.9%**（官方）、Alcoa Alumar 权益未限产比例 **100%**（Q3 末 Curtailed=0 本库自算）、Albras 2025 产量/电解产能 **96.1%**（本库自算）；电力成本补 CBA 3T26 自发电均价 **R$112/MWh**、外购合同均价 **R$381/MWh**、不含折旧现金成本 **US$2,018/t（R$10,375/t）** 与含折旧总成本 **R$11,845/t**；更正 Aluar 风电 **582 MW 于 2026-08 投产**（非 FY2026 内）、补 Futaleufú 水电特许权延至最长 **2026-12-15**（Resolución 130/2026）；CBA 股权交易签约日更正为 **2026-01-29** 且截至 **2026-11-04** 官方报告仍未交割；Hydro 年报发布日更正为 **2026-02-13**。⑥ 信源与落库：页面引用与台账 `data/raw/southAmerica/source_register.json` 严格同为 **22 个唯一 URL**（全部 `tier=primary`，South32 改用官网 PDF/新闻页替代 LSE 声明门链接）；`al.db` 南美 `[reg:southAmerica]` 数据点由 29 条更新为 **42 条**（全部 primary & usable=1）；`southAmerica.html` 静态欧洲模板残留已清理；核对记录见 `数据库/南美洲查询结果与信源核对记录.md`。
- **非洲复核修订落库（2026-12-28 复核定稿，脚本 `scripts/build_africa_review.py`；Hy 原脚本 `build_africa_data.py` 保留未动）**：① 口径边界：IAI `Africa` 含喀麦隆、埃及、加纳、莫桑比克、尼日利亚、南非六国（无 `**`）；USGS MCS 2026 未单列任何非洲国家，`usgsCompare:[]` 保持空态不反推全球余项；补用 **USGS 2024 分国矿产年鉴**（2026-08 出版）五国产量与设施锚点。② 国家产能柱 5 国有柱＋尼日利亚定性行：南非 **72.0**（官网 720kt，USGS 72.6 并列）、埃及 **32.0**（剔除 3.0 再生铝）、莫桑比克 **58.0** 全部橙段停保（USGS 580,000 t 与 South32 AGM 备忘录约 580kt 双确认，**2026-03-15** care and maintenance）、加纳 **20.0** 与喀麦隆 **10.0** 用原生 `capUnsplitLabel`「低负荷运行（官方未披露精确在产吨数）」色块（VALCO 活跃槽 127→约 90 台据 GIADEC 2026-08-21 公告）；尼日利亚 USGS 年鉴全文 0 铝条目故 `builtNum:null` 不画柱。③ 产量：IAI 2025 **161.5**、2026 1—11 **107.8**（**−27.06%**，3 月 11.2→4 月 9.0 断崖对应 Mozal 停产，11 月 8.6／−35.3%）；USGS 2024 五国合计 **157.74**（72.3/51.18/30.0e/1.4e/2.86）与 IAI 2024 的 157.6 仅差 0.14 万吨；Hillside FY26 **71.7**（100% 厂级）与 Mozal **24.8**（63.7% 权益）分列；**Hillside FY27 指引 72.0 从实际产量移入 `planOut`**。④ 费用/交易：Mozal 停保一次性约 US$60M、年维护 US$5M（区别于季报 US$33M 重组+US$89M 存货核销），股权 63.7/32.4/3.9；Alcoa 收购 South32 铝资产已于 **2026-10-15 股东批准**、预计 **2027H1 交割**（不含 Mozal，Bayside 冶炼 2014 已停炼）。⑤ 影响表 3 组小计 **−58 / — / —**；`planBars/planLegend` 空态并清 HTML 静态假图例；右下比例 99.6%（Hillside 717/720）/ 103%（Mozal 指引达成率）/ 7.0%（VALCO USGS e 值比）。19 个 primary URL（剔除 LSE 声明门链接）落库 **35 条**（全部 primary & usable=1）；核对记录见 `数据库/非洲查询结果与信源核对记录.md` 与 `data/raw/africa/verified_web_excerpts.md`。
- **大洋洲复核修订落库（2026-12-28 复核定稿，脚本 `scripts/build_oceania_review.py`；Hy 原脚本 `build_oceania_data.py` 保留未动）**：① 口径：IAI `Oceania = Australia, New Zealand`；USGS MCS 2026 仅单列澳大利亚（2025e 150.0 / 产能 173.0），新西兰进全球余项不反推但引 USGS 新年鉴 2024 报告产量。② 国家柱整合为 **澳大利亚 172.7**（Tomago 59.0 + Boyne **58.4** + Portland 35.8 + Bell Bay **19.5**，前三项及 Bell Bay 取力拓 20-F 设施表 100% 精确值、Portland 取 Alcoa 10-K；补回 Hy 漏掉的第二大厂 Boyne，与 USGS 173.0 差 0.3）与 **新西兰 36.0**（在产约 33.0＋Line 4 闲置约 3.0；20-F 32.3 与 USGS 35.0e 口径并列）。③ 产量：IAI 2025 **187.8**、2026 1—11 **175.8**（+2.45%）；`curOut` 用力拓澳三厂合计 **126.8**（不子母重复）、NZAS 31.5（20-F）、USGS 2024 澳 **157.5895** 与新 **29.0**；**剔除 USGS 150.0 双落库重复与力拓全球权益 338.0 污染**。④ 右下比例（`origin='tool'` 自算）：Boyne 86.3%（504/584）、Portland Alcoa 权益未限产 **93.9%**（(197−12)/197，权益闲置降至 12 kt，替代旧 85.8%）、NZAS 97.5%（315/323，note 注 360 分母则约 87.5%）。⑤ 规划只画 Tiwai Line 4 **+3.0**（3.5 年 50 MW／冬季 25 MW 过渡协议，2027-10 启动、2027-12 满产，长期 PPA 在谈），`planLegend` 只留 1 蓝例；影响表 3 组小计 **3 / — / —**。⑥ 修复 Bell Bay 缺连字符导致的 **404** 链接（Hydro Tasmania 供至 2031-12-31），补 Portland 587 MW 互换与 Tomago/Boyne PPA，删去 NZAS 页未核到的 572 MW 数字。14 个 primary URL 落库 **29 条**（全部 primary & usable=1）；核对记录见 `数据库/大洋洲查询结果与信源核对记录.md` 与 `data/raw/oceania/verified_web_excerpts.md`。
- **七区复核通用纪律补丁（2026-12-28 北美/非洲/大洋洲复核发现）**：① `region.js` 按 `Object.keys(texts)` 用 `$(id).textContent` 覆盖，若 `texts` 写 HTML 不存在的假 id（如 `monthChartTitle`）会静默失败，导致页面真显示 HTML 静态骨架里的「欧洲」标题，而 `verify_web.js` 只查坐标会漏报——复核脚本已强制断言 `set(texts) <= HTML 真实 15 个 id` 并直接清理 HTML 静态标题与 `aria-label`；② `region.js` 用纯文本渲染不解析 Markdown `**`，所有显示字符串禁止带字面 `**`；③ `usgsCompare` 与 `curOut` 均落 `output` 指标，同一 USGS 产量只能放一处，公司子项与合计不得同列，集团全球产量与来年产量指引（入 `planOut`）不得混入区域实际产量；④ `planLegend` 为空或色段全零时渲染器保留 HTML 静态图例，必须同步清空 HTML 静态图例；⑤ `build_db.py` 重建后七区 `[reg:xxx]` 合计 289 条全部 `primary & usable=1`（区域共享指标下另有 1 条欧洲欧盟口径定性记录未带 `[reg:]` 前缀），全库 `secondary & usable=1 = 0`（66 条 secondary 均 `usable=0` 留痕），触发器实测拦截未追溯二手 `usable=1`。
- **复现（2026-12-29 第三步起新规则）**：页面只读 `web/data/os_view.js`（不再加载 `os.js` / `regions.js`），标准复现一键命令为 `python 数据库/scripts/rebuild_overseas_pipeline.py`（依次执行 `build_db.py` → `build_os_view.py` → `verify_web.js`），单源与改库变异测试再跑 `python 数据库/scripts/verify_step3_single_source.py`。详见《海外前端单源视图切换（第三步）记录.md》。

- **雪球电解铝成本拆分逐项核查落库（2026-12-28，脚本 `scripts/build_xueqiu_cost_audit.py` 可复现）**：① 来源判定：雪球原帖《铝产业链笔记---电解铝企业成本对比》（2023-01-06，用户 `modest_`）与 5 张成本结构图均无出处、无参数时点、无公式，5 图统一水印 `JM1184632`；公开检索未能定位原始研报，判定为**未追溯的疑似券商测算模型**，5 家公司 58 条分项/总成本数据点全部 `tier=secondary`、`usable=0` 留痕，进 `v_untraced`，不进可用图表、结论与估算输入。② 算术验算：中国铝业分项小计之和 15632 vs 图列完全成本 15852（差 +220，唯一显著不自洽且未列平均运费）；宏桥 15755 vs 15754、神火云南 15302 vs 15301、神火新疆 13060 vs 13059、天山 13846 vs 13845 均为 ±1 舍入；云铝/神火两基地/天山「完全成本 + 平均运费 = 总成本」闭合；神火综合成本 14126 反解需云南权重约 25.35%，与 2022 年云南 90/新疆 80 万吨产能结构不符，不可复现。③ 一手锚点：13 条官方技术系数（青铜峡铝业环评实测与设计值、工信部规范条件、克拉玛依管委会 0.46 毛耗）与 17 条 2022 年报法定披露（中铝/宏桥/云铝/神火/天山）全部 `usable=1`；其中区分氟化盐≠纯氟化铝、阳极毛耗 0.46≠净耗 0.410、直流电耗 13025≠综合交流电耗 13445。④ 本库自算 4 条单吨营业成本入 `estimate` 表（中铝 17,629.85、宏桥 15,211.67、神火 12,739.06、天山 13,435.97 元/吨；云铝年报未单列电解铝销量，不倒推）；分子分母均为年报一手值且不含期间费用与税金。⑤ 页面：国内供给页 `cn.html#sec-xq-cost` 默认折叠「二手禁用留痕」区展示 7 张核对表与 16 条来源墙；行业和公司页 `company.html` 第三方估算区加跳转提示。核对记录见 `数据库/雪球电解铝成本拆分核对记录.md`。

## 分地区年度产量与世界分布图（2026-12-28 按 Q 最新要求改版：含中国 + 放大通栏 + 可拖动时间轴）

- **中国纳入世界大图（2026-12-28 11:09 Q 明确指示，覆盖此前“图上不含中国”约定）**：`os.js` 的 `regionalAnnual.rows` 每行新增独立的 `china` 字段（`v` = IAI `China (Estimated)` 月度加总、`yoy` 同长度区间同比、`shareWorld` 占全球比重、`nbs` 统计局月度库官方参照值〔2021—2026 有值〕）与 `worldV` / `worldYoy` 全球字段；原 `row.v` 与 `row.regions`（海外七地理区 + 未报告估计八列）完全不变，海外八列闭合不变，且每年 `china.v + row.v = worldV` 严格相等（已实测闭合差 0.00）。中国气泡用 IAI 中国估计而非统计局值的原因：同图其他区域全是 IAI 月度列，统一口径才能满足全球闭合；统计局官方值（如 2025 年 4,501.6 万吨 vs IAI 4,421.9 万吨）在地图下方「中国与海外同口径对照」卡片并列展示。
- **地图放大与底图修正**：`os.html` 00 节世界地图改为通栏大图面板，`<svg id="chartOsWorld" viewBox="0 0 1200 620">`（渲染宽度约为旧版半栏图的两倍）；`build_world_outline.py` 画布改为 `1200×620`（`SCALE_X=3.24`、`SCALE_Y=285`），中央经线由 130°E 调为 **155°E**，使左右切割线落在大西洋开阔洋面 25°W，修复了旧版切割线穿过巴西东部导致南美轮廓右端被裁的问题，同时修复经线只按原始 [-180,180] 经度绘制导致右半球缺经线的 bug；锚点共 8 个（新增 `china`），中国、非洲（24°E,8°N）、亚洲除中（印度腹地 79°E,22°N）等气泡中心均经红点投影诊断与截图确认落在对应陆地内部。底图仍只用 Natural Earth 公共领域 `land` 自然海岸线、**不绘国界**。
- **可拖动年度时间轴与平滑过渡**：00 节顶部改为时间轴面板——`#osGeoYearRange` 滑块（`min=0, max=7, step=1` 对应 `2019—2026*`），监听 `input` 事件拖动过程中即时切换；保留 `#osGeoYearSeg` 可点击年份刻度（与滑块位置、大字号年份 `#osGeoBigYear`、左上角/中上方 HUD 同步），另加 `#osGeoPlayBtn` 自动播放（950ms/步演示 2019—2026*，到底自动停止，手动拖动或点刻度自动停止播放）。拖动时 `drawOsWorld()` 在真实浏览器中复用已有 `<circle>`/`<text>` 节点改属性（配合 CSS `transition: r .24s ease-out`），实现气泡半径平滑变化；下方 `osGeoSummary`、`tblOsGeoAnnual`（新增中国(IAI)列与 IAI 全球列）、下方左侧海外排序图（8 条横条：海外七区 + 未报告估计，2026-12-28 13:07 Q 要求中国不排进排序图）同步刷新，右侧改为占比环形饼图 `#chartOsGeoPie`（含中国琥珀色扇区、海外七区分类色扇区及灰色未报告估计扇区，合计 100% 占 IAI 全球比重，图例行显示产量/占比/同比，下方 `osGeoCnCard` 保留当年统计局官方产量参照小注）；`verify_web.js` 已断言排序图不含中国且饼图含中国。
- **颜色与图例**：中国为琥珀色气泡（`#e8912d`，图例单列“中国（IAI 中国估计列）”），海外七区仍为青绿色阶（按海外七区内部 min/max 分档，不被中国体量压白），标签第二行显示 `占海外/占全球比重 ｜ 同比`（红增绿减）。半径公式统一 `r = 6 + 0.7√产量`。
- **校验**：`scripts/verify_web.js` 除原有 8 个年份按钮点击测试外，新增对中国气泡存在性与 `#osGeoYearRange` 全部 8 个档位 `input` 事件遍历的 SVG 边界 / NaN 断言。复现：`python 数据库/scripts/fetch_iai.py --offline` → `python 数据库/scripts/build_world_outline.py` → `python 数据库/scripts/build_db.py` → `node 数据库/scripts/verify_web.js`（13 页全部 PASS，已用无头 Edge 对 2019 / 2025 / 2026* 多时点截图人工验收）。

## 网站信息架构与骨架约定（2026-12-28）

1. **顶栏 4 个入口**（固定命名，不加修饰词）：`架构树` / `电解铝` / `上游` / `行业和公司`。
   - 「电解铝」下设二级标签：`国内供给`（cn.html）｜`海外供给`（os.html，含 7 个分地区子页，顶部保留分地区栏）｜`价格与价差`（price.html）。原 cn.html 与 os.html 内容与图表代码零改动。
   - 「上游」（upstream.html）为**轻量支撑层**：铝土矿与氧化铝合在一页，详略靠「默认速览 + 折叠口径 + 冲击触发再展开专题」控制。
   - 「行业和公司」（company.html）为**深度档案层**：行业格局（集中度、分省、电力、氧化铝自给）是公司产能的聚合视角，放顶部与对比总表共用底数；单公司档案用 `#公司key` 切换 7 节固定模板（概况股权 / 分基地产能 / 产量 / 成本与配套 / 财务分红 / 在建项目 / 口径与原始链接），成本「公司披露」与「券商测算」分栏展示。
2. **骨架阶段纪律**：价格与上游图位为占位框，公司数值在 `data/companies.js` 全部为 `null`（显示「待录入」），不以假数充数；架构树新增 5 个自建主题、15 个新指标 ID（铝土矿 7、氧化铝 5、行业格局 3）仅作指标字典（definition/why/caliber_risk/src 齐全），`datapoint` 为 0；氧化铝现货价沿用已有 `cn.supply.cost.alumina`，价格沿用 `gl.price`，不重复建 ID。
3. **后续正式录数时的落库计划**：价格序列优先走 Wind EDB（记录 Wind 代码，`tier='primary'`）；公司数据录入时新建 `company` 维度表，并给 `datapoint` 增加可空 `company_id`（或专用公司明细表），使对比总表与单公司档案读同一底数，避免为每家公司建一套指标 ID。

## 三项已定决策（2026-12-23）

1. 存储：**SQLite**
2. 网页：**本地静态 HTML**，不上云不发布 —— 会涉及多轮修改，本地方便改
3. 录入：**对话中由 AI 落库**；**每条数据来源必须附链接**

## ★ 来源纪律（2026-12-23 用户定，强制）

**券商研报不能直接引用，必须追溯到原始数据来源才能用。**

| 层级 | 包含 | 可否引用 |
|---|---|---|
| **一手 `primary`** | 统计局 / 工信部 / 发改委、交易所、公司公告、SMM / ALD / 安泰科**原始序列**、Wind / iFinD | ✅ 可直接引用 |
| **二手 `secondary`** | 券商研报、期货公司周报、媒体报道、协会讲话转述、研报里「引 SMM」那句话 | ❌ 只能当线索 |

二手来源的数值**可以入库留痕**（`usable=0` + `unverified` 写明原因），
但**不进图表、不进结论、不参与估算输入**，直到追溯到一手来源。

追溯动作 = 填 `source.upstream_url` + `traced_on`；填完才能把 `usable` 置 1。
schema 用触发器强制：`tier='secondary'` 且 `upstream_url IS NULL` 时，
INSERT / UPDATE `usable=1` 直接 ABORT。视图 `v_untraced` 是待追溯作业清单。

**当前影响**：国内月度产能主图用 Wind `S5809465` ALD 在产产能一手序列（连续、完整）；
ALD 官网月度文章免费预览「运行产能 / 建成产能」另有 2026 年 9 个月一手值入库（`usable=1`），网页作旁证提示框列出，不并入主图（与 Wind 在产口径差约 8 万吨）。
华创 2026-10 运行产能 **4,552.1** 已追溯到 ALD 官网 2026-11-04 文章原文，由 ALD 官网 `primary` 数据点承载可用值，华创二手行 `usable=0` 归档留痕；
华创 **99.77%** 利用率在付费段未核到原文，**仍禁用**（`v_untraced` 现存 7 条二手未追溯留痕）。

## 树的结构

```
L0  全球 · 电解铝
L1  区域        国内 / 海外 / 全球汇总层
L2  供需        供给端 / 需求端 / 跨区域汇总
L3  主题        22 个（产能天花板、产量与增速、成本结构、出口、投产不确定性 …）
L4  指标        89 个（TOPICS 内，库内另加 8 个分地区通用指标共 97）—— 树的叶子，数据点挂在指标上（含官方年末生产能力 cn.supply.ceiling.officialCap、ALD 官网建成产能 cn.supply.operating.built）
```

每个节点带两个正交标签 `region`（国内/海外/全球汇总）与 `side`（供给/需求/汇总），
因此同一份数据可按两种顺序重组展示：

- **区域优先**（默认）：全球 → 区域 → 供需 → 主题
- **供需优先**：全球 → 供需 → 区域 → 主题

## 指标字典为什么是重点

每个指标强制写四栏：**是什么 / 为什么看 / 口径分歧 / 常见来源**。
「口径分歧」一栏是本库的核心价值 —— 它记录**不同数据源为什么对不上**，
这正是自主估算时最容易踩坑、也最值得练的部分。

## 硬规则（写进 schema 的约束）

- 每条数据点必须带出处四件套：**机构 / 指标口径 / 时点 / 获取方式**；`source.url` 为 `NOT NULL`，缺字段不入库
- 「工具返回的」(`datapoint`) 与「我算出来的」(`estimate`) **物理分表** —— 守住「评估证据只能是亲手产出」
- `estimate.hint_level` 记录用了第几级提示；提示用得越多，越不算能力证据
- 研报 PDF / 页图 / 全文不入库；入库的是「数值 + 出处指针 + 链接」

两个视图用于自动暴露问题：

- `v_caliber_conflict` —— 同指标同时点、不同机构的数值并排，**口径冲突自动暴露**
- `v_estimate_gap` —— 我的估算 vs 原文数值，自动算差值
- `v_untraced` —— 二手来源且未追溯的数据点，**待追溯作业清单**

## 架构出处

华创证券《有色金属行业 2027 年度投资策略》（2026-11-23）铝章节 p10–p15，公开预览页。
**p16（投资建议 / 红利价值）未获取**，已在树的 `投资结论与红利价值` 节点上标注缺口。
