# -*- coding: utf-8 -*-
"""
雪球《铝产业链笔记---电解铝企业成本对比》成本拆分逐项核查数据生成器。

纪律：
1. 雪球帖子（含 5 张图）为二手来源，未标注出处、未定位到原始研报（水印 JM1184632），
   全部数据点 usable=0，只作留痕；不进图表、不进结论、不作估算输入。
2. 同时整理可核验的一手锚点：
   - 官方技术系数（宁夏生态环境厅环评报告书、工信部规范条件、克拉玛依高新区管委会）
   - 五家公司 2022 年报/财务决算报告官方分产品收入、成本、销量（用于本库自算单吨营业成本）
3. 输出 data/raw/xueqiuCost/audit_data.json（供 build_db.py 同源落库）
   与 web/data/cost_audit.js（供网页展示），两者完全一致。
"""
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_JSON = os.path.join(ROOT, 'data', 'raw', 'xueqiuCost', 'audit_data.json')
OUT_JS = os.path.join(ROOT, 'web', 'data', 'cost_audit.js')

POST_URL = 'https://www.xueqiu.com/7305934056/239426645'
IMG = {
    'chalco': 'https://xqimg.imedao.com/18585ef6887374be3fb2af76.png',
    'hongqiao': 'https://xqimg.imedao.com/18585f0ad7b379833fe43d68.png',
    'yunlv': 'https://xqimg.imedao.com/18585f48a25378123fee103b.png',
    'shenhuo': 'https://xqimg.imedao.com/18585f671ae374f43fb2ba44.png',
    'tianshan': 'https://xqimg.imedao.com/18585f795f937e1b3fe3f705.png',
}

SECONDARY_SOURCES = [
    {'key': 'xq_post', 'org': '雪球用户 modest_', 'title': '铝产业链笔记---电解铝企业成本对比（2023-01-06）',
     'url': POST_URL, 'pub_date': '2023-01-06', 'access_way': '官网正文与 5 张原图核读', 'source_type': '社交媒体/个人笔记',
     'tier': 'secondary', 'upstream': '未注明；5 张图均带水印 JM1184632，疑似券商研报截图，未定位到原报告',
     'note': '正文只给 5 家公司的总成本，无分项、无时点、无出处；分项来自帖内 5 张成本结构图。'},
]
for k, company in [('chalco', '中国铝业'), ('hongqiao', '中国宏桥'), ('yunlv', '云铝股份'),
                   ('shenhuo', '神火股份'), ('tianshan', '天山铝业')]:
    SECONDARY_SOURCES.append({
        'key': 'xq_' + k, 'org': '雪球用户 modest_（图：' + company + '成本结构组成）',
        'title': company + '成本结构组成（原帖配图，水印 JM1184632）',
        'url': IMG[k], 'pub_date': '2023-01-06', 'access_way': '雪球原帖配图原图逐项核读',
        'source_type': '社交媒体配图/疑似研报截图', 'tier': 'secondary',
        'upstream': '同帖未注明；水印 JM1184632，公开检索未能定位原研报',
        'note': '原帖：' + POST_URL + '；未追溯到原始研报与一手数据，所有数值 usable=0。'
    })

PRIMARY_SOURCES = [
    {'key': 'qtx_eia_2025', 'org': '宁夏回族自治区生态环境厅（批复公示）',
     'title': '青铜峡铝业股份有限公司青铜峡铝业分公司电解槽“以大代小”升级改造项目环境影响报告书',
     'url': 'https://sthjt.nx.gov.cn/zwgk/hjpj_63348/hjyxpjsl/202508/P020250801589647360727.pdf',
     'pub_date': '2025-08-01', 'access_way': '官网 PDF 原文核读', 'source_type': '官方环评批复文件',
     'tier': 'primary', 'note': '载明截至 2024 年末实际单耗与改造后设计指标，并引用 GB21346-2022、能效标杆 13000kWh/t 等国家标准。'},
    {'key': 'klmygxq_anode', 'org': '克拉玛依高新技术产业开发区管委会',
     'title': '年产 25 万吨铝用预焙阳极一体化项目（项目概要）',
     'url': 'https://klmygxq.klmy.gov.cn/klmygxq/zsyz/202609/d352c9896ddb475ab0d6f54c994a8915.shtml',
     'pub_date': '2026-09-01', 'access_way': '管委会官网原文核读', 'source_type': '地方政府官方文件',
     'tier': 'primary', 'note': '明确“按行业吨铝预焙阳极 0.46 吨单耗测算”，可与雪球模型 0.46 对照（毛耗口径）。'},
    {'key': 'miit_norm_2020', 'org': '工业和信息化部',
     'title': '《铝行业规范条件》（2020 年第 6 号公告，附 2019 征求意见稿原文）',
     'url': 'https://www.miit.gov.cn/cms_files/filemanager/oldfile/miit/n1146285/n1146352/n3054355/n3057569/n3057573/c7751020/part/7812535.doc',
     'pub_date': '2020-02-28', 'access_way': '工信部官网（本机 curl 403，经官网检索索引核读，需用户自查）',
     'source_type': '部委规范性文件', 'tier': 'primary',
     'note': '铝液综合交流电耗 ≤13500 kWh/t；征求意见稿明确氧化铝单耗<1920kg/t、氟化盐<18kg/t、炭阳极净耗<410kg/t。'},
    {'key': 'ndrc_plan_2024', 'org': '国家发展改革委等五部门',
     'title': '《电解铝行业节能降碳专项行动计划》',
     'url': 'https://www.gov.cn/zhengce/zhengceku/202407/P020240724372747395880.pdf',
     'pub_date': '2024-07-03', 'access_way': '中国政府网 PDF 原文核读', 'source_type': '部委政策文件',
     'tier': 'primary', 'note': '严格执行阶梯电价、严禁优惠电价，能效标杆/基准水平约束电耗。'},
    {'key': 'chalco_ar2022', 'org': '中国铝业股份有限公司',
     'title': '中国铝业 2022 年年度报告（上交所法定披露）',
     'url': 'https://static.sse.com.cn/disclosure/listedinfo/announcement/c/new/2023-03-22/601600_20230322_TVK3.pdf',
     'pub_date': '2023-03-22', 'access_way': '上交所 PDF 原文核读', 'source_type': '交易所法定披露',
     'tier': 'primary', 'note': '原铝分产品营业收入/营业成本、自产原铝（含合金）外销量。'},
    {'key': 'hongqiao_ar2022', 'org': '中国宏桥集团有限公司',
     'title': '中国宏桥 2022 年年报（公司官网投资者关系）',
     'url': 'http://hongqiaogroup.cn/Uploads/File/2023/04/21/1.20230421171016.pdf',
     'pub_date': '2023-04-21', 'access_way': '公司官网 PDF 原文核读', 'source_type': '公司年报',
     'tier': 'primary', 'note': '铝合金产品收入、毛利、销量、平均售价；氧化铝产品平均售价（均不含增值税）。'},
    {'key': 'yunlv_ar2022', 'org': '云南铝业股份有限公司',
     'title': '云铝股份 2022 年年度报告全文',
     'url': 'https://disc.static.sse.org.cn/disc/disk03/finalpage/2023-03-21/6d12066d-865f-4c89-ad9f-b86d37d5b95a.PDF',
     'pub_date': '2023-03-22', 'access_way': '交易所指定披露 PDF 原文核读', 'source_type': '交易所法定披露',
     'tier': 'primary', 'note': '分产品电解铝营业收入/营业成本、铝产品营业成本构成、绿电比例 88.6%。'},
    {'key': 'shenhuo_ar2022', 'org': '河南神火煤电股份有限公司',
     'title': '神火股份 2022 年年度报告全文',
     'url': 'https://disc.static.szse.cn/download/disc/disk03/finalpage/2023-03-27/969e9daf-cd09-461b-bb7d-d0ae22a5eed8.PDF',
     'pub_date': '2023-03-28', 'access_way': '深交所 PDF 原文核读', 'source_type': '交易所法定披露',
     'tier': 'primary', 'note': '铝锭分产品营业收入/营业成本、铝产品销量、有色金属营业成本构成。'},
    {'key': 'shenhuo_fin2022', 'org': '河南神火煤电股份有限公司',
     'title': '神火股份 2022 年度财务决算报告',
     'url': 'https://static.cninfo.com.cn/finalpage/2023-03-28/1216236761.PDF',
     'pub_date': '2023-03-28', 'access_way': '巨潮资讯网 PDF 原文核读', 'source_type': '公司公告',
     'tier': 'primary', 'note': '电解铝产品平均售价 17,114.82 元/吨（不含税）、销量 162.60 万吨。'},
    {'key': 'tianshan_ar2022', 'org': '天山铝业集团股份有限公司',
     'title': '天山铝业 2022 年年度报告全文',
     'url': 'https://disc.static.sse.org.cn/disc/disk03/finalpage/2023-03-18/32fa3787-4d91-4e49-bbbc-59cc0179c0ac.PDF',
     'pub_date': '2023-03-18', 'access_way': '交易所指定披露 PDF 原文核读', 'source_type': '交易所法定披露',
     'tier': 'primary', 'note': '销售自产铝锭分产品营业收入/营业成本、销售量；铝行业营业成本构成。'},
]

# ------------------------------------------------------------------
# 雪球 5 张图逐项转录（单位：元/吨；price=不含税价，cons=吨铝消耗，sub=小计）
# ------------------------------------------------------------------
def mkrow(item, price, cons, sub):
    return {'item': item, 'price': price, 'cons': cons, 'sub': sub}

TABLES = [
    {
        'key': 'chalco', 'company': '中国铝业', 'code': '601600.SH', 'image': IMG['chalco'],
        'imageTitle': '图：中国铝业成本结构组成（单位：元/吨）',
        'rows': [
            mkrow('氧化铝', 2236, 1.92, 4293),
            mkrow('阳极碳块', 5350, 0.46, 2461),
            mkrow('氟化铝', 7782, 0.02, 156),
            mkrow('电力成本', 0.50, 13500, 6750),
            mkrow('其他成本', None, 850, 850),
            mkrow('运输成本', 100, 1.92, 192),
            mkrow('三费费用及税金', None, 930, 930),
        ],
        'fullCost': 15852, 'avgFreight': None, 'totalCost': 15852, 'compositeCost': None,
    },
    {
        'key': 'hongqiao', 'company': '中国宏桥', 'code': '1378.HK', 'image': IMG['hongqiao'],
        'imageTitle': '图：中国宏桥成本结构组成（单位：元/吨）',
        'rows': [
            mkrow('氧化铝', 2142, 1.92, 4113),
            mkrow('阳极碳块', 6350, 0.46, 2921),
            mkrow('氟化铝', 7782, 0.02, 156),
            mkrow('电力成本', 0.53, 13500, 7155),
            mkrow('其他成本', None, None, 480),
            mkrow('三费费用及税金', None, 930, 930),
        ],
        'fullCost': 15754, 'avgFreight': None, 'totalCost': 15754, 'compositeCost': None,
    },
    {
        'key': 'yunlv', 'company': '云铝股份', 'code': '000807.SZ', 'image': IMG['yunlv'],
        'imageTitle': '表：云铝股份成本结构组成（单位：元/吨）',
        'rows': [
            mkrow('氧化铝', 2450, 1.92, 4704),
            mkrow('阳极碳块', 5450, 0.46, 2507),
            mkrow('氟化铝', 7782, 0.02, 156),
            mkrow('电力成本', 0.40, 13500, 5400),
            mkrow('其他成本', None, 1050, 1050),
            mkrow('运输成本（原材料）', 100, 1.92, 192),
            mkrow('三费费用及税金', None, None, 1030),
        ],
        'fullCost': 15039, 'avgFreight': 200, 'totalCost': 15239, 'compositeCost': None,
    },
    {
        'key': 'shenhuo', 'company': '神火股份', 'code': '000933.SZ', 'image': IMG['shenhuo'],
        'imageTitle': '表：神火股份成本结构组成（单位：元/吨）',
        'sides': ['云南神火', '新疆神火'],
        'rows': [
            mkrow('氧化铝', [2506, 2566], 1.92, [4812, 4927]),
            mkrow('阳极碳块', [6550, 5350], 0.46, [3013, 2461]),
            mkrow('氟化铝', [7782, 7782], 0.02, [156, 156]),
            mkrow('电力成本', [0.40, 0.225], [13563, 13500], [5425, 3038]),
            mkrow('其他成本', None, [950, 860], [950, 860]),
            mkrow('运输成本（原料）', [50, 400], 1.92, [96, 768]),
            mkrow('三费费用及税金', None, 850, [850, 850]),
        ],
        'fullCost': [15301, 13059], 'avgFreight': [200, 600], 'totalCost': [15501, 13659],
        'compositeCost': 14126,
    },
    {
        'key': 'tianshan', 'company': '天山铝业', 'code': '002532.SZ', 'image': IMG['tianshan'],
        'imageTitle': '表：天山铝业成本结构组成（单位：元/吨）',
        'rows': [
            mkrow('氧化铝', 2430, 1.92, 4666),
            mkrow('阳极碳块', 5350, 0.46, 2461),
            mkrow('氟化铝', 7782, 0.02, 156),
            mkrow('电力成本', 0.25, 13500, 3375),
            mkrow('其他成本', None, 860, 860),
            mkrow('运输成本（原材料）', 400, 1.92, 768),
            mkrow('三费费用及税金', None, None, 1560),
        ],
        'fullCost': 13845, 'avgFreight': 600, 'totalCost': 14445, 'compositeCost': None,
    },
]

# ------------------------------------------------------------------
# 算术核对
# ------------------------------------------------------------------
def audit_table(t):
    if 'sides' in t:
        out = []
        for si, sname in enumerate(t['sides']):
            s = sum(r['sub'][si] if isinstance(r['sub'], list) else r['sub'] for r in t['rows'])
            mul_errs = []
            for r in t['rows']:
                p = r['price'][si] if isinstance(r['price'], list) else r['price']
                c = r['cons'][si] if isinstance(r['cons'], list) else r['cons']
                sub = r['sub'][si] if isinstance(r['sub'], list) else r['sub']
                if isinstance(p, (int, float)) and isinstance(c, (int, float)):
                    if abs(p * c - sub) > 1.01:
                        mul_errs.append(r['item'])
            out.append({'side': sname, 'rowSum': s, 'statedFull': t['fullCost'][si],
                        'diffFull': t['fullCost'][si] - s, 'avgFreight': t['avgFreight'][si],
                        'statedTotal': t['totalCost'][si],
                        'diffTotal': t['totalCost'][si] - (t['fullCost'][si] + t['avgFreight'][si]),
                        'mulErrors': mul_errs})
        # 综合成本权重反解：云南权重 = (14126-13659)/(15501-13659)
        w = (t['compositeCost'] - t['totalCost'][1]) / (t['totalCost'][0] - t['totalCost'][1])
        w90 = (t['totalCost'][0] * 90 + t['totalCost'][1] * 80) / 170
        w80 = (t['totalCost'][0] * 80 + t['totalCost'][1] * 90) / 170
        out.append({'side': '综合成本', 'compositeCost': t['compositeCost'],
                    'impliedYunnanShare': round(w * 100, 2),
                    'by_90_80': round(w90, 2), 'by_80_90': round(w80, 2),
                    'note': '原文未给权重；按 2022 年云南 90 万吨/新疆 80 万吨产能加权分别得 '
                            + str(round(w90, 2)) + ' / ' + str(round(w80, 2)) + '，均不等于 14126；'
                            '反解需云南权重约 ' + str(round(w * 100, 2)) + '%，口径不可复现。'})
        return out
    s = sum(r['sub'] for r in t['rows'])
    mul_errs = []
    for r in t['rows']:
        if isinstance(r['price'], (int, float)) and isinstance(r['cons'], (int, float)):
            if abs(r['price'] * r['cons'] - r['sub']) > 1.01:
                mul_errs.append(r['item'])
    return [{'side': t['company'], 'rowSum': s, 'statedFull': t['fullCost'],
             'diffFull': t['fullCost'] - s, 'avgFreight': t['avgFreight'],
             'statedTotal': t['totalCost'],
             'diffTotal': None if t['avgFreight'] is None else t['totalCost'] - (t['fullCost'] + t['avgFreight']),
             'mulErrors': mul_errs}]

for t in TABLES:
    t['audit'] = audit_table(t)

# ------------------------------------------------------------------
# 一手技术系数（primary，usable=1）
# ------------------------------------------------------------------
COEFS = [
    # 宁夏青铜峡环评：截至 2024 年末实际值
    {'key': 'qtx_al2o3_2024', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（实测）', 'period': '2024',
     'name': '氧化铝单耗', 'value': 1.920, 'unit': '吨/吨铝',
     'caliber': '宁夏生态环境厅批复环评报告书：截至 2024 年末青铜峡铝业全厂实际氧化铝单耗 1920 kg/t.Al；与雪球模型 1.92 口径一致'},
    {'key': 'qtx_fluoride_2024', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（实测）', 'period': '2024',
     'name': '氟化盐单耗', 'value': 0.018, 'unit': '吨/吨铝',
     'caliber': '同上：实际氟化盐单耗 18 kg/t.Al；雪球模型 0.02 吨氟化铝为近似取值（非同一口径：氟化盐≠纯氟化铝）'},
    {'key': 'qtx_anode_net_2024', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（实测）', 'period': '2024',
     'name': '阳极炭块净耗', 'value': 0.410, 'unit': '吨/吨铝',
     'caliber': '同上：实际阳极单耗（净耗）410 kg/t.Al；雪球模型 0.46 为毛耗口径，含残极等损耗，二者不可直接等价'},
    {'key': 'qtx_ac_net_2024', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（实测）', 'period': '2024',
     'name': '铝液综合交流电耗', 'value': 13445, 'unit': 'kWh/吨铝',
     'caliber': '同上：截至 2024 年末实际 13445 kWh/t；接近雪球模型 13500 kWh/t，但高于国家 13000 kWh/t 标杆'},
    {'key': 'qtx_dc_2024', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（实测）', 'period': '2024',
     'name': '铝液直流电耗', 'value': 13025, 'unit': 'kWh/吨铝',
     'caliber': '同上：截至 2024 年末实际 13025 kWh/t（直流口径，低于综合交流电耗）'},
    # 改造后设计值
    {'key': 'qtx_al2o3_design', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（600kA 改造设计）', 'period': '改造设计',
     'name': '氧化铝单耗', 'value': 1.918, 'unit': '吨/吨铝',
     'caliber': '环评报告书：SY600 改造后设计氧化铝单耗 1918 kg/t.Al（GB21346-2022 一级≤1930）'},
    {'key': 'qtx_alf3_design', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（600kA 改造设计）', 'period': '改造设计',
     'name': '氟化铝单耗', 'value': 0.016, 'unit': '吨/吨铝',
     'caliber': '环评报告书：改造后设计氟化铝单耗 16 kg/t.Al（一级≤22）'},
    {'key': 'qtx_anode_design', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（600kA 改造设计）', 'period': '改造设计',
     'name': '阳极炭块净耗', 'value': 0.405, 'unit': '吨/吨铝',
     'caliber': '环评报告书：改造后设计预焙炭阳极净耗 405 kg/t.Al（一级≤410）'},
    {'key': 'qtx_ac_design', 'sourceKey': 'qtx_eia_2025', 'company': '青铜峡铝业（600kA 改造设计）', 'period': '改造设计',
     'name': '铝液直流电耗', 'value': 12467, 'unit': 'kWh/吨铝',
     'caliber': '环评报告书：改造后设计铝液直流电耗 12467 kWh/t；满足 13000 kWh/t 标杆与 GB21346-2022 一级 12950'},
    {'key': 'qtx_ac_bench', 'sourceKey': 'qtx_eia_2025', 'company': '国家能效标杆（环评引用）', 'period': '2023版标准',
     'name': '铝液交流电耗标杆水平', 'value': 13000, 'unit': 'kWh/吨铝',
     'caliber': '环评引用《工业重点领域能效标杆水平和基准水平（2023 年版）》与 GB21346-2022 一级限额 12950'},
    # 政府文件直接给 0.46 毛耗
    {'key': 'klmy_anode_046', 'sourceKey': 'klmygxq_anode', 'company': '行业通用（克拉玛依高新区管委会）', 'period': '2026-09',
     'name': '预焙阳极毛耗系数', 'value': 0.46, 'unit': '吨/吨铝',
     'caliber': '克拉玛依高新区管委会项目概要原文：“按行业吨铝预焙阳极 0.46 吨单耗测算”；与雪球模型 0.46 完全一致，属毛耗口径（对比净耗 0.41）'},
    {'key': 'miit_al2o3_1920', 'sourceKey': 'miit_norm_2020', 'company': '工信部规范条件', 'period': '2020',
     'name': '氧化铝单耗上限', 'value': 1.920, 'unit': '吨/吨铝',
     'caliber': '工信部《铝行业规范条件》征求意见稿第十二条：氧化铝单耗原则上应低于 1920 千克/吨铝（本机 curl 403，需用户自查原文）'},
    {'key': 'miit_ac_13500', 'sourceKey': 'miit_norm_2020', 'company': '工信部规范条件', 'period': '2020',
     'name': '铝液综合交流电耗上限', 'value': 13500, 'unit': 'kWh/吨铝',
     'caliber': '工信部 2020 年第 6 号公告《铝行业规范条件》：铝液综合交流电耗不大于 13500 kWh/t（本机 curl 403，需用户自查原文）'},
]

# ------------------------------------------------------------------
# 一手公司年报锚点（primary，usable=1）——供 estimate 表自算单吨成本
# ------------------------------------------------------------------
OFFICIAL = [
    {'key': 'chalco_2022_cost', 'sourceKey': 'chalco_ar2022', 'company': '中国铝业', 'period': '2022',
     'item': '原铝分产品营业成本', 'value': 120764484000, 'unit': '元',
     'caliber': '2022 年报「主营业务分产品情况」原铝营业成本 120,764,484 千元（不含税营业成本口径，不含期间费用）'},
    {'key': 'chalco_2022_rev', 'sourceKey': 'chalco_ar2022', 'company': '中国铝业', 'period': '2022',
     'item': '原铝分产品营业收入', 'value': 138465822000, 'unit': '元',
     'caliber': '2022 年报「主营业务分产品情况」原铝营业收入 138,465,822 千元'},
    {'key': 'chalco_2022_vol', 'sourceKey': 'chalco_ar2022', 'company': '中国铝业', 'period': '2022',
     'item': '自产原铝（含合金）外销量', 'value': 685, 'unit': '万吨',
     'caliber': '2022 年报「主要运营数据」自产原铝（含合金）外销量 685 万吨；与分产品原铝收入 1384.66 亿元/685 万吨≈20215 元/吨互相印证同口径'},

    {'key': 'hongqiao_2022_rev', 'sourceKey': 'hongqiao_ar2022', 'company': '中国宏桥', 'period': '2022',
     'item': '铝合金产品收入', 'value': 96226971000, 'unit': '元',
     'caliber': '2022 年报按产品收入毛利表：96,226,971 千元（不含增值税）'},
    {'key': 'hongqiao_2022_gp', 'sourceKey': 'hongqiao_ar2022', 'company': '中国宏桥', 'period': '2022',
     'item': '铝合金产品毛利', 'value': 12973509000, 'unit': '元',
     'caliber': '2022 年报按产品收入毛利表：12,973,509 千元，毛利率 13.5%'},
    {'key': 'hongqiao_2022_vol', 'sourceKey': 'hongqiao_ar2022', 'company': '中国宏桥', 'period': '2022',
     'item': '铝合金产品销量', 'value': 547.3, 'unit': '万吨',
     'caliber': '2022 年报主席报告：约 547.3 万吨；平均售价约 17,582 元/吨（不含增值税）'},
    {'key': 'hongqiao_2022_alumina_price', 'sourceKey': 'hongqiao_ar2022', 'company': '中国宏桥', 'period': '2022',
     'item': '氧化铝产品平均销售价格', 'value': 2580, 'unit': '元/吨',
     'caliber': '2022 年报主席报告：约 2,580 元/吨（不含增值税），销量约 829.8 万吨；用于对照雪球宏桥氧化铝不含税价 2,142（口径不同、时点不同，不可直接判错）'},

    {'key': 'shenhuo_2022_cost', 'sourceKey': 'shenhuo_ar2022', 'company': '神火股份', 'period': '2022',
     'item': '铝锭分产品营业成本', 'value': 20713718156.71, 'unit': '元',
     'caliber': '2022 年报「占营业收入或营业利润 10% 以上」分产品表：铝锭营业成本 20,713,718,156.71 元'},
    {'key': 'shenhuo_2022_rev', 'sourceKey': 'shenhuo_ar2022', 'company': '神火股份', 'period': '2022',
     'item': '铝锭分产品营业收入', 'value': 28258375279.52, 'unit': '元',
     'caliber': '2022 年报同表：铝锭营业收入 28,258,375,279.52 元，毛利率 26.70%'},
    {'key': 'shenhuo_2022_vol', 'sourceKey': 'shenhuo_ar2022', 'company': '神火股份', 'period': '2022',
     'item': '铝产品销售量', 'value': 162.60, 'unit': '万吨',
     'caliber': '2022 年报实物销售表：铝产品销量 162.60 万吨，产量 163.50 万吨；财务决算报告给电解铝平均售价 17,114.82 元/吨（不含税）'},

    {'key': 'tianshan_2022_cost', 'sourceKey': 'tianshan_ar2022', 'company': '天山铝业', 'period': '2022',
     'item': '销售自产铝锭营业成本', 'value': 15587071165.85, 'unit': '元',
     'caliber': '2022 年报分产品表：销售自产铝锭营业成本 15,587,071,165.85 元（不含外购贸易铝锭）'},
    {'key': 'tianshan_2022_rev', 'sourceKey': 'tianshan_ar2022', 'company': '天山铝业', 'period': '2022',
     'item': '销售自产铝锭营业收入', 'value': 20227560593.05, 'unit': '元',
     'caliber': '2022 年报分产品表：销售自产铝锭营业收入 20,227,560,593.05 元，毛利率 22.94%'},
    {'key': 'tianshan_2022_vol', 'sourceKey': 'tianshan_ar2022', 'company': '天山铝业', 'period': '2022',
     'item': '销售自产铝锭销售量', 'value': 116.01, 'unit': '万吨',
     'caliber': '2022 年报实物销售表：销售自产铝锭 116.01 万吨（不含集团内部自用量），生产量 115.81 万吨'},

    {'key': 'yunlv_2022_cost', 'sourceKey': 'yunlv_ar2022', 'company': '云铝股份', 'period': '2022',
     'item': '电解铝分产品营业成本', 'value': 18499455551.42, 'unit': '元',
     'caliber': '2022 年报分产品表：电解铝营业成本 18,499,455,551.42 元，营业收入 22,336,725,308.70 元，毛利率 17.18%；注意年报未单列该分产品对应销量，不得用全公司铝产品销量 267.31 万吨直接相除'},
    {'key': 'yunlv_2022_mat_ratio', 'sourceKey': 'yunlv_ar2022', 'company': '云铝股份', 'period': '2022',
     'item': '铝产品营业成本中原材料占比', 'value': 49.16, 'unit': '%',
     'caliber': '2022 年报「营业成本构成」：铝产品原材料 20,263,687,062.76 元占 49.16%；燃料及动力 14,279,345,221.36 元占 34.64%；折旧 1,402,911,801.33 元占 3.40%'},
    {'key': 'yunlv_2022_power_ratio', 'sourceKey': 'yunlv_ar2022', 'company': '云铝股份', 'period': '2022',
     'item': '铝产品营业成本中燃料及动力占比', 'value': 34.64, 'unit': '%',
     'caliber': '2022 年报「营业成本构成」：燃料及动力占比 34.64%；与雪球云铝模型电力 5400/15239=35.44%、原材料 7559/15239=49.60% 结构性接近（但非同一年份和口径）'},
    {'key': 'yunlv_2022_green', 'sourceKey': 'yunlv_ar2022', 'company': '云铝股份', 'period': '2022',
     'item': '生产用电绿电比例', 'value': 88.6, 'unit': '%',
     'caliber': '2022 年报「核心竞争力分析」：2022 年生产用电结构中绿电比例约 88.6%；原帖称水电发电量占比 78%、绿色能源占比 85% 为云南全省口径，非云铝公司口径'},
]

# ------------------------------------------------------------------
# 本库自算单吨营业成本（estimate 表，输入均为上列 primary datapoint）
# ------------------------------------------------------------------
ESTIMATES = [
    {'key': 'est_chalco_2022', 'company': '中国铝业', 'period': '2022', 'value': round(120764484000 / (685 * 10000), 2),
     'unit': '元/吨',
     'formula': '120,764,484,000 元 ÷ (685 万吨 × 10,000) = 17,629.85 元/吨',
     'assumptions': '分母用年报「自产原铝（含合金）外销量 685 万吨」，分子用同表「原铝分产品营业成本」；不含期间费用与税金；收入/销量≈20,215 元/吨印证口径一致',
     'inputs': ['chalco_2022_cost', 'chalco_2022_vol']},
    {'key': 'est_hongqiao_2022', 'company': '中国宏桥', 'period': '2022', 'value': round((96226971000 - 12973509000) / (547.3 * 10000), 2),
     'unit': '元/吨',
     'formula': '(96,226,971,000 − 12,973,509,000) 元 ÷ (547.3 万吨 × 10,000) = 15,211.67 元/吨',
     'assumptions': '销售成本 = 年报铝合金产品收入 − 毛利；销量用年报「约 547.3 万吨」（原文带“约”字）；不含销售/行政/财务费用',
     'inputs': ['hongqiao_2022_rev', 'hongqiao_2022_gp', 'hongqiao_2022_vol']},
    {'key': 'est_shenhuo_2022', 'company': '神火股份', 'period': '2022', 'value': round(20713718156.71 / (162.60 * 10000), 2),
     'unit': '元/吨',
     'formula': '20,713,718,156.71 元 ÷ (162.60 万吨 × 10,000) = 12,739.06 元/吨',
     'assumptions': '分子为年报铝锭分产品营业成本，分母为年报铝产品销售量；不含期间费用与税金；与雪球图列云南/新疆总成本 15,501 / 13,659 元/吨口径不同，不可直接对比',
     'inputs': ['shenhuo_2022_cost', 'shenhuo_2022_vol']},
    {'key': 'est_tianshan_2022', 'company': '天山铝业', 'period': '2022', 'value': round(15587071165.85 / (116.01 * 10000), 2),
     'unit': '元/吨',
     'formula': '15,587,071,165.85 元 ÷ (116.01 万吨 × 10,000) = 13,435.97 元/吨',
     'assumptions': '分子仅取「销售自产铝锭」营业成本（不含外购贸易铝锭），分母取同表销售量 116.01 万吨；不含期间费用与税金',
     'inputs': ['tianshan_2022_cost', 'tianshan_2022_vol']},
]

# ------------------------------------------------------------------
# 展开成 datapoint 行（build_db.py 4k 段直接消费）
# ------------------------------------------------------------------
UNV = ('二手来源：雪球个人笔记转引含 JM1184632 水印的疑似券商研报截图，原帖未注明出处、未定位原始研报，'
       '且模型时点未标注；按本库来源纪律 usable=0，不进图表、结论与估算输入')

def build_datapoints():
    dps = []
    # 1) 雪球成本拆分逐项（usable=0）
    for t in TABLES:
        sid = 'xq_' + t['key']
        cal_head = '[xq:' + t['key'] + '] 二手留痕｜' + t['imageTitle'] + '｜原帖 2023-01-06 未标注参数时点｜'
        if 'sides' in t:
            for si, sname in enumerate(t['sides']):
                for r in t['rows']:
                    sub = r['sub'][si]
                    p = r['price'][si] if isinstance(r['price'], list) else r['price']
                    c = r['cons'][si] if isinstance(r['cons'], list) else r['cons']
                    dps.append({
                        'metric_id': 'cn.supply.cost.companyBreakdown', 'source_key': sid,
                        'value': sub, 'unit': '元/吨', 'period': '2023-01-06', 'period_type': '转载时点(模型年份未注明)',
                        'caliber': cal_head + sname + '｜' + r['item'] + '｜不含税价 ' + str(p) +
                                   '｜吨铝消耗 ' + str(c) + '｜小计 ' + str(sub),
                        'origin': 'report', 'usable': 0, 'unverified': UNV,
                    })
                for field, label in [('fullCost', '完全生产成本'), ('avgFreight', '吨铝平均运输成本'),
                                     ('totalCost', '总成本')]:
                    dps.append({
                        'metric_id': 'cn.supply.cost.companyTotal', 'source_key': sid,
                        'value': t[field][si], 'unit': '元/吨', 'period': '2023-01-06',
                        'period_type': '转载时点(模型年份未注明)',
                        'caliber': cal_head + sname + '｜' + label + ' ' + str(t[field][si]) + ' 元/吨',
                        'origin': 'report', 'usable': 0, 'unverified': UNV,
                    })
            dps.append({
                'metric_id': 'cn.supply.cost.companyTotal', 'source_key': sid,
                'value': t['compositeCost'], 'unit': '元/吨', 'period': '2023-01-06',
                'period_type': '转载时点(模型年份未注明)',
                'caliber': cal_head + '神火综合成本 14126 元/吨｜原文未给云南/新疆权重，按 90/80 万吨产能加权不可复现',
                'origin': 'report', 'usable': 0,
                'unverified': UNV + '；且综合成本权重不可复现（算术核对发现）',
            })
        else:
            for r in t['rows']:
                dps.append({
                    'metric_id': 'cn.supply.cost.companyBreakdown', 'source_key': sid,
                    'value': r['sub'], 'unit': '元/吨', 'period': '2023-01-06', 'period_type': '转载时点(模型年份未注明)',
                    'caliber': cal_head + r['item'] + '｜不含税价 ' + str(r['price']) +
                               '｜吨铝消耗 ' + str(r['cons']) + '｜小计 ' + str(r['sub']),
                    'origin': 'report', 'usable': 0, 'unverified': UNV,
                })
            for field, label in [('fullCost', '完全生产成本'), ('avgFreight', '吨铝平均运输成本'),
                                 ('totalCost', '总成本')]:
                if t[field] is None:
                    continue
                dps.append({
                    'metric_id': 'cn.supply.cost.companyTotal', 'source_key': sid,
                    'value': t[field], 'unit': '元/吨', 'period': '2023-01-06',
                    'period_type': '转载时点(模型年份未注明)',
                    'caliber': cal_head + label + ' ' + str(t[field]) + ' 元/吨',
                    'origin': 'report', 'usable': 0, 'unverified': UNV,
                })

    # 2) 一手技术系数（usable=1）
    for c in COEFS:
        dps.append({
            'metric_id': 'cn.supply.cost.unitCoef', 'source_key': c['sourceKey'],
            'value': c['value'], 'unit': c['unit'], 'period': c['period'], 'period_type': '官方实测/标准',
            'caliber': '[coef] ' + c['company'] + '｜' + c['name'] + '｜' + c['caliber'],
            'origin': 'official', 'usable': 1,
        })

    # 3) 一手公司年报锚点（usable=1）
    for o in OFFICIAL:
        dps.append({
            'key': o['key'],
            'metric_id': 'cn.supply.cost.companyOfficial', 'source_key': o['sourceKey'],
            'value': o['value'], 'unit': o['unit'], 'period': o['period'], 'period_type': '年度法定披露',
            'caliber': '[ar22:' + o['company'] + '] ' + o['item'] + '｜' + o['caliber'],
            'origin': 'official', 'usable': 1,
        })
    return dps

AUDIT = {
    'post': {'url': POST_URL, 'author': '雪球用户 modest_', 'pub_date': '2023-01-06',
             'title': '铝产业链笔记---电解铝企业成本对比',
             'watermark': 'JM1184632（5 张图同一水印）',
             'conclusion': '原帖与 5 张配图均未标注数据来源、参数时点或计算公式；公开检索未能定位水印 JM1184632 对应的原始研报，'
                           '也未在其他公开页面检索到相同的分项数值组合。判定为「未追溯的疑似券商测算模型」，全部 usable=0 留痕。'},
    'sources': {'secondary': SECONDARY_SOURCES, 'primary': PRIMARY_SOURCES},
    'tables': TABLES,
    'coefs': COEFS,
    'official': OFFICIAL,
    'estimates': ESTIMATES,
    'datapoints': build_datapoints(),
}

if __name__ == '__main__':
    os.makedirs(os.path.dirname(OUT_JSON), exist_ok=True)
    with open(OUT_JSON, 'w', encoding='utf-8') as f:
        json.dump(AUDIT, f, ensure_ascii=False, indent=2)
    with open(OUT_JS, 'w', encoding='utf-8') as f:
        f.write('// 由 scripts/build_xueqiu_cost_audit.py 生成，勿手改；与 data/raw/xueqiuCost/audit_data.json 同源\n')
        f.write('window.COST_AUDIT = ' + json.dumps(AUDIT, ensure_ascii=False, indent=2) + ';\n')
    print('written:', OUT_JSON)
    print('written:', OUT_JS)
    print('datapoints:', len(AUDIT['datapoints']), 'estimates:', len(ESTIMATES))
    for t in TABLES:
        print('AUDIT', t['company'], t['audit'])
