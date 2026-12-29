# -*- coding: utf-8 -*-
"""构建南美洲（southAmerica）子页数据与一手信源台账，并写入 regions.js 的 southAmerica 段。

复现：python 数据库/scripts/build_south_america_data.py
纪律：仅 tier='primary' 官方统计 / SEC 法定披露 / 交易所公告 / 公司年报与官网原文；
媒体转述、券商研报、咨询机构报告转引（含委内瑞拉 Wood Mackenzie / SMM 数字）不入库。
本地不留大体积 PDF/HTML 原件，只保留可点击官方链接、来源元数据与关键数值摘录。
"""
import csv
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
SA_RAW = os.path.join(ROOT, 'data', 'raw', 'southAmerica')
os.makedirs(SA_RAW, exist_ok=True)

U_IAI = 'https://international-aluminium.org/statistics/primary-aluminium-production/'
U_USGS = 'https://pubs.usgs.gov/periodicals/mcs2026/mcs2026-aluminum.pdf'
U_ALCOA = 'https://www.sec.gov/Archives/edgar/data/1675149/000119312526077167/aa-20251231.htm'
U_S32 = 'https://www.londonstockexchange.com/en/news/article/form-8-5-ept-ri/17694705'
U_HYDRO = 'https://www.hydro.com/globalassets/06-investors/reports-and-presentations/annual-report/ar-2025/integrated-annual-report-2025.pdf'
U_HYDRO_PAGE = 'https://www.hydro.com/en/global/investors/reports-and-presentations/annual-reports/annual-report-2025/'
U_CBA_4T25 = 'https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/98a706d1-9b2b-c25a-304f-2708930dcbf2?origin=2'
U_CBA_INST = 'https://api.mziq.com/mzfilemanager/v2/d/73a23c6c-b1fd-4abb-beba-056de474f2ec/6cb969cb-da91-5014-4a2d-03d9871e0943?origin=2'
U_CBA_3T26 = 'https://filemanager-cdn.mziq.com/published/73a23c6c-b1fd-4abb-beba-056de474f2ec/97cbb407-2353-460e-973c-2c35092d2dfe'
U_ALUAR_MEM = 'https://cdn.aluar.com.ar/assets/uploads/EEFF_Aluar_Ejercicio_2025_2026_4_T_c41c605c28.pdf'
U_ALUAR_PRO = 'https://cdn.aluar.com.ar/files/inversores/Prospecto%20de%20Actualizaci%C3%B3n.pdf'
U_ALUAR_INV = 'https://www.aluar.com.ar/inversores'
U_CVG = 'https://www.cvg.com.ve/'

# ---------------- 1. IAI 官方 CSV 核验月度、年度与同比 ----------------
with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
    rd = csv.reader(f, delimiter=';')
    hdr = [h.strip('"') for h in next(rd)]
    ci = hdr.index('South America')
    kt = {}
    for row in rd:
        if not row or not row[0].strip('"'):
            continue
        v = row[ci].strip('"')
        if v:
            kt[row[0].strip('"')[:7]] = float(v)

monthly = []
for y in (2025, 2026):
    for m in range(1, 13):
        p = f'{y}-{m:02d}'
        if p not in kt:
            continue
        monthly.append({
            'period': p,
            'v': round(kt[p] / 10.0, 1),
            'yoy': round((kt[p] / kt[f'{y-1}-{m:02d}'] - 1.0) * 100, 1),
        })
assert len(monthly) == 23
assert round(sum(kt[f'2025-{m:02d}'] for m in range(1, 13)), 1) == 1551.0
assert round(sum(kt[f'2025-{m:02d}'] for m in range(1, 12)), 1) == 1418.0
assert round(sum(kt[f'2026-{m:02d}'] for m in range(1, 12)), 1) == 1422.0
assert kt['2026-11'] == 129.0
yoy_26 = (sum(kt[f'2026-{m:02d}'] for m in range(1, 12)) / 1418.0 - 1.0) * 100
assert round(yoy_26, 2) == 0.28
print('IAI South America 核验通过：2025 全年 155.1；2026 1—11 月 142.2（同比 +0.28%）')

# ---------------- 2. 一手来源元数据台账（全部 primary） ----------------
S = [
    {
        'key': 'iai', 'org': '国际铝业协会（IAI）',
        'title': 'Primary Aluminium Production（官方 Includes 表、* / ** 注释与全量月度导出 CSV）',
        'pub_date': '持续更新（本地导出至 2026-11）', 'url': U_IAI,
        'access_way': 'IAI 官网统计页 + alvis 官方 Export All Data 接口导出 CSV',
        'tier': 'primary',
        'key_facts': [
            'South America Includes：Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；现行列无 ** 未报告国',
            '原铝定义为电解槽抽出液态原铝，不含合金添加剂与再生铝；单位 kt，本库 ÷10 转万吨',
            '2025 全年 1,551 kt（155.1 万吨）、2026 1—11 月 1,422 kt（142.2 万吨，同比 +0.28%）、2026-11 为 129 kt（12.9 万吨）',
        ],
        'caliber_risk': 'IAI 月度列可随成员补报回溯修订；2025-01 起欧洲合并为 Europe (inc Russia)，GCC 自 2010 起单列，故南美列与早期年份不可直接拼接',
        'traceability': '在线原文链接核对；关键摘录见本登记与同目录 verified_web_excerpts.md',
    },
    {
        'key': 'usgs_mcs2026', 'org': '美国地质调查局（USGS，National Minerals Information Center）',
        'title': 'Mineral Commodity Summaries 2026 — Aluminum（DOI 10.3133/mcs2026）',
        'pub_date': '2026-02-06', 'url': U_USGS,
        'access_way': 'USGS 官方 PDF 下载 + workbuddy-pdf 文本提取',
        'tier': 'primary',
        'key_facts': [
            'Brazil：Smelter production 2024 e1,100 kt / 2025e 1,200 kt；Yearend capacity 2024 1,280 kt / 2025e 1,280 kt',
            'Other countries：产量 6,680 / 7,000 kt、年末产能 10,500 / 11,000 kt；World total 产量 72,800 / 74,000 kt、产能 78,800 / 79,700 kt',
            'e = Estimated（三位有效数字舍入）；正文说明美国、中国等国产能依据公司与政府报告修订',
        ],
        'caliber_risk': 'USGS 南美只单列巴西；阿根廷（Aluar）、委内瑞拉、苏里南等均进入 Other countries，不能反推分国值；2025e 为估计值',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'alcoa_10k', 'org': 'Alcoa Corporation（SEC 2025 Form 10-K）',
        'title': 'Alcoa Corporation Annual Report on Form 10-K for Fiscal Year Ended December 31, 2025',
        'pub_date': '2026-02（SEC 法定披露）', 'url': U_ALCOA,
        'access_way': 'SEC EDGAR 合规 User-Agent 下载 HTML 原文并核读 Alumar 段落',
        'tier': 'primary',
        'key_facts': [
            'Brazil São Luís (Alumar)：Nameplate 447（000 mtpy）；Alcoa Corporation Consolidated Capacity 268（000 mtpy）',
            'Alcoa had approximately 25,000 mtpy idle capacity at the Alumar smelter',
            'As of December 31, 2025 按 Alcoa 权益口径 268,000 mtpy 约 91% 运行；长期可再生 PPA 至 2038 年',
            '冶炼厂/铸造厂由 Alcoa Alumínio（60%）与 South32（40%）持有',
        ],
        'caliber_risk': '447 为 100% 厂级铭牌，268 为 Alcoa 合并权益产能（447×60%）；25 kt 闲置与 91% 运行均属权益口径，不得直接加到 100% 厂级产能柱上',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'south32_rns', 'org': 'South32 Limited（伦敦证券交易所 RNS）',
        'title': 'Quarterly Report: June 2026（Form 8.5 EPT RI）',
        'pub_date': '2026-08', 'url': U_S32,
        'access_way': 'LSE 官方公告页在线核读',
        'tier': 'primary',
        'key_facts': [
            'BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：Aluminium production (kt) FY25 138、FY26 144',
            'Brazil Aluminium saleable production increased by 4% (or 6kt) to 144kt in FY26，超修订后指引 7%，三条 potlines 持续爬坡',
            '2026-07-01 宣布除 Mozal 外铝价值链资产出售给 Alcoa Corporation，预计 H2 FY27 完成',
        ],
        'caliber_risk': '144 kt 为 40% 非运营权益、South32 财年（2025-07—2026-06）口径；不得乘 2.5 当作全厂自然年产量，也不等于新增产能',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'hydro_ar2025', 'org': 'Norsk Hydro ASA',
        'title': 'Integrated Annual Report 2025 (English)',
        'pub_date': '2026-06-30（年报页更新日期）', 'url': U_HYDRO,
        'access_way': 'Hydro 官网年报页下载英文 PDF，pypdf 逐页核读 p.155 / p.156 / p.302',
        'tier': 'primary',
        'key_facts': [
            'Albras Brazil：466 (100% basis) electrolysis capacity；460 (100% basis) casthouse capacity',
            'Primary aluminium production 448 kmt；Casthouse production 370 kmt',
            'Hydro holds 51 percent of the shares in Albras；Albras 为南美最大原铝厂、四条预焙线；Slovalco 与 Albras 产量及财务全额合并',
        ],
        'caliber_risk': '466 与 448 为 100% 厂级口径且 Hydro 全额合并，不按 51% 折算；448 kmt 为 2025 自然年产量，不等于 466 产能',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'hydro_page', 'org': 'Norsk Hydro ASA',
        'title': 'Annual Report 2025 官方发布页（含英文/挪威文 PDF 与发布日期）',
        'pub_date': 'Updated: June 30, 2026', 'url': U_HYDRO_PAGE,
        'access_way': 'Hydro 官网在线核读',
        'tier': 'primary',
        'key_facts': ['确认 Integrated Annual Report 2025 (English).pdf 官方下载入口与更新时间 2026-06-30'],
        'caliber_risk': '仅作年报发布日期与官方入口佐证，不单独提供产能数值',
        'traceability': '在线原文链接核对',
    },
    {
        'key': 'cba_4t25', 'org': 'Companhia Brasileira de Alumínio（CBA，巴西铝业）',
        'title': 'Apresentação de Resultados 4T25（官方 RI / MZI 文件）',
        'pub_date': '2026-03-05', 'url': U_CBA_4T25,
        'access_way': 'CBA RI 页面解析 MZI file manager API 后下载官方 PDF 核读',
        'tier': 'primary',
        'key_facts': [
            'A Votorantim assinou contrato para vender sua participação na CBA para Chalco e Rio Tinto, com conclusão sujeita às aprovações legais e regulatórias',
            '4T25 业绩演示披露股权出售协议待监管批准',
        ],
        'caliber_risk': '股权出售尚待监管批准，不等于控制权已变更，也不改变现有产能',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'cba_inst', 'org': 'Companhia Brasileira de Alumínio（CBA，巴西铝业）',
        'title': 'Apresentação Institucional - 4T25（官方 RI / MZI 文件）',
        'pub_date': '2026-03（4T25 机构演示）', 'url': U_CBA_INST,
        'access_way': 'CBA RI 页面 MZI API 获取官方 PDF 直链后核读 p.9 / p.26',
        'tier': 'primary',
        'key_facts': [
            'p.9：Salas Fornos 430 ktpa（1）— O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos',
            'p.26：Restart da Sala Forno 1 — Adiciona 50 ktpa de capacidade na produção de alumínio líquido； projeto a ser executado após a conclusão do Upgrade da Sala Pasta e da Purificação do Licor',
        ],
        'caliber_risk': '376 ktpa 为当前 Salas Fornos 产能，430 ktpa 为投资后目标（+54 ktpa）；Sala Forno 1 重启 +50 ktpa 为前置条件性子项目，与 376+50=426 的 4 kt 差额按官方并列不强行等式',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'cba_3t26', 'org': 'Companhia Brasileira de Alumínio（CBA，巴西铝业）',
        'title': 'Apresentação de Resultados 3T26（官方 RI / MZI 文件）',
        'pub_date': '2026-11', 'url': U_CBA_3T26,
        'access_way': 'CBA RI 官方文件 CDN 下载 PDF 核读 p.11 / p.12',
        'tier': 'primary',
        'key_facts': [
            'p.11：Geração própria cresceu 15% vs. 3T25, atendendo 100% das necessidades de energia na produção de alumínio',
            'p.12：Custo de Produção do Alumínio Líquido 3T26 US$ 2.018/t（按季度平均汇率折算）',
        ],
        'caliber_risk': '自有发电覆盖 100% 铝生产用电与季度折算成本均为公司口径定性背景，非电解铝厂专属长期 PPA 结算电价，不填电价图',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'aluar_mem', 'org': 'Aluar Aluminio Argentino S.A.I.C.（阿根廷铝业）',
        'title': 'Memoria y Estados Financieros — 57° Ejercicio Económico (2025-2026)',
        'pub_date': '财年截至 2026-06-30', 'url': U_ALUAR_MEM,
        'access_way': 'Aluar 投资者页下载官方 PDF（4T 文件含年度 Memoria）并核读',
        'tier': 'primary',
        'key_facts': [
            'Durante el ejercicio económico finalizado en junio 2026 la planta productora de aluminio primario en Puerto Madryn operó a plena capacidad',
            'La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9% (comparable con el 96,8% del ejercicio anterior)',
            'La producción total de aluminio líquido alcanzó las 450.677 toneladas，同比 +5.350 toneladas',
        ],
        'caliber_risk': 'Aluar 财年为 7 月—次年 6 月，450,677 t 为 FY2026 液态铝产量，不能与 IAI/USGS 自然年数据直接相加；97.9% 为装机平均利用率而非满负荷年产能',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'aluar_pro', 'org': 'Aluar Aluminio Argentino S.A.I.C.（阿根廷铝业）',
        'title': 'Prospecto de Actualización del Programa Global de Emisión de Obligaciones Negociables',
        'pub_date': '债券招募说明书更新版（投资者页）', 'url': U_ALUAR_PRO,
        'access_way': 'Aluar 投资者页下载官方 PDF 核读',
        'tier': 'primary',
        'key_facts': [
            'capacidad de producción de aluminio primario de 460.000 toneladas anuales en su planta de Puerto Madryn',
            'La Ampliación de Planta II culminó en 2011 y permitió un incremento de la producción a 460.000 toneladas anuales',
            'único productor de aluminio primario en Argentina',
        ],
        'caliber_risk': '460,000 tpa 为官方原铝产能；阿根廷仅此一家原铝厂，但 USGS 未单列阿根廷，进入 Other countries',
        'traceability': '在线原文链接核对；关键摘录见同目录 verified_web_excerpts.md',
    },
    {
        'key': 'aluar_inv', 'org': 'Aluar Aluminio Argentino S.A.I.C.（阿根廷铝业）',
        'title': 'Inversores 官方投资者页面（财报与招募说明书入口）',
        'pub_date': '持续更新', 'url': U_ALUAR_INV,
        'access_way': 'Aluar 官网在线核读',
        'tier': 'primary',
        'key_facts': ['提供 2025-2026 年度财报与 Prospecto de Actualización 官方下载入口'],
        'caliber_risk': '入口页，数值以所链接 PDF 原文为准',
        'traceability': '在线原文链接核对',
    },
    {
        'key': 'cvg', 'org': 'Corporación Venezolana de Guayana（CVG，委内瑞拉瓜亚那公司）',
        'title': 'CVG 官方网站（改版维护中占位页，作为官方数据缺口留痕）',
        'pub_date': '© CVG 2025（2026-12 核读时为 "Nueva Versión en Construcción"）', 'url': U_CVG,
        'access_way': 'CVG 官网在线核读',
        'tier': 'primary',
        'key_facts': [
            '页面显示 "Nueva Versión en Construcción"，未包含 Venalum / Alcasa 原铝产能或 2025/2026 产量官方数字与公告链接',
            'IAI Includes 表仍列 Venezuela；USGS MCS 2026 未单列委内瑞拉',
        ],
        'caliber_risk': '官方一手公开数字不足；媒体转述的 Wood Mackenzie/SMM 委内瑞拉产能与产量（如 46 万吨、64 万吨、月产约 8,000 吨等）均为二手，按纪律不入库、不进图表，仅作继续跟踪线索',
        'traceability': '在线原文链接核对；缺口说明见同目录 verified_web_excerpts.md',
    },
]
assert len(S) == 13
assert all(s['tier'] == 'primary' for s in S)
S_BY_URL = {s['url']: s for s in S}

# ---------------- 3. 南美洲页面数据对象 ----------------
SA = {
    'name': '南美洲',
    'iaiCol': 'South America',
    'metricId': 'os.supply.output.southAmerica',
    'lead': '按 IAI「South America」列覆盖的阿根廷、巴西、委内瑞拉（及历史区间墨西哥、苏里南）整合原铝产能、产量与规划，配套 IAI 月度走势、USGS 官方锚点对照、公司披露运行比例与事件时间线。全部数值来自 IAI、USGS、SEC 10-K、LSE RNS 与公司官网/年报，来源链接在页面下方来源墙与折叠核对表中逐条可点开（核对日 2026-12-28）。',
    'capChartNote': '仅画有官方一手厂级/装机吨数的巴西与阿根廷两条：巴西 128.9 万吨/年 = Alcoa Alumar 铭牌 44.7 + Hydro Albras 电解产能 46.6 + CBA Salas Fornos 当前 37.6（USGS 巴西 2025e 年末产能对照 128.0）；阿根廷 46.0 = Aluar Puerto Madryn 官方 460,000 tpa。Alumar 三条 potline 持续爬坡，故其 44.7 归蓝色「爬坡中」段；Alcoa 权益口径约 91% 运行与 2.5 万吨闲置不折算进 100% 厂级柱。委内瑞拉无可用官方 2025/2026 数值，不画精确柱。',
    'monthlyNote': '月份（2025 年各月 → 2026 年 1—11 月；来源：IAI 官方月度导出 South America 列）',
    'kpis': [
        {
            'label': 'IAI 南美洲产量（2026 年 1—11 月）', 'value': '142.2', 'unit': '万吨',
            'sub': '同比 +0.28%（上年同期 141.8 万吨）；2025 全年 155.1 万吨；现行 Includes 表无 ** 未报告国',
            'url': U_IAI,
        },
        {
            'label': '巴西 2025e 原铝产量 / 年末产能', 'value': '120.0', 'unit': '万吨',
            'sub': 'USGS MCS 2026：年末产能 128.0 万吨/年，本库同表自算利用率 93.8%（120/128）；2024 为 e1,100 / 1,280 kt',
            'url': U_USGS,
        },
        {
            'label': '巴西三厂厂级产能加总', 'value': '128.9', 'unit': '万吨/年',
            'sub': 'Alcoa Alumar 44.7 + Hydro Albras 46.6 + CBA Salas Fornos 37.6；与 USGS 128.0 差 0.9（0.7%）属口径/时点/舍入差异',
            'url': U_HYDRO,
        },
        {
            'label': '阿根廷 Aluar 装机 / FY2026 液态铝产量', 'value': '46.0', 'unit': '万吨/年',
            'sub': '官方招募说明书 460,000 tpa；FY2026 液态铝 450,677 t、装机平均利用率 97.9%（财年 7 月—次年 6 月，不并入 IAI 自然年）',
            'url': U_ALUAR_MEM,
        },
    ],
    'monthly': monthly,
    'usgsCompare': [
        {
            'country': '巴西',
            'cap': 128.0,
            'out': 120.0,
            'note': 'USGS MCS 2026 同表：2025e 产量 1,200 kt、年末产能 1,280 kt；2024 产量 e1,100 kt、年末产能 1,280 kt。南美其他国家（含阿根廷、委内瑞拉）未单列，进入 Other countries。',
            'url': U_USGS,
        },
    ],
    'planBars': [
        {
            'label': 'CBA Salas Fornos 扩建', 'v': 5.4, 'kind': 'cond', 'tag': '条件性',
            'note': 'CBA 机构演示 4T25 p.9：投资后 Salas Fornos 由 376 ktpa 提升至 430 ktpa（+54 ktpa，即 5.4 万吨/年）；p.26：前置子项目 Sala Forno 1 重启拟新增 50 ktpa 液态铝产能，须先完成 Sala Pasta Upgrade 与 Licor Purification。376+50=426 与 430 的 4 kt 差额按官方原文并列，不强行等式；不计入当前有效供给。',
            'url': U_CBA_INST,
        },
    ],
    'progressBars': [
        {
            'label': 'Alcoa Alumar 权益', 'short': 'Alcoa Alumar 权益运行比例', 'v': 91.0,
            'period': '2025-12-31', 'tag': '2025-12-31 官方', 'color': '#0284c7',
            'legend': 'Alcoa Alumar · 权益 268 kt 运行比例',
            'note': 'Alcoa 2025 Form 10-K：按 Alcoa 合并权益 268,000 mtpy 约 91% 运行（截至 2025-12-31），权益内约 25,000 mtpy 闲置；长期可再生 PPA 至 2038 年。权益口径，不等于 100% 厂级 447 kt 的开工率。',
            'org': 'Alcoa Corporation', 'url': U_ALCOA,
        },
        {
            'label': 'Aluar Puerto Madryn', 'short': 'Aluar FY2026 装机平均利用率', 'v': 97.9,
            'period': 'FY2026', 'tag': 'FY2026 官方', 'color': '#0d9488',
            'legend': 'Aluar · FY2026 装机利用率',
            'note': 'Aluar Memoria 2026：截至 2026-06-30 财年，Puerto Madryn 满负荷运行，装机平均利用率 97.9%（上年 96.8%），液态铝产量 450,677 t；财年口径（7 月—次年 6 月）。',
            'org': 'Aluar Aluminio Argentino', 'url': U_ALUAR_MEM,
        },
        {
            'label': 'Hydro Albras（100%）', 'short': 'Hydro Albras 2025 产量/电解产能', 'v': 96.1,
            'period': '2025', 'tag': '本库自算', 'color': '#d97706',
            'legend': 'Albras · 2025 产量÷电解产能', 'origin': 'tool',
            'note': '本库按 Hydro 2025 年报 p.155/156：2025 原铝产量 448 kmt ÷ 电解产能 466 kmt（100% basis）= 96.1%；Hydro 持股 51%，但产量与财务全额合并；不与 Alcoa 权益口径或 Aluar 财年口径横比。',
            'org': 'Norsk Hydro ASA', 'url': U_HYDRO,
        },
    ],
    'texts': {
        'sec1Title': '现有产能 · 按国家整合',
        'sec1Lead': '按 IAI South America 覆盖的国家整合巴西三厂与阿根廷 Aluar 的官方一手厂级/装机产能（万吨/年）；色段按运行状态归属（在产 / 爬坡中），委内瑞拉因无官方 2025/2026 数值不画精确柱，口径说明见下方。',
        'capChartTitle': '巴西与阿根廷原铝产能结构（万吨/年）',
        'capChartSub': '单位：万吨/年；巴西 44.7+46.6+37.6=128.9（USGS 对照 128.0）、阿根廷 46.0；色段加总等于柱长，各厂精确口径见下方核对表',
        'sec2Lead': '左图为 IAI 官方月度原铝产量走势；右图为 USGS MCS 2026 同表巴西「2025e 年末产能 vs 2025e 产量」单列对照（南美其他国家未单列）。',
        'monthlyTitle': 'IAI 南美洲原铝月度产量（万吨/月）',
        'monthlySub': '左轴为月产量（万吨），右轴为当月同比（%）；2025 与 2026 各月同比均由 IAI 官方月度原值计算',
        'usgsTitle': '外部官方锚点（USGS）：巴西年末产能 vs 2025e 产量',
        'sec3Lead': '左图登记有官方吨数的条件性产能扩张；右图为三家巴西/阿根廷主体按各自官方口径披露或本库自算的运行比例（不可横向比较）。下方影响表按确定性分组小计。',
        'planTitle': '规划与扩建项目分级（万吨/年产能）',
        'planSub': '橙=条件性规划（投资与前置技改未完成，不计入当前供给）；无精确吨数的爬坡与股权变更见下方影响表',
        'powerTitle': '公司披露运行比例对照（各主体口径不同）',
        'powerSub': 'Alcoa 权益运行 91.0% vs Aluar 财年装机利用率 97.9% vs Hydro Albras 产量/产能 96.1%；定义不同，不可横向比较',
        'powerLegend': '',
    },
    'boxTitles': {
        'capCaliber': '现有产能口径要点（巴西三厂闭合、阿根廷单厂与委内瑞拉缺口）',
        'outCaliber': '月度产量口径要点（IAI 与公司财年口径隔离）',
        'usgsCaliber': '为什么这里只画巴西一列？2025e 是什么？',
        'planCaliber': '条件性扩建与股权变更口径要点',
        'powerCaliber': '运行比例口径要点（本库按官方同表自算与官方披露并列）',
    },
    'capSegments': [
        {'k': 'capRun', 'color': '#0d9488', 'label': '正常运营 / 满负荷在产'},
        {'k': 'capRestart', 'color': '#0284c7', 'label': '产线爬坡 / 复产推进中'},
        {'k': 'capIdle', 'color': '#d97706', 'label': '停产闲置 / 条件性待定'},
    ],
    'capAxisNote': '厂级一手产能（万吨/年；巴西三厂 128.9、USGS 对照 128.0；阿根廷 Aluar 46.0；详见下方口径框）',
    'usgsAxisNote': 'USGS MCS 2026：仅巴西单列（1,200 / 1,280 kt）；其他南美国家并入 Other countries',
    'planLegend': [
        {'color': '#d97706', 'label': '条件性规划 / 待投资与前置技改'},
    ],
    'planAxisNote': '产能规模（万吨/年）：仅登记有官方吨数的条件性扩建；无精确吨数的爬坡与股权变更见下表',
    'progressAxisNote': '各条口径不同（权益运行比例 / 财年装机利用率 / 厂级产量÷产能），不可横向比较',
    'capPolicyNoteText': '加总说明：数字列可直接复制到 Excel 求和（单元格内无中文单位，正数=产能增加/复产方向、负数=停产/闲置/关停方向）。「条件性产能扩张」「存量爬坡 / 股权变更」「官方数据缺口」确定性不同，底部只按组给算术小计，不提供跨组混合净合计。无精确吨数的爬坡、股权出售与官方数据缺口记「—」不参与加总；权益口径闲置量不折算进 100% 厂级产能。',
    'capByCountry': True,
    'routeTitle': '可追溯方式说明',
    'route': [
        '按你的要求，本地不保留大体积原始 PDF / HTML / Excel 副本；每条数据均附官方或公司原始网页/PDF 链接（图表口径说明、来源链接墙、数据库 source.url 三处一致），点击即可在线打开原文核对。',
        '本地仅保留轻量级核对台账：数据库/data/raw/southAmerica/source_register.json（机构、标题、发布日期、获取方式、URL、关键数值与原文短句、口径风险）与 verified_web_excerpts.md（关键段落逐字摘录），配合 regions.js 的 caliber 字段交叉核对。',
        '复查产能优先打开：USGS MCS 2026 铝分册（巴西 1,200 / 1,280 kt）、Alcoa 2025 Form 10-K（Alumar 447 / 268 / 91% / 25 idle）、Hydro 2025 年报 p.155/156/302（Albras 466 / 448 / 51%）、CBA 机构演示 4T25 p.9/p.26（376→430 / Sala Forno 1 +50）、Aluar Memoria 2026 与招募说明书（460,000 tpa / 450,677 t / 97.9%）。',
        '持续跟踪四个节点：①CBA Salas Fornos 376→430 投资决议、Sala Pasta Upgrade 与 Licor Purification 完工进度，以及 Votorantim 向 Chalco/Rio Tinto 出售股权的监管审批；②South32 将 Brazil Aluminium 40% 权益出售给 Alcoa 预计 H2 FY27 完成后，Alumar 三条 potline 爬坡与 Alcoa 权益 25 kt 闲置是否恢复；③Aluar FY2027 财年（截至 2027-06）是否维持 97.9% 以上装机利用率；④CVG 新官网或委内瑞拉政府/交易所正式文件是否披露 Venalum/Alcasa 官方 2025/2026 产能与产量（在此之前不采信媒体与咨询机构转引数字）。',
    ],
    'planOutNote': '暂无免费公开的官方机构对南美洲未来原铝年度产量的吨数预测序列（商业机构付费预测无法公开核验原始序列，券商与媒体转引不符合信源纪律；公司披露为厂级产量或权益财年口径，不能硬作区域年度产量预测）。项目级条件性扩建安排见左侧分级图与「规划建设或减少产能」影响表。',
    'capCaliber': [
        '国家覆盖与数据缺口：IAI 官网 Includes 表明确 South America = Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；现行列无 ** 未报告国。墨西哥自 2004-01、苏里南自 2001-08 起不再计入本列。IAI 免费公开数据只有区域月度产量，没有分国产能；USGS MCS 2026 仅单列巴西，阿根廷与委内瑞拉均进入 Other countries，不能反推分国年末产能。',
        '巴西三厂厂级加总与 USGS 对照：Alcoa 10-K 载 São Luís (Alumar) 铭牌 447 kt（100% 厂级）；Hydro 2025 年报 p.155 载 Albras 电解产能 466 kmt（100% basis）；CBA 机构演示 4T25 p.9 载 Salas Fornos 当前 376 ktpa。三者加总 447+466+376 = 1,289 kt（128.9 万吨/年），与 USGS 2025e 巴西年末产能 1,280 kt 差 9 kt（0.7%），属口径/时点/舍入差异；本库并列呈现、不强行对齐，也不把 Alcoa 权益 268 kt 或 Hydro 51% 持股折算进 100% 厂级柱。',
        'Alcoa 权益与闲置口径隔离：Alcoa 10-K 中 268 kt 为 Alcoa 合并权益产能（Alcoa Alumínio 60% × 447 ≈ 268），其中约 25 kt 闲置、按权益口径约 91% 运行；South32 持 40% 且为非运营权益。Alcoa 权益内 25 kt 闲置属权益口径，绝不折算成 100% 厂级闲置量加入巴西国家柱。',
        '阿根廷单厂：Aluar 官方招募说明书载 Puerto Madryn 原铝产能 460,000 tpa（46.0 万吨/年），为阿根廷唯一原铝生产商；Aluar 2025-2026 Memoria 载 FY2026 满负荷运行、装机利用率 97.9%、液态铝 450,677 t（同比 +5,350 t），风电装机扩至 582 MW。阿根廷财年为 7 月—次年 6 月，与 IAI/USGS 自然年口径隔离，不并入 IAI 南美 155.1 万吨。',
        '委内瑞拉官方数据缺口：IAI Includes 列覆盖 Venezuela，USGS MCS 2026 未单列；CVG 官网在 2026-12 核读时为「Nueva Versión en Construcción」维护页，未发布 Venalum/Alcasa 2025/2026 官方产能或产量数字。媒体与咨询机构转引（Wood Mackenzie 重启估算、SMM 开工率、百科设计产能等）均为二手，按信源纪律不落可用数值、不画精确产能柱。',
    ],
    'outCaliber': [
        'IAI South America 官方月度序列为向 IAI 报告企业的液态原铝产量（不含合金添加剂与再生铝），单位 kt ÷10 换算万吨；最新月份 2026-11。2025 全年 155.1 万吨，2026 年 1—11 月 142.2 万吨（上年同期 141.8 万吨，同比 +0.28%），11 月 12.9 万吨（同比 +0.8%）。',
        'IAI 与 USGS 口径不同：IAI 2025 全年南美 155.1 万吨 vs USGS 2025e 巴西单列 120.0 万吨，差 35.1 万吨主要为 IAI 阿根廷、委内瑞拉等国产出及估计差异；因 USGS 未单列其余国家，不强行对齐、不把差额反推为某国产量。IAI 数据可随成员修订而回溯调整。',
        '公司披露按厂分列且不跨口径相加：Hydro Albras 2025 原铝产量 448 kmt（100% 厂级、全额合并）；South32 Brazil Aluminium FY26 40% 非运营权益产量 144 kt（FY25 138 kt，财年 2025-07—2026-06，不乘 2.5）；Aluar FY2026 液态铝 450,677 t（财年 2025-07—2026-06）。三者期间与权益口径各不相同，仅并列核对，不汇总为区域产量。',
    ],
    'usgsCaliber': [
        '为什么用「美国地质调查局」的数据：USGS National Minerals Information Center 的 Mineral Commodity Summaries（MCS 2026，DOI 10.3133/mcs2026，2026-02-06 发布，公共领域）提供各国同表「2025e 冶炼产量 vs 2025e 年末产能」。IAI 免费公开数据只有产量、没有分国年末产能，USGS 巴西条目可作独立官方锚点交叉验证三厂厂级加总。',
        '为什么只画巴西一列：USGS MCS 2026 在南美只单列 Brazil（2025e 产量 1,200 kt、年末产能 1,280 kt；2024 为 e1,100 / 1,280 kt）；阿根廷虽为 IAI South America 成员且有 Aluar 官方 460,000 tpa，但 USGS 将其并入 Other countries，按纪律不为凑图虚构第二列。',
        '2025 标 e 与修订说明：e = Estimated（三位有效数字舍入，首发时多数国家 2025 年报尚未定稿）。USGS 正文说明产能数据依据公司和政府报告修订；巴西 2024/2025 年末产能均列 1,280 kt，与三厂一手加总 1,289 kt 的 9 kt 差异属口径/舍入。最终核实数通常要等 MCS 2027 或更晚的 Minerals Yearbook。',
    ],
    'planCaliber': [
        '已实现与规划严格分开：本区目前唯一给出明确官方吨数的产能扩张是 CBA Salas Fornos 由 376 ktpa 提升至 430 ktpa（+5.4 万吨/年），属需投资与前置技改的条件性目标，不计入当前有效供给；Sala Forno 1 重启 +50 ktpa 须在完成 Sala Pasta Upgrade 与 Licor Purification 后执行，官方 376+50=426 与 430 的 4 kt 差额并列呈现不强行等式。',
        '爬坡与股权变更不是新增产能：South32 FY26 报告确认 Brazil Aluminium 三条 potline 持续爬坡、40% 权益产量 144 kt（FY25 138 kt），属于存量产线利用率提升；2026-07-01 宣布将其铝价值链资产（不含 Mozal）出售给 Alcoa，预计 H2 FY27 完成，属股权转移而非产能增减。Alcoa 权益内约 25 kt 闲置为存量闲置基数，无官方复产计划吨数，不登记为规划新增。',
        '无官方数值不硬填：委内瑞拉 Venalum/Alcasa 的潜在重启在媒体与咨询机构中有多种估算（如 46 万吨、64 万吨等），但均未核到 CVG 或委内瑞拉政府/交易所的一手 2025/2026 披露，按纪律不进分级图与影响表数值列，只保留口径缺口说明与跟踪节点。',
        '下方「规划建设或减少产能：新闻与政策影响表」把条件性扩建、存量爬坡/股权变更与官方数据缺口分组登记并把精确吨数单列；表内按确定性分组小计，与本节分级图数据同源。',
    ],
    'powerCaliber': [
        '本区右下槽位画「运行比例」而非电价：Alcoa Alumar 91.0% 为 2025 Form 10-K 披露的 Alcoa 权益口径运行比例（268 kt 权益产能）；Aluar 97.9% 为 Memoria 2026 披露的 FY2026 装机平均利用率；Hydro Albras 96.1% 为本库按 Hydro 2025 年报 448 kmt ÷ 466 kmt（100% basis）自算。三条定义、期间、权益口径均不同，仅并列展示、不可横向比较或求均值。',
        '与欧洲/GCC/北美口径不可横比：欧洲为 Eurostat 统一档位含税工业电价、GCC 为官方披露槽台数重启比例、北美为 USGS 同表产能利用率；本区 Alcoa 91% 是权益口径而非 100% 厂级开工率，Aluar 97.9% 是 7 月—次年 6 月财年而非自然年，Albras 96.1% 是自然年产量/电解产能。',
        '电力成本背景（不填单厂结算价）：Alcoa 10-K 明确 Alumar 长期可再生 PPA 至 2038 年；Aluar 官方年报披露风电装机扩至 582 MW；CBA 3T26 演示 p.11 称自有发电较 3T25 增长 15%、满足铝生产 100% 用电需求，p.12 载 3T26 液态铝生产成本 US$2,018/t（季度平均汇率折算）。以上为一手定性/折算背景，不拿媒体均价冒充单厂结算电价。',
    ],
    'sourceGroups': [
        {
            'group': '官方统计（IAI / USGS）',
            'items': [
                {'label': 'IAI Primary Aluminium Production（Includes 表与月度导出）', 'url': U_IAI},
                {'label': 'USGS MCS 2026 铝分册（巴西 1,200 / 1,280 kt）', 'url': U_USGS},
            ],
        },
        {
            'group': 'SEC 法定披露与交易所公告',
            'items': [
                {'label': 'Alcoa 2025 Form 10-K（Alumar 447 / 268 / 91% / 25 idle）', 'url': U_ALCOA},
                {'label': 'South32 LSE RNS Quarterly Report: June 2026（Brazil Aluminium 40% 144 kt）', 'url': U_S32},
            ],
        },
        {
            'group': '公司年报与官方 RI / 投资者文件（巴西）',
            'items': [
                {'label': 'Hydro Integrated Annual Report 2025（Albras 466 / 448 / 51%）', 'url': U_HYDRO},
                {'label': 'Hydro Annual Report 2025 官方发布页（2026-06-30）', 'url': U_HYDRO_PAGE},
                {'label': 'CBA Apresentação de Resultados 4T25（Votorantim 出售股权）', 'url': U_CBA_4T25},
                {'label': 'CBA Apresentação Institucional 4T25（376→430 / Sala Forno 1 +50）', 'url': U_CBA_INST},
                {'label': 'CBA Apresentação de Resultados 3T26（自有发电覆盖 100%）', 'url': U_CBA_3T26},
            ],
        },
        {
            'group': '公司年报与官方投资者文件（阿根廷、委内瑞拉缺口）',
            'items': [
                {'label': 'Aluar Memoria y EEFF 2025-2026（450,677 t / 97.9%）', 'url': U_ALUAR_MEM},
                {'label': 'Aluar Prospecto de Actualización（460,000 tpa / 阿根廷唯一）', 'url': U_ALUAR_PRO},
                {'label': 'Aluar Inversores 官方投资者页', 'url': U_ALUAR_INV},
                {'label': 'CVG 官网（维护中，官方数值缺口留痕）', 'url': U_CVG},
            ],
        },
    ],
    'curCap': [
        {
            'country': '巴西',
            'company': '三厂加总：Alcoa Alumar 44.7 + Hydro Albras 46.6 + CBA Salas Fornos 37.6',
            'built': '128.9', 'builtNum': 128.9,
            'operating': 'Alcoa 权益口径 91% 运行（Alumar）；Albras 2025 产量 448 kmt；CBA Salas Fornos 当前 376 ktpa',
            'opNum': None,
            'capRun': 84.2, 'capRestart': 44.7, 'capIdle': 0,
            'status': '绿段 84.2 = Albras 46.6 + CBA 37.6；蓝段 44.7 = Alumar 整厂铭牌（South32 确认三条 potline 持续爬坡；Alcoa 权益 26.8 中约 2.5 闲置不折算进厂级柱）。USGS 2025e 年末产能对照 128.0。',
            'caliber': 'Alcoa 10-K São Luís (Alumar) Nameplate 447 kt（Alcoa 合并权益 268 kt、约 91% 运行、约 25 kt 闲置）；Hydro 2025 年报 Albras 电解产能 466 kmt（100% basis、Hydro 持股 51% 且全额合并）；CBA 机构演示 4T25 p.9 Salas Fornos 当前 376 ktpa（投资后 430 ktpa）。三厂 100% 厂级加总 1,289 kt，与 USGS 1,280 kt 差 9 kt 属口径/时点/舍入差异，不强行对齐。',
            'asof': 'Alcoa 2025 10-K / Hydro 2025 年报 / CBA 4T25 机构演示 / USGS MCS 2026',
            'url': U_ALCOA,
        },
        {
            'country': '阿根廷',
            'company': 'Aluar Puerto Madryn（阿根廷唯一原铝生产商）',
            'built': '46.0', 'builtNum': 46.0,
            'operating': 'FY2026 满负荷运行，装机平均利用率 97.9%（上年 96.8%），液态铝产量 450,677 t',
            'opNum': None,
            'capRun': 46.0, 'capRestart': 0, 'capIdle': 0,
            'status': '全部在产；FY2026 并网风电扩至 582 MW；财年为 7 月—次年 6 月，不与 IAI/USGS 自然年直接相加',
            'caliber': 'Aluar 官方招募说明书载 Puerto Madryn 原铝产能 460,000 tpa（Ampliación de Planta II 于 2011 年完成），为阿根廷唯一原铝生产商；USGS MCS 2026 未单列阿根廷，并入 Other countries。',
            'asof': 'Aluar Prospecto de Actualización / Memoria 2026（截至 2026-06-30）',
            'url': U_ALUAR_PRO,
        },
        {
            'country': '委内瑞拉',
            'company': 'CVG Venalum / Alcasa（官方 2025/2026 数值缺口，不画精确柱）',
            'built': '无可用一手数值', 'builtNum': None,
            'operating': 'IAI Includes 列覆盖 Venezuela；USGS MCS 2026 未单列（进入 Other countries）；CVG 官网维护中',
            'opNum': None,
            'status': '不填精确产能与产量：CVG 官网 2026-12 核读为「Nueva Versión en Construcción」，无 Venalum/Alcasa 2025/2026 官方公告；媒体转引的 Wood Mackenzie/SMM 数字仅作线索，按纪律不落可用值',
            'caliber': '官方一手数据缺口留痕行，单位不适用，不参与产能堆叠图与任何加总。待 CVG 新官网或委内瑞拉政府/交易所正式披露后再补。',
            'asof': '2026-12-28 核读',
            'url': U_CVG,
        },
    ],
    'curOut': [
        {
            'metric': '南美洲区域合计（IAI South America）', 'country': '南美洲',
            'period': '2025', 'pkey': '2025', 'ptype': '年度(月加总)',
            'value': '155.1', 'num': 155.1, 'unit': '万吨',
            'caliber': '本库按 IAI 官方 CSV 月度原值加总 1,551 kt ÷10；Includes：Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela；无 ** 未报告国。',
            'url': U_IAI,
        },
        {
            'metric': '南美洲区域合计（IAI South America）', 'country': '南美洲',
            'period': '2026 1—11 月', 'pkey': '2026', 'ptype': '年度(月加总)',
            'value': '142.2', 'num': 142.2, 'unit': '万吨',
            'caliber': '本库按 IAI 官方 CSV 2026 年 1—11 月原值加总 1,422 kt ÷10；上年同期 1,418 kt（141.8 万吨），同比 +0.28%。',
            'url': U_IAI,
        },
        {
            'metric': '南美洲区域合计（IAI South America）', 'country': '南美洲',
            'period': '2026-11', 'pkey': '2026-11', 'ptype': '月度',
            'value': '12.9', 'num': 12.9, 'unit': '万吨',
            'caliber': 'IAI 官方 CSV 2026-11 原值 129 kt ÷10；上年同月 128 kt（12.8 万吨），同比 +0.8%。',
            'url': U_IAI,
        },
        {
            'metric': 'Albras 2025 原铝产量（100% basis）', 'country': '巴西',
            'period': '2025', 'pkey': '2025', 'ptype': '年度(公司年报)',
            'value': '44.8', 'num': 44.8, 'unit': '万吨',
            'caliber': 'Hydro Integrated Annual Report 2025 p.155/156：Primary aluminium production 448 kmt（100% basis）；Hydro 持股 51% 但产量与财务全额合并；铸造产量 370 kmt 不属原铝，不并入。',
            'url': U_HYDRO,
        },
        {
            'metric': 'Brazil Aluminium 40% 非运营权益产量', 'country': '巴西',
            'period': 'FY26', 'pkey': 'FY26', 'ptype': '年度(公司财年/权益)',
            'value': '14.4', 'num': 14.4, 'unit': '万吨',
            'caliber': 'South32 LSE RNS Quarterly Report: June 2026：BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED) FY26 144 kt、FY25 138 kt；财年为 2025-07—2026-06，不乘 2.5、不与自然年 IAI/USGS 合计。',
            'url': U_S32,
        },
        {
            'metric': 'Aluar Puerto Madryn 液态铝产量', 'country': '阿根廷',
            'period': 'FY2026', 'pkey': 'FY2026', 'ptype': '年度(公司财年)',
            'value': '45.0677', 'num': 45.0677, 'unit': '万吨',
            'caliber': 'Aluar Memoria 2026：Producción total de aluminio líquido 450,677 toneladas（同比 +5,350 t），装机平均利用率 97.9%；财年为 2025-07—2026-06，不与 IAI/USGS 自然年合计。',
            'url': U_ALUAR_MEM,
        },
    ],
    'planCap': [
        {
            'project': 'CBA Salas Fornos 产能提升（376 → 430 ktpa）', 'country': '巴西',
            'pkey': '条件性', 'kind': '条件性规划',
            'addition': '5.4 万吨/年（376 → 430 ktpa；Sala Forno 1 重启子项目 +50 ktpa）', 'addNum': 5.4,
            'start': '投资决议与前置技改未完成，未公布投产日期',
            'status': '条件性：须投资并完成 Sala Pasta Upgrade 与 Licor Purification 后方可执行 Sala Forno 1 重启；不计入当前有效供给',
            'caliber': 'CBA 机构演示 4T25 p.9 与 p.26；官方 430 与 376+50=426 的 4 kt 差额按原文并列。',
            'url': U_CBA_INST,
        },
    ],
    'planOut': [],
    'capPolicy': [
        {
            'date': '2026-03（4T25 机构演示）', 'pkey': '2026-03',
            'group': '条件性产能扩张',
            'item': 'CBA Salas Fornos 376 → 430 ktpa（含 Sala Forno 1 +50 ktpa 重启）',
            'capNum': 5.4, 'valueText': '5.4',
            'condition': '正数为条件性目标增量 430−376=54 ktpa；须投资并先完成 Sala Pasta Upgrade 与 Licor Purification；官方 376+50=426 与 430 差 4 kt 并列不强行等式。不计入当前有效供给。',
            'org': 'Companhia Brasileira de Alumínio（CBA）', 'url': U_CBA_INST,
        },
        {
            'date': '2026-07-01 / 2026-08', 'pkey': '2026-07-01',
            'group': '存量爬坡 / 股权变更',
            'item': 'South32 宣布将 Brazil Aluminium 等铝价值链资产（不含 Mozal）出售给 Alcoa，预计 H2 FY27 完成',
            'capNum': None, 'valueText': '—',
            'condition': '股权转移而非产能增减，官方未披露新增或关停电解吨数，记「—」不参与加总。',
            'org': 'South32 Limited（LSE RNS）', 'url': U_S32,
        },
        {
            'date': 'FY26（截至 2026-06）', 'pkey': 'FY26',
            'group': '存量爬坡 / 股权变更',
            'item': 'Alumar 三条 potline 持续爬坡：South32 40% 非运营权益产量 144 kt（FY25 138 kt）',
            'capNum': None, 'valueText': '—',
            'condition': '存量产线利用率提升（权益财年口径），非新增产能；不乘 2.5 推算全厂、不折算自然年，记「—」。',
            'org': 'South32 Limited（LSE RNS）', 'url': U_S32,
        },
        {
            'date': '2025-12-31（10-K）', 'pkey': '2025-12-31',
            'group': '存量爬坡 / 股权变更',
            'item': 'Alcoa Alumar 按 Alcoa 权益口径约 91% 运行、约 25 kt 闲置；长期可再生 PPA 至 2038',
            'capNum': None, 'valueText': '—',
            'condition': '25 kt 为 Alcoa 权益口径存量闲置基数（非新增、非关停），不折算进 100% 厂级产能柱，记「—」。',
            'org': 'Alcoa Corporation（SEC 10-K）', 'url': U_ALCOA,
        },
        {
            'date': '2026-12-28 核读', 'pkey': '2026-12-28',
            'group': '官方数据缺口',
            'item': '委内瑞拉 CVG Venalum / Alcasa：IAI 列覆盖但官方 2025/2026 产能产量缺失',
            'capNum': None, 'valueText': '—',
            'condition': 'CVG 官网改版维护中，未发布可核验一手数值；媒体/咨询机构估算仅作线索不入库、不参与加总，待官方披露后补。',
            'org': 'Corporación Venezolana de Guayana（CVG 官网）', 'url': U_CVG,
        },
    ],
    'events': [
        {
            'date': '2026-11 / 2026-12 核读', 'org': '国际铝业协会（IAI）',
            'type': '官方月度统计', 'tone': 'neutral',
            'title': 'IAI South America 月度序列：2026 年 1—11 月 142.2 万吨，同比 +0.28%',
            'impact': '2025 全年 155.1 万吨；2026-11 为 12.9 万吨（同比 +0.8%）；Includes 表无 ** 未报告国，阿根廷、巴西、委内瑞拉均在列',
            'url': U_IAI,
        },
        {
            'date': '2026-08', 'org': 'South32 Limited（LSE RNS）',
            'type': '季度产量与资产出售', 'tone': 'policy',
            'title': 'Quarterly Report: June 2026：Brazil Aluminium 40% 权益 FY26 产量 144 kt，三条 potline 持续爬坡',
            'impact': '同比 +6 kt（FY25 138 kt），超修订后指引 7%；2026-07-01 宣布除 Mozal 外铝价值链资产出售给 Alcoa，预计 H2 FY27 完成',
            'url': U_S32,
        },
        {
            'date': 'FY2026（截至 2026-06-30）', 'org': 'Aluar Aluminio Argentino',
            'type': '公司年报', 'tone': 'good',
            'title': 'Memoria 2026：Puerto Madryn 满负荷运行，装机利用率 97.9%，液态铝 450,677 t',
            'impact': '同比 +5,350 t（上年利用率 96.8%）；风电装机扩至 582 MW；阿根廷唯一原铝生产商，财年口径不与自然年合计',
            'url': U_ALUAR_MEM,
        },
        {
            'date': '2026-06-30', 'org': 'Norsk Hydro ASA',
            'type': '公司年报', 'tone': 'neutral',
            'title': 'Integrated Annual Report 2025 发布：Albras 电解产能 466 kmt、2025 原铝产量 448 kmt',
            'impact': 'Hydro 持股 51%，产量与财务全额合并；Albras 为南美最大原铝厂、四条预焙线，本库自算产量/产能 96.1%',
            'url': U_HYDRO,
        },
        {
            'date': '2026-03-05', 'org': 'Companhia Brasileira de Alumínio（CBA）',
            'type': '股权变动', 'tone': 'policy',
            'title': '4T25 业绩演示：Votorantim 签署协议向 Chalco 与 Rio Tinto 出售 CBA 股权',
            'impact': '交易完成须经法律与监管批准；不改变当前 376 ktpa 产能，但影响后续 Salas Fornos 扩建投资主体与节奏',
            'url': U_CBA_4T25,
        },
        {
            'date': '2026-03（4T25）', 'org': 'Companhia Brasileira de Alumínio（CBA）',
            'type': '条件性扩建', 'tone': 'policy',
            'title': '机构演示：Salas Fornos 需投资由 376 ktpa 提升至 430 ktpa；Sala Forno 1 重启拟 +50 ktpa',
            'impact': '前置条件为完成 Sala Pasta Upgrade 与 Licor Purification；属条件性规划，未计入当前有效供给',
            'url': U_CBA_INST,
        },
        {
            'date': '2026-02-06', 'org': '美国地质调查局（USGS）',
            'type': '官方年度统计', 'tone': 'neutral',
            'title': 'MCS 2026：巴西 2025e 产量 1,200 kt、年末产能 1,280 kt（2024 为 e1,100 / 1,280 kt）',
            'impact': '本库同表自算巴西 2025e 利用率 93.8%；南美其他国家未单列，进入 Other countries',
            'url': U_USGS,
        },
        {
            'date': '2026-02（SEC 10-K）', 'org': 'Alcoa Corporation',
            'type': '法定披露', 'tone': 'neutral',
            'title': '2025 Form 10-K：Alumar 铭牌 447 kt、Alcoa 合并权益 268 kt、91% 运行、约 25 kt 闲置',
            'impact': '长期可再生 PPA 至 2038 年；Alcoa Alumínio 60% / South32 40%；权益口径闲置不折算进 100% 厂级柱',
            'url': U_ALCOA,
        },
        {
            'date': '2026-11（3T26）', 'org': 'Companhia Brasileira de Alumínio（CBA）',
            'type': '公司业绩演示', 'tone': 'good',
            'title': '3T26 演示：自有发电较 3T25 增长 15%，满足铝生产 100% 用电需求',
            'impact': 'p.12 载 3T26 液态铝生产成本 US$2,018/t（季度平均汇率折算）；属公司背景，非长期 PPA 结算电价',
            'url': U_CBA_3T26,
        },
        {
            'date': '2026-12-28 核读', 'org': 'Corporación Venezolana de Guayana（CVG）',
            'type': '官方数据缺口', 'tone': 'warn',
            'title': 'CVG 官网处于改版维护中，未发布 Venalum/Alcasa 2025/2026 官方产能与产量',
            'impact': 'IAI 列覆盖 Venezuela、USGS 不单列；媒体与咨询机构转引数字均为二手，按信源纪律不落可用值、不画精确产能柱',
            'url': U_CVG,
        },
    ],
}

# ---------------- 4. 全量链接一致性与数值自检 ----------------
wall_urls = [it['url'] for g in SA['sourceGroups'] for it in g['items']]
assert len(wall_urls) == len(set(wall_urls)), '来源墙存在重复 URL'
assert set(wall_urls) == set(S_BY_URL), '来源墙与来源台账 URL 集合不一致'
used_urls = set()
for key in ['curCap', 'curOut', 'usgsCompare', 'planCap', 'planOut', 'progressBars', 'capPolicy', 'events', 'kpis']:
    for row in SA.get(key, []):
        if row.get('url'):
            used_urls.add(row['url'])
assert used_urls.issubset(set(S_BY_URL)), '存在未登记的一手链接：' + str(used_urls - set(S_BY_URL))
for r in SA['curCap']:
    if r.get('builtNum') is not None:
        seg_sum = sum(r.get(k, 0) or 0 for k in ['capRun', 'capRestart', 'capIdle'])
        assert abs(seg_sum - r['builtNum']) < 0.01, f"{r['country']} 色段加总 {seg_sum} ≠ 柱长 {r['builtNum']}"
assert round(44.7 + 46.6 + 37.6, 1) == 128.9
assert round(128.9 + 46.0, 1) == 174.9
assert round(120.0 / 128.0 * 100, 1) == 93.8
assert round(448.0 / 466.0 * 100, 1) == 96.1

# ---------------- 5. 写出来源台账与逐字摘录 ----------------
payload = {
    'scope': '南美洲分地区子页（southAmerica）一手公开来源登记：IAI、USGS、SEC 10-K、LSE RNS、Hydro/CBA/Aluar 官方年报与投资者文件、CVG 官方缺口留痕',
    'verified_on': '2026-12-28',
    'discipline': '仅 tier=primary 官方统计 / 法定披露 / 交易所公告 / 公司官网与年报；媒体、券商与咨询机构转引（含委内瑞拉 Wood Mackenzie / SMM 数字）一律不入库可用数值。',
    'sources': S,
    'storage_policy': '用户确认（2026-12-25）：不保留大体积原始文件副本，保存官方/公司原文链接与来源元数据及关键数值摘录即可追溯核对。',
}
with open(os.path.join(SA_RAW, 'source_register.json'), 'w', encoding='utf-8') as f:
    json.dump(payload, f, ensure_ascii=False, indent=2)

lines = [
    '# 南美洲（southAmerica）子页一手信源核验摘录',
    '',
    '- 核对日期：2026-12-28',
    '- 说明：按你的要求，本地不保存大体积原始 PDF/HTML 副本，只保留可点击的官方原文链接与核对时读到的关键原文/数值。全部 tier=primary；引用网址与 `regions.js`、`al.db` 的 `source.url` 一致。',
    '- 口径闭合：IAI 南美 2025 全年 155.1 万吨、2026 1—11 月 142.2 万吨（同比 +0.28%）；USGS MCS 2026 仅单列巴西 2025e 产量 1,200 kt / 年末产能 1,280 kt；巴西三厂厂级产能 44.7 + 46.6 + 37.6 = 128.9 万吨/年（与 USGS 差 0.9）；阿根廷 Aluar 460,000 tpa / FY2026 450,677 t；委内瑞拉官方一手数值不足，不填精确柱。',
    '',
    '## 一、逐条来源元数据与核对要点',
    '',
]
for i, s in enumerate(S, 1):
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
    '## 二、关键段落逐字摘录',
    '',
    '### IAI 官方 Includes 与月度导出',
    '> South America: Argentina, Brazil, Mexico (1/1973-12/2003), Suriname (1/1973-7/2001), Venezuela',
    '',
    '> 月度原值（kt）：2025 全年 131, 119, 131, 125, 130, 127, 134, 132, 128, 133, 128, 133（合计 1,551）；2026 1—11 月 128, 118, 132, 127, 132, 128, 133, 133, 129, 133, 129（合计 1,422）。',
    '',
    '### USGS MCS 2026 Aluminum（核心表）',
    '> Brazil | Smelter production: 2024 e1,100 / 2025e 1,200 | Yearend capacity: 2024 1,280 / 2025e 1,280',
    '',
    '> Other countries | 6,680 / 7,000 | 10,500 / 11,000；World total (rounded) | 72,800 / 74,000 | 78,800 / 79,700；e = Estimated。',
    '',
    '### Alcoa 2025 Form 10-K（Alumar）',
    '> Brazil São Luís (Alumar) Nameplate 447 (000 mtpy)；Alcoa Corporation Consolidated Capacity 268 (000 mtpy)',
    '',
    '> Alcoa had approximately 25,000 mtpy idle capacity at the Alumar smelter；operating at approximately 91 percent of the site\'s total annual capacity of 268,000 mtpy (Alcoa share) as of December 31, 2025。',
    '',
    '> The Alumar smelter purchases power under several long-term power purchase agreements that expire in 2038. Long-term power secured is from renewable sources. Smelter and casthouse owned by Alcoa Alumínio (60%) and South32 (40%).',
    '',
    '### South32 LSE RNS Quarterly Report: June 2026',
    '> BRAZIL ALUMINIUM (40% SHARE, NON-OPERATED)：Aluminium production (kt) FY25 138, FY26 144',
    '',
    '> Brazil Aluminium saleable production increased by 4% (or 6kt) to 144kt in FY26, exceeding revised guidance by 7%, as the smelter continued to ramp-up all three potlines.',
    '',
    '> On 1 July, we announced the sale of our aluminium value chain assets (excluding Mozal Aluminium) to Alcoa Corporation ... expected to complete in H2 FY27.',
    '',
    '### Hydro Integrated Annual Report 2025（p.155 / p.156 / p.302）',
    '> Albras Brazil 466 (100% basis) electrolysis capacity, 460 (100% basis) casthouse capacity；Primary aluminium production 448 kmt, Casthouse production 370 kmt',
    '',
    '> Part-owned subsidiary with NAAC. Largest producer in South America. Four prebake lines. Hydro holds 51 percent of the shares in Albras ... Slovalco and Albras are fully consolidated in terms of volumes and financial results.',
    '',
    '### CBA Apresentação Institucional - 4T25（p.9 / p.26）',
    '> Salas Fornos 430ktpa (1): O investimento é necessário para aumentar a capacidade 376 ktpa para 430 ktpa na Salas Fornos.',
    '',
    '> Restart da Sala Forno 1: Adiciona 50ktpa de capacidade na produção de alumínio líquido; projeto a ser executado após o conclusão do Upgrade da Sala Pasta e da Purificação do Licor.',
    '',
    '### CBA Apresentação de Resultados 4T25 / 3T26',
    '> 4T25: A Votorantim assinou contrato para vender sua participação na CBA para Chalco e Rio Tinto, com conclusão sujeita às aprovações legais e regulatórias.',
    '',
    '> 3T26 p.11: Geração própria cresceu 15% vs. 3T25, atendendo 100% das necessidades de energia na produção de alumínio. p.12: Custo de Produção do Alumínio Líquido 3T26 US$ 2.018/t.',
    '',
    '### Aluar Memoria y EEFF 2025-2026 / Prospecto de Actualización',
    '> Durante el ejercicio económico finalizado en junio 2026 la planta productora de aluminio primario en Puerto Madryn operó a plena capacidad... La utilización media de la capacidad instalada durante el ejercicio que se reseña fue del 97,9% (comparable con el 96,8% del ejercicio anterior).',
    '',
    '> La producción total de aluminio líquido alcanzó las 450.677 toneladas, siendo este volumen superior en 5.350 toneladas respecto del ejercicio anterior.',
    '',
    '> capacidad de producción de aluminio primario de 460.000 toneladas anuales en su planta de Puerto Madryn ... único productor de aluminio primario en Argentina.',
    '',
    '### CVG 官网（官方数据缺口）',
    '> Nueva Versión en Construcción. El sitio estará disponible pronto. © CVG 2025',
    '',
    '> 核读结论：页面无 Venalum / Alcasa 原铝产能或 2025/2026 产量官方数字与公告链接；媒体与咨询机构转引数字仅作线索，不落可用值。',
    '',
]
with open(os.path.join(SA_RAW, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(lines))

# ---------------- 6. 仅替换 regions.js 的 southAmerica 段 ----------------
s = open(REGIONS_JS, encoding='utf-8').read()
i = s.index('window.OS_REGIONS = ') + len('window.OS_REGIONS = ')
j = s.rindex(';')
d = json.loads(s[i:j])
assert set(d.keys()) == {'europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania'}
d['southAmerica'] = SA
out = s[:i] + json.dumps(d, ensure_ascii=False, indent=2) + s[j:]
open(REGIONS_JS, 'w', encoding='utf-8').write(out)

print('已写出 data/raw/southAmerica/source_register.json 与 verified_web_excerpts.md')
print('已更新 regions.js 的 southAmerica 段：',
      'curCap', len(SA['curCap']), 'curOut', len(SA['curOut']),
      'planCap', len(SA['planCap']), 'planOut', len(SA['planOut']),
      'capPolicy', len(SA['capPolicy']), 'events', len(SA['events']),
      'sourceGroups', [len(g['items']) for g in SA['sourceGroups']])
