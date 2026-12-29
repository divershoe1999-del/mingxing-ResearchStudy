# -*- coding: utf-8 -*-
"""生成海外七个地区的子页面骨架（数据来自 web/os/data/regions.js）。

地区划分严格对应 IAI 七个地理区域列，不含 IAI「未报告产量估计」（非地理列）与中国。
复现：python 数据库/scripts/build_region_pages.py
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_DIR = os.path.join(ROOT, 'web', 'os')

REGIONS = [
    ('europe',       '欧洲',       '欧洲（含俄罗斯，可比）'),
    ('gcc',          'GCC 海湾',   'GCC 海湾六国'),
    ('asiaExCn',     '亚洲除中',   '亚洲（除中国，不含 GCC）'),
    ('northAmerica', '北美洲',     '北美洲'),
    ('southAmerica', '南美洲',     '南美洲'),
    ('africa',       '非洲',       '非洲'),
    ('oceania',      '大洋洲',     '大洋洲'),
]

TPL = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · 海外地区子页 · 电解铝研究库</title>
<link rel="stylesheet" href="../style.css">
</head>
<body data-region="{slug}">

<header>
  <div class="hd">
    <h1>电解铝研究库 <span class="tag os">海外 · {title}</span></h1>
    <span class="sub">地区子页 · 现有产能产量 / 计划产能产量 / 新闻事件</span>
  </div>
  <nav>
    <a href="../index.html"><span class="dot" style="background:#7c3aed"></span>架构树</a>
    <a href="../cn.html"><span class="dot" style="background:#2563eb"></span>国内</a>
    <a href="../os.html" class="on"><span class="dot" style="background:#0d9488"></span>海外</a>
  </nav>
  <div class="subnav">
    <span class="lb">海外地区</span>
    <a href="../os.html" class="overview">总览</a>
{subnav}
  </div>
</header>

<main>

<section>
  <h2><span class="num">00</span><span id="rName">{title}</span> <span class="tag os" id="rMetric"></span> <span class="tag skeleton">骨架待填</span></h2>
  <p class="lead" id="rLead"></p>
  <p class="subnote" id="rSub"></p>
  <div id="rKpis" style="margin-top:8px"></div>
</section>

<section>
  <h2><span class="num">01</span><span id="sec1Title">现有产能 · 按国家整合</span> <span class="tag os">建成 / 重启 / 闲置分色</span></h2>
  <p class="lead" id="sec1Lead">以国家为单位汇总原铝电解产能（万吨/年），不再逐厂铺表；鼠标悬停色块可看口径说明，核对链接在文末来源墙或折叠明细表。</p>
  <div class="panel">
    <h3 class="pt" id="capChartTitle">各国现有原铝产能结构（建成 / 名义口径汇总，万吨/年）</h3>
    <div class="psub" id="capChartSub">单位：万吨/年；按国家整合现有电解原铝产能，各分段含义见下方图例</div>
    <div class="chartwrap"><svg id="chartCurCap" viewBox="0 0 960 430" role="img" aria-label="各国现有原铝产能结构堆叠条形图"></svg></div>
    <div class="legend" id="capLegend">
      <span><i style="background:#0d9488"></i>正常运营 / 在产</span>
      <span><i style="background:#0284c7"></i>重启推进中</span>
      <span><i style="background:#d97706"></i>停产闲置 / 条件性待定</span>
    </div>
    <div class="subnote" id="capChartNote" style="margin-top:6px"></div>
    <div class="box info" id="capCaliber" style="margin-top:8px;margin-bottom:0"></div>
  </div>
  <details class="fold">
    <summary>国家产能口径与原文链接核对表</summary>
    <div class="tw"><table id="tblCurCap"></table></div>
  </details>
</section>

<section>
  <h2><span class="num">02</span>现有产量 · 走势与口径对照 <span class="tag os">IAI / USGS 官方统计</span></h2>
  <p class="lead" id="sec2Lead">左图为 IAI 欧洲可比报告列月度走势（已落库序列）；右图为外部官方机构 USGS 对三个单独列出欧洲国家的「年末产能 vs 年度产量」同表对照。</p>
  <div class="grid cols2">
    <div class="panel">
      <h3 class="pt" id="monthlyTitle">IAI 欧洲可比原铝月度产量（万吨/月）</h3>
      <div class="psub" id="monthlySub">左轴为月产量（万吨），右轴为当月同比（%）；各颜色含义见下方图例</div>
      <div class="chartwrap"><svg id="chartMonthly" viewBox="0 0 600 330" role="img" aria-label="IAI 欧洲可比月度原铝产量走势"></svg></div>
      <div class="legend" id="monthlyLegend"><span><i style="background:#8fd8d1"></i>2025 月度产量</span><span><i style="background:#0d9488"></i>2026 月度产量</span><span><i class="ln" style="background:#d97706"></i>当月同比 %</span></div>
      <div class="box info" id="outCaliber" style="margin-top:8px;margin-bottom:0"></div>
    </div>
    <div class="panel">
      <h3 class="pt" id="usgsTitle">外部官方锚点（USGS）：年末产能 vs 2025e 产量</h3>
      <div class="psub" id="usgsSub">USGS 国家矿产信息中心全球矿产统计（2026-02-06 发布）；e = Estimated 估计值，原因见下方口径框</div>
      <div class="chartwrap"><svg id="chartUsgs" viewBox="0 0 600 330" role="img" aria-label="USGS 国家产能与产量同口径对照"></svg></div>
      <div class="legend" id="usgsLegend"><span><i style="background:#7ccbc3"></i>年末产能（万吨/年）</span><span><i style="background:#0d9488"></i>2025e 原铝产量（万吨，估计值）</span></div>
      <div class="box info" id="usgsCaliber" style="margin-top:8px;margin-bottom:0"></div>
    </div>
  </div>
  <details class="fold">
    <summary>区域 / 国家产量明细核对表（含不同统计口径与链接）</summary>
    <div class="tw"><table id="tblCurOut"></table></div>
  </details>
</section>

<section>
  <h2><span class="num">03</span><span id="sec3Title">复产规划、工业电价与事件时间线</span> <span class="tag os">区分已实现与条件性</span></h2>
  <p class="lead" id="sec3Lead">规划图把「已实现对照 / 重启进行中 / 条件性规划」分开着色；电价图采用 Eurostat 统一档位口径。下方事件以时间线卡片呈现，每张卡片带原文链接。</p>
  <div class="grid cols2">
    <div class="panel">
      <h3 class="pt" id="planTitle">复产与规划项目分级（万吨/年产能）</h3>
      <div class="psub" id="planSub">已实现产能增量与尚未批准/未投产规划分开比较，条件性规划不算当前供给</div>
      <div class="chartwrap"><svg id="chartPlanCap" viewBox="0 0 600 300" role="img" aria-label="复产与规划项目产能分级条形图"></svg></div>
      <div class="legend" id="planLegend"><span><i style="background:#0d9488"></i>已实现（对照）</span><span><i style="background:#0284c7"></i>重启进行中</span><span><i style="background:#d97706"></i>条件性规划（未批/未投产）</span></div>
      <div class="box info" id="planCaliber" style="margin-top:8px;margin-bottom:0"></div>
    </div>
    <div class="panel">
      <h3 class="pt" id="powerTitle">欧洲非居民工业电价对比（2026-S1，含税）</h3>
      <div class="psub" id="powerSub">Eurostat nrg_pc_205 band IG（年用电 ≥150,000 MWh）标准档位电价；不等于铝厂专属 PPA 结算价</div>
      <div class="chartwrap"><svg id="chartPower" viewBox="0 0 600 300" role="img" aria-label="欧洲工业电价横向对比条形图"></svg></div>
      <div class="legend" id="powerLegend"><span><i style="background:#0d9488"></i>各国含税电价</span><span><i style="background:#64748b"></i>欧盟 EU-27 均值（虚线为参考线）</span></div>
      <div class="box info" id="powerCaliber" style="margin-top:8px;margin-bottom:0"></div>
    </div>
  </div>
  <div class="panel" style="margin-top:14px">
    <h3 class="pt">规划建设或减少产能：新闻与政策影响表 <span class="tag os">数值列可直接加总</span></h3>
    <div class="psub">数字列只填官方披露的具体产能吨数（万吨/年）：正数=新增/复产方向，负数=减少/停产闲置方向；未给精确吨数的写「—」且不参与加总。底部按性质分组小计，不跨组混加。</div>
    <div class="tw"><table id="tblCapPolicy"></table></div>
    <div class="subnote" id="capPolicyNote" style="margin-top:6px"></div>
  </div>

  <h3 style="margin-top:14px">关键政策与供给事件时间线（点击卡片右下角链接核对原文）</h3>
  <div class="grid cols2" id="rEventsTimeline"></div>
  <details class="fold">
    <summary>计划产能、计划产量与事件行式核对表（供精确筛选）</summary>
    <div class="tw"><table id="tblPlanCap"></table></div>
    <div class="tw" style="margin-top:8px"><table id="tblPlanOut"></table></div>
    <div class="tw" style="margin-top:8px"><table id="tblEvents"></table></div>
  </details>
</section>

<section>
  <h2><span class="num">04</span>来源链接与追溯说明</h2>
  <div class="grid cols2">
    <div class="box warn" style="margin:0" id="rRule"></div>
    <div class="box info" style="margin:0" id="rRoute"></div>
  </div>
  <div id="rSourceLinks" style="margin-top:10px"></div>
</section>

</main>

<footer>
  数据落库纪律沿用总项目：数值 + 出处指针 + 链接，不收录研报原文。个人学习用途，不构成投资建议。
</footer>

<script src="data/regions.js"></script>
<script src="region.js"></script>
</body>
</html>
'''


def main():
    for slug, short, title in REGIONS:
        subnav = '\n'.join(
            '    <a href="%s.html"%s>%s</a>' % (s, ' class="on"' if s == slug else '', sh)
            for s, sh, _ in REGIONS
        )
        html = TPL.format(slug=slug, title=title, subnav=subnav)
        path = os.path.join(OUT_DIR, slug + '.html')
        with open(path, 'w', encoding='utf-8') as f:
            f.write(html)
        print('wrote', path)


if __name__ == '__main__':
    main()
