# -*- coding: utf-8 -*-
"""南美洲（southAmerica）子页复核修订脚本（2026-12-28，在 Hy 初稿基础上独立核验修订）。

原则：
1. 只使用一手官方来源（IAI、USGS MCS/Minerals Yearbook、SEC EDGAR 10-K/10-Q/6-K、公司年报与官网业绩/季报 PDF）；
2. 只替换 web/os/data/regions.js 中的 southAmerica 对象，其余六个地区对象严格不变；
3. 链接追溯模式：本地不保存大体积 PDF/HTML 原件，仅写 data/raw/southAmerica/source_register.json 与 verified_web_excerpts.md；
4. 台账 sources 与页面实际引用的全部 url 严格一一对应，全部 tier='primary'。
"""
import csv
import json
import os
import shutil
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
SA_RAW = os.path.join(ROOT, 'data', 'raw', 'southAmerica')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
os.makedirs(SA_RAW, exist_ok=True)

# ---------------- 1. 从本地 IAI 官方 CSV 重算 South America 23 个月 ----------------
monthly_map = {}
with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
    for row in csv.DictReader(f, delimiter=';'):
        if row.get('Row') != 'Data':
            continue
        per = row['Period from'][:7]
        val = row.get('South America', '').strip()
        if per >= '2024-01' and val:
            monthly_map[per] = float(val)

months = [f'2025-{m:02d}' for m in range(1, 13)] + [f'2026-{m:02d}' for m in range(1, 12)]
assert len(months) == 23
monthly = []
for p in months:
    y, m = int(p[:4]), int(p[5:])
    prev_p = f'{y-1}-{m:02d}'
    v_kt = monthly_map[p]
    prev_kt = monthly_map[prev_p]
    yoy = round((v_kt / prev_kt - 1.0) * 100, 1)
    monthly.append({'period': p, 'v': round(v_kt / 10.0, 2), 'yoy': yoy})

sum_2024 = sum(monthly_map[f'2024-{m:02d}'] for m in range(1, 13))
sum_2025 = sum(monthly_map[f'2025-{m:02d}'] for m in range(1, 13))
sum_25_11 = sum(monthly_map[f'2025-{m:02d}'] for m in range(1, 12))
sum_26_11 = sum(monthly_map[f'2026-{m:02d}'] for m in range(1, 12))
assert (sum_2024, sum_2025, sum_25_11, sum_26_11) == (1521.0, 1551.0, 1418.0, 1422.0), (sum_2024, sum_2025, sum_25_11, sum_26_11)
assert monthly_map['2026-11'] == 129.0 and monthly_map['2025-11'] == 128.0
assert monthly[-1]['yoy'] == 0.8
yoy_26_cum = round((sum_26_11 / sum_25_11 - 1) * 100, 2)
assert yoy_26_cum == 0.28
print('IAI CSV 重算通过：2024=1521 kt, 2025=1551 kt, 2025 1-11=1418 kt, 2026 1-11=1422 kt (+0.28%), 2026-11=129 kt (+0.8%)')

# ---------------- 2. 官方原文 URL 常量 ----------------
U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_MCS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_MYB_BR = 'https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-brazil.pdf'
U_MYB_VE = 'https://pubs.usgs.gov/myb/vol3/2024/myb3-2024-venezuela.pdf'
U_AA_10K = 'https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm'
U_AA_10Q = 'https://www.sec.gov/Archives/edgar/data/1675149/000119312526437885/aa-20260930.htm'
U_RIO_6K = 'https://www.sec.gov/Archives/edgar/data/863064/000086306426000008/ex16d30rtchalcovotorantim2.htm'
U_HYDRO_AR = 'https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf'
U_HYDRO_PR = 'https://www.hydro.com/en/global/media/news/2026/integrated-annual-report-2025-increasing-resilience-to-reach-2030-ambitions/'
U_S32_JUN = 'https://www.south32.net/docs/default-source/all-financial-results/quarterly-report---june-2026.pdf?sfvrsn=af822f49_3'
U_S32_JUN_NEWS = 'https://www.south32.net/news-media/latest-news/quarterly-report-june-2026'
U_S32_SEP = 'https://www.south32.net/docs/default-source/exchange-releases/quarterly-report-september-2026-0x37edaf39755acccf.pdf?sfvrsn=67df574c_0'
U_S32_SEP_NEWS = 'https://www.south32.net/news-media/latest-news/quarterly-report-september-2026'
U_S32_BA = 'https://www.south32.net/what-we-do/our-locations/americas/brazil-aluminium'
U_CBA_MF = 'https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/36274b00-e274-7ec1-3525-f4424febc5f5?origin=2'
U_CBA_INST = 'https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2'
U_CBA_R3 = 'https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/7f897cc8-15e4-4306-899d-ea63f20ba39d'
U_CBA_P3 = 'https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/97cbb407-2353-460e-973c-2c35092d2dfe'
U_ALUAR_MEM = 'https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf'
U_ALUAR_PRO = 'https://cdn.aluar.com.ar/files/inversores/Prospecto%20de%20Actualizaci%C3%B3n.pdf'
U_ALUAR_INV = 'https://www.aluar.com.ar/inversores'
U_CVG = 'https://www.cvg.com.ve/'

# ---------------- 3. 南美洲数据对象（国家整合图表 + 对应模块口径框） ----------------
sa = {
    'name': '南美洲',
    'iaiCol': 'South America',
    'metricId': 'os.supply.output.southAmerica',
    'lead': '按 IAI「South America」列覆盖的阿根廷、巴西、委内瑞拉（历史区间另含墨西哥至 2003-12、苏里南至 2001-07）整合原铝产能与产量。全部数值取自 IAI、USGS（MCS 与 2024 矿产年鉴）、SEC 法定披露及公司年报/官网季报 PDF；本地不保留大体积原件，每个模块下方口径框与页面底部来源墙均可直接点开原文核对（复核日 2026-12-28）。',
    'capChartNote': '注：柱长为各国 100% 厂级产能口径加总（巴西、阿根廷为公司披露当前在产口径；委内瑞拉为 USGS 2024 矿产年鉴设施表口径，全部属非正常运行段）；悬停色块查看构成，国家口径差异见本模块下方口径框。',
    'monthlyNote': '月份（2025 年各月 → 2026 年 1—11 月；来源：IAI 官方月度导出 CSV 的 South America 列，kt÷10 为万吨）',
    'kpis': [
        {'label': 'IAI 南美洲产量（2026 年 1—11 月）', 'value': '142.2', 'unit': '万吨',
         'sub': '同比 +0.28%（上年同期 141.8 万吨）；2025 全年 155.1 万吨；11 月单月 12.9 万吨（同比 +0.8%）', 'url': U_IAI},
        {'label': '巴西三厂当前在产产能加总', 'value': '128.9', 'unit': '万吨/年',
         'sub': 'Alumar 44.7（2026Q3 完成重启）+ Albras 46.6 + CBA 37.6；USGS 2025e 年末产能对照 128.0', 'url': U_AA_10Q},
        {'label': '阿根廷 Aluar 产能 / FY2026 利用率', 'value': '46.0', 'unit': '万吨/年',
         'sub': '官方招募说明书 460,000 tpa；FY2026 液态铝 45.07 万吨（450,677 t）、装机平均利用率 97.9%（财年 7 月—次年 6 月）', 'url': U_ALUAR_MEM},
        {'label': '委内瑞拉设施产能（非正常运行）', 'value': '61.0', 'unit': '万吨/年',
         'sub': 'USGS 2024 矿产年鉴设施表 Alcasa 17.0 + Venalum 44.0；Alcasa 标 Inactive，2024 全国原铝产量估计仅 0.8 万吨（e 值）', 'url': U_MYB_VE},
    ],
    'monthly': monthly,
    'usgsCompare': [
        {'country': '巴西', 'cap': 128, 'out': 120,
         'note': 'USGS MCS 2026（2026-02 发布）：Brazil 2025e 产量 1,200 kt（120.0 万吨）、2025e 年末产能 1,280 kt（128.0 万吨/年）；2024 为 e1,100 kt、年末产能 1,280 kt。南美其他国家（含阿根廷、委内瑞拉）未在 MCS 单列，进入全球余项 Other countries。',
         'pkey': '2025e', 'url': U_MCS},
    ],
    'planBars': [
        {'label': 'CBA Salas Fornos 扩建', 'v': 5.4, 'kind': 'cond', 'tag': '条件性扩建',
         'note': 'CBA 2026-03 机构演示 p.9 脚注：须投资才能把 Salas Fornos 产能由 376 ktpa（37.6 万吨/年）提升至 430 ktpa（43.0 万吨/年），净增 54 ktpa（5.4 万吨/年）。p.26 另列的 Sala Forno 1 重启 +50 ktpa 为同一车间扩产体系内的重叠子项目（须先完成 Sala Pasta Upgrade 与 Licor Purification），不重复加总。',
         'url': U_CBA_INST},
    ],
    'progressBars': [
        {'label': 'Aluar 财年装机利用率', 'short': 'Aluar FY2026 装机平均利用率', 'v': 97.9, 'period': 'FY2026',
         'tag': '官方披露', 'color': '#0d9488', 'legend': 'Aluar · FY2026 装机平均利用率',
         'note': 'Aluar Memoria 2026（PDF p.5）：La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9%（上年 96,8%）；同财年液态铝产量 450.677 t（450,677 t）。财年为 2025-07—2026-06。',
         'org': 'Aluar Aluminio Argentino', 'url': U_ALUAR_MEM},
        {'label': 'Alcoa Alumar 权益未限产比例', 'short': 'Alcoa Alumar 权益产能未限产比例（2026Q3 末）', 'v': 100, 'period': '2026-09-30',
         'tag': 'Curtailed=0 自算', 'color': '#0284c7', 'legend': 'Alcoa · Alumar 权益未限产比例（2026Q3 末）', 'origin': 'tool',
         'note': '本库按 Alcoa 2026 Q3 Form 10-Q 产能表 Alumar 行自算：截至 2026-09-30 Alcoa 权益 Capacity 268 kmt、Curtailed 为「—」（0 kmt），未限产比例 = (268−0)÷268 = 100%（此前 2026-06-30 Curtailed 20 kmt、2025-09-30 为 25 kmt）。10-Q 正文确认 2026Q3 完成 268 kmt 权益重启。权益口径，非 100% 厂级全年利用率。',
         'org': 'Alcoa Corporation（SEC 10-Q）', 'url': U_AA_10Q},
        {'label': 'Hydro Albras 产量/产能', 'short': 'Albras 2025 原铝产量÷电解产能', 'v': 96.1, 'period': '2025',
         'tag': '本库自算', 'color': '#d97706', 'legend': 'Albras · 2025 原铝产量÷电解产能', 'origin': 'tool',
         'note': '本库按 Hydro Integrated Annual Report 2025（PDF p.302「Production capacity Hydro Aluminium Metal」附表）自算：Albras 2025 Primary aluminium production 448 kmt ÷ Electrolysis capacity 466 kmt（100% basis）= 96.14%（保留一位小数为 96.1%）；Hydro 持股 51%，产量与财务全额合并。',
         'org': 'Norsk Hydro ASA', 'url': U_HYDRO_AR},
    ],
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '按国家整合巴西、阿根廷、委内瑞拉的原铝产能（万吨/年）。巴西三厂与阿根廷 Aluar 当前均处正常运行状态（Alumar 重启已于 2026Q3 完成）；委内瑞拉按 USGS 2024 矿产年鉴设施表产能列示 61.0 万吨/年，因 Alcasa 标注 Inactive、Bauxilum 氧化铝厂故障中断 Venalum 原料且全国产量估计仅 0.8 万吨，全部归入非正常运行段。色段对应关系见图上色块图例。',
        'capChartTitle': '南美洲分国现有原铝产能结构（万吨/年）',
        'capChartSub': '巴西 44.7+46.6+37.6=128.9（USGS 2025e 对照 128.0）、阿根廷 46.0、委内瑞拉设施口径 61.0（非正常运行）；色段之和等于柱长',
        'sec2Lead': '左图为 IAI 官方 South America 列 2025-01 至 2026-11 共 23 个月的月度产量与同比；右图为 USGS MCS 2026 单列的巴西 2025e 年末产能与产量对照（USGS MCS 在南美只单列巴西）。',
        'monthlyTitle': 'IAI 南美洲原铝月度产量与同比（2025-01—2026-11）',
        'monthlySub': '柱：月产量（万吨，左轴）；折线：当月同比（%，右轴）；数据由 IAI 官方 CSV 原值直接换算与计算',
        'usgsTitle': '外部官方锚点（USGS MCS 2026）：巴西年末产能 vs 2025e 产量',
        'usgsSub': 'USGS MCS 2026（2026 年 2 月发布）：巴西 2025e 年末产能 vs 2025e 产量；e = Estimated 估计值，原因见下方口径框',
        'sec3Title': '产能规划与影响、运行比例与事件时间线',
        'sec3Lead': '左图只列尚未计入现有在产产能的官方条件性扩建；右图并列三家主体各自披露或本库按官方数自算的运行/利用率指标（定义与时点不同，不可平均或排名）。下方影响表按性质分组并对数字列给组内小计。',
        'planTitle': '规划与条件性扩建产能（万吨/年）',
        'planSub': '仅列入 CBA Salas Fornos 由 37.6 提升至 43.0 万吨/年的投资后目标增量（+5.4）；已完成的复产、股权交易及无官方吨数的政策事项见下方影响表',
        'powerTitle': '运行与利用比例对照（各主体口径不同）',
        'powerSub': 'Aluar FY2026 装机利用率 97.9%（官方）｜Alcoa Alumar 权益未限产比例 100%（Q3 末 Curtailed=0，本库自算）｜Albras 2025 原铝产量/电解产能 96.1%（本库自算）',
    },
    'boxTitles': {
        'capCaliber': '现有产能口径要点（国家整合与厂级/权益隔离）',
        'outCaliber': '产量口径要点（自然年、财年、季度与权益隔离）',
        'usgsCaliber': '为什么用 USGS 数据？2025e 与年鉴 e 是什么？',
        'planCaliber': '规划扩建与影响表加总口径要点',
        'powerCaliber': '运行比例与电力成本口径要点',
    },
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '正常运营 / 在产产能'},
        {'k': 'capIdle', 'color': '#d97706', 'label': '非正常运行 / 停产受限产能（USGS 设施口径）'},
    ],
    'capAxisNote': '原铝产能（万吨/年，100% 厂级/设施口径；巴西、阿根廷为公司当前在产口径，委内瑞拉为 USGS 2024 年鉴设施表口径，详见下方口径框）',
    'usgsAxisNote': 'USGS MCS 2026 同表（千吨换算万吨）：巴西 2025e 年末产能 1,280 kt、2025e 产量 1,200 kt；南美其他国家未在 MCS 单列',
    'planLegend': [
        {'color': '#d97706', 'label': '条件性扩建（须投资与前置技改，未计入当前供给）'},
    ],
    'planAxisNote': '产能增量（万吨/年）：只画未兑现的条件性扩建，不与现有 01 图产能相加',
    'progressAxisNote': '单位：%（三条定义、时点与权益口径均不同，不可求均值或横向排名）',
    'capPolicyNoteText': '加总说明：数字列单元格只有纯数字，可直接复制到 Excel 求和（单位均为万吨/年；正数为产能增加方向、负数为减少方向）。「条件性规划扩建」「存量复产（已兑现）」「股权与控制权变更」「政策与原料/电力约束」物理含义不同，底部只对每组非空数字给组内算术小计，无数值组显示「—」而不写 0，且不提供跨组混合净合计。CBA 的 Sala Forno 1 子项目 +50 ktpa 与 376→430 ktpa 目标重叠，不重复计列；Alumar 权益闲置由 25 kt 恢复至 0 属已兑现存量复产且已包含在 01 现有产能内，也不重复计入未来增量。SQL 复核：SELECT period_type, COUNT(value) AS n_val, SUM(value) AS sum_wt FROM datapoint WHERE metric_id=\'os.supply.region.capImpact\' AND caliber LIKE \'[reg:southAmerica]%\' GROUP BY period_type;',
    'capByCountry': True,
    'routeTitle': '可追溯方式说明（链接追溯模式）',
    'route': [
        '本地不保留大体积原始 PDF / HTML 副本；每条数据均附官方或公司原始网页/PDF 链接（图表下方核对表、来源链接墙、数据库 source.url 三处一致），点击即可在线打开原文核对。',
        '本区全部链接均为 tier=primary：IAI 官方统计与 CSV、USGS 官方 MCS 与 Minerals Yearbook、SEC EDGAR 法定文件（10-K / 10-Q / 6-K）、公司官网年报与业绩/季度报告 PDF。媒体、券商研报与付费咨询机构估算只作查找线索，不写入任何图表数值。',
        '本地台账与原文摘录位置：data/raw/southAmerica/source_register.json（来源元数据与关键事实）和 verified_web_excerpts.md（核对时读到的关键原文句与页码），与 regions.js 中本页引用的 URL 一一对应。',
        '复核修订说明：本次在 Hy 初稿基础上逐项重核原文，修正了 Alumar 重启状态（已由爬坡更新为 2026Q3 完成）、Aluar 风电投产时点（2026 年 8 月而非 FY2026）、CBA 液态铝产量与销量拆分、Hydro 年报发布日期与 Albras 页码、CBA 股权交易签约日与最新交割状态，并用 USGS 2024 矿产年鉴补齐委内瑞拉官方产能与产量估计。',
    ],
    'planOutNote': '官方区域级未来产量预测序列在免费公开渠道暂缺；此处登记一条公司官方产量指引作参考——South32 对 Brazil Aluminium（40% 非运营权益口径）的 FY2027 产量指引为 140 kt（14.0 万吨），系股东权益口径而非区域总量预测，不与 IAI 自然年产量相加。',
    'capCaliber': [
        'IAI 覆盖与 USGS 单列边界：IAI 官网 Includes 表明确 South America = Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；现行列无「**」未报告国，委内瑞拉在 IAI 报告列内，墨西哥与苏里南早已退出本列。IAI 免费公开数据只有区域月度产量、没有分国产能；USGS MCS 2026 在南美仅单列巴西，阿根廷、委内瑞拉进入 Other countries（该列为全球余项：2025e 产量 7,000 kt、年末产能 11,000 kt，切勿误当成南美或亚洲数据）。',
        '巴西 128.9 万吨/年的厂级构成与运行状态：① Albras（Hydro 持 51%，产量与财务全额合并）电解产能 46.6 万吨/年（Hydro AR 2025 p.302：Electrolysis capacity 466 kmt，100% basis；铸造产能 460 kmt 不属电解产能）；② Alumar / São Luís（Alcoa 60% / South32 40%）铭牌 44.7 万吨/年（Alcoa 2025 10-K Nameplate 447 kt；South32 官网 Brazil Aluminium 页亦载 447 kt/年）——Alcoa 2026 Q3 10-Q 披露 2026Q3 已完成其权益 268 kt（26.8 万吨）重启、权益 Curtailed 降至「—」（0），South32 2026-10-19 季报确认季末全部电解槽投入运行，故整厂 44.7 计入在产产能（2025 年末「权益 91% 运行、25 kt 闲置」为 Alcoa 60% 权益口径旧时点数据，不折算进厂级柱）；③ CBA Salas Fornos（Alumínio, SP）当前 37.6 万吨/年（CBA 2026-03 机构演示 p.9：当前 376 ktpa、投资后 430 ktpa）。三厂合计 44.7+46.6+37.6 = 128.9 万吨/年。',
        '为什么巴西不把 Poços de Caldas 算进电解产能：Alcoa 2025 10-K 冶炼产能表中 Brazil Poços de Caldas 一行产能为 N/A，脚注 (2) 原文明确「The Poços de Caldas facility is a casthouse and does not include a smelter」（铸造厂，不含电解冶炼厂；其 390 kt 属氧化铝精炼产能）。故巴西在产电解铝厂只有 Albras、Alumar、CBA 三家，与 CBA 演示口径一致。',
        '巴西官方口径交叉对比（并列呈现，不强行凑成同一数）：USGS MCS 2026 巴西年末产能 128.0 万吨/年（1,280 kt）与公司三厂加总 128.9 万吨差 0.9 万吨/年（约 0.7%，属口径、时点与舍入差异）；USGS 2024 巴西矿产年鉴（2026-08 出版）设施表另列 Albras Barcarena 460,000e t、Alumar 447,000e t、CBA Alumínio City smelter 440,000e t（均带 e 估计标记，合计 134.7 万吨/年）。其中 USGS 对 CBA 的 44.0 万吨估计高于 CBA 自报的当前运行产能 37.6 万吨——而 CBA 官方 3T26 液态铝产量为 94 kt/季（年化约 37.6 万吨/年），与公司自报的 376 ktpa 相互印证。本图主柱因此采用公司披露的当前产能口径，USGS 数值作独立官方锚点。',
        '阿根廷 46.0 万吨/年：Aluar 官方 Prospecto（p.10/p.25）载 Puerto Madryn 原铝装机 460,000 tpa（784 台电解槽，2011 年完成 Ampliación de Planta II），为阿根廷唯一原铝生产商，FY2026 装机平均利用率 97.9%。注意风电时点修正：风电总装机 582 MW 是在 2026 年 8 月（即 FY2026 于 6 月 30 日结束之后、FY2027 初）完成第四期 56 台×6 MW（+336 MW）建设并投产后才达到的容量（此前已投运 245.8 MW），并非 FY2026 年内扩至 582 MW。',
        '委内瑞拉 61.0 万吨/年设施产能与极低点产状态：USGS 2024 委内瑞拉矿产年鉴（2026-08 出版，数据收录截至 2026-04-27）设施表列 Alcasa 170,000 t/年与 Venalum 440,000 t/年（均位于 Puerto Ordaz，CVG 控股），合计 61.0 万吨/年。状态证据：Alcasa 行带脚注「1 Inactive」（非在产）；Venalum 设施名称栏为「do.」承接上行，而年鉴正文明确记载 2024 年 11 月全国唯一氧化铝厂 Bauxilum（设施表亦标 1 Inactive）唯一活性焙烧炉 Calciner 102 故障致该厂停产，中断了 Venalum 炼铝用冶金级氧化铝供应，且截至 2024 年末尚无该厂未来进展更新；产量表估计 2024 全国原铝产量仅 8,000e t（0.8 万吨，e 估计值），2023 同 8,000e t、2022 为 8,400e t、2020/2021 为 20,000e t。据此 61.0 全部归入非正常运行段，opNum（在产产能）不填精确值。CVG 官网 2026-12-28 核读仍显示「Nueva Versión en Construcción」，无更新的官方复产披露；媒体与咨询机构转引数字不采用。',
        '地理边界排除：Mozal 铝厂位于莫桑比克 Maputo（South32 持 63.7%，2026 年 3 月进入维护保养 care and maintenance），属于非洲，不在 IAI South America 列内，本页产能、产量与规划图表均不纳入（仅在并购事项中注明交易范围「不含 Mozal」）。',
    ],
    'outCaliber': [
        'IAI 官方月度与年度合计：IAI 官方 CSV South America 列为液态原铝（不含合金添加剂与再生铝），单位 kt，除以 10 换算为万吨。2025 全年 1,551 kt＝155.1 万吨（2024 全年 1,521 kt＝152.1 万吨，同比约 +2.0%）；2026 年 1—11 月累计 1,422 kt＝142.2 万吨，上年同期 1,418 kt＝141.8 万吨，同比 +0.28%；2026-11 单月 129 kt＝12.9 万吨（上年同月 128 kt，同比 +0.8%）。IAI 月度序列会随成员补报回溯修订。',
        '公司披露产量须按各自口径分开看（不能与 IAI 自然年合计直接相加）：① Hydro Albras 2025 原铝产量 44.8 万吨（448 kmt，100% 厂级自然年口径；铸造产量 370 kmt 不是原铝，不并入）；② South32 Brazil Aluminium FY26（2025-07—2026-06）产量 14.4 万吨（144 kt，为 40% 非运营权益口径，FY25 为 138 kt），2026 年 7—9 月（1Q FY27）同口径产量 4.0 万吨（40 kt，同比 +8%），官方未乘 2.5 推算全厂自然年产量；③ Aluar Puerto Madryn FY2026（2025-07—2026-06）液态铝产量 45.0677 万吨（450,677 t，同比 +5,350 t）；④ CBA 3T26（2026Q3）液态铝产量 9.4 万吨（94 kt，3T25 为 93 kt、2T26 为 94 kt）。',
        '重要更正与防误读：CBA 3T26 演示 p.10 上方的 72 / 73 / 73 kt 是「Primários」原铝销量（73+31+28 与 34/31/31、26/27/28 分别加总为 132/131/132 kt 总销量），而右下方「Volume de Produção de Alumínio Líquido (kt)」才是液态铝产量（93 / 94 / 94 kt），CBA 官方 3T26 业绩发布稿 p.3 文字亦确认「alumínio líquido de 94 mil toneladas」。CBA 每季液态铝约 94 kt，年化约 37.6 万吨，与其当前 376 ktpa 产能吻合。',
        '为什么 IAI 南美 155.1 万吨与 USGS 巴西 120.0 万吨相差 35.1 万吨：这 35.1 万吨同时受①阿根廷与委内瑞拉的产出、②IAI 报告企业覆盖口径与③USGS 对巴西 2025e 的三位有效数字估计差异共同影响，且年份/财年区间不完全一致（例如单 Aluar 一个财年液态铝就达 45.07 万吨），因此不能把 35.1 万吨简单等同于阿根廷＋委内瑞拉的精确产量。',
        'USGS 官方产量锚点：巴西 2025e 产量 120.0 万吨（1,200 kt）只通过右侧 USGS 图（usgsCompare）落库一次，不在本表重复列示；USGS 2024 矿产年鉴给出巴西 2024 原铝产量 1,100,000e t（110.0 万吨，与 MCS e1,100 kt 一致）与委内瑞拉 2024 原铝产量 8,000e t（0.8 万吨，e 估计值）。',
    ],
    'usgsCaliber': [
        '为什么引用美国地质调查局（USGS）：USGS National Minerals Information Center 的《Mineral Commodity Summaries》（MCS）与《Minerals Yearbook》（矿产年鉴）是美国政府公开、免费、公共领域的官方矿产统计出版物。IAI 免费公开数据只有区域月度产量而没有分国年末产能，USGS 提供同表的各国冶炼产能与产量，是官方且免费的独立交叉验证锚点。',
        '2025e 是什么、为什么 2025 结束了还写 e：MCS 表头「2025e」中的 e 代表 Estimated（估计值）。MCS 2026 于 2026 年 2 月出版，2025 年虽已结束，但各国年末产能盘点与企业全年最终产量数据尚未全部正式汇编完成，USGS 依据当时可获得的企业报告与政府资料给出估计值，并在修订说明中写明美国、中国等国产能依据公司与政府报告修订（历年 MCS 会在后续版本回溯修订上一年估计）。因此 1,200 kt / 1,280 kt 要按 USGS 官方估计口径理解，不是伪造或过期数据；同理矿产年鉴产量表中的 8,000e t、1,100,000e t 与设施表中的 460,000e t 等，带 e 即为估计值，且 USGS 估计数按不超过三位有效数字舍入。',
        'USGS MCS 的 Other countries 是全球余项而非地区合计：MCS 铝表只单列约 12 个主要国家（南美只有巴西），Other countries 产量 6,680 / 7,000 kt、年末产能 10,500 / 11,000 kt 是全世界其余未单列国家的合计（含中国以外与欧洲以外的全球产铝国），绝不能误读为南美或亚洲的数据。',
        '矿产年鉴补位与发布时间：USGS《Minerals Yearbook 2024》巴西卷与委内瑞拉卷封面出版时间为 2026 年 8 月（USGS Reston, Virginia: 2026；表注数据分别收录至 2026-05-13 与 2026-04-27，PDF 文件生成为 2026 年 10—11 月系官方后续数据发布包制作时间）。年鉴补齐了 MCS 未单列的委内瑞拉产量与 Alcasa/Venalum 设施产能，并提供设施级状态脚注（1 Inactive）。',
    ],
    'planCaliber': [
        '规划图只画未计入现有产能的未来扩产：CBA 2026-03 机构演示 p.9 脚注 (1) 原文「O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos」，说明由当前 376 ktpa（37.6 万吨/年）提升至 430 ktpa（43.0 万吨/年）必须先投资，净增 54 ktpa＝5.4 万吨/年。该项目尚无已公布的投资完成与投产日期，不计入 01 现有在产产能。',
        '重叠子项目不重复加总：同一演示 p.26 列有「Restart da Sala Forno 1* — Adiciona 50ktpa de capacidade na produção de alumínio líquido」，脚注「* Projeto a ser executado após a conclusão do Upgrade da Sala Pasta e da Purificação do Licor」（须先完成阳极糊车间升级与精炼厂铝液净化后执行）。它与 376→430 ktpa 目标同属 Salas Fornos 扩产/重启安排，官方两处数字 376+50=426 与 430 本身存在 4 kt 差额，属范围重叠口径，故影响表与规划图只计一次 +5.4 万吨/年，不把 +50 ktpa（5.0 万吨/年）再叠加一遍。同理 p.25 的「Restart de 78 fornos Sala Fornos 3 — Adiciona 30ktpa de capacidade」明确标注「Concluído em 2022」（2022 年已完成），属于历史已实现项目，绝不列入未来规划数值。',
        'Alumar 复产是已兑现存量恢复而非未来新增：Alcoa 权益 268 kt 重启在 2025 年末约 91% 运行（Curtailed 25 kt）、2026-06-30 Curtailed 降至 20 kt、2026Q3 全部完成（2026-09-30 Curtailed 为 0），South32 季报确认季末全部电解槽运行。该恢复已经体现在本页当前 128.9 万吨在产产能中，若把权益恢复的 2.5 万吨（或折算值）当作未来新增产能加进规划合计，就会重复计算，故影响表将其单列为「存量复产（已兑现，非新增产能）」组并记「—」。',
        '股权交易与政策事项为什么不填产能吨数：Alcoa 收购 South32 的 Alumar 40% 权益（使 Alcoa 权益由 60% 增至 100%，预计 2027 上半年交割）、Chalco 与 Rio Tinto 合资收购 CBA 68.596% 控股权（截至 2026-11-04 官方报告仍未交割）均属股东变更，物理电解产能不随股权过户而增减；Futaleufú 水电特许权延期、Bauxilum 氧化铝厂故障与美国 50% 关税影响电力保障、原料供应或出口流向，官方文件未给出新增或关停的具体产能吨数，故全部记「—」，也不以委内瑞拉「61.0−0.8」这类本库差值冒充官方减产数字。',
        '加总纪律：底部只对同一分组内的非空 capNum 数值求和，无数值组显示「—」（不以 0 代替）；条件性扩建 5.4 万吨/年是唯一进入数值加总列的未来产能增量，不与已计入 01 现有产能的复产或已建成项目相加。',
    ],
    'powerCaliber': [
        '三条比例各自定义不同、不可平均：① Aluar 97.9% 为 Memoria 2026 官方披露的 FY2026 装机平均利用率（上年 96.8%，财年 2025-07—2026-06）；② Alcoa Alumar 100% 为本库按 Alcoa 2026 Q3 10-Q 产能表自算的期末权益未限产比例（2026-09-30 Capacity 268 kmt、Curtailed 为「—」即 0，(268−0)/268=100%，本库自算 origin=tool）；③ Albras 96.1% 为本库按 Hydro AR 2025 自算的 2025 自然年原铝产量÷电解产能（448÷466 kmt，100% 厂级，origin=tool）。三者在计算定义、时间窗口（财年均值/期末时点/自然年比值）和权益范围（100% 厂级与 Alcoa 60% 权益）上均不同，仅并列展示。',
        '为什么右下槽位不画区域电价图：南美没有像欧洲 Eurostat nrg_pc_205 那样免费公开、口径统一的非居民大工业档位电价统计序列，各厂用电高度依赖自备水电/热电、长期 PPA 或自有风电。本页因此用官方运行比例占据该图位，电力成本与电力结构只引用公司一手报告中的具体数字并注明口径，不拿媒体电价报价填充。',
        'CBA 官方披露的电力成本（2026-11-04 3T26 业绩演示 p.11）：平均电力成本（CUSTO MÉDIO, R$/MWh）——自有发电（GERAÇÃO PRÓPRIA）3T26 为 R$112/MWh（3T25 为 R$107/MWh、2T26 为 R$114/MWh、2025 全年 R$108/MWh）；外购合同（CONTRATOS）3T26 为 R$381/MWh（3T25 为 R$399/MWh、2T26 为 R$373/MWh）。官方标题原文：「Geração própria cresceu 15% vs. 3T25, atendendo 100% das necessidades de energia na produção de alumínio」（自有发电同比增长 15%，满足铝生产 100% 的能源需求；不用于液态铝生产的余电外售并计入能源板块收入）。注意这是公司自有发电与外购合同平均成本，不是电网统一目录电价。',
        'CBA 液态铝生产成本（3T26 演示 p.12 修正口径标注）：3T26 含折旧生产总成本为 R$11,845/t（其中折旧 R$1,470/t、现金成本 R$10,375/t），而 US$2,018/t 是「不含折旧的现金成本（cash cost）」按当季平均汇率折算值（3T25 为 US$1,959/t、2T26 为 US$2,077/t；对应 USD/BRL 季均汇率 3T26 5.14、2T26 5.05、3T25 5.45）。Hy 初稿只写「生产成本 US$2,018/t」未注明是不含折旧的 cash cost，此处已修正标注。',
        '巴西其他主体电力保障（一手披露）：Alumar 通过数份长期电力购买协议（PPA）购电，到期年份为 2038 年，锁定电力来自可再生来源（Alcoa 2025 10-K）；South32 官网 Brazil Aluminium 页说明其 40% 权益份额电力 100% 为可再生电力、冶炼厂具备 447 kt/年金属产能。CBA 整体拥有约 1.6 GW 可再生发电资产组合（含 21 座水电厂及风电场），铝业务使用 100% 可再生电力（Rio Tinto 2026-01-30 SEC 6-K 公告）。',
        'Aluar 电力结构与水电特许权延期风险（Memoria 2026 p.3/p.5/p.8/p.11）：FY2026 全厂用电 6,819,827 MWh，其中自备热电 3,048,718 MWh、Hidroeléctrica Futaleufú 水电 2,946,785 MWh（约占总用电 43.2%）、自有风电 824,324 MWh；电厂用电中可再生电力占比 55.3%。风电 Etapa II–Fase IV（56 台 6 MW，投资约 4 亿美元）于 2026 年 8 月完成建设、安装与调试并投入运行后，风电总装机达 582 MW，使风场成为阿根廷最大风电场（约占阿根廷风电装机的 13%）。Futaleufú 水电特许权原于 2025-06-15 到期，经 Resolución 231/2025、374/2025（2025-09-15）、503/2025（2025-12-11）依次短期延长后，阿根廷能源秘书处 Resolución 130/2026（2026-06-05）将其延至最长 2026-12-15（或新一轮全国及国际公开招标完成之日孰先，届时可提前 90 天终止）；在特许权延长有效期间，Aluar 与 Hidroeléctrica Futaleufú S.A. 的购电合同继续有效。2026-12-15 之后的新特许权归属与电价条款是跟踪 Aluar 电力成本的关键节点。',
    ],
    'sourceGroups': [
        {'group': '官方统计：IAI 与 USGS（MCS 与 2024 矿产年鉴）', 'items': [
            {'label': 'IAI Primary Aluminium Production（Includes 表与官方 CSV 导出）', 'url': U_IAI},
            {'label': 'USGS MCS 2026 铝分册（巴西 2025e：1,200 / 1,280 kt）', 'url': U_MCS},
            {'label': 'USGS 2024 矿产年鉴·巴西卷（2026-08 出版，产量表与设施表）', 'url': U_MYB_BR},
            {'label': 'USGS 2024 矿产年鉴·委内瑞拉卷（产量 8,000e t、设施 170k/440k 与 Inactive）', 'url': U_MYB_VE},
        ]},
        {'group': 'SEC 法定披露（10-K / 10-Q / 6-K）', 'items': [
            {'label': 'Alcoa 2025 Form 10-K（Alumar 铭牌 447 / 权益 268 / PPA 至 2038）', 'url': U_AA_10K},
            {'label': 'Alcoa 2026 Q3 Form 10-Q（2026Q3 完成 Alumar 重启、Curtailed 0；South32 交易进展）', 'url': U_AA_10Q},
            {'label': 'Rio Tinto Form 6-K 附件（2026-01-30 宣布与 Chalco 合资收购 CBA 68.596%）', 'url': U_RIO_6K},
        ]},
        {'group': '巴西公司官方年报、季报与重大事实公告', 'items': [
            {'label': 'Hydro Integrated Annual Report 2025（PDF p.302 Albras 466 / 448 kmt）', 'url': U_HYDRO_AR},
            {'label': 'Hydro 官方新闻稿：Annual Report 2025 发布（2026-02-13）', 'url': U_HYDRO_PR},
            {'label': 'South32 Brazil Aluminium 官方资产页（Alcoa 60% / South32 40%、447 kt/年）', 'url': U_S32_BA},
            {'label': 'CBA Material Fact（2026-01-29，向 Chalco / Rio Tinto 出售 68.596% 股权签约）', 'url': U_CBA_MF},
            {'label': 'CBA 机构演示 2026-03（p.9 376→430 ktpa、p.25 已完成 30ktpa、p.26 Sala Forno 1 +50）', 'url': U_CBA_INST},
            {'label': 'CBA 3T26 官方业绩发布稿（2026-11-04：液态铝 94 kt、成本 R$11,845/t、交易未完成）', 'url': U_CBA_R3},
            {'label': 'CBA 3T26 业绩演示 PDF（p.10–12 产量、自有/外购电价与现金成本）', 'url': U_CBA_P3},
        ]},
        {'group': 'South32 官方季报（Brazil Aluminium 40% 权益与并购审批）', 'items': [
            {'label': 'South32 Quarterly Report June 2026（PDF：FY26 权益产量 144 kt）', 'url': U_S32_JUN},
            {'label': 'South32 Quarterly Report June 2026 官方发布页（2026-07-20）', 'url': U_S32_JUN_NEWS},
            {'label': 'South32 Quarterly Report September 2026（PDF：1Q FY27 40 kt、全部槽在运、FY27 指引 140 kt）', 'url': U_S32_SEP},
            {'label': 'South32 September 2026 季报官方新闻页（股东批准出售铝资产、预计 2027 年上半年交割）', 'url': U_S32_SEP_NEWS},
        ]},
        {'group': '阿根廷公司一手报告与委内瑞拉官方渠道状态', 'items': [
            {'label': 'Aluar Memoria y Estados Financieros 2025-2026（450,677 t / 97.9% / 风电 582 MW / 特许权）', 'url': U_ALUAR_MEM},
            {'label': 'Aluar Prospecto de Actualización（Puerto Madryn 460,000 tpa、784 台电解槽）', 'url': U_ALUAR_PRO},
            {'label': 'Aluar Inversores 官方投资者页（财报下载入口）', 'url': U_ALUAR_INV},
            {'label': 'CVG 官网（核读时处于改版维护页，解释为何委内瑞拉采 USGS 年鉴口径）', 'url': U_CVG},
        ]},
    ],
}

# ---------------- 3b. 五张明细表、影响表与事件时间线 ----------------
sa['curCap'] = [
    {
        'country': '巴西',
        'company': '三厂 100% 厂级加总：Alumar 44.7 + Albras 46.6 + CBA Salas Fornos 37.6',
        'operating': '三厂当前全部正常运行：Alumar 2026Q3 完成重启（Alcoa 权益 Curtailed=0，全部电解槽在运行）；Albras 2025 原铝产量 44.8 万吨；CBA 当前 Salas Fornos 37.6（3T26 液态铝 9.4 万吨/季）',
        'built': '128.9', 'builtNum': 128.9, 'opNum': 128.9,
        'capRun': 128.9, 'capRestart': 0, 'capIdle': 0,
        'status': '三厂均计入正常运行段：Alumar 44.7（重启完成，Alcoa Q3 10-Q 与 South32 季报确认）；Albras 46.6（100% basis 电解产能）；CBA Salas Fornos 37.6（公司披露当前运行产能）。USGS MCS 2025e 年末产能对照 128.0；USGS 2024 年鉴设施表估计口径合计 134.7（其中 CBA 44.0e 与公司当前口径不同），差异并列说明见下方口径框。',
        'caliber': 'Alcoa 2025 10-K São Luís (Alumar) Nameplate 447 kt（Alcoa 权益 268 kt、South32 40%；2026 Q3 10-Q 确认 2026Q3 完成 268 kt 权益重启、Curtailed 为 —/0）；Hydro AR 2025 PDF p.302 Albras Electrolysis capacity 466 kmt（100% basis，Hydro 持 51% 但全额合并）；CBA 2026-03 机构演示 p.9 Salas Fornos 当前 376 ktpa。Poços de Caldas 在 10-K 中脚注明确为不含冶炼厂的铸造厂（casthouse），不计电解产能。',
        'asof': '2026Q3–2026-11（各公司最新披露）', 'url': U_AA_10Q,
    },
    {
        'country': '阿根廷',
        'company': 'Aluar Puerto Madryn（阿根廷唯一原铝生产商）',
        'operating': 'FY2026 装机平均利用率 97.9%（上年 96.8%），液态铝产量 450,677 t（45.0677 万吨，同比 +5,350 t）',
        'built': '46.0', 'builtNum': 46.0, 'opNum': 46.0,
        'capRun': 46.0, 'capRestart': 0, 'capIdle': 0,
        'status': '全部计入正常运行段。风电 Etapa II–Fase IV（56×6=336 MW）于 2026 年 8 月建成投产后，自有风电总装机达到 582 MW（此前在运 245.8 MW），属 FY2027 初投产而非 FY2026 年内。财年为 7 月—次年 6 月，不与 IAI/USGS 自然年产量直接相加。',
        'caliber': 'Aluar Prospecto de Actualización（2025-11-20 版）p.10/p.25：Puerto Madryn 原铝产能 460,000 tpa（784 台电解槽，Ampliación de Planta II 2011 年完成）；Memoria 2026（PDF p.5）载 FY2026 利用率 97.9%、液态铝 450.677（西语千分位）吨。USGS MCS 2026 未单列阿根廷，并入 Other countries。',
        'asof': 'FY2026（截至 2026-06-30）/ 2026-08 风电投产', 'url': U_ALUAR_MEM,
    },
    {
        'country': '委内瑞拉',
        'company': 'USGS 2024 矿产年鉴设施表口径：Alcasa 17.0 + Venalum 44.0',
        'operating': '非正常运行：Alcasa 在 USGS 设施表中标 1 Inactive；Bauxilum 氧化铝厂 2024-11 焙烧炉故障中断 Venalum 氧化铝供应；2024 全国原铝产量估计仅 0.8 万吨（8,000e t）',
        'built': '61.0', 'builtNum': 61.0, 'opNum': None,
        'capRun': 0, 'capRestart': 0, 'capIdle': 61.0,
        'status': '61.0 全部计入非正常运行段。依据 USGS 官方年鉴：Alcasa 带 Inactive 脚注，Venalum 炼铝原料受 Bauxilum 焙烧炉停产中断，全国 2024 原铝产量估计（0.8 万吨）仅约为设施产能（61.0 万吨）的 1.3%；无 CVG 更新官方复产披露，故不宣称精确在产产能（opNum 留空）。',
        'caliber': 'USGS Minerals Yearbook 2024 Venezuela（封面 2026 年 8 月出版，表注数据截至 2026-04-27）：FACILITIES TABLE 列 Metal 行 Alcasa Capacity 170,000 t（带脚注 1 Inactive）、Venalum 440,000 t（Facility name 栏 do. 承接上行；正文明确其氧化铝原料被 Bauxilum 故障中断）；PRODUCTION TABLE 列 Aluminum, primary, metal, unalloyed 2024 为 8,000e t（单位 Metric tons，e=Estimated）。61.0 为设施铭牌/参考产能而非当前有效产出。',
        'asof': '2024 年末口径（USGS 年鉴 2026-08 出版）', 'url': U_MYB_VE,
    },
]

sa['curOut'] = [
    {'metric': '南美洲区域合计（IAI South America）', 'country': '南美洲', 'period': '2025', 'pkey': '2025',
     'ptype': '年度(月加总)', 'value': '155.1', 'num': 155.1, 'unit': '万吨',
     'caliber': '本库按 IAI 官方 CSV South America 列 2025 年各月原值加总 1,551 kt ÷10；Includes 含 Argentina、Brazil、Venezuela（墨西哥至 2003-12、苏里南至 2001-07 退出）；无 ** 未报告国。', 'url': U_IAI},
    {'metric': '南美洲区域合计（IAI South America）', 'country': '南美洲', 'period': '2026 1—11 月', 'pkey': '2026',
     'ptype': '年度(月加总)', 'value': '142.2', 'num': 142.2, 'unit': '万吨',
     'caliber': '本库按 IAI 官方 CSV 2026 年 1—11 月原值加总 1,422 kt ÷10；上年同期 1,418 kt（141.8 万吨），同比 +0.28%（本库同长度区间自算）。', 'url': U_IAI},
    {'metric': '南美洲区域合计（IAI South America）', 'country': '南美洲', 'period': '2026-11', 'pkey': '2026-11',
     'ptype': '月度', 'value': '12.9', 'num': 12.9, 'unit': '万吨',
     'caliber': 'IAI 官方 CSV 2026-11 原值 129 kt（12.9 万吨）；上年同月 128 kt（12.8 万吨），同比 +0.8%。', 'url': U_IAI},
    {'metric': 'Albras 2025 原铝产量（100% 厂级）', 'country': '巴西', 'period': '2025', 'pkey': '2025',
     'ptype': '年度(公司年报)', 'value': '44.8', 'num': 44.8, 'unit': '万吨',
     'caliber': 'Hydro Integrated Annual Report 2025 PDF p.302「Production capacity Hydro Aluminium Metal」表 Albras Brazil 行：Primary aluminium production 448 kmt（100% basis，即 44.8 万吨）；Hydro 持股 51% 但产量与财务全额合并；铸造产量 370 kmt（37.0 万吨）不属原铝，不并入。', 'url': U_HYDRO_AR},
    {'metric': 'Brazil Aluminium 产量（South32 40% 非运营权益）', 'country': '巴西', 'period': 'FY26（2025-07—2026-06）', 'pkey': 'FY26',
     'ptype': '年度(公司财年/权益)', 'value': '14.4', 'num': 14.4, 'unit': '万吨',
     'caliber': 'South32 Quarterly Report June 2026（2026-07-20 发布）p.7：BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED) FY26 144 kt（14.4 万吨），FY25 为 138 kt，同比 +6 kt（+4%），超修订后指引 7%；财年为 2025-07—2026-06，不乘 2.5 推算全厂，也不与自然年 IAI/USGS 相加。', 'url': U_S32_JUN},
    {'metric': 'Brazil Aluminium 产量（South32 40% 权益，季度）', 'country': '巴西', 'period': '1Q FY27（2026 年 7—9 月）', 'pkey': '2026Q3(FY27Q1)',
     'ptype': '季度(公司财年/权益)', 'value': '4.0', 'num': 4.0, 'unit': '万吨',
     'caliber': 'South32 Quarterly Report September 2026（2026-10-19 发布）p.5：BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED) 1Q27 Aluminium production 40 kt（4.0 万吨），上年同季 1Q26 为 37 kt，同比 +8%（+3 kt）；官方原文确认季末全部电解槽投入运行（all pots in operation by the end of the quarter）。40% 权益季度口径。', 'url': U_S32_SEP},
    {'metric': 'Aluar Puerto Madryn 液态铝产量', 'country': '阿根廷', 'period': 'FY2026（2025-07—2026-06）', 'pkey': 'FY2026',
     'ptype': '年度(公司财年)', 'value': '45.0677', 'num': 45.0677, 'unit': '万吨',
     'caliber': 'Aluar Memoria 2026 PDF p.5：La producción total de aluminio líquido alcanzó las 450.677 toneladas（西语点分千位，即 450,677 t＝45.0677 万吨），同比多 5,350 t（上年 445,327 t），装机平均利用率 97.9%；财年为 7 月—次年 6 月，不与 IAI/USGS 自然年合计。', 'url': U_ALUAR_MEM},
    {'metric': 'CBA 液态铝产量（季度公司口径）', 'country': '巴西', 'period': '3T26（2026Q3）', 'pkey': '2026Q3',
     'ptype': '季度(公司季报)', 'value': '9.4', 'num': 9.4, 'unit': '万吨',
     'caliber': 'CBA 官方 3T26 RESULTADOS 业绩发布稿（2026-11-04）p.3 原文确认液态铝产量 94 mil toneladas（94 kt＝9.4 万吨），3T26 演示 p.10 右下液态铝产量图同为 94 kt（3T25 93 kt、2T26 94 kt）；同页 73 kt 的 Primários 为原铝销量不是产量。单季液态铝口径，不与 IAI 自然年直接相加。', 'url': U_CBA_R3},
    {'metric': '委内瑞拉原铝产量（USGS 矿产年鉴估计）', 'country': '委内瑞拉', 'period': '2024', 'pkey': '2024',
     'ptype': '年度(USGS年鉴估计)', 'value': '0.8', 'num': 0.8, 'unit': '万吨',
     'caliber': 'USGS Minerals Yearbook 2024 Venezuela PRODUCTION TABLE（p.5，Metric tons）：Aluminum, primary, metal, unalloyed 2024 = 8,000e t（0.8 万吨，e=USGS 官方估计值）；2023 为 8,000e t、2022 为 8,400e t、2021/2020 为 20,000e t。2026 年尚无委内瑞拉官方年度产量发布，此列为最新官方年鉴可比口径。', 'url': U_MYB_VE},
]

sa['planCap'] = [
    {'project': 'CBA Salas Fornos 产能提升（投资后 376 → 430 ktpa）', 'country': '巴西', 'pkey': '条件性',
     'kind': '条件性规划', 'addition': '5.4 万吨/年（37.6 → 43.0 万吨/年，即 376 → 430 ktpa）', 'addNum': 5.4,
     'start': '须先完成投资及前置技改；未公布确定投产日期',
     'status': '条件性规划：未计入当前有效供给（当前按 37.6 万吨/年计入 01 图）',
     'caliber': 'CBA 2026-03 机构演示 p.9 脚注 (1) 明确需投资才能由 376 ktpa 提至 430 ktpa；p.26 的 Restart da Sala Forno 1（+50 ktpa）为须先完成 Sala Pasta Upgrade 与 Licor Purification 的重叠子项目（376+50=426 与 430 差 4 kt），不重复计入数值列；p.25 的 Sala Fornos 3 重启 +30 ktpa 已于 2022 年完成，不在规划内。',
     'url': U_CBA_INST},
]

sa['planOut'] = [
    {'org': 'South32 Limited（Brazil Aluminium 40% 非运营权益指引）', 'horizon': 'FY2027（2026-07—2027-06）', 'pkey': 'FY2027',
     'value': '14.0', 'unit': '万吨',
     'assumption': 'South32 Quarterly Report September 2026（2026-10-19）p.5 官方产量指引：FY27 production guidance remains unchanged at 140kt（140 kt＝14.0 万吨，对应 South32 持有的 40% 非运营权益份额，非 100% 厂级产量，也非南美区域总产量预测；同报告预计 1Q27 末全部电解槽已运行）。',
     'url': U_S32_SEP},
]

sa['capPolicy'] = [
    {'date': '2026-03（机构演示）', 'pkey': '2026-03', 'group': '条件性规划扩建（未计入现有供给）',
     'item': 'CBA Salas Fornos 电解产能投资后由 376 ktpa 提升至 430 ktpa（37.6 → 43.0 万吨/年）', 'capNum': 5.4, 'valueText': '5.4',
     'condition': '正数为需投资实现的扩产净增量 430−376=54 ktpa（5.4 万吨/年）。p.26 另述的 Sala Forno 1 重启 +50 ktpa 为同一车间扩产体系中的重叠子项目（须先完成 Sala Pasta Upgrade 与 Licor Purification），只在此计一次、不另加 5.0；p.25 的 +30 ktpa 已于 2022 年完成不计入。尚未建成，不计入当前供给。',
     'org': 'Companhia Brasileira de Alumínio（CBA）', 'url': U_CBA_INST},
    {'date': '2025—2026Q3（2026Q3 完成）', 'pkey': '2026Q3', 'group': '存量复产（已兑现，非新增产能）',
     'item': 'Alumar（São Luís）电解铝重启全部完成：Alcoa 权益 268 kt 复产到位', 'capNum': None, 'valueText': '—',
     'condition': 'Alcoa 2026 Q3 10-Q 确认 2026Q3 完成其 268 kmt（26.8 万吨）权益重启；权益 Curtailed 从 2025-09-30 的 25 kt 降至 2026-06-30 的 20 kt、再降至 2026-09-30 的「—」（0），South32 季报确认季末全部电解槽运行。属存量闲置恢复且已包含在现有 128.9 万吨在产产能中，不作为未来新增产能加总，记「—」。',
     'org': 'Alcoa Corporation（SEC 10-Q）', 'url': U_AA_10Q},
    {'date': '2026-10-15 / 2026-10-29（Q3 10-Q）', 'pkey': '2026-10-15', 'group': '股权与控制权变更（非产能增减）',
     'item': 'Alcoa 收购 South32 铝价值链资产（含 Alumar 电解 40% 权益，不含 Mozal）：股东已批准，待交割', 'capNum': None, 'valueText': '—',
     'condition': '2026-06-30 签 Umbrella Implementation Deed（07-01 公告），2026-10-15 South32 股东批准；Alcoa S-4 已生效、2026-09 完成 26 亿美元发债筹资。预计 2027 年上半年（Closing expected in the first half of 2027）交割，仍须监管批准。交易含 South32 在 MRN 33%、Alumar 精炼 36%、Alumar 电解 40% 等权益；对价为 31 亿美元现金＋约 1,700 万股 Alcoa 股票（约定值约 10 亿美元）＋最高 7.5 亿美元或有对价（现金部分自 10-15 起另计 5% 年化 ticking fee）。交割后 Alcoa 持 Alumar 电解 100% 权益（原 60%），属股权归集，不增减物理产能。',
     'org': 'Alcoa Corporation（SEC 10-Q）', 'url': U_AA_10Q},
    {'date': '2026-01-29 签约 / 2026-11-04 未交割', 'pkey': '2026-01-29', 'group': '股权与控制权变更（非产能增减）',
     'item': 'Votorantim 拟向 Chalco（67%）与 Rio Tinto（33%）合资公司出售 CBA 68.596% 控股权', 'capNum': None, 'valueText': '—',
     'condition': 'CBA 2026-01-29 Material Fact 披露 SPA 签署（446,606,615 股＝总股本与表决权的 68.596%；Rio Tinto 公告 R$10.50/股、对应约 9.026 亿美元），交割须获 CADE、中国/德国/韩国/乌拉圭反垄断机构及 ANEEL/CCEE 等批准。CBA 2026-11-04 3T26 报告明确「截至本报告发布日交易尚未完成」。属股权变更，不直接改变 CBA 当前 37.6 万吨电解产能，记「—」。',
     'org': 'CBA（Material Fact 与 3T26 报告）', 'url': U_CBA_R3},
    {'date': '2026-06-05（决议）/ 2026-12-15（期限点）', 'pkey': '2026-06-05', 'group': '政策与原料/电力约束（未公告精确产能吨数）',
     'item': '阿根廷能源秘书处 Resolución 130/2026 将 Aluar 电力来源 Futaleufú 水电特许权延至最长 2026-12-15', 'capNum': None, 'valueText': '—',
     'condition': 'Aluar Memoria 2026 p.3 披露：Futaleufú 水电特许权原 2025-06-15 到期，经 Resolución 231/2025、374/2025、503/2025 多次短期延长后，由 2026-06-05 第 130/2026 号决议延至最长 2026-12-15 或新一轮全国及国际公开招标完成孰先（届时可提前 90 天终止）。FY2026 该水电供 Aluar 2,946,785 MWh（约占总用电 43.2%），影响电力保障与成本，但未公告减产吨数，记「—」。',
     'org': 'Aluar（引阿根廷能源秘书处决议）', 'url': U_ALUAR_MEM},
    {'date': '2024-11（故障）/ 2026-08（年鉴出版）', 'pkey': '2024-11', 'group': '政策与原料/电力约束（未公告精确产能吨数）',
     'item': '委内瑞拉唯一氧化铝厂 Bauxilum 焙烧炉故障，中断 Venalum 冶金级氧化铝供应', 'capNum': None, 'valueText': '—',
     'condition': 'USGS 2024 委内瑞拉矿产年鉴正文记载：2024 年 11 月 Bauxilum 唯一活性焙烧炉 Calciner 102 故障使该唯一氧化铝厂停止运行，中断了供应给 C.V.G. Venalum 炼铝的冶金级氧化铝生产（halted production of metallurgical-grade alumina used by C.V.G. Venalum for aluminum production），截至 2024 年底无未来进展更新；2024 全国原铝产量估计仅 8,000e t（0.8 万吨）。官方未公告当期减产吨数，不以设施产能 61.0 与产量的差值冒充官方减产数字加总，记「—」。',
     'org': 'USGS Minerals Yearbook 2024 Venezuela', 'url': U_MYB_VE},
    {'date': '2025-03 / 2025-06（税率生效）', 'pkey': '2025-06', 'group': '政策与原料/电力约束（未公告精确产能吨数）',
     'item': '美国对铝及铝制品进口关税由 25% 上调至 50%，持续影响南美铝出口流向', 'capNum': None, 'valueText': '—',
     'condition': 'USGS MCS 2026 Events and Trends 载：2025 年 3 月美国对铝及铝衍生品征收 25% 关税并取消国别豁免，6 月关税翻倍至 50%（英国维持 25%）。Aluar Memoria 2026 p.3 亦确认其最大出口目的地美国的 50% 铝关税持续适用、直接影响其供需关系。属贸易与价格政策，未伴随本区电解产能增减吨数公告，记「—」。',
     'org': 'USGS / Aluar（官方文件）', 'url': U_MCS},
]

sa['events'] = [
    {'date': '2026-11-04', 'org': 'Companhia Brasileira de Alumínio（CBA）', 'type': '季度业绩与股权进展', 'tone': 'neutral',
     'title': '3T26 官方报告：液态铝产量 94 kt、平均生产成本 R$11,845/t；Chalco/Rio Tinto 股权交易仍未完成',
     'impact': '自有发电同比增 15% 并满足铝生产 100% 用电（自发电均价 R$112/MWh、外购合同均价 R$381/MWh）；不含折旧现金成本 US$2,018/t（含折旧总成本 R$11,845/t）；股权交割仍待先决条件与监管批准',
     'url': U_CBA_R3},
    {'date': '2026-10-29', 'org': 'Alcoa Corporation（SEC 10-Q）', 'type': '法定披露：复产完成', 'tone': 'good',
     'title': '2026 Q3 10-Q：完成 Alumar 冶炼厂重启（268 kt Alcoa 权益），Curtailed 降至「—」（0）',
     'impact': '10-Q 产能表 Alumar 权益 Curtailed 由 2025-09-30 的 25 kt、2026-06-30 的 20 kt 降至 0；Alumar 由存量爬坡转为全部权益产能完成重启，01 图按全厂在产列示',
     'url': U_AA_10Q},
    {'date': '2026-10-19', 'org': 'South32 Limited（官网季报）', 'type': '季度产量与指引', 'tone': 'good',
     'title': 'September 2026 季报：Brazil Aluminium 1Q FY27 权益产量 40 kt（+8%），季末全部电解槽在运行',
     'impact': '40% 非运营权益口径产量 40 kt（上年同季 37 kt）；FY2027 全年 40% 权益产量指引维持 140 kt（14.0 万吨）；不含已停产的 Mozal',
     'url': U_S32_SEP},
    {'date': '2026-10-15', 'org': 'South32 Limited（官网新闻）', 'type': '并购股东批准', 'tone': 'policy',
     'title': 'South32 股东大会批准向 Alcoa 出售铝价值链资产（不含 Mozal）',
     'impact': '管理层表示交易按计划预计在 2027 年上半年（June 2027 half year）完成交割，仍须相关监管批准；Alcoa 对 Alumar 电解权益将由 60% 升至 100%',
     'url': U_S32_SEP_NEWS},
    {'date': '2026-09-04（审计报告日）', 'org': 'Aluar Aluminio Argentino S.A.I.C.', 'type': '年度财报（公司财年）', 'tone': 'good',
     'title': 'Memoria 2026：Puerto Madryn 液态铝 450,677 t（+5,350 t），装机平均利用率 97.9%',
     'impact': 'FY2026（2025-07—2026-06）利用率高于上年 96.8%；风电第四期 56×6 MW 于 2026 年 8 月投产，风电总装机达 582 MW（晚于 FY2026 结束日，修正 Hy 财年归属）',
     'url': U_ALUAR_MEM},
    {'date': '2026-08（封面出版月）', 'org': '美国地质调查局（USGS）', 'type': '官方矿产年鉴·委内瑞拉', 'tone': 'warn',
     'title': '2024 矿产年鉴委内瑞拉卷：设施产能 Alcasa 17 万吨（Inactive）、Venalum 44 万吨，全国原铝产量估计仅 0.8 万吨',
     'impact': '2024-11 Bauxilum 唯一活性焙烧炉故障中断 Venalum 氧化铝供应；弥补 USGS MCS 不单列委内瑞拉与 CVG 官网维护的数据缺口，支撑委内瑞拉 61.0 万吨设施产能归入非正常运行段',
     'url': U_MYB_VE},
    {'date': '2026-08（封面出版月）', 'org': '美国地质调查局（USGS）', 'type': '官方矿产年鉴·巴西', 'tone': 'neutral',
     'title': '2024 矿产年鉴巴西卷：2024 原铝产量 1,100,000e t；设施表列 Albras 46.0e / Alumar 44.7e / CBA 44.0e 万吨',
     'impact': '巴西 2024 产量与 MCS 的 e1,100 kt 一致；设施表 CBA 44.0 万吨估计值高于 CBA 自报当前运行产能 37.6 万吨，本页按公司当前在产口径画主柱并并列披露差异',
     'url': U_MYB_BR},
    {'date': '2026-07-20', 'org': 'South32 Limited（官网季报）', 'type': '财年产量（40% 权益）', 'tone': 'neutral',
     'title': 'Quarterly Report June 2026：Brazil Aluminium FY26 权益产量 144 kt，同比 +6 kt',
     'impact': '较 FY25 的 138 kt 增长 4%，超修订后指引 7%（South32 财年 2025-07—2026-06）；股权出售给 Alcoa 的交易当时预计 H2 FY27 完成（后经 10 月股东批准维持 2027 上半年）',
     'url': U_S32_JUN_NEWS},
    {'date': '2026-06-05', 'org': 'Aluar（披露阿根廷能源秘书处 Resolución 130/2026）', 'type': '电力特许权政策', 'tone': 'warn',
     'title': 'Futaleufú 水电特许权延期上限确定为 2026-12-15 或新公开招标完成孰先',
     'impact': 'Aluar FY2026 约 43.2% 用电来自该水电；新特许权招标结果与后续电价条款将影响其电力成本与生产稳定性（本集团尚无产能吨数变动公告）',
     'url': U_ALUAR_MEM},
    {'date': '2026-03（PDF 生成 2026-03-19）', 'org': 'Companhia Brasileira de Alumínio（CBA）', 'type': '条件性扩产规划', 'tone': 'policy',
     'title': '机构演示披露 Salas Fornos 需投资由 376 ktpa 提至 430 ktpa；Sala Forno 1 重启拟 +50 ktpa',
     'impact': '净扩产目标 +54 ktpa（+5.4 万吨/年）未计入当前在产产能；Sala Forno 1 重启须先完成 Sala Pasta Upgrade 与 Licor Purification，与 376→430 目标重叠不重复加总',
     'url': U_CBA_INST},
    {'date': '2026-02-13', 'org': 'Norsk Hydro ASA', 'type': '年度报告发布', 'tone': 'neutral',
     'title': 'Hydro 发布 Integrated Annual Report 2025：Albras 电解产能 466 kmt、2025 原铝产量 448 kmt',
     'impact': 'Hydro 官方新闻稿确认发布日为 2026-02-13（修正 Hy 误用的网页 Updated 2026-06-30）；Albras 数据位于 PDF p.302 附表（修正 Hy 误写的 p.155/156），Hydro 持股 51% 全额合并',
     'url': U_HYDRO_PR},
    {'date': '2026-02（MCS 2026）', 'org': '美国地质调查局（USGS）', 'type': '官方年度统计锚点', 'tone': 'neutral',
     'title': 'MCS 2026 铝分册：巴西 2025e 产量 1,200 kt、年末产能 1,280 kt（2024 为 e1,100 / 1,280 kt）',
     'impact': '本页按同表计算 2025e 产量/年末产能比值 93.8%（120/128）；2025e 为 USGS 在 2026-02 刊印时点的官方估计口径（e=Estimated），非本库臆造',
     'url': U_MCS},
    {'date': '2026-01-30', 'org': 'Rio Tinto（SEC Form 6-K 附件公告）', 'type': '法定公告：并购条款与资产概况', 'tone': 'policy',
     'title': 'Rio Tinto 公告与 Chalco 组成 33%/67% 合资公司收购 Votorantim 所持 CBA 68.596% 股份',
     'impact': '现金对价 R$10.50/股（对应 Votorantim 持股约 9.026 亿美元，Rio Tinto 份额约 2.978 亿美元）；公告描述 CBA 拥有 1.6 GW 可再生发电组合、约 0.4 Mt 冶炼产能（属约数描述，精确当前产能以 CBA 自报 37.6 万吨为准）',
     'url': U_RIO_6K},
    {'date': '2026-01-29', 'org': 'Companhia Brasileira de Alumínio（CBA Material Fact）', 'type': '重大事实公告：SPA 签署', 'tone': 'policy',
     'title': 'CBA 披露控股股东 Votorantim 签署股权购买协议，出售全部 68.596% 持股（修正日期）',
     'impact': '正式签约日为 2026-01-29（修正 Hy 把 4T25 演示 PDF 生成时间 2026-03-05 当成事件日期）；交割须获 CADE、中/德/韩/乌拉圭反垄断及 ANEEL/CCEE 等批准，并触发后续强制要约收购 OPA',
     'url': U_CBA_MF},
    {'date': '2026-12-28 核读', 'org': 'Corporación Venezolana de Guayana（CVG）', 'type': '官方渠道状态留痕', 'tone': 'warn',
     'title': 'CVG 官网仍处改版维护（Nueva Versión en Construcción），委内瑞拉最新官方锚点采用 USGS 年鉴',
     'impact': 'CVG 未发布可在线核验的 Venalum/Alcasa 2025/2026 产能或复产公告，故不采用媒体/咨询机构二手估算，改用 2026-08 出版的 USGS 官方矿产年鉴口径并标明时点',
     'url': U_CVG},
]

# ---------------- 4. 信源登记表（与页面引用 URL 严格一一对应） ----------------
def S(key, org, title, pub_date, url, access_way, key_facts, caliber_risk):
    return {'key': key, 'org': org, 'title': title, 'pub_date': pub_date, 'url': url,
            'access_way': access_way, 'tier': 'primary', 'key_facts': key_facts, 'caliber_risk': caliber_risk}

SOURCES = [
    S('sa_iai', '国际铝业协会（IAI）', 'Primary Aluminium Production 官方统计页（Includes 国别表、定义与全量月度 CSV 导出）',
      '持续更新（本地导出至 2026-11）', U_IAI, '官网统计页与公开 CSV（数据库本地缓存 IAI_primary_aluminium_all_data.csv）核读',
      ['South America Includes：Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；现行列无 ** 未报告国',
       '2024 全年 1,521 kt（152.1 万吨）、2025 全年 1,551 kt（155.1 万吨）、2025 1—11 月 1,418 kt（141.8 万吨）、2026 1—11 月 1,422 kt（142.2 万吨，同比 +0.28%）、2026-11 为 129 kt（12.9 万吨，同比 +0.8%）'],
      '单位为 kt（液态原铝，不含合金添加剂与再生铝）；本页按 kt÷10 换算万吨。IAI 月度值会随成员补报回溯修订；墨西哥自 2004-01、苏里南自 2001-08 起退出本列，长历史拼接需注意。'),
    S('sa_mcs', '美国地质调查局（USGS National Minerals Information Center）', 'Mineral Commodity Summaries 2026 — Aluminum（MCS 2026）',
      '2026-02', U_MCS, '官网 PDF 直接下载（curl 200）并用 pypdf 提取 p.2 表格与 Events and Trends',
      ['World Smelter Production and Capacity 表：Brazil Smelter production 2024 e1,100、2025e 1,200；Yearend capacity 2024 1,280、2025e 1,280（单位 thousand metric tons，即 kt）',
       'Other countries 产量 6,680 / 7,000 kt、年末产能 10,500 / 11,000 kt（全球余项，非南美合计）；World total (rounded) 产量 72,800 / 74,000 kt、产能 78,800 / 79,700 kt',
       '正文：In March, the United States imposed a 25% tariff on aluminum... By June, tariffs doubled to 50% ad valorem for most countries'],
      'e = Estimated（USGS 官方估计值，按不超过三位有效数字舍入），2025e 为 2026-02 刊发时点对 2025 全年与年末产能的估计口径，后续版本可回溯修订。南美仅单列巴西，阿根廷与委内瑞拉在 Other countries，不可由 Other countries 反推。'),
    S('sa_myb_br', '美国地质调查局（USGS）', '2024 Minerals Yearbook — Brazil（Volume III, Area Reports: International）',
      '2026-08', U_MYB_BR, '官网 PDF 直接下载并用 pypdf layout 模式核读封面、p.9 Production Table、p.11 Facilities Table',
      ['封面 U.S. Geological Survey / August 2026；Suggested citation 注明 Minerals yearbook 2024, volume III（DOI 10.5066/P1KEQASH）',
       'PRODUCTION TABLE—BRAZIL（Metric tons, gross weight）：Aluminum, primary, metal 2020 685,100；2021 771,700；2022 810,900；2023 1,021,700；2024 1,100,000e',
       'FACILITIES TABLE—BRAZIL（Metal 行）：Albras Barcarena smelter 460,000e t；Alcoa-South32 JV Sao Luis (Alumar) smelter 447,000e t；CBA Alumínio City smelter 440,000e t'],
      '封面出版月为 2026-08（表注数据收录至 2026-05-13，PDF 元数据生成时间为 2026-10-27）。设施表产能多带 e（估计值），其中 CBA 44.0 万吨估计高于 CBA 自报的当前运行产能 37.6 万吨；且该表部分氧化铝产能存在明显排版异常（如 CBA 精炼厂列 6,400,000e t），本页只引用电解 Metal 行并与公司披露交叉。'),
    S('sa_myb_ve', '美国地质调查局（USGS）', '2024 Minerals Yearbook — Venezuela（Volume III, Area Reports: International）',
      '2026-08', U_MYB_VE, '官网 PDF 直接下载并用 pypdf layout 模式与字符坐标核读封面、p.4 正文、p.5 产量表、p.6 设施表与 p.8 脚注',
      ['封面 August 2026；PRODUCTION TABLE—VENEZUELA（单位 Metric tons, gross weight）：Aluminum, primary, metal, unalloyed 2020 20,000e、2021 20,000e、2022 8,400e、2023 8,000e、2024 8,000e（即 2024 为 0.8 万吨）',
       'FACILITIES TABLE—VENEZUELA：Alumina Bauxilum Refinery in Puerto Ordaz 脚注 1 产能 2,000,000 t；Metal 行 Alcasa Capacity 170,000 t（Facility name 带脚注 1）、Venalum Capacity 440,000 t（Facility name 为 do. 承接上行）；表末脚注 1 = Inactive',
       '正文 Aluminum and Bauxite and Alumina 段：In November 2024, Bauxilum alumina refinery became nonoperational following a breakdown on the company\'s Calciner 102... The incident halted production of metallurgical-grade alumina used by C.V.G. Venalum for aluminum production. By the end of 2024, there was no update on the future of the company'],
      'Venalum 行 Facility name 印作 do.（ditto）且该单元格无单独印刷的上标 1 字符，故本页对「Inactive」严格表述为 Alcasa 带 1 Inactive、Bauxilum 标 Inactive 且官方正文明确其故障中断 Venalum 氧化铝原料；据此结合极低产量估计把 61.0 万吨设施产能归入非正常运行段，opNum 不填精确值。表注数据截至 2026-04-27，2026 年委内瑞拉当年产量无官方更新。'),
    S('sa_aa_10k', 'Alcoa Corporation（SEC EDGAR）', 'Alcoa 2025 Form 10-K（财政年度截至 2025-12-31）',
      '2026-02-26', U_AA_10K, 'SEC EDGAR 合规 UA 下载 HTML（约 8.9 MB，200）并检索正文与表格',
      ['冶炼产能表：Brazil São Luís (Alumar) Nameplate Capacity 447（千 mtpy）、Alcoa Corporation Consolidated Capacity 268（Alcoa 权益份额）；脚注 (2)：The Poços de Caldas facility is a casthouse and does not include a smelter.',
       'idle capacity includes ... 25,000 mtpy at the Alumar smelter（承接 Alcoa consolidated 2,645,000 mtpy 冶炼口径，故 25 kt 为 Alcoa 权益口径）；As of December 31, 2025 权益口径约 91% 运行',
       'Alumar purchases power under several long-term power purchase agreements that expire in 2038. Long-term power secured is from renewable sources.'],
      '447 kt 为 100% 厂级铭牌，268 kt 与 25 kt 闲置、91% 运行均为 Alcoa 60% 权益口径，不得混算；Alumar 运行状态已有 2026 Q3 10-Q 更新（重启已完成、Curtailed 0），本页主图采用更新后的状态。'),
    S('sa_aa_10q', 'Alcoa Corporation（SEC EDGAR）', 'Alcoa 2026 Q3 Form 10-Q（报告期截至 2026-09-30）',
      '2026-10-29', U_AA_10Q, 'SEC submissions JSON 定位 accession 0001193125-26-437885 后下载 HTML（约 4.8 MB）并用 BeautifulSoup 解析产能表',
      ['Capacity Restarts 段：During the third quarter of 2026, the Company completed the restart of the Alumar (Brazil) smelter after the continued progress in the second quarter of 2026. The total annual capacity of the site is 268 kmt (Alcoa share).',
       '产能表 São Luís (Alumar) (3) Brazil：September 30, 2026 Capacity 268 / Curtailed —；June 30, 2026 Capacity 268 / Curtailed 20；September 30, 2025 Capacity 268 / Curtailed 25。脚注 (3)：In the third quarter of 2026, the Company completed the restart of its 268 kmt share of capacity at the Alumar smelter... The restart was announced in the third quarter of 2021 and production began in the second quarter of 2022.',
       'AliGroup Acquisition（Note C）：收购 South32 在 Worsley 86%、Hillside 100%、MRN 33%、Alumar refinery 36%、Alumar smelter 40% 权益（不含 Mozal）；S-4 已生效、2026 年 9 月完成 26 亿美元发债；On October 15, 2026, South32 shareholders approved the Transaction；对价 $3,100M 现金＋约 17M 股 Alcoa 股票（约定值约 $1,000M）＋最高 $750M 或有对价＋自 2026-10-15 起现金部分 5% 年化 ticking fee；Closing is expected in the first half of 2027, subject to... regulatory approvals'],
      '268 kmt 与 Curtailed 均严格为 Alcoa 60% 权益口径（对应该厂部分）；100% 未限产比例（本页 progressBars 的 100%）为本库按 268 与 0 自算并标 origin=tool，不等于官方公布的全年产量利用率。'),
    S('sa_rio_6k', 'Rio Tinto（SEC Form 6-K Exhibit 99.16）', 'Media Release: Rio Tinto strengthens its global low-carbon aluminium footprint through joint acquisition with Chalco of Votorantim\'s interest in CBA',
      '2026-01-30', U_RIO_6K, 'WebSearch 读取 SEC 官方 6-K 附件全文',
      ['Rio Tinto 与 Chalco 签署最终协议，通过 33% Rio Tinto / 67% Chalco 持有的合资公司收购 Votorantim 持有的 CBA 68.596% 控股权',
       '现金对价 R$10.50/股（较 20 日 VWAP R$8.67 溢价约 21.2%），对应 Votorantim 股权价值约 $902.6M（Rio Tinto 份额约 $297.8M）；交割后触发剩余股份强制要约（OPA）',
       'CBA 背景：1.6 GW 可再生发电资产组合（21 座水电厂及风电场）、铝业务 100% 可再生电力、Alumínio Complex 含 0.8 Mt 氧化铝精炼产能与约 0.4 Mt 铝冶炼产能'],
      '公告日期为 2026-01-30（CBA 本地 Material Fact 日期为 2026-01-29 圣保罗时间）；文中约 0.4 Mt 为约数描述，精确当前产能采用 CBA 官方演示 376 ktpa。'),
    S('sa_hydro_ar', 'Norsk Hydro ASA', 'Integrated Annual Report 2025',
      '2026-02-13', U_HYDRO_AR, '官网 PDF 用 pypdf 逐页核读（本轮重下超时，沿用本轮早前已核读的 p.302 原文与 europe 台账 p.302 记录交叉确认）',
      ['Production capacity Hydro Aluminium Metal 附表（PDF p.302）Albras Brazil 行：Electrolysis capacity 466 kmt (100% basis)、Casthouse 460 kmt；Primary aluminium production 448 kmt、Casthouse production 370 kmt',
       'Hydro 持 Albras 51% 股份，产量与财务全额合并（fully consolidated）；长期可再生电力为其巴西运营基础'],
      '466 与 448 为 100% 厂级口径，不乘 51%；448 kmt 是 2025 自然年原铝产量而非产能，370 kmt 是铸造产量不属原铝。发布日以官方新闻稿 2026-02-13 为准（网页底部 Updated 2026-06-30 是页面更新日期）。'),
    S('sa_hydro_pr', 'Norsk Hydro ASA', '官方新闻稿：Integrated Annual Report 2025: Increasing resilience to reach 2030 ambitions',
      '2026-02-13', U_HYDRO_PR, 'WebSearch 检索 hydro.com 官方新闻页并读取 Published 日期',
      ['页面明确标注 Published: February 13, 2026；Annual Report 2025 官方发布入口'],
      '仅用于确认年报正式发布日期与入口，Albras 产能与产量数值以年报 PDF p.302 表为准。'),
    S('sa_s32_jun', 'South32 Limited', 'Quarterly Report — June 2026（PDF）',
      '2026-07-20', U_S32_JUN, 'WebSearch 读取 south32.net 官方 PDF 全文（curl 直连 PDF 被 403 拦截，浏览器与搜索可读）',
      ['p.7 BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：Brazil Aluminium saleable production increased by 4% (or 6kt) to 144kt in FY26, exceeding revised guidance by 7%, as the smelter continued to ramp-up all three potlines.',
       'p.12 Approved for release to the market ... 20 July 2026；1 July 2026 公告出售铝价值链资产（excluding Mozal Aluminium）隐含 EV 最高 US$5.6B'],
      '144 kt 是 South32 40% 非运营权益产量、South32 财年 FY26（2025-07—2026-06）口径，不能乘 2.5 当作全厂产量；South32 官网 PDF 对裸 curl 返回 403 反爬，但来源为官方公开 PDF。'),
    S('sa_s32_jun_news', 'South32 Limited', 'Quarterly Report June 2026 官方新闻发布页',
      '2026-07-20', U_S32_JUN_NEWS, 'WebSearch 读取 south32.net 官方 HTML 页',
      ['发布日期 2026-07-20，提供 June 2026 Quarterly Report PDF 官方下载链接'],
      '新闻页为季报导读，精确数值以同链接 PDF 为准。'),
    S('sa_s32_sep', 'South32 Limited', 'Quarterly Report — September 2026（PDF）',
      '2026-10-19', U_S32_SEP, 'WebSearch 读取 south32.net 官方 PDF 全文（p.1–2、p.5、p.7–9）',
      ['p.5 BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：1Q27 Aluminium production 40 kt（1Q26 37 kt，+8%）；Brazil Aluminium saleable production increased by 8% (or 3kt) to 40kt in the September 2026 quarter, as the smelter ramped-up, with all pots in operation by the end of the quarter. FY27 production guidance remains unchanged at 140kt.',
       'Production summary：Brazil Aluminium (non-operated) 4Q26 37 / 1Q27 40 / FY27e 140 kt',
       'p.2 Corporate update：On 15 October 2026, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa Corporation (the Transaction) at our Annual General Meeting. The Transaction is expected to complete in the June 2027 half year, subject to satisfaction or waiver of remaining conditions precedent.'],
      '40 kt 与指引 140 kt 均为 40% 权益口径（South32 财年 1Q FY27＝2026 年 7—9 月，FY27＝2026-07 至 2027-06）；June 2027 half year 即 2027 自然年上半年（H2 FY27），与 Alcoa 10-Q 表述一致。'),
    S('sa_s32_sep_news', 'South32 Limited', 'Quarterly Report September 2026 官方新闻页',
      '2026-10-19', U_S32_SEP_NEWS, 'FetchURL 工具直接抓取 200 成功并核对全文',
      ['On 15 October, South32 shareholders approved the sale of our aluminium value chain assets to Alcoa.',
       'The transaction remains on track for completion in the June 2027 half year, subject to relevant regulatory approvals'],
      '新闻页为季报导读，产量吨数以季报 PDF 为准；页面本身可在浏览器直接打开。'),
    S('sa_s32_ba', 'South32 Limited', 'Brazil Aluminium 官方运营资产页',
      '持续更新（页面更新于 2026-07）', U_S32_BA, 'WebSearch 读取 south32.net 官方资产页',
      ['South32 holds a 40 per cent share in the non-operated Alumar aluminium smelter... Alcoa holds a 60 per cent share.',
       'It has a solid metal production capacity of 447kt per year. South32 share powered by 100 per cent renewable power.',
       'Mozal Aluminium 位于莫桑比克 Maputo（South32 持 63.7%），2026 年 3 月进入 care and maintenance'],
      '447 kt/年为全厂金属产能参考口径，股权比例为 40% 非运营权益；Mozal 位于非洲不纳入南美。'),
    S('sa_cba_mf', 'Companhia Brasileira de Alumínio（CBA）', 'Material Fact（Fato Relevante）：控股股东 Votorantim 签署 SPA 出售 68.596% CBA 股权',
      '2026-01-29', U_CBA_MF, 'WebSearch 读取官方 MZI file manager PDF 全文',
      ['São Paulo, 29 de janeiro de 2026：Votorantim 签署 SPA 向 Chalco 与 Rio Tinto 出售 446.606.615 股，占总股本与表决权的 68.596%',
       '交割先决条件：CADE、中国/德国/韩国/乌拉圭反垄断机构批准，以及 ANEEL、CCEE 等监管批准；交割后买方有义务进行 OPA 公开要约（拟同步寻求退市要约）'],
      '正式签约日期是 2026-01-29（修正 Hy 把 4T25 演示 PDF 生成日期 2026-03-05 当作签约日期）；本 PDF 只确认签约与条件，后续是否交割以 3T26 报告为准。'),
    S('sa_cba_inst', 'Companhia Brasileira de Alumínio（CBA）', 'Apresentação Institucional（2026-03 机构演示，4T25 版）',
      '2026-03-19', U_CBA_INST, '官网 MZI file manager 下载 PDF（6.4 MB）用 pypdf 逐页检索与全文读取 p.9、p.25、p.26',
      ['p.9 Negócio Alumínio：Salas Fornos 标 430ktpa (¹)；脚注 (1) 原文 O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos.（当前 376 ktpa → 投资后 430 ktpa，净增 54 ktpa）',
       'p.26 Pipeline robusto de projetos：Restart da Sala Forno 1* — Adiciona 50ktpa de capacidade na produção de alumínio líquido；脚注 * Projeto a ser executado após a conclusão do Upgrade da Sala Pasta e da Purificação do Licor',
       'p.25 历史项目：Restart de 78 fornos Sala Fornos 3 — Adiciona 30ktpa de capacidade，明确标 Concluído em 2022'],
      '37.6 万吨为 CBA 自报当前 Salas Fornos 产能，43.0 万吨为需投资实现的目标产能；Sala Forno 1 的 +50 ktpa 与 376→430 目标范围重叠（376+50=426 与 430 差 4 kt），不可重复相加；Sala Fornos 3 的 +30 ktpa 已于 2022 年完成，不属于未来规划。'),
    S('sa_cba_r3', 'Companhia Brasileira de Alumínio（CBA）', '3T26 RESULTADOS 官方业绩发布稿（Release de Resultados）',
      '2026-11-04', U_CBA_R3, '官网 filemanager-cdn 下载 PDF 用 pypdf 提取 p.2–3 核对',
      ['p.2 日期 São Paulo, 04 de novembro de 2026；p.3 摘要：...produção de alumínio líquido de 94 mil toneladas e custo médio de produção de R$11.845/t',
       'Capital Market 段：截至 30/09/2026 CBAV3 收 R$11.23；按 2026-01-29 Material Fact 向 Chalco 与 Rio Tinto 出售 68.596% 股权（参考价 R$10.50/股），As of the date of this report, the transaction had not yet been completed.（葡萄牙语：Até a data de emissão desse relatório, a operação não havia sido concluída.）'],
      '94 kt 是 3T26 单季液态铝产量（公司口径），不是原铝单列销量；未交割结论截至 2026-11-04 官方报告发布日。'),
    S('sa_cba_p3', 'Companhia Brasileira de Alumínio（CBA）', 'Apresentação de Resultados 3T26（业绩演示 PDF）',
      '2026-11-04', U_CBA_P3, '官网 filemanager-cdn 下载 PDF 用 pypdf layout 版面模式逐列对齐核读 p.10、p.11、p.12',
      ['p.10：Primários 销量 72/73/73 kt、Transformados 34/31/31 kt、Reciclagem 26/27/28 kt、Total 销量 132/131/132 kt（对应 3T25/2T26/3T26）；右下 Volume de Produção de Alumínio Líquido (kt) 为 93 / 94 / 94 kt',
       'p.11：Balanço Energético 下 CUSTO MÉDIO (R$/MWH) 表——CONTRATOS 2024 246、2025 411、3T25 399、2T26 373、3T26 381；GERAÇÃO PRÓPRIA 2024 99、2025 108、3T25 107、2T26 114、3T26 112；标题 Geração própria cresceu 15% vs. 3T25, atendendo 100% das necessidades de energia na produção de alumínio',
       'p.12：Custo de Produção do Alumínio Líquido 3T25 12.121（Depreciação 1.442 / Cash Cost 10.679）、2T26 11.891（1.403 / 10.488）、3T26 11.845（1.470 / 10.375）R$/t；底部 US$ Cash cost（按当季平均汇率折算）3T25 US$1.959/t、2T26 US$2.077/t、3T26 US$2.018/t'],
      'US$2,018/t 是不含折旧的 cash cost 换算值（10.375÷5.14≈2,018），含折旧总成本为 R$11,845/t；必须用 layout 模式对齐列，避免把 73 kt 原铝销量误读成液态铝产量。'),
    S('sa_aluar_mem', 'Aluar Aluminio Argentino S.A.I.C.', 'Memoria y Estados Financieros Consolidados al 30 de junio de 2026（2025-2026 财年年报）',
      '2026-09-04（审计报告签署日）', U_ALUAR_MEM, '官网 CDN PDF 直接下载（约 2.9 MB）用 pypdf 核读 p.3、p.5、p.8、p.9、p.11、p.56',
      ['p.5 LA PRODUCCIÓN — PLANTA DE PUERTO MADRYN：La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9% (comparable con el 96,8% del ejercicio anterior). La producción total de aluminio líquido alcanzó las 450.677 toneladas, siendo este volumen superior en 5.350 toneladas respecto del ejercicio anterior.（西语点分千位：450,677 t，上年 445,327 t）',
       'p.3 / p.8 风电：Etapa II – Fase IV 于 2026 年 8 月完成建设、安装与调试（finalizó durante el mes de agosto de 2026 la construcción...），56 台×6 MW＝336 MW，投资约 USD 400 millones；Con la finalización de este proyecto, se dispone de una capacidad total de generación eólica de 582 MW.（此前已运行风电 245.8 MW 见 Prospecto）',
       'p.5 用电结构：总耗电 6.819.827 MWh，其中 Futaleufú 水电 2.946.785 MWh、自备热电 3.048.718 MWh、自有风电 824.324 MWh；p.11 可再生电力消费占 55,3%（占阿根廷全国风电装机 13%）',
       'p.3 特许权：Futaleufú 特许权原 2025-06-15 到期，经 Resolución 231/2025、374/2025（2025-09-15）、503/2025（2025-12-11）延长至 2026-06-15 后，最终经 Resolución 130/2026（2026-06-05）延至最长 2026-12-15 inclusive（或新公开招标完成孰先，可提前 90 天终止）；购电合同随特许权延长继续执行',
       'p.3 关税：美国（公司最大出口目的地）对铝进口持续适用 50% 关税（aranceles del 50%）'],
      '财年为 2025-07-01 至 2026-06-30，与 IAI/USGS 自然年不同；582 MW 风电是在 2026 年 8 月（财年后、年报发布前）才全部投产的，不可写成 FY2026 年内扩至 582 MW；液态铝含后续浇铸/直售分配，不与其他厂自然年产量相加。'),
    S('sa_aluar_pro', 'Aluar Aluminio Argentino S.A.I.C.', 'Prospecto de Actualización（债券招募说明书更新版，2025）',
      '2025-11-20', U_ALUAR_PRO, '官网 CDN PDF 直接下载用 pypdf 核读 p.10、p.13、p.15、p.23、p.25、p.26',
      ['p.10 / p.25：capacidad de producción de aluminio primario de 460.000 toneladas anuales en su planta de Puerto Madryn；784 cubas con una capacidad instalada de 460.000 toneladas anuales',
       'p.13：La Ampliación de Planta II culminó en 2011 y permitió un incremento de la producción a 460.000 toneladas anuales（投资约 US$1.300 millones）；截至 2024 年完成前三期风场装机 245.8 MW',
       'p.23：并行的第四期（56×6 MW＝336 MW）在建，完成后风电总容量 582 MW'],
      'Prospecto 于 2025-11 签发，当时第四期风电仍在建（预估 2026Q4 完工），后来 Memoria 2026 确认实际于 2026-08 提前完工；产能 46.0 万吨不受风电投产时间影响。'),
    S('sa_aluar_inv', 'Aluar Aluminio Argentino S.A.I.C.', 'Inversores 官方投资者关系页',
      '持续更新', U_ALUAR_INV, '官网公开投资者入口页（指向 Memoria 与 Prospecto PDF）',
      ['提供 Aluar 年度财报（EEFF/Memoria）与 Prospecto de Actualización 官方 PDF 下载入口'],
      '入口页不单独承载数值，具体数字以链接指向的 PDF 原文为准。'),
    S('sa_cvg', 'Corporación Venezolana de Guayana（CVG）', 'CVG 官方网站（改版维护状态留痕）',
      '2026-12-28 核读', U_CVG, '在线核读官网首页文本',
      ['页面显示 Nueva Versión en Construcción（新版建设中），未提供 Venalum / Alcasa 2025/2026 可核验的产能或产量公告链接'],
      '仅用于说明委内瑞拉官方一手渠道当前的数据缺口，从而解释本页采用 USGS 2024 矿产年鉴作为最新官方锚点；不从该维护页提取任何产能产量数值。'),
]

# ---------------- 5. 严格断言 ----------------
reg_urls = [s['url'] for s in SOURCES]
assert len(reg_urls) == len(set(reg_urls)), 'SOURCES 中存在重复 URL'
assert all(s['tier'] == 'primary' for s in SOURCES)
assert all('key_facts' in s and s['key_facts'] for s in SOURCES)

def collect_urls(obj, out):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k == 'url' and isinstance(v, str):
                out.add(v)
            else:
                collect_urls(v, out)
    elif isinstance(obj, list):
        for v in obj:
            collect_urls(v, out)

used_urls = set()
collect_urls(sa, used_urls)
assert used_urls == set(reg_urls), f'URL 不一致：页面多出 {used_urls - set(reg_urls)}；台账多余 {set(reg_urls) - used_urls}'
print(f'URL 一致性自检通过：页面引用与台账均为 {len(used_urls)} 个唯一 URL，全部 tier=primary。')

# 检查共享 URL 若已在其他目录 source_register.json 中出现，tier 必须也是 primary（防 build_db setdefault 取到二手）
import glob
for other_path in glob.glob(os.path.join(ROOT, 'data', 'raw', '*', 'source_register.json')):
    other = json.load(open(other_path, encoding='utf-8'))
    for s in other.get('sources', []):
        if s['url'] in used_urls:
            assert s.get('tier', 'primary') == 'primary', f"共享 URL 在其他台账非 primary: {other_path} {s['url']}"

# 逻辑自检
assert round(sum(r['capRun'] for r in sa['curCap']), 2) == 174.9
assert round(sum(r.get('capIdle', 0) for r in sa['curCap']), 2) == 61.0
for r in sa['curCap']:
    if r['builtNum'] is not None:
        assert abs(r['builtNum'] - (r.get('capRun', 0) + r.get('capRestart', 0) + r.get('capIdle', 0))) < 1e-6
assert all(r['num'] is not None for r in sa['curOut'])
assert all(r['capNum'] is None or isinstance(r['capNum'], (int, float)) for r in sa['capPolicy'])
assert 'powerLegend' not in sa['texts']
assert all('绿段' not in r['status'] and '蓝段' not in r['status'] and '橙段' not in r['status'] for r in sa['curCap'])
print('色段闭合、curOut 非空、无文字描述颜色自检通过。')

# ---------------- 6. 只替换 regions.js 的 southAmerica，其余对象严格不变 ----------------
node_bin = shutil.which('node.cmd') or shutil.which('node')
raw_text = open(REGIONS_JS, encoding='utf-8').read()
marker = 'window.OS_REGIONS = {'
idx_marker = raw_text.index(marker)
head = raw_text[:idx_marker]
tail_pos = raw_text.rfind('};')
assert tail_pos > idx_marker
tail = raw_text[tail_pos + 1:]  # 保留原分号与尾部换行

with tempfile.TemporaryDirectory(dir=os.path.join(ROOT, 'data', 'raw')) as td:
    dump_json = os.path.join(td, 'all_regions_before.json')
    out_json = os.path.join(td, 'sa_new.json')
    reader_js = os.path.join(td, 'read.js')
    with open(reader_js, 'w', encoding='utf-8') as f:
        f.write("const fs=require('fs'); global.window={}; eval(fs.readFileSync(process.argv[2],'utf8')); fs.writeFileSync(process.argv[3], JSON.stringify(window.OS_REGIONS),'utf8');\n")
    subprocess.run(['cmd.exe', '/c', node_bin, reader_js, REGIONS_JS, dump_json], check=True, capture_output=True)
    all_regions = json.load(open(dump_json, encoding='utf-8'))
    before_other = {k: v for k, v in all_regions.items() if k != 'southAmerica'}
    all_regions['southAmerica'] = sa
    with open(out_json, 'w', encoding='utf-8') as f:
        json.dump(all_regions, f, ensure_ascii=False, indent=2)
    # 写回（保留 head 与原 tail）
    new_text = head + 'window.OS_REGIONS = ' + open(out_json, encoding='utf-8').read() + tail
    with open(REGIONS_JS, 'w', encoding='utf-8') as f:
        f.write(new_text)
    # 再读一次验证
    verify_json = os.path.join(td, 'verify.json')
    subprocess.run(['cmd.exe', '/c', node_bin, reader_js, REGIONS_JS, verify_json], check=True, capture_output=True)
    after_all = json.load(open(verify_json, encoding='utf-8'))
    assert after_all['southAmerica'] == sa, '写入后 southAmerica 校验不一致'
    for k, v in before_other.items():
        assert after_all[k] == v, f'非目标地区 {k} 被改动！'
    print('regions.js 已只更新 southAmerica；其余', len(before_other), '个地区（含欧洲、GCC、亚洲除中、北美、非洲）逐键比对完全不变：', list(before_other.keys()))

# ---------------- 7. 写出本地台账与摘录（小型文本，不留大原件） ----------------
payload = {
    'region': 'southAmerica',
    'generated_on': '2026-12-28',
    'scope': '南美洲（southAmerica）子页复核修订版一手信源台账（与 regions.js 的 southAmerica 引用 URL 一一对应）',
    'storage_policy': '链接追溯模式：本地不保留大体积 PDF/HTML 原件，只保留官方原文链接、来源元数据与关键数值摘录；全部 tier=primary。',
    'sources': SOURCES,
}
with open(os.path.join(SA_RAW, 'source_register.json'), 'w', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

lines = [
    '# 南美洲（southAmerica）子页一手信源核验摘录与台账（2026-12-28 复核修订版）',
    '',
    '- 复核方式：在 Hy 初稿（`scripts/build_south_america_data.py`，保留未动）基础上独立重核全部原文，修订脚本为 `scripts/build_south_america_review.py`。',
    f'- 存储纪律：本地不保存大体积 PDF/HTML 原件，只保留官方链接、元数据、页码与关键原文句；本表 {len(SOURCES)} 个 URL 与 `regions.js` 中 `southAmerica` 实际引用的 URL **严格一一相等**，全部 `tier=primary`。',
    '- 重要提醒：PDF 中的西语/葡语点分千位（如 `450.677` 表示 450,677）与表格多栏数字对齐（CBA p.10 的 73 kt 是销量、94 kt 才是产量）均已按原文/版面坐标核对。',
    '',
    '## 一、逐条来源元数据与核对要点',
    '',
]
for i, s in enumerate(SOURCES, 1):
    lines.append(f"### {i}. {s['title']}")
    lines.append(f"- 机构：{s['org']}")
    lines.append(f"- 发布日期：{s['pub_date']}")
    lines.append(f"- 原文链接：{s['url']}")
    lines.append(f"- 获取方式：{s['access_way']}")
    lines.append('- 核对到的关键内容：')
    for kf in s['key_facts']:
        lines.append(f'  - {kf}')
    lines.append(f"- 口径风险：{s['caliber_risk']}")
    lines.append('')

lines += [
    '## 二、本次复核纠正/补充 Hy 初稿的关键事项对照',
    '',
    '1. **Alumar 状态过时（最重要更新）**：Hy 依据 2025 年末 10-K 与 2026 年 8 月南32季报，把 Alumar 整厂 44.7 万吨画为蓝色「爬坡中」，右下比例写「权益 91% 运行 / 2.5 万吨闲置」。经 Alcoa 2026 Q3 10-Q（2026-10-29）与 South32 September 2026 季报（2026-10-19）核实：Alcoa 已于 **2026Q3 完成其 268 kt 权益重启**，Curtailed 由 25 kt（2025-09）→20 kt（2026-06）→**0（—）**（2026-09-30），South32 确认**季末全部电解槽已投入运行**。故将 Alumar 44.7 改为正常在产，巴西 128.9 万吨全部为在产产能；91% / 25 kt 仅作为 2025 年末历史口径保留在说明中。',
    '2. **Alumar 并购进展补全**：补入 2026-10-15 South32 股东大会批准交易（South32 10-19 官方季报与新闻页核实）、S-4 生效、26 亿美元发债完成、交割预期明确为 **2027 年上半年（June 2027 half year）**（Alcoa Q3 10-Q 与 South32 季报一致）；交易范围仍不含 Mozal（Mozal 属非洲莫桑比克）。South32 季报链接由带点击声明门且 slug 奇怪的 LSE 链接换成 `south32.net` 官方 PDF 与官方 HTML 新闻页双入口。',
    '3. **Aluar 风电时点修正**：Hy 写「FY2026 并网风电扩至 582 MW」。Memoria 2026 p.3/p.8 原文确认第四期 56×6=336 MW 于 **2026 年 8 月**才完成建设、安装与调试并投产（财年已于 2026-06-30 结束），此后风电总装机才达 **582 MW**（此前在运 245.8 MW）。因此 582 MW 已投产属实，但时点须改为 **2026-08（FY2027 初）**。同时补充 Futaleufú 水电特许权经 Resolución 130/2026 延至最长 2026-12-15 的一手风险点。',
    '4. **CBA 产量与成本口径细化**：CBA p.10 用 `layout` 模式对齐后确认 73 kt 是 Primários 原铝**销量**，液态铝**产量**是 **94 kt/季（9.4 万吨，3T26 业绩稿 p.3 文字确认）**，与当前 37.6 万吨年产能年化吻合（已补进 `curOut`）。3T26 的 US$2,018/t 经核实存在，但它是**不含折旧的现金成本（cash cost R$10,375/t）按季均汇率折算值**，含折旧总成本是 **R$11,845/t**；已在口径框标明。电力成本补入官方 p.11 均价：自有发电 **R$112/MWh**、外购合同 **R$381/MWh**（3T26）。',
    '5. **CBA 股权交易日期与状态更正**：Hy 把 4T25 演示 PDF 生成日期 `2026-03-05` 当成出售签约日。正式签约日为 **2026-01-29**（CBA Material Fact 原文），买方为 67% Chalco / 33% Rio Tinto 合资公司、收购 68.596% 股权、R$10.50/股；且截至 CBA **2026-11-04 3T26 报告**交易**仍未完成交割**（纠正部分媒体「2 月已交割」的二手误传）。',
    '6. **CBA 扩建数值与历史完成项目区分**：复核确认 Hy 的 376→430 ktpa（+5.4 万吨）和 p.26 Sala Forno 1 +50 ktpa 均真实存在于官方演示 p.9/p.26，并非编造；但两者范围重叠（376+50=426≠430，差 4 kt），故只在数值列计一次 +5.4，+50 仅作条件说明；另防止误读 p.25 的 +30 ktpa（2022 年已完成 `Concluído em 2022`）。',
    '7. **委内瑞拉由「不画柱」升级为 USGS 官方年鉴产能与产量**：Hy 因 CVG 官网维护而让委内瑞拉缺柱。本次查到 **USGS《Minerals Yearbook 2024 Venezuela》**（封面 2026-08 出版，数据截至 2026-04-27）给出设施产能 Alcasa 170,000 t（带 `1 Inactive`）与 Venalum 440,000 t（合计 **61.0 万吨/年**）以及 2024 全国原铝产量 **8,000e t（0.8 万吨，e 估计）**，正文明确 Bauxilum 唯一活性焙烧炉故障中断 Venalum 氧化铝供应。据此画 61.0 万吨柱并**全部归入非正常运行段**（橙色图例色块，无空图例），opNum 留空，既不空缺也不虚报在产。',
    '8. **Hydro 年报日期与页码更正**：Albras 466/448 kmt 在年报 PDF **p.302**「Production capacity Hydro Aluminium Metal」附表（Hy 写的 p.155/156 是少数股东权益段落）；年报官方发布日为 **2026-02-13**（Hy 写的 2026-06-30 是网页 Updated 日期），已用 Hydro 官方发布新闻稿核实。',
    '9. **USGS 交叉口径补充与去重**：补充 USGS 2024 巴西年鉴设施表 `e` 产能（Albras 46.0e / Alumar 44.7e / CBA 44.0e，合计 134.7）与 CBA 37.6 当前运行口径的差异解释；明确 USGS `Other countries`（7,000 / 11,000 kt）是全球余项而非南美数据；USGS 巴西 120.0 万吨只经 `usgsCompare` 落库一次不重复。',
    '10. **图例与模板残留清理**：`capSegments` 只保留有真实非零色段的 `capRun` 与 `capIdle`（消除 Hy 版 0 值 `capIdle` 对应的无色段图例及多余蓝段图例）；右下 `progressBars` 三条保持 3 条不撞横轴，`texts` 不放 `powerLegend`；修正 `southAmerica.html` 静态模板中的「欧洲电价」「IAI 欧洲可比」等字样与 SVG `aria-label`。',
]
with open(os.path.join(SA_RAW, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines) + '\n')
print('已写出 data/raw/southAmerica/source_register.json 与 verified_web_excerpts.md（无大体积原件）。')

# 估算预期落库条数供下一步核对
exp = 0
for r in sa['curCap']:
    exp += (1 if r.get('builtNum') is not None else 0) + (1 if r.get('opNum') is not None else 0)
exp += len(sa['curOut']) + sum(1 for u in sa['usgsCompare'] if u.get('url'))
exp += sum(1 for r in sa['planCap'] if r.get('addNum') is not None) + sum(1 for r in sa['planCap'] if r.get('addNum') is None)
exp += len(sa['planOut']) + len(sa['progressBars']) + len(sa['capPolicy']) + len(sa['events'])
print(f'预期 [reg:southAmerica] 标记数据点落库条数：{exp}')
