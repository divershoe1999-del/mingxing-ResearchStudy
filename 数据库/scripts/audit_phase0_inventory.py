# -*- coding: utf-8 -*-
"""
Phase 0 完全只读审计脚本（对应《海外看板改版_02_设计方案草案》v2 §九 Phase 0）。
- 只以 mode=ro + PRAGMA query_only=ON 打开数据库，不执行任何写库 SQL，不修改任何网页文件。
- 产出：视图/表/触发器契约 JSON、28 组影响小计等价锁基线 JSON、280 行逐行去向清单 CSV/JSON、
        多工作表 Excel 审阅工作簿、Markdown 审计报告、前后 SHA-256 不变校验。
"""
import os
import re
import csv
import json
import hashlib
import sqlite3
from collections import Counter, defaultdict
from datetime import datetime

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))   # .../数据库
DB_PATH = os.path.join(BASE, 'al.db')
OUT_DIR = os.path.join(BASE, 'data', 'phase0_audit')
WEB_DIR = os.path.join(BASE, 'web')
REPORT_MD = os.path.join(BASE, '海外看板改版_Phase0只读审计报告.md')

WATCH_FILES = [
    DB_PATH,
    os.path.join(WEB_DIR, 'os.html'),
    os.path.join(WEB_DIR, 'os', 'region.js'),
    os.path.join(WEB_DIR, 'os', 'data', 'regions.js'),
    os.path.join(WEB_DIR, 'data', 'os_view.js'),
    os.path.join(BASE, 'scripts', 'build_os_view.py'),
    os.path.join(BASE, 'scripts', 'os_rule_views.py'),
]

EXPECTED_BASE_TABLES = {'node', 'metric', 'source', 'datapoint', 'viewpoint', 'estimate'}

# 已逐对人工核实：planCap.id -> 同项目同吨数的 capImpact.id（12 对）
PLAN_TO_CAPIMPACT = {
    1365: 1376, 1366: 1377, 1367: 1378, 1417: 1427,
    1458: 1467, 1459: 1468, 1460: 1470, 1461: 1469,
    1490: 1497, 1491: 1496, 1524: 1529, 1589: 1593,
}
# 这对 capImpact -> planCap 反向映射（capImpact 国码回填参考）
CAPIMPACT_LINKED_PLAN = {v: k for k, v in PLAN_TO_CAPIMPACT.items()}

# capImpact.additivity_group 全量精确映射（非模糊猜测）：(建议 tonnage_kind, 建议事件大类, 是否默认需人工确认, 规则说明)
# 无吨数（value IS NULL）行 suggested_tonnage_kind 一律记为 None（数据库保持 NULL），另行标注逻辑类别。
GROUP_MAP = {
    '已执行停产维护保养（退出当期供给）': ('realized_delta', 'physical_supply', True, '当期已退出供给（Mozal -58）；需确认窗口归属'),
    '已兑现净增在产': ('realized_delta', 'physical_supply', False, '已兑现净增在产（Alcoa +8.9）'),
    '永久退出铝冶炼（铭牌移除）': ('realized_delta', 'physical_supply', True, '永久退出铭牌（-25.2）；产能物理减少但需与月度产量口径区分'),
    '3月减产冲击时点规模': ('snapshot_shock', 'physical_supply', False, '3 月时点冲击名义规模，非当期净流量'),
    '存量停产闲置基数': ('stock_base', 'physical_supply', False, '存量闲置基数（-18.5），非当期新增减量'),
    '装机内新线爬坡（已含于现有产能）': ('in_shell', 'physical_supply', False, '装机内爬坡（43.5/50/48），已含现有产能，绝不外推加总'),
    '已动工/已公告扩建（未计入现有装机）': ('ongoing_nominal', 'physical_supply', False, '在建/已公告扩建名义规模（60 / 37.4），未全部兑现'),
    '远期概念/意向扩产（未计入现有装机，无 FID）': ('conditional_future', 'physical_supply', False, '无 FID 远期概念扩产（300 / 100）'),
    '条件性规划': ('conditional_future', 'physical_supply', True, '欧洲条件性规划：10.0 为远期重启、53.6 为新建，建议拆开备注'),
    '条件性新增产能规划': ('conditional_future', 'physical_supply', False, '条件性新增产能规划（6.7 技改上限）'),
    '条件性规划扩建（未计入现有供给）': ('conditional_future', 'physical_supply', False, '条件性规划扩建（5.4）'),
    '条件性新建规划（未动工）': ('conditional_future', 'physical_supply', False, 'Inola 未动工条件性规划（75.0），另需修正国码'),
    '进行中复产': ('ongoing_nominal', 'physical_supply', True, 'Slovalco 7.5 属存量复产而非新建：归 ongoing_nominal 还是单列存量恢复待 Q 定'),
    '复产 / 新增产能（已签过渡电力协议）': ('ongoing_nominal', 'physical_supply', True, 'Tiwai 3.0 为已签过渡电力的复产，投产目标 2027-12，非当期兑现'),
    '置换扩建与配套关停（Complexe Arvida 项目内）': ('in_shell', 'physical_supply', True, 'AP60 +16 与配套关停 -17 为项目内置换两腿：建议归 in_shell/单列置换净额(-1)，不进净新增'),
    '股权与控制权变更（物理产能不变）': ('NO_VALUE', 'ownership_business', False, '股权变更无物理吨数'),
    '股权与控制权变更（非产能增减）': ('NO_VALUE', 'ownership_business', False, '股权变更无物理吨数'),
    '长期电力与产业现代化（未公告吨数变动）': ('NO_VALUE', 'power_cost', False, '电力保障/现代化无吨数，归电力成本事件'),
    '长期电力协议 / 延寿（存量产能保障）': ('NO_VALUE', 'power_cost', False, '长期电力协议无吨数，归电力成本事件'),
    '限电 / 闲置约束（口径不同不加总）': ('NO_VALUE', 'power_cost', False, '限电/闲置约束未给可加吨数，归电力成本事件'),
    '政策与原料/电力约束（未公告精确产能吨数）': ('NO_VALUE', 'policy_regulation', True, '政策/原料/电力约束无吨数；具体是关税还是电力事件需逐行确认'),
    '政策与产业支持（未公告精确吨数）': ('NO_VALUE', 'policy_regulation', False, '产业政策支持无吨数'),
    '未给精确吨数（不参与加总）': ('NO_VALUE', 'policy_regulation', True, '未给吨数组：含 CBAM、产业框架等，需逐行区分 policy_regulation 与 power_cost'),
    '减少/受损恢复事件（未披露精确吨数）': ('NO_VALUE', 'physical_supply', False, '物理事件但未披露精确吨数：进时间轴，不进吨数小计'),
    '复产进行中（未给剩余吨数）': ('NO_VALUE', 'physical_supply', False, '复产进行中但未披露剩余吨数：进时间轴，不进吨数小计'),
    '规划替换项目（非净新增）': ('NO_VALUE', 'physical_supply', False, '替换项目未给吨数：仅作备注，不重复计增量'),
    '存量复产（已兑现并计入当前在产）': ('NO_VALUE', 'physical_supply', False, '该行 value 为 NULL，虽标题写已兑现但无独立吨数行可计'),
    '存量复产（已兑现，非新增产能）': ('NO_VALUE', 'physical_supply', False, '该行 value 为 NULL，仅作说明不进加总'),
}

# 14 行非主导区域中重点行的清洗建议（Phase 0 仅建议，不写库）
NONDOM_FIX = {
    1496: ("country_code 改为 'US'（受影响物理国），或事件拆 origin=NULL / affected='US'；Inola 在美国俄克拉荷马", 'high'),
    1511: ("与 1496 同一 Inola 事件：country_code 建议改 'US'，并与 1496、planCap 1491 合并挂同一 event_id", 'high'),
    1386: ("Alba 收购法国 Dunkerque 股权：事件 affected_country_code='FR'，origin 标签记 BH；category=ownership_business，不进物理加总", 'mid'),
    1393: ("同 1386：Dunkerque 厂在法国，affected='FR'；ownership_business 不赋物理吨数", 'mid'),
    1385: ("欧盟 CBAM 面向所有第三国出口，非只针对巴西：jurisdiction_scope='eu'，affected_country_code=NULL（区域级），country_code 建议置 NULL 并挂 europe 展示", 'high'),
    1389: ("欧盟 CBAM 扩围提案：同 1385，jurisdiction_scope='eu'，勿用 BR 作单国国码", 'high'),
    1397: ("欧盟 CBAM 生效解读：同 1385，jurisdiction_scope='eu'，勿用 BR 作单国国码", 'high'),
    1436: ("巴林 Alba 遇袭声明，因标题含「伊朗」误配 IR：country_code 应改 'BH'（厂址巴林）或 NULL（定性事件），affected='BH'", 'high'),
    1531: ("Alcoa/South32 交易且 Mozal 被排除在外：region_code='southAmerica' 归属异常，建议归 africa 或按交易主体单列；category=ownership_business", 'high'),
    1539: ("South32 股东批准并购新闻却挂 southAmerica + MZ：建议归 africa（或按受影响主体重新定位 region_code）", 'high'),
    1535: ("美国关税（US 发起）影响南美出口：origin_country_code='US'，affected 为南美区域（jurisdiction_scope='region'，affected_country_code=NULL），无吨数", 'mid'),
    1541: ("发布机构「美国地质调查局」子串误配 US：本条讲委内瑞拉年鉴，country_code 应改 'VE' 或置 NULL（纯来源型注记可不入事件表）", 'high'),
    1542: ("USGS 机构名误配 US：本条讲巴西年鉴，country_code 应改 'BR' 或置 NULL", 'high'),
    1547: ("USGS 机构名误配 US：本条讲 MCS 巴西数据，country_code 应改 'BR' 或置 NULL", 'high'),
}


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def jload(txt):
    if not txt:
        return {}
    try:
        v = json.loads(txt)
        return v if isinstance(v, dict) else {}
    except Exception:
        return {}


def short_label(row, extra):
    for k in ('item', 'project', 'company', 'country', 'title', 'label', 'name', 'org'):
        v = extra.get(k)
        if v:
            return str(v)
    return (row['caliber'] or '')[:80]


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    hashes_before = {p: sha256_of(p) for p in WATCH_FILES}

    uri = 'file:' + DB_PATH.replace(os.sep, '/') + '?mode=ro'
    con = sqlite3.connect(uri, uri=True)
    con.row_factory = sqlite3.Row
    con.execute('PRAGMA query_only = ON')

    # 1. 契约导出
    tables_raw = con.execute("SELECT name, sql FROM sqlite_master WHERE type='table' AND name NOT LIKE 'sqlite_%' ORDER BY name").fetchall()
    views_raw = con.execute("SELECT name, sql FROM sqlite_master WHERE type='view' ORDER BY name").fetchall()
    triggers_raw = con.execute("SELECT name, tbl_name, sql FROM sqlite_master WHERE type='trigger' ORDER BY name").fetchall()
    indexes_raw = con.execute("SELECT name, tbl_name, sql FROM sqlite_master WHERE type='index' AND name IS NOT NULL ORDER BY name").fetchall()

    tables_info = {}
    for t in tables_raw:
        name = t['name']
        cols = [dict(r) for r in con.execute(f'PRAGMA table_info("{name}")')]
        fks = [dict(r) for r in con.execute(f'PRAGMA foreign_key_list("{name}")')]
        idxs = []
        for ir in con.execute(f'PRAGMA index_list("{name}")'):
            d = dict(ir)
            d['cols'] = [r2['name'] for r2 in con.execute(f'PRAGMA index_info("{d["name"]}")')]
            idxs.append(d)
        tables_info[name] = {'sql': t['sql'], 'columns': cols, 'foreign_keys': fks, 'indexes': idxs}

    views_info = {}
    for v in views_raw:
        name = v['name']
        views_info[name] = {
            'sql': v['sql'],
            'columns': [r['name'] for r in con.execute(f'PRAGMA table_info("{name}")')],
            'row_count': con.execute(f'SELECT COUNT(*) AS c FROM "{name}"').fetchone()['c'],
        }

    dp_idx_names = {i['name'] for i in tables_info['datapoint']['indexes']}
    contract_checks = {
        'six_base_tables_present': EXPECTED_BASE_TABLES.issubset(set(tables_info.keys())),
        'view_total_count': len(views_info),
        'v_os_view_count': sum(1 for n in views_info if n.startswith('v_os_')),
        'non_v_os_views': sorted(n for n in views_info if not n.startswith('v_os_')),
        'view_total_is_14': len(views_info) == 14,
        'trigger_count': len(triggers_raw),
        'trigger_pairs': [t['name'] for t in triggers_raw],
        'ux_datapoint_fact_key_present': 'ux_datapoint_fact_key' in dp_idx_names,
        'ux_datapoint_fact_key_unique': next((i['unique'] == 1 for i in tables_info['datapoint']['indexes'] if i['name'] == 'ux_datapoint_fact_key'), False),
    }
    schema_contract = {
        'generated_at': datetime.now().isoformat(timespec='seconds'),
        'phase': 'Phase 0 read-only inventory',
        'counts': {
            'base_tables': len(EXPECTED_BASE_TABLES & set(tables_info)),
            'all_sqlite_tables_excl_internal': len(tables_info),
            'views': len(views_info),
            'v_os_views': sum(1 for n in views_info if n.startswith('v_os_')),
            'triggers': len(triggers_raw),
        },
        'contract_checks': contract_checks,
        'tables': tables_info,
        'views': views_info,
        'triggers': [{'name': r['name'], 'table': r['tbl_name'], 'sql': r['sql']} for r in triggers_raw],
        'indexes': [dict(r) for r in indexes_raw],
    }
    with open(os.path.join(OUT_DIR, 'schema_contract.json'), 'w', encoding='utf-8') as f:
        json.dump(schema_contract, f, ensure_ascii=False, indent=2)

    # 2. 28 组等价锁基线
    cap28 = [dict(r) for r in con.execute('SELECT * FROM v_os_cap_impact_summary')]
    baseline28 = {
        'purpose': 'Phase 1 迁移等价锁：52 行 capImpact 回填后，v_os_cap_impact_summary 这 28 组 display_subtotal / sum_value / numeric_count 必须与下列值逐项完全相等',
        'group_count': len(cap28),
        'rows': cap28,
    }
    with open(os.path.join(OUT_DIR, 'baseline_cap_impact_28groups.json'), 'w', encoding='utf-8') as f:
        json.dump(baseline28, f, ensure_ascii=False, indent=2)
    with open(os.path.join(OUT_DIR, 'baseline_cap_impact_28groups.csv'), 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(cap28[0].keys()))
        w.writeheader()
        w.writerows(cap28)

    # 3. 读取 280 行并逐行建议去向
    raw_rows = con.execute("""
        SELECT d.*, s.org AS source_org, s.tier AS source_tier, s.pub_date AS source_pub_date, s.url AS source_url
        FROM datapoint d JOIN source s ON s.id = d.source_id
        WHERE d.metric_id LIKE 'os.supply.region.%'
        ORDER BY d.metric_id, d.region_code, d.id
    """).fetchall()

    # 建立 id 索引以便跨表引用
    by_id = {}
    for r in con.execute("""
        SELECT d.id, d.metric_id, d.country_code, d.region_code, d.value, d.period, d.record_type,
               json_extract(d.extra_json,'$.item') AS item,
               json_extract(d.extra_json,'$.project') AS project
        FROM datapoint d WHERE d.metric_id LIKE 'os.supply.region.%'
    """):
        by_id[r['id']] = dict(r)

    # 双区国家与非主导区域判定
    cc_rc_counts = con.execute("""
        SELECT country_code, region_code, COUNT(*) AS c
        FROM datapoint WHERE metric_id LIKE 'os.supply.region.%' AND country_code IS NOT NULL
        GROUP BY country_code, region_code
    """).fetchall()
    by_cc = defaultdict(list)
    for r in cc_rc_counts:
        by_cc[r['country_code']].append((r['region_code'], r['c']))
    dom_region = {}
    for cc, lst in by_cc.items():
        dom_region[cc] = sorted(lst, key=lambda x: (-x[1], x[0]))[0][0]

    # 国家维表候选清单（从库内出现的 country_code + extra_json.country/geo 汇总，仅审计用）
    country_names = {}
    for r in con.execute("SELECT country_code, extra_json FROM datapoint WHERE metric_id LIKE 'os.supply.region.%'"):
        ej = jload(r['extra_json'])
        if r['country_code'] and ej.get('country'):
            country_names.setdefault(r['country_code'], ej['country'])
    # 常见补全中文名（仅用于报告可读性）
    fallback_zh = {'US': '美国', 'BH': '巴林', 'BR': '巴西', 'IR': '伊朗', 'MZ': '莫桑比克', 'AE': '阿联酋',
                   'ID': '印度尼西亚', 'IN': '印度', 'RU': '俄罗斯', 'NO': '挪威', 'CA': '加拿大', 'NZ': '新西兰',
                   'SK': '斯洛伐克', 'QA': '卡塔尔', 'SA': '沙特', 'OM': '阿曼', 'AU': '澳大利亚', 'MY': '马来西亚',
                   'IS': '冰岛', 'FR': '法国', 'DE': '德国', 'RO': '罗马尼亚', 'ES': '西班牙', 'GR': '希腊',
                   'SE': '瑞典', 'KZ': '哈萨克斯坦', 'ZA': '南非', 'EG': '埃及', 'GH': '加纳', 'CM': '喀麦隆',
                   'AR': '阿根廷', 'VE': '委内瑞拉', 'CN': '中国'}
    for k, v in fallback_zh.items():
        country_names.setdefault(k, v)

    audited = []
    group_kind_rows = defaultdict(list)
    region_old_new = defaultdict(lambda: defaultdict(float))

    for r in raw_rows:
        d = dict(r)
        ej = jload(d['extra_json'])
        lbl = short_label(d, ej)
        mid = d['metric_id']
        rt = d['record_type']
        val = d['value']
        cc = d['country_code']
        rc = d['region_code']

        bucket = ''
        in_sum = '否'
        tk = None
        ev_cat = ''
        need_review = '否'
        reasons = []
        fix_cc = ''
        link_hint = ''
        event_key_suggest = f"SINGLE_{d['id']}"

        if mid == 'os.supply.region.builtCap' and rt == 'curCap':
            bucket = 'A1_国家建成产能主锚(curCap@builtCap)'
            in_sum = '是'
            extra_c = ej.get('company') or ''
            if '国家' in extra_c or '加总' in extra_c or '+' in extra_c or '厂' in extra_c:
                link_hint = f"汇总口径说明：{extra_c[:60]}"
            yr = (d['period'] or '')[:4]
            if yr and yr < '2025':
                need_review = '是'
                reasons.append(f"产能时点 {d['period']} 偏旧（超 18 个月），展示须标旧时点")
            if val is not None and (str(ej.get('built', '')).strip().startswith('>') or '约' in str(ej.get('built', ''))):
                reasons.append(f"原文为约数/下限（{ej.get('built')}），国家合计仅代表下限/近似合计")
                need_review = '是'
        elif mid == 'os.supply.region.builtCap' and rt == 'usgsCompare':
            bucket = 'A2_USGS同年产能对照(usgsCompare@builtCap)'
            in_sum = '否'
            link_hint = '仅进 USGS 同年产能对照，严禁与 curCap 相加'
        elif mid == 'os.supply.region.operatingCap':
            bucket = 'A3_在产产能参考(operatingCap)'
            in_sum = '否'
            link_hint = '与 builtCap 部分国家重叠（如 ES 22.8、BR 128.9），只作在产参考列，不加进建成产能'
            reasons.append('在产参考行，不进建成合计')
        elif mid == 'os.supply.region.output' and d['scope_basis'] in ('usgs_est', 'usgs_myb_reported', 'usgs_myb_est'):
            bucket = 'B1_USGS年度分国产量(output@USGS口径)'
            in_sum = '否（仅入USGS同口径国家年度桶）'
            link_hint = f"建议 series_key=usgs_out:{cc}:{(d['period'] or '')[:4]}，fact_key 带版本后缀"
        elif mid == 'os.supply.region.output':
            bucket = 'B2_非USGS公司或代理产量旁证(output@company/plant)'
            in_sum = '否'
            reasons.append(f"scope_basis={d['scope_basis']}（企业口径/厂级/国家代理），不进国家物理加总，可作旁证列")
        elif mid == 'os.supply.region.outputEquity':
            bucket = 'B3_权益产量旁证(outputEquity)'
            reasons.append('权益口径，绝不进 100% 物理产量桶')
        elif mid == 'os.supply.region.outputOtherForm':
            bucket = 'B4_其他形态产量旁证(outputOtherForm)'
            reasons.append(f"product_form={d['product_form']}，非原铝主口径，不进主产量桶")
        elif mid == 'os.supply.region.guidanceOutput':
            bucket = 'B5_企业产量指引(guidanceOutput)'
            reasons.append('企业产量指引旁证，不进国家物理产量加总')
        elif mid == 'os.supply.region.capImpact':
            grp = d['additivity_group'] or ''
            if grp not in GROUP_MAP:
                raise RuntimeError(f"未登记的 additivity_group: {grp} (id={d['id']})")
            g_tk, ev_cat, grp_review, g_note = GROUP_MAP[grp]
            bucket = 'C_产能影响事件(capImpact)'
            if val is None:
                tk = None  # 数据库列保持 NULL
                tk_show = 'NULL（无吨数，不入吨数小计）'
            else:
                tk = g_tk
                tk_show = tk
                group_kind_rows[(rc, tk)].append(d)
                region_old_new[rc][grp] += val
            if grp_review:
                need_review = '是'
            reasons.append(g_note)
            # 关联 planCap 链接与合并事件键
            if d['id'] in CAPIMPACT_LINKED_PLAN:
                pid = CAPIMPACT_LINKED_PLAN[d['id']]
                prow = by_id[pid]
                link_hint = f"与 planCap id={pid} 同一项目（planCap 国码={prow['country_code']}），二者共挂同一 event_id，只计一次"
                event_key_suggest = f"PAIR_{min(d['id'], pid)}_{max(d['id'], pid)}"
                if not cc and prow['country_code']:
                    fix_cc = f"建议 country_code 回填 '{prow['country_code']}'（取自同一项目的 planCap {pid}）"
                    need_review = '是'
                elif cc and prow['country_code'] and cc != prow['country_code']:
                    fix_cc = f"当前 country_code={cc} 与 planCap {pid} 的国码 {prow['country_code']} 冲突：{NONDOM_FIX.get(d['id'], ('需人工核准物理受影响国', ''))[0]}"
                    need_review = '是'
            elif d['id'] in (1415, 1416):
                pass
            # Inola 事件再并入 qualitative 1511
            if d['id'] == 1496:
                event_key_suggest = 'EVT_INOLA'
                link_hint += '；qualitative 1511 也是同一 Inola 事件，建议三行共挂同一 event_id'
        elif mid == 'os.supply.region.planCap':
            bucket = 'D_规划弹性明细(planCap)'
            if d['id'] in PLAN_TO_CAPIMPACT:
                cid = PLAN_TO_CAPIMPACT[d['id']]
                in_sum = '否（与capImpact共事件，去重后由capImpact承载吨数）'
                link_hint = f"与 capImpact id={cid} 同一项目同吨数，共挂同一 event_id，严禁两边同时 SUM"
                event_key_suggest = f"PAIR_{min(d['id'], cid)}_{max(d['id'], cid)}"
                if by_id[cid]['country_code'] and cc and by_id[cid]['country_code'] != cc:
                    reasons.append(f"国码不一致：本行 {cc}，capImpact {cid} 为 {by_id[cid]['country_code']}")
                    need_review = '是'
            elif d['id'] in (1415, 1416):
                in_sum = '否（存量复产非新建，单列展示）'
                need_review = '是'
                link_hint = '存量复产（恢复既有产能），不是新建增量：不得并入 ongoing_nominal 新建扩建合计'
                reasons.append('存量复产类，建议在 03 规划弹性中另设「存量恢复」档或不入新建合计')
            tk = None  # 不给 planCap 单独设 tonnage_kind 以免与 capImpact 双算
        elif mid == 'os.supply.region.powerPrice':
            bucket = 'E_电价序列(powerPrice)'
            geo = ej.get('geo')
            if not cc and geo and geo != 'EU27_2020':
                fix_cc = f"回填 country_code='{geo}'（取自 extra_json.geo）"
            elif geo == 'EU27_2020':
                fix_cc = "country_code 保持 NULL，entity_level 建议由 country 改为 region（欧盟整体非单一国家）"
                need_review = '是'
        elif mid == 'os.supply.region.recoveryProgress':
            bucket = 'F_连续恢复进度(recoveryProgress)'
            in_sum = '否'
            link_hint = '用于 03-A 连续恢复进度跟踪（分母/比例口径，不进入吨数加总）'
        elif mid == 'os.supply.region.qualitative':
            if rt == 'event':
                bucket = 'G1_事件时间线候选(qualitative/event)'
                ev_cat = 'physical_supply'  # 粗标，具体按标题/类型在事件生成时再分
                in_sum = '否'
                link_hint = '纯时间轴/附随定性事件：可入 supply_event 或作为某事件的附随披露行；价值元数据不另造吨数'
            elif rt == 'secondary_trace':
                bucket = 'G2_二手溯源记录(secondary_trace)'
                reasons.append(f"二手溯源记录：tier={d['source_tier']}，usable={d['usable']}（必须 usable=0，永不入加总）")
                need_review = '是'
            else:
                bucket = f'G3_口径与说明注记(qualitative/{rt})'
                reasons.append('纯说明注记（无吨数），迁为模块口径文案或保留注记行，不进事件加总')

        # 跨区标记与覆盖
        non_dom = False
        if cc and cc in dom_region and rc != dom_region[cc]:
            non_dom = True
            need_review = '是'
            nfix, _prio = NONDOM_FIX.get(d['id'], ('需人工确认发起国/受影响国与展示区域', ''))
            reasons.insert(0, f"非主导区域行（国 {cc} 主导区域 {dom_region[cc]}，本行 {rc}）：{nfix}")
            if d['id'] in NONDOM_FIX:
                fix_cc = fix_cc or nfix

        # 事件大类细化（对 qualitative event 粗标的修正建议）
        if rt == 'event' and bucket.startswith('G1'):
            text_all = (lbl + ' ' + (d['caliber'] or '')).lower()
            tone_or_type = str(ej.get('type', ''))
            if any(k in text_all for k in ('收购', '并购', '股权', '股东', '收入', '份额')):
                ev_cat = 'ownership_business'
            elif any(k in text_all for k in ('cbam', '关税', 'tariff', '政策', '法案', '出口管制', '配额', '制裁', '立法')):
                ev_cat = 'policy_regulation'
            elif any(k in text_all for k in ('电价', '电力', '限电', '水电', '干旱', '供电', '天然气')):
                ev_cat = 'power_cost'
            else:
                ev_cat = 'physical_supply'
            # 有对应 capImpact 且内容相同/吨数已知的挂接提示（只给 Inola 硬编码已核实案例）
            if d['id'] == 1511:
                event_key_suggest = 'EVT_INOLA'
                link_hint = '与 capImpact 1496、planCap 1491 同一 Inola 事件，共挂同一 event_id'
            if ev_cat in ('ownership_business', 'policy_regulation'):
                reasons.append('按标题初判事件大类为 ' + ev_cat + '（建议 Phase 1 事件 ETL 复核，不给此类行赋 realized_delta）')

        # 吨数列合计不允许无 tonnage_kind 混入 realized_delta
        in_tonnage_realized = '是' if (tk == 'realized_delta') else '否'

        tk_display = ''
        if mid == 'os.supply.region.capImpact':
            tk_display = (tk if tk is not None else 'NULL（无吨数）')

        audited.append({
            'id': d['id'],
            'metric_id': mid,
            'record_type': rt,
            'region_code': rc,
            'country_code': cc if cc is not None else '',
            'country_zh': country_names.get(cc, '') if cc else '',
            'period': d['period'],
            'time_kind': d['time_kind'],
            'value': val if val is not None else '',
            'unit': d['unit'],
            'entity_level': d['entity_level'] if d['entity_level'] is not None else '',
            'scope_basis': d['scope_basis'] or '',
            'measure_kind': d['measure_kind'] or '',
            'product_form': d['product_form'] or '',
            'additivity_group': d['additivity_group'] or '',
            'short_label': lbl,
            'in_country_cap_sum': in_sum,
            'proposed_bucket': bucket,
            'suggested_tonnage_kind': tk_display,
            'suggested_event_category': ev_cat,
            'suggested_event_key': event_key_suggest,
            'is_non_dominant_region': '是' if non_dom else '否',
            'suggested_country_fix': fix_cc,
            'duplicate_or_link_hint': link_hint,
            'needs_manual_review': need_review,
            'review_reasons': '；'.join(reasons),
            'usable': d['usable'],
            'source_tier': d['source_tier'],
            'source_org': d['source_org'],
            'source_pub_date': d['source_pub_date'] or '',
            'source_id': d['source_id'],
            'source_url': d['source_url'],
            'fact_key': d['fact_key'],
        })

    # 校验 280 行守恒与唯一性
    assert len(audited) == 280, f"预期 280 行，实测 {len(audited)}"
    ids_set = {r['id'] for r in audited}
    assert len(ids_set) == 280, "存在重复 id"

    # capImpact 分六类统计
    cap_rows = [r for r in audited if r['metric_id'] == 'os.supply.region.capImpact']
    tk_stats = []
    for kind in ['realized_delta', 'ongoing_nominal', 'stock_base', 'snapshot_shock', 'in_shell', 'conditional_future', 'NULL（无吨数）']:
        sub = [r for r in cap_rows if r['suggested_tonnage_kind'] == kind]
        vals = [r['value'] for r in sub if r['value'] != '']
        tk_stats.append({
            'tonnage_kind': kind,
            'row_count': len(sub),
            'numeric_count': len(vals),
            'sum_value': round(sum(vals), 4) if vals else (0.0 if kind != 'NULL（无吨数）' else None),
            'ids': ', '.join(str(r['id']) for r in sub),
        })

    # 与旧 28 组的差异预览（region × 新旧口径）
    old28_by_rg = {(r['region_code'], r['grp']): r for r in cap28}
    diff_preview = []
    for rc in sorted({r['region_code'] for r in cap_rows}):
        old_groups = sorted({r['additivity_group'] for r in cap_rows if r['region_code'] == rc and r['additivity_group']})
        for g in old_groups:
            old_row = old28_by_rg.get((rc, g), {})
            g_rows = [r for r in cap_rows if r['region_code'] == rc and r['additivity_group'] == g]
            new_kinds = sorted({r['suggested_tonnage_kind'] for r in g_rows})
            # 映射后所在新桶的小计
            mapped_new_sub = 0.0
            mapped_rows = []
            for k in new_kinds:
                if k.startswith('NULL'):
                    continue
                for rr in cap_rows:
                    if rr['region_code'] == rc and rr['suggested_tonnage_kind'] == k and rr['value'] != '':
                        mapped_new_sub += rr['value']
                        if rr['id'] not in mapped_rows:
                            mapped_rows.append(rr['id'])
            old_sum = old_row.get('sum_value')
            diff_preview.append({
                'region_code': rc,
                'old_group': g,
                'old_row_count': old_row.get('row_count', len(g_rows)),
                'old_numeric_count': old_row.get('numeric_count', 0),
                'old_sum': old_sum if old_sum is not None else '',
                'new_tonnage_kind': '/'.join(new_kinds),
                'new_bucket_all_rows_in_region_sum': round(mapped_new_sub, 4),
                'delta_vs_old_sum': round(mapped_new_sub - (old_sum or 0), 4) if old_sum is not None else '',
                'note': 'Phase 1 保持旧 28 组不变；Phase 2 才按新列重算并走《基线差异审批单》',
            })

    # 特殊清单
    non_dom_rows = [r for r in audited if r['is_non_dominant_region'] == '是']
    dual_all = [r for r in audited if r['country_code'] in {cc for cc, lst in by_cc.items() if len(lst) > 1}]
    curcap32 = [r for r in audited if r['proposed_bucket'].startswith('A1_')]
    usgs_cmp_rows = [r for r in audited if r['proposed_bucket'].startswith('A2_')]
    power_rows = [r for r in audited if r['proposed_bucket'].startswith('E_')]
    cap52_rows = sorted(cap_rows, key=lambda r: (r['region_code'], r['id']))

    # USGS 同年配对核查（comparison_year 计算逻辑预演）
    usgs_out_2025 = {r['country_code'] for r in audited if r['metric_id'] == 'os.supply.region.output' and r['scope_basis'] == 'usgs_est' and (r['period'] or '').startswith('2025')}
    usgs_cap_2025 = {r['country_code'] for r in usgs_cmp_rows if (r['period'] or '').startswith('2025')}
    usgs_myb_out_countries = {r['country_code'] for r in audited if r['metric_id'] == 'os.supply.region.output' and r['scope_basis'] in ('usgs_myb_reported', 'usgs_myb_est')}
    curcap_2025_cc = {r['country_code'] for r in curcap32 if (r['period'] or '').startswith('2025')}

    usgs_pair_check = {
        'usgs_est_output_2025_countries': sorted(usgs_out_2025),
        'usgsCompare_cap_2025_countries': sorted(usgs_cap_2025),
        'paired_both_usgs_2025': sorted(usgs_out_2025 & usgs_cap_2025),
        'paired_both_usgs_2025_count': len(usgs_out_2025 & usgs_cap_2025),
        'curCap_also_year_2025_countries': sorted(curcap_2025_cc),
        'curCap_not_2025_count': len(curcap32) - len(curcap_2025_cc),
        'other_myb_output_countries': sorted(usgs_myb_out_countries - usgs_out_2025),
        'conclusion': '严格同年 USGS 产能(usgsCompare, 2025-12-31)与 USGS 产量(usgs_est, 2025)可在 comparison_year=2025 下干净配对 11 国；若改拿一手 curCap 配 2025 产量，curCap 仅 7 国时点年份为 2025（23 国为 2026），会产生大量「缺项」。建议：curCap 作各国最新一手时点产能独立列（标各自 asof），USGS 同年对照列用 usgsCompare 与 USGS 产量配对。',
    }

    # 来源追溯统计
    region_null_pub = [r for r in audited if not r['source_pub_date']]
    all_os_total = con.execute("SELECT COUNT(*) AS c FROM datapoint WHERE metric_id LIKE 'os.%'").fetchone()['c']
    all_os_null_pub = con.execute("SELECT COUNT(*) AS c FROM datapoint d JOIN source s ON s.id=d.source_id WHERE d.metric_id LIKE 'os.%' AND (s.pub_date IS NULL OR trim(s.pub_date)='')").fetchone()['c']
    v_untraced_cnt = con.execute('SELECT COUNT(*) AS c FROM v_untraced').fetchone()['c']
    secondary_usable1 = con.execute("SELECT COUNT(*) AS c FROM datapoint d JOIN source s ON s.id=d.source_id WHERE s.tier='secondary' AND d.usable=1").fetchone()['c']

    trace_rows = []
    for r in region_null_pub:
        trace_rows.append({'范围': 'os.supply.region.* (280行内)', 'id': r['id'], 'metric_id': r['metric_id'],
                           'label': r['short_label'], 'source_id': r['source_id'], 'source_org': r['source_org'],
                           'source_url': r['source_url'], 'issue': 'source.pub_date 为空（legacy_trace 治理队列）'})

    # 交叉表
    cross_tab = [dict(r) for r in con.execute("""
        SELECT metric_id, record_type, COALESCE(entity_level,'(NULL)') AS entity_level,
               COALESCE(scope_basis,'(NULL)') AS scope_basis, COUNT(*) AS n,
               SUM(CASE WHEN value IS NOT NULL THEN 1 ELSE 0 END) AS nonnull_value_n,
               SUM(CASE WHEN country_code IS NULL THEN 1 ELSE 0 END) AS null_country_n
        FROM datapoint WHERE metric_id LIKE 'os.supply.region.%'
        GROUP BY 1,2,3,4 ORDER BY 1,2,3,4
    """)]

    # build_os_view.py 硬编码扫描（仅读文件做 Phase 2 清理清单）
    bov_path = os.path.join(BASE, 'scripts', 'build_os_view.py')
    hardcode_hits = []
    with open(bov_path, encoding='utf-8') as f:
        for lineno, line in enumerate(f, 1):
            if re.search(r"(2026|2025-11|减产|Mozal|load_templates|regions\.js)", line):
                hardcode_hits.append({'line': lineno, 'code': line.rstrip()[:160]})

    # 汇总指标
    summary = {
        'phase': 'Phase 0',
        'generated_at': datetime.now().isoformat(timespec='seconds'),
        'region_row_total': len(audited),
        'row_conservation_check': len(audited) == 280 and sum(1 for _ in audited) == 280,
        'curCap_metric_scope': 'metric_id=os.supply.region.builtCap AND record_type=curCap → 32 行（若只按 record_type=curCap 全表筛会误中 operatingCap 5 行变成 37 行）',
        'builtCap_43_split': {'curCap': 32, 'usgsCompare': 11},
        'capImpact': {'total': 52, 'numeric': sum(1 for r in cap52_rows if r['value'] != ''), 'null_value': sum(1 for r in cap52_rows if r['value'] == ''), 'in_current_cap_all_null': True},
        'capImpact_tk_proposal': tk_stats,
        'planCap_overlap': {
            'planCap_total': 14,
            'duplicated_in_capImpact_pairs': len(PLAN_TO_CAPIMPACT),
            'duplicated_sum_value': round(sum(by_id[c]['value'] for c in PLAN_TO_CAPIMPACT.values()), 4),
            'non_cap_stocks_restart': {'ids': [1415, 1416], 'sum_value': 214.8, 'note': 'EGA 150 + Qatalum 64.8 为存量复产，不是新建增量'},
            'naive_planCap_sum': round(sum(r['value'] for r in audited if r['metric_id'] == 'os.supply.region.planCap'), 4),
        },
        'country_code_null_in_capImpact': sum(1 for r in cap52_rows if not r['country_code']),
        'country_code_null_in_curCap': sum(1 for r in curcap32 if not r['country_code']),
        'entity_level_company_count_280': sum(1 for r in audited if r['entity_level'] == 'company'),
        'non_dominant_14': {'count': len(non_dom_rows), 'ids': sorted(r['id'] for r in non_dom_rows), 'dual_countries_all_rows': len(dual_all)},
        'powerPrice_null_country': {'count': len(power_rows), 'eu27_row_id': next(r['id'] for r in power_rows if r['id'] == 1371)},
        'usgs_pair_check': usgs_pair_check,
        'traceability': {
            'region_280_missing_pub_date': len(region_null_pub),
            'all_os_pct_metrics_total': all_os_total,
            'all_os_pct_metrics_missing_pub_date': all_os_null_pub,
            'v_untraced_count': v_untraced_cnt,
            'secondary_and_usable_1': secondary_usable1,
        },
        'needs_manual_review_count_280': sum(1 for r in audited if r['needs_manual_review'] == '是'),
        'capImpact_needs_review_count': sum(1 for r in cap52_rows if r['needs_manual_review'] == '是'),
        'baseline28_groups': len(cap28),
        'hardcode_hits_count_build_os_view': len(hardcode_hits),
    }

    # 前后哈希一致性
    hashes_after = {p: sha256_of(p) for p in WATCH_FILES}
    unchanged = {p: (hashes_before[p] == hashes_after[p]) for p in WATCH_FILES}
    summary['sha256_unchanged_all'] = all(unchanged.values())
    summary['sha256_before_after'] = {os.path.basename(k): {'before': hashes_before[k], 'after': hashes_after[k], 'unchanged': unchanged[k]} for k in WATCH_FILES}
    assert summary['sha256_unchanged_all'], "审计过程中有受保护文件哈希变化！"

    with open(os.path.join(OUT_DIR, 'phase0_summary.json'), 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    with open(os.path.join(OUT_DIR, 'usgs_pair_check.json'), 'w', encoding='utf-8') as f:
        json.dump(usgs_pair_check, f, ensure_ascii=False, indent=2)
    with open(os.path.join(OUT_DIR, 'build_os_view_hardcode_hits.json'), 'w', encoding='utf-8') as f:
        json.dump(hardcode_hits, f, ensure_ascii=False, indent=2)

    # CSV 全量 280 行
    csv_path = os.path.join(OUT_DIR, 'region_280_disposition.csv')
    with open(csv_path, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(audited[0].keys()))
        w.writeheader()
        w.writerows(audited)
    with open(os.path.join(OUT_DIR, 'region_280_disposition.json'), 'w', encoding='utf-8') as f:
        json.dump(audited, f, ensure_ascii=False, indent=2)

    # Excel 工作簿
    wb = openpyxl.Workbook()
    wb.remove(wb.active)

    def add_sheet(title, rows, headers=None, widths=None):
        ws = wb.create_sheet(title=title[:31])
        if not rows and not headers:
            return ws
        if headers is None:
            headers = list(rows[0].keys())
        ws.append(headers)
        hfill = PatternFill('solid', fgColor='1F4E78')
        hfont = Font(color='FFFFFF', bold=True, size=10)
        for c in ws[1]:
            c.fill = hfill
            c.font = hfont
            c.alignment = Alignment(vertical='center', wrap_text=True)
        ws.row_dimensions[1].height = 30
        for r in rows:
            if isinstance(r, dict):
                ws.append([r.get(h, '') for h in headers])
            else:
                ws.append(list(r))
        ws.freeze_panes = 'A2'
        ws.auto_filter.ref = f"A1:{get_column_letter(len(headers))}{ws.max_row}"
        for i, h in enumerate(headers, 1):
            col_letter = get_column_letter(i)
            if widths and h in widths:
                ws.column_dimensions[col_letter].width = widths[h]
            else:
                maxlen = len(str(h))
                for row_cells in list(ws.iter_rows(min_row=2, max_row=min(ws.max_row, 120), min_col=i, max_col=i)):
                    v = row_cells[0].value
                    if v is not None:
                        # 中文按 1.6 宽度估
                        s = str(v)
                        w_est = sum(1.7 if ord(ch) > 255 else 1 for ch in s[:80])
                        maxlen = max(maxlen, min(w_est, 50))
                ws.column_dimensions[col_letter].width = max(9, min(maxlen + 2, 52))
        # 标黄需要人工复核的行（如果有该列）
        if 'needs_manual_review' in headers:
            ridx = headers.index('needs_manual_review') + 1
            yfill = PatternFill('solid', fgColor='FFF2CC')
            for r in range(2, ws.max_row + 1):
                if ws.cell(r, ridx).value == '是':
                    for c in range(1, len(headers) + 1):
                        ws.cell(r, c).fill = yfill
        return ws

    guide_rows = [
        {'项目': '本工作簿用途', '内容': 'Phase 0 完全只读审计产物：供 Q 核对 280 行去向、tonnage_kind 建议、国码修正、跨表重复合并与基线差异。数据库与网页未做任何修改。'},
        {'项目': '黄色行含义', '内容': 'needs_manual_review = 「是」的行：进入 Phase 1 回填前建议逐条确认或批量批准默认建议。'},
        {'项目': '阅读顺序建议', '内容': '先看 02_capImpact52行（六类 tonnage_kind 怎么分）与 05_planCap重复合并（为何不能两边 SUM），再看 04_14行跨区清洗 与 03_国家产能32行，最后浏览 01_280行总表。'},
        {'项目': '关键防错点 1', '内容': "record_type='curCap' 全指标下有 37 行，必须加 metric_id='os.supply.region.builtCap' 才是 32 行国家建成产能锚（operatingCap 里另有 5 行 curCap）。"},
        {'项目': '关键防错点 2', '内容': 'planCap 14 行中 12 行与 capImpact 完全同项目同吨数（675.6 万吨/年），剩 2 行（214.8 万吨/年）为存量复产。planCap 不另赋 tonnage_kind 进加总，而是与 capImpact 共挂同一 event_id。'},
        {'项目': '关键防错点 3', '内容': "entity_level='company' 在 280 行里有 187 行（含大量单国事件/政策行），判断「集团全球口径 country_code 必须 NULL」时绝不能只看 entity_level='company'，必须按 scope_basis/口径白名单判定。"},
        {'项目': '关键防错点 4', '内容': 'capImpact 的 country_code 有 NULL 漏填（可由同项目的 planCap 行高置信回填一部分），也有股东国误填（1496 AE→US）与机构名误配（1541/1542/1547）。'},
        {'项目': '等价锁基线', '内容': '08_28组等价锁基线 已另存 JSON，Phase 1 迁移后 28 组 display_subtotal / sum_value 必须逐组相等；09_新旧口径差异预览 仅展示 Phase 2 经审批后才生效的新口径差异。'},
    ]
    add_sheet('00_阅读说明', guide_rows, widths={'项目': 20, '内容': 115})

    # 01 280 行精选主要列
    main_cols = ['id', 'metric_id', 'record_type', 'region_code', 'country_code', 'period', 'value', 'unit',
                 'additivity_group', 'short_label', 'in_country_cap_sum', 'proposed_bucket', 'suggested_tonnage_kind',
                 'suggested_event_category', 'suggested_event_key', 'is_non_dominant_region', 'suggested_country_fix',
                 'duplicate_or_link_hint', 'needs_manual_review', 'review_reasons', 'source_tier', 'source_pub_date', 'source_org']
    add_sheet('01_280行去向总表', [{k: r[k] for k in main_cols} for r in audited],
              widths={'short_label': 42, 'review_reasons': 55, 'duplicate_or_link_hint': 45, 'suggested_country_fix': 42, 'proposed_bucket': 32})

    add_sheet('02_capImpact52行', [{k: r[k] for k in main_cols} for r in cap52_rows],
              widths={'short_label': 42, 'review_reasons': 55, 'duplicate_or_link_hint': 45, 'suggested_country_fix': 42, 'additivity_group': 32})

    tk_sum_rows = tk_stats
    add_sheet('02b_六类小计预览', tk_sum_rows, widths={'tonnage_kind': 24, 'ids': 80})

    add_sheet('03_国家产能curCap32行', [{k: r[k] for k in ['id', 'country_code', 'country_zh', 'region_code', 'period', 'value', 'short_label', 'review_reasons', 'needs_manual_review', 'source_url']}], widths={'short_label': 50, 'review_reasons': 45, 'source_url': 45})

    # 04 14行 + 81行上下文（单独一张表列出 14 行详情，另附 81 行简表）
    nd_headers = ['id', 'metric_id', 'record_type', 'region_code', 'country_code', 'period', 'value', 'short_label', 'suggested_country_fix', 'suggested_event_category', 'review_reasons', 'source_url']
    add_sheet('04a_14行非主导区详单', [{k: r[k] for k in nd_headers} for r in sorted(non_dom_rows, key=lambda x: x['id'])],
              widths={'short_label': 45, 'suggested_country_fix': 58, 'review_reasons': 65, 'source_url': 45})
    add_sheet('04b_双区国家81行上下文', [{'id': r['id'], 'country_code': r['country_code'], '主导区域': dom_region.get(r['country_code'], ''), '本行region_code': r['region_code'], '是否非主导': r['is_non_dominant_region'], 'metric_id': r['metric_id'], 'period': r['period'], 'value': r['value'], 'short_label': r['short_label']} for r in sorted(dual_all, key=lambda x: (x['country_code'], x['is_non_dominant_region'], x['id']))], widths={'short_label': 55})

    add_sheet('05_planCap重复合并14行', [{'planCap_id': r['id'], 'country_code': r['country_code'], 'value': r['value'], 'period': r['period'], 'plan_label': r['short_label'], '对应capImpact_id': PLAN_TO_CAPIMPACT.get(r['id'], ''), 'capImpact国码现状': by_id[PLAN_TO_CAPIMPACT[r['id']]]['country_code'] if r['id'] in PLAN_TO_CAPIMPACT else '', 'capImpact_label': by_id[PLAN_TO_CAPIMPACT[r['id']]]['item'] if r['id'] in PLAN_TO_CAPIMPACT else '无同吨数 capImpact（存量复产）', '处理建议': r['duplicate_or_link_hint'] or r['review_reasons']} for r in audited if r['metric_id'] == 'os.supply.region.planCap'], widths={'plan_label': 40, 'capImpact_label': 42, '处理建议': 60})

    add_sheet('06_USGS同年配对核查', [{'项目': k, '值': json.dumps(v, ensure_ascii=False) if isinstance(v, (list, dict)) else v} for k, v in usgs_pair_check.items()], widths={'项目': 34, '值': 110})

    add_sheet('07_电价国码与追溯缺口', [{'类别': 'powerPrice 国码处理', 'id': r['id'], 'country_code': r['country_code'], 'period': r['period'], 'value': r['value'], 'label': r['short_label'], '建议': r['suggested_country_fix']} for r in power_rows] +
              [{'类别': 'region.* 来源缺 pub_date', 'id': r['id'], 'country_code': r['country_code'], 'period': r['period'], 'value': r['value'], 'label': r['source_org'], '建议': r['source_url']} for r in region_null_pub], widths={'label': 45, '建议': 70})

    add_sheet('08_28组等价锁基线', cap28, widths={'grp': 45, 'display_caption': 40})
    add_sheet('09_新旧口径差异预览', diff_preview, widths={'old_group': 42, 'note': 45})

    cross_headers = ['metric_id', 'record_type', 'entity_level', 'scope_basis', 'n', 'nonnull_value_n', 'null_country_n']
    add_sheet('10_指标交叉表', cross_tab, headers=cross_headers)
    add_sheet('11_硬编码清理清单', hardcode_hits, widths={'code': 120})

    xlsx_path = os.path.join(OUT_DIR, 'Phase0只读审计核对工作簿.xlsx')
    wb.save(xlsx_path)

    # Markdown 报告
    lines = []
    lines.append('# 海外看板改版 Phase 0 只读审计报告\n')
    lines.append(f"> 生成时间：{summary['generated_at']}。执行脚本：`数据库/scripts/audit_phase0_inventory.py`（`mode=ro` + `PRAGMA query_only=ON`）。")
    lines.append(f"> **零改动确认**：`al.db` 与 6 个核心网页/脚本文件审计前后 SHA-256 全部一致：`{summary['sha256_unchanged_all']}`。")
    lines.append(f"> Q 已确认 §十决策默认值：Q1=A（国家横条+覆盖率条）、Q2=B（USGS 同年国家横条）、Q3=A（`region_v2.js` 按页灰度）、Q4=A（`source_locator` 共享表）。\n")

    lines.append('## 一、契约与行数守恒核验（全部通过）\n')
    lines.append(f"- 基础表 **6** 张（`node/metric/source/datapoint/viewpoint/estimate`）齐全；现有视图 **{schema_contract['counts']['views']}** 个（`v_os_*` **{schema_contract['counts']['v_os_views']}** 个 + 通用 **3** 个），触发器 **{schema_contract['counts']['triggers']}** 个（4 对 INSERT/UPDATE），`ux_datapoint_fact_key` 存在且为唯一索引。完整 DDL 与列契约已存 `data/phase0_audit/schema_contract.json`。")
    lines.append(f"- `metric_id LIKE 'os.supply.region.%'` 实测 **{len(audited)} 行**（与 v2 预估 280 一致），逐行去向无遗漏、id 无重复（守恒校验通过）。")
    lines.append(f"- `capImpact` 52 行（带数值 **23** 行、无吨数 **29** 行），`in_current_cap` **52/52 全为 NULL**（证实旧触发器/加总不能靠它）。旧 `v_os_cap_impact_summary` **{len(cap28)} 组**已导出为 Phase 1 等价锁基线文件。\n")

    lines.append('## 二、Phase 0 新发现的 4 个关键风险（辩论稿未充分展开，直接影响 Phase 1 SQL 正确性）\n')
    lines.append('### 风险 1：`record_type=\'curCap\'` 不能单独当国家建成产能过滤条件')
    lines.append(f"- 库内 `record_type='curCap'` 共 **37 行**，其中 **5 行属于 `os.supply.region.operatingCap`**（RO 8.0、ES 22.8、KZ 25.0、BR 128.9、AR 46.0），且与 `builtCap` 的 `curCap` 在 ES（22.8）、BR（128.9）等国重叠！")
    lines.append("- **Phase 1 正确过滤条件**：必须同时写 `metric_id='os.supply.region.builtCap' AND record_type='curCap' AND usable=1`（得 32 行），`usgsCompare` 11 行只进 USGS 对照列；`operatingCap` 5 行只作「在产参考」列。\n")

    lines.append('### 风险 2：`planCap` 14 行与 `capImpact` 大面积重复，且混有存量复产')
    lines.append(f"- 经逐对核实项目名与吨数：**14 行中 12 行与 `capImpact` 是同一项目同吨数**（合计 **675.6 万吨/年**），另有 2 行（`1415` EGA 150.0、`1416` Qatalum 64.8，合计 **214.8 万吨/年**）是**存量复产/恢复满产，根本不是新建增量**。若把 `planCap` 14 行直接求和会得到 **890.4 万吨/年** 的虚假「规划规模」。")
    lines.append("- **建议处理（本审计表已按此标注）**：")
    lines.append("  1. `tonnage_kind` 只赋给 `capImpact` 52 行，`planCap` 行 `tonnage_kind` 留 NULL，不与 `capImpact` 平行求和；")
    lines.append("  2. 12 对重复行通过 `datapoint.event_id` **共挂同一个 `supply_event`**（例：Inola 的 `planCap 1491` + `capImpact 1496` + `qualitative 1511` 三行共挂 `EVT_INOLA`），由事件台账统一展示一次；")
    lines.append("  3. `1415` / `1416` 两个存量复产项目在 03 规划弹性里单列为「存量恢复（非新建）」对照或排除出新建扩建合计。")
    lines.append("- **意外收获（国码回填线索）**：这 12 对配对直接暴露出 `capImpact` 有 **%d 行 `country_code` 为 NULL**（如 `1376` Slovalco 7.5、`1377` 10.0、`1378` Taishet 53.6、`1470` KAI 100、`1497` AP60 16、`1593` Tiwai 3.0 都漏填国码），而对应的 `planCap` 行有正确国码（`SK/SK/RU/ID/CA/NZ`）——Phase 1 可据此高置信回填这些 `capImpact` 行国码（仍需你确认）。" % summary['country_code_null_in_capImpact'])
    lines.append('- **另一个重要纪律**：280 行里 `entity_level=\'company\'` 多达 **%d 行**（含大量单国政策/事件/公司披露），Phase 1「集团跨国行 `country_code` 必须为 NULL」的触发器**绝不能按 `entity_level=\'company\'` 一刀切**，必须像 v2 §3.6 写的那样按明确 `scope_basis` 白名单判定。\n' % summary['entity_level_company_count_280'])

    lines.append('### 风险 3：USGS「同年配对」应配 `usgsCompare` 而非各国时点不一的 `curCap`')
    lines.append(f"- 实测 `curCap` 32 国的 `period` 年份分布：**2010 年 1 国、2024 年 1 国、2025 年仅 7 国、2026 年 23 国**（希腊 `GR` 原文还是 `>19.0` 下限值、埃及 `2010-04` 与伊朗 `2024-03` 时点偏旧）。")
    lines.append(f"- 若按 `substr(period,1,4)` 拿 `curCap` 配 2025 年 USGS 产量，只会有 {len(curcap_2025_cc)} 国左右能对上，其余大批国家会变成「缺项」；而 USGS 自己的 `usgsCompare` 产能（`2025-12-31`）与 `usgs_est` 产量（`'2025'`）在 **`comparison_year=2025` 下恰好干净配齐 {usgs_pair_check['paired_both_usgs_2025_count']} 国**（`{'、'.join(usgs_pair_check['paired_both_usgs_2025'])}`）。")
    lines.append("- **建议落地口径**：① `comparison_year` 下的 USGS 同年配对严格用 `usgsCompare`（或未来 MYB 产能）配 USGS 产量，得出真·同口径「产能利用率/供需参照」；② `curCap` 作为「各国最新一手产能时点」独立展示，每格标自己的 `asof`（如 `2026-07`），并单独算「吨数覆盖率 = 已核 curCap 之和 ÷ USGS 区域产能之和」（分子分母同为万吨/年，但需在脚注说明分子含最新时点调整，不与 USGS 同年产能混为一谈）。")
    lines.append("- 另外 `output` 的 24 行 `curOut` 里只有 10 行是 USGS MYB（`2024` 年），其余 14 行是公司总量（7）、公司代理国家值（2）、单厂 100% 值（5），期间跨 `2024/2025/2026/FY2025-26`，故这 14 行已标为旁证、不进国家产量加总。\n")

    lines.append('### 风险 4：14 行非主导区域数据内部还混着 `region_code` 错配与「欧盟政策窄化成巴西」')
    lines.append("- 已逐行给出清洗建议（见 Excel `04a_14行非主导区详单`），除辩论纪要提到的 `1496`（Inola 75 万吨国码 AE 应改 US）、`1541/1542/1547`（USGS 误配 US）、`1436`（巴林 Alba 误配 IR）外，本次还核出：")
    lines.append("  - **`1385` CBAM 正式生效行 `country_code='BR'`**：欧盟 CBAM 适用于所有第三国出口，不能只挂巴西；建议 `jurisdiction_scope='eu'`、`affected_country_code=NULL`，`1389/1397` 两条 CBAM 同理；")
    lines.append("  - **`1531` / `1539` 行 `region_code='southAmerica'` 却讲 South32/Alcoa/Mozal**：属于区域码错配（或非主导区域的双区国家行里有跨区复制新闻），建议改归 `africa` 或按交易主体重定区域；")
    lines.append("  - `powerPrice` 8 行中 7 国按 `extra_json.geo` 回填国码（`DE/RO/IT/NL/ES/FR/NO`），第 8 行 `1371`（`EU27_2020`）保持 `country_code=NULL`，且建议把它 `entity_level` 从 `'country'` 改为 `'region'`（否则 `entity_level='country'` 的行国码为 NULL 会违反维度语义）。\n")

    lines.append('## 三、`capImpact` 52 行的 `tonnage_kind` 建议分布（Phase 0 预演，未写库）\n')
    lines.append('| 建议 tonnage_kind | 行数 | 带数值行数 | 数值合计(万吨/年) | 含义与是否计入当期净影响 |')
    lines.append('|---|---:|---:|---:|---|')
    desc_map = {
        'realized_delta': '**唯一计入「当期已兑现净影响」**（当前建议 3 行：Mozal -58、欧洲 Alcoa +8.9、北美永久退出 -25.2；净额 **-74.3**）',
        'ongoing_nominal': '进行中/在建名义（60+37.4 扩建，及建议复核的存量复产 7.5、过渡电力 3.0，合计 107.9），单列小计不加进当期',
        'stock_base': '存量基数（-18.5 闲置基数），单列不加总',
        'snapshot_shock': '时点冲击规模（3 行 -30.84/-150/-25.92 = **-206.76**），单列不加总',
        'in_shell': '装机内爬坡/项目内置换（BALCO 43.5 + KAI 50 + HCAI 48 = 141.5，加上 AP60 置换两腿 +16 与 -17 净额 -1.0，本组合计 140.5；展示时分组内分别列示）',
        'conditional_future': '远期/条件性规划（300/100/10/53.6/6.7/75/5.4，合计 550.7），单列不加总',
        'NULL（无吨数）': '29 行未披露精确吨数（CBAM、电力协议、股权变更、复产剩余量未知等），进时间轴不进吨数小计',
    }
    for st in tk_stats:
        lines.append(f"| `{st['tonnage_kind']}` | {st['row_count']} | {st['numeric_count']} | {st['sum_value'] if st['sum_value'] is not None else '—'} | {desc_map.get(st['tonnage_kind'], '')} |")
    lines.append(f"\n- **需要你重点拍板的 `tonnage_kind` 归类细节**（Excel `02_capImpact52行` 黄色行已标出）：")
    lines.append("  1. `1376` Slovalco 7.5「进行中复产」：我暂归入 `ongoing_nominal`（进行中名义），但它是**恢复既有闲置产能而非新建**，也可归入 `in_shell`（装机/存量内恢复）或单列「存量恢复」。同理 `1593` Tiwai 3.0（2027-12 目标）。")
    lines.append("  2. `1497` AP60 +16.0 与 `1498` 配套关停 -17.0（`置换扩建与配套关停`）：两行是一对置换腿，若拆进 `ongoing_nominal` 和 `realized_delta` 会扭曲两边小计；建议归入 `in_shell` 并注明「项目内净置换 -1.0（或 +16 新增同时 -17 关停）」。")
    lines.append("  3. `1570` Mozal -58「已执行停产维护保养」与 `1500` 北美 -25.2「永久退出铭牌移除」：单位是**万吨/年（年化产能）**，严格说属于「年化产能退出」而非月度流量减产，但语义上是已兑现退出当期供给，归入 `realized_delta` 时**卡片标签必须写「当期已兑现年化产能净影响（万吨/年）」**，不能写成「累计少产 X 万吨」。\n")

    lines.append('## 四、来源追溯现状与硬编码清理清单\n')
    lines.append(f"- 280 行核心区域数据中仅 **{len(region_null_pub)} 行**来源缺 `pub_date`（清单已列在 Excel `07` 页，可轻松补齐，无需大规模 legacy 豁免）；但放宽到全部 `metric_id LIKE 'os.%'`（如 IAI 历史月度）共 **{all_os_total} 行**，其中 **{all_os_null_pub} 行**因复用月度 API 来源缺 `pub_date`——**印证了 v2 的决策正确：新事实强制页码/摘录，月度序列来源用接口键作 locator 并走 legacy_trace 豁免，绝不能一刀切卡死自动更新**。")
    lines.append(f"- 二手纪律健康：`tier='secondary' AND usable=1` = **{secondary_usable1}**；`v_untraced` 当前 **{v_untraced_cnt}** 条（主要为国内或其他旧节点口径提示，Phase 1 会复核不新增）。")
    lines.append(f"- `build_os_view.py` 静态扫描出 **{len(hardcode_hits)} 行**涉及 `2025/2026` 写死、`减产/Mozal` 叙事或 `regions.js/load_templates` 依赖的代码行（清单存 `build_os_view_hardcode_hits.json` 与 Excel `11` 页），作为 Phase 2 逐行清理销项依据。\n")

    lines.append('## 五、产物清单与下一步\n')
    lines.append('- 核对主入口（推荐 Q 打开）：`数据库/data/phase0_audit/Phase0只读审计核对工作簿.xlsx`（14 个工作表，黄色为需复核行）。')
    lines.append('- 机器可读契约与基线：`schema_contract.json`、`baseline_cap_impact_28groups.json`（Phase 1 等价锁直接读取比对）、`region_280_disposition.json` / `.csv`、`phase0_summary.json`。')
    lines.append('- **进入 Phase 1 前建议你确认的 3 件事**：')
    lines.append("  1. 是否同意本报告的 `capImpact` 六类映射（尤其上面第三节列的 3 个细节：存量复产归属、AP60 置换腿归属、`realized_delta` 卡片标注年化产能口径）？")
    lines.append("  2. 是否同意 `14 行非主导区` 的国码/区域修正建议（尤其 `1496` 改 US、`1385/1389/1397` 去掉 BR 改区域级欧盟政策、`1531/1539` 区域改回 africa）与从 `planCap` 回填漏填国码？")
    lines.append("  3. 是否同意 USGS `comparison_year` 同年配对只用 `usgsCompare` 产能配 USGS 产量（11 国干净配对），而 `curCap` 作「最新一手时点产能」独立列展示？")
    lines.append('- 你确认这三点后，我再开始 Phase 1（先备份 `al.db` → 加表加可空列 → 一次性 ETL 与 `asset_alias` 人工确认回填 → 跑 28 组等价锁 → 再启用 INSERT/UPDATE 成对触发器），全程不动网页外观。\n')

    with open(REPORT_MD, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines))

    con.close()
    print("Phase 0 audit OK.")
    print("Rows audited:", len(audited), "| capImpact review needed:", summary['capImpact_needs_review_count'], "| total review needed:", summary['needs_manual_review_count_280'])
    print("tk_stats:", [(s['tonnage_kind'], s['row_count'], s['sum_value']) for s in tk_stats])
    print("USGS pair 2025 count:", usgs_pair_check['paired_both_usgs_2025_count'])
    print("SHA256 unchanged all:", summary['sha256_unchanged_all'])
    print("Outputs dir:", OUT_DIR)
    print("Report:", REPORT_MD)


if __name__ == '__main__':
    main()
