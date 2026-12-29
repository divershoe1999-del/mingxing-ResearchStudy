# -*- coding: utf-8 -*-
"""海外底层规则辅助模块：把展示表行映射为规范维度（供 build_db.py、导出器与校验器共用）。

原则：
1. 只按显式字段（url 域名、metric 名称、ptype、单位）分类，不从长散文里瞎猜数值；
2. 时间拆成 规范 period + 纯时间 period_type + time_kind + period_start/end + is_partial，
   原始展示期间保留在 display_period；业务分组名放 additivity_group，记录类型放 record_type；
3. 非液态原铝形态（铸金属/净成品/成品铝/出货量）与权益口径原铝从主产量指标分流；
4. 未公布日期的规划/事件一律 time_kind='unspecified'，不编造月份或日期。
"""
import re

IAI_DOMAIN = 'international-aluminium.org'
USGS_DOMAIN = 'usgs.gov'

# USGS 2024 矿产年鉴报告值（非 e 估计）的国家（按 metric 关键词匹配）
USGS_REPORTED_KEYS = ['加拿大', '南非', '莫桑比克', '喀麦隆', '澳大利亚', '新西兰']

PLANT_KEYWORDS = ['Al Taweelah 厂', 'Albras', 'Aluar Puerto Madryn', 'CBA 液态铝', 'INALUM',
                  'NZAS Tiwai', 'ALRO', 'METLEN', 'Hillside', 'Qatalum', 'Mozal', 'Sohar', 'Boyne']

_COUNTRY_MAP = [
    ('印尼', 'ID'), ('印度尼西亚', 'ID'), ('西班牙', 'ES'), ('瑞典', 'SE'), ('荷兰', 'NL'), ('波兰', 'PL'),
    ('加拿大', 'CA'), ('美国', 'US'), ('俄罗斯', 'RU'), ('挪威', 'NO'), ('冰岛', 'IS'),
    ('罗马尼亚', 'RO'), ('ALRO', 'RO'), ('希腊', 'GR'), ('METLEN', 'GR'),
    ('印度', 'IN'), ('Vedanta', 'IN'), ('BALCO', 'IN'), ('Hindalco', 'IN'), ('NALCO', 'IN'),
    ('马来西亚', 'MY'), ('Press Metal', 'MY'), ('伊朗', 'IR'),
    ('巴林', 'BH'), ('Alba', 'BH'), ('阿联酋', 'AE'), ('EGA', 'AE'), ('Al Taweelah', 'AE'),
    ('卡塔尔', 'QA'), ('Qatalum', 'QA'), ('阿曼', 'OM'), ('Sohar', 'OM'), ('沙特', 'SA'), ('Ma’aden', 'SA'), ("Ma'aden", 'SA'),
    ('南非', 'ZA'), ('Hillside', 'ZA'), ('莫桑比克', 'MZ'), ('Mozal', 'MZ'), ('埃及', 'EG'),
    ('加纳', 'GH'), ('VALCO', 'GH'), ('喀麦隆', 'CM'), ('尼日利亚', 'NG'),
    ('澳大利亚', 'AU'), ('力拓澳大利亚', 'AU'), ('Boyne', 'AU'), ('Portland', 'AU'),
    ('新西兰', 'NZ'), ('NZAS', 'NZ'), ('委内瑞拉', 'VE'),
    ('巴西', 'BR'), ('Albras', 'BR'), ('Alumar', 'BR'), ('CBA', 'BR'), ('Alunorte', 'BR'),
    ('阿根廷', 'AR'), ('Aluar', 'AR'), ('印尼', 'ID'), ('INALUM', 'ID'), ('印度尼西亚', 'ID'),
    ('中国', 'CN'), ('斯洛伐克', 'SK'), ('哈萨克斯坦', 'KZ'), ('塔吉克', 'TJ'), ('土耳其', 'TR'),
    ('法国', 'FR'), ('德国', 'DE'),
]


def country_code_of(r):
    txt = ' '.join(str(r.get(k) or '') for k in ('country', 'metric', 'item', 'company', 'project', 'org', 'short', 'title'))
    for cn, cc in _COUNTRY_MAP:
        if cn in txt:
            return cc
    return None


def is_iai_row(r):
    return IAI_DOMAIN in (r.get('url') or '')


def is_usgs_row(r):
    return USGS_DOMAIN in (r.get('url') or '')


def is_usgs_mcs(r):
    """USGS Mineral Commodity Summaries 2026（2025e 估计值）vs 矿产年鉴 MYB（报告/年鉴值）。"""
    return is_usgs_row(r) and 'mcs' in (r.get('url') or '').lower()


def product_form_of(r):
    m = str(r.get('metric') or '') + ' ' + str(r.get('ptype') or '')
    if '出货' in m:
        return 'shipments'
    if '净成品' in m:
        return 'net_finished'
    if '铸金属' in m or '铸造金属' in m or 'Hot Metal' in m or '热金属' in m:
        # 注意：Aluar「液态铝」不含上述词；BALCO「热金属」在英文铝业即原铝 hot metal，但此处按显式产品口径分流？保持液态原铝：
        if 'BALCO' in m and '热金属' in m:
            return 'primary_aluminium'
        return 'cast_metal'
    if '成品铝产量' in m:
        return 'finished_aluminium'
    return 'primary_aluminium'


def _curout_entity_level(r):
    m = str(r.get('metric') or '')
    if any(k in m for k in ('集团', '多厂', '三厂', '两厂', 'Vedanta', 'Ma’aden', "Ma'aden", '力拓', 'CBA', '总量')) or m.startswith('EGA 集团'):
        return 'company'
    return 'plant' if any(k in m for k in PLANT_KEYWORDS) else 'company'


def classify_curout(slug, r):
    """非 IAI curOut 行 → 路由与维度；IAI 行调用方跳过（由 IAI 主序列唯一承载）。

    USGS MCS 2026 2025e 国家产量无论出现在 curOut 还是 usgsCompare，统一由 curOut 入
    os.supply.region.output 时写 fact_key='usgs_out:2025:<cc>'，usgsCompare 侧不再重复写 output 行。
    """
    pf = product_form_of(r)
    m = str(r.get('metric') or '')
    ptype = str(r.get('ptype') or '')
    cc = country_code_of(r)
    if is_usgs_row(r):
        est = not (any(k in m for k in USGS_REPORTED_KEYS) and '估计' not in ptype and '估计' not in m)
        if is_usgs_mcs(r):
            scope = 'usgs_est'
            fk = f'usgs_out:2025:{cc}'
        else:
            scope = ('usgs_myb_est' if est else 'usgs_myb_reported')
            fk = None  # 调用方生成通用 curOut 键
        return {'target_metric': 'os.supply.region.output', 'product_form': 'primary_aluminium',
                'scope_basis': scope, 'entity_level': 'country', 'country_code': cc, 'fact_key': fk}
    ent = _curout_entity_level(r)
    if pf != 'primary_aluminium':
        return {'target_metric': 'os.supply.region.outputOtherForm', 'product_form': pf,
                'scope_basis': 'company_disclosed', 'entity_level': ent, 'country_code': cc, 'fact_key': None}
    is_eq = ('权益' in ptype) or any(k in m for k in ('50% 权益', '40% 权益', '40% 非运营权益', '63.7% 权益'))
    if is_eq:
        return {'target_metric': 'os.supply.region.outputEquity', 'product_form': 'primary_aluminium',
                'scope_basis': 'equity', 'entity_level': ent, 'country_code': cc, 'fact_key': None}
    scope = 'company_national_proxy' if any(k in m for k in ('ALRO', 'METLEN')) else ('plant_100' if ent == 'plant' else 'company_total')
    return {'target_metric': 'os.supply.region.output', 'product_form': 'primary_aluminium',
            'scope_basis': scope, 'entity_level': ent, 'country_code': cc, 'fact_key': None}


def _mk(period, period_type, time_kind, is_partial, start, end):
    return {'period': period, 'period_type': period_type, 'time_kind': time_kind,
            'is_partial': is_partial, 'period_start': start, 'period_end': end}


def _explicit_range(raw):
    m = re.search(r'(20\d{2})-(\d{2})\s*[—–~至/-]\s*(20\d{2})-(\d{2})', str(raw or ''))
    if m:
        return f'{m.group(1)}-{m.group(2)}', f'{m.group(3)}-{m.group(4)}'
    return None


def _shift_ym(y, m, delta_m):
    tot = y * 12 + (m - 1) + delta_m
    return tot // 12, tot % 12 + 1


def _fiscal_label(s):
    """解析 FY 标签，返回 (起始年, 结束年)。单写 FY2026 指结束于 2026 的财年（起始 2025）。"""
    m = re.search(r'FY\s*(\d{2,4})(?:\s*[-–/]\s*(\d{2}|\d{4}))?', s or '', re.I)
    if not m:
        return None
    a, b = m.group(1), m.group(2)
    if b:
        st_y = 2000 + int(a) if len(a) == 2 else int(a)
        en_y = 2000 + int(b) if len(b) == 2 else int(b)
        if len(b) == 2 and en_y < st_y:
            en_y += 100
        return st_y, en_y
    en_y = (2000 + int(a)) if len(a) == 2 else int(a)
    return en_y - 1, en_y


def parse_time_period(raw_period, pkey=None, ptype=None, asof=None, default_date=None, slug=None, country_code=None):
    """通用流量/时点时间解析（用于 curOut、progressBars、events、qualitative、curCap）。"""
    raw = str(raw_period or '').strip()
    pk = str(pkey or '').strip()
    t = str(ptype or '')
    s = pk or raw

    # 财年
    is_fy = bool(re.search(r'FY\s*\d', s, re.I)) or '财年' in t or '伊历' in raw
    if is_fy and country_code == 'IR':
        m_ir = re.search(r'FY\s*(\d{4})', pk + ' ' + raw)
        st_y = int(m_ir.group(1)) if m_ir else 2024
        return _mk(f'FY{st_y}', '财年', 'fiscal_year', 0, f'{st_y}-03', f'{st_y+1}-03')
    if is_fy and not re.search(r'(?:^|[^A-Za-z])Q[1-4]|\dQ', s, re.I):
        fy = _fiscal_label(pk + ' ' + raw) or _fiscal_label(s)
        if fy:
            st_y, fy_end = fy
        else:
            yrs = [int(y) for y in re.findall(r'20\d{2}', raw + ' ' + pk)]
            st_y = yrs[0] if yrs else 2025
            fy_end = st_y + 1
        rng = _explicit_range(raw)
        is_partial = 0
        if rng:
            st, en = rng
            # 「截至 YYYY-MM」导致财年截断（如 Mozal 截至 2026-03）
        else:
            if (slug == 'asiaExCn' and country_code != 'IR') or '04—' in raw or ('04-' in raw):
                m0 = 4
            else:
                m0 = 7
            st = f'{st_y}-{m0:02d}'
            ey, em = _shift_ym(st_y, m0, 11)
            en = f'{ey}-{em:02d}'
        cut = re.search(r'截至\s*(20\d{2})-(\d{2})', raw)
        if cut:
            en_cut = f'{cut.group(1)}-{cut.group(2)}'
            if en_cut < en:
                en = en_cut
                is_partial = 1
        lbl = f'FY{fy_end}'
        pm = re.search(r'(FY\d{4}-\d{2})', pk + ' ' + raw)
        if pm:
            lbl = pm.group(1)
        return _mk(lbl, '财年', 'fiscal_year', is_partial, st, en)

    # 半年度（支持 2025H1 / 2025-H2）
    hm = re.search(r'(20\d{2})\s*-?\s*H([12])\b', s, re.I) or re.search(r'(20\d{2})\s*-?\s*H([12])\b', raw, re.I)
    if hm or ('半年' in t and '累计' not in t):
        if hm:
            y, h = int(hm.group(1)), int(hm.group(2))
        else:
            ym = re.search(r'(20\d{2})', raw)
            y = int(ym.group(1)) if ym else 2026
            h = 1
        st, en = (f'{y}-01', f'{y}-06') if h == 1 else (f'{y}-07', f'{y}-12')
        return _mk(f'{y}H{h}', '半年度', 'half_year', 0, st, en)

    # YTD 累计（先于季度判断，防止「累计(前三季度)」误判）
    if '累计' in t or re.search(r'M1-\d+|至\d{2}', s) or re.search(r'20\d{2}-\d{2}/20\d{2}-\d{2}', s):
        ym = re.search(r'(20\d{2})', pk + ' ' + raw)
        y = int(ym.group(1)) if ym else 2026
        end_m = None
        m1 = re.search(r'20\d{2}[-/](\d{2})\s*/\s*20\d{2}[-/](\d{2})', s)
        m2 = re.search(r'M1-(\d{1,2})', s)
        m3 = re.search(r'至(\d{1,2})', s)
        if m1:
            end_m = int(m1.group(2))
        elif m2:
            end_m = int(m2.group(1))
        elif m3:
            end_m = int(m3.group(1))
        elif '前三季度' in t or '1—9' in raw or '1—9' in pk:
            end_m = 9
        elif '1—11' in raw or '1—11' in pk or '1-11' in raw:
            end_m = 11
        if end_m is None or end_m == 12:
            return _mk(f'{y}', '年度', 'calendar_year', 0, f'{y}-01', f'{y}-12')
        return _mk(f'{y}-01/{y}-{end_m:02d}', '累计', 'ytd', 1, f'{y}-01', f'{y}-{end_m:02d}')

    # 自然季度（含 2026Q3(FY27Q1)、3T26（2026Q3）、2026-Q2）
    nat_q = (re.search(r'(20\d{2})Q([1-4])\b', s) or re.search(r'(20\d{2})-Q([1-4])\b', s)
             or re.search(r'(20\d{2})Q([1-4])', s))
    q3m = re.search(r'(\d)T(\d{2})', raw)
    if nat_q or q3m or re.fullmatch(r'Q[1-4]', s):
        if nat_q:
            y, qn = int(nat_q.group(1)), int(nat_q.group(2))
        elif q3m:
            qn = int(q3m.group(1))
            ym = re.search(r'(20\d{2})', raw + pk)
            y = int(ym.group(1)) if ym else (2000 + int(q3m.group(2)))
        else:
            ym = re.search(r'(20\d{2})', raw)
            y = int(ym.group(1)) if ym else 2026
            qn = int(s[1])
        return _mk(f'{y}-Q{qn}', '季度', 'quarter', 0, f'{y}-{(qn-1)*3+1:02d}', f'{y}-{qn*3:02d}')

    # 单月份 YYYY-MM
    mm = re.match(r'^(20\d{2})-(\d{2})$', s)
    if mm:
        y, m = mm.group(1), mm.group(2)
        return _mk(f'{y}-{m}', '月度', 'month', 0, f'{y}-{m}', f'{y}-{m}')

    # 完整年度（2025 / 2025e / 2024（USGS 年鉴报告值）/ 2025（自然年））
    if re.match(r'^20\d{2}(?:e?$|[（(])', s) or (('年度' in t or '自然年' in raw) and re.search(r'20\d{2}', s)):
        y = re.search(r'(20\d{2})', s).group(1)
        return _mk(y, '年度', 'calendar_year', 0, f'{y}-01', f'{y}-12')

    # 时点
    src = str(asof or raw)
    dm = re.search(r'(20\d{2}-\d{2}-\d{2})', src)
    if dm:
        dt = dm.group(1)
        return _mk(dt, '时点', 'as_of', 0, dt, dt)
    ym2 = re.search(r'(20\d{2})-(\d{2})', src)
    if ym2:
        ym_s = ym2.group(0)
        return _mk(ym_s, '时点', 'as_of', 0, ym_s, ym_s)
    y2 = re.search(r'(20\d{2})', src)
    if y2:
        y = y2.group(1)
        return _mk(f'{y}', '时点', 'as_of', 0, f'{y}-01', f'{y}-12')
    fd = default_date or '2026-12-25'
    return _mk(fd, '时点', 'as_of', 0, fd, fd)


def parse_plan_time(pkey, start_raw, default_date=None):
    """规划产能时间：只取明确的年度/季度/日期键；无明确时点归 unspecified，不编日期。"""
    pk = str(pkey or '').strip()
    raw = str(start_raw or '').strip()
    s = pk if pk else raw

    qm = re.match(r'^(20\d{2})-?Q([1-4])', s)
    if qm:
        y, qn = int(qm.group(1)), int(qm.group(2))
        return _mk(f'{y}-Q{qn}', '季度', 'quarter', 0, f'{y}-{(qn-1)*3+1:02d}', f'{y}-{qn*3:02d}')
    # 仅季度文本如 2030Q3
    qm2 = re.match(r'^(20\d{2})Q([1-4])\b', s)
    if qm2:
        y, qn = int(qm2.group(1)), int(qm2.group(2))
        return _mk(f'{y}-Q{qn}', '季度', 'quarter', 0, f'{y}-{(qn-1)*3+1:02d}', f'{y}-{qn*3:02d}')
    if re.match(r'^FY\d{4}', s):
        fy = _fiscal_label(s)
        st_y, fy_end = fy[0], fy[1]
        return _mk(f'FY{fy_end}', '财年', 'fiscal_year', 0, f'{st_y}-04', f'{fy_end}-03')
    if re.match(r'^20\d{2}-\d{2}-\d{2}$', pk):
        return _mk(pk, '时点', 'as_of', 0, pk, pk)
    if re.match(r'^20\d{2}-\d{2}$', pk):
        return _mk(pk, '月度', 'month', 0, pk, pk)
    if re.match(r'^20\d{2}$', pk):
        return _mk(pk, '年度', 'calendar_year', 0, f'{pk}-01', f'{pk}-12')
    # 纯年份 horizon（planOut 的 '2026'）或明确 4 位年份目标
    clean_label = re.split(r'[；;。｜]', raw)[0].strip()[:28] if raw else ''
    label = pk if pk and not pk.endswith('unspecified') and '-' not in pk[:3] else (clean_label or '时点待定')
    if pk and pk.endswith('unspecified'):
        label = clean_label or '时点待定'
    return _mk(label[:40] or '时点待定', '事件期(无精确时点)', 'unspecified', None, None, None)


def ratio_kind_of(short, tag, note):
    txt = str(short or '') + ' ' + str(tag or '') + ' ' + str(note or '')
    s = str(short or '')
    if '电解槽' in txt and '重启' in txt:
        return 'pots_restart'
    if '指引达成率' in txt or '指引达成' in s or '达成率' in s:
        return 'guidance_achievement'
    if '未限产' in s or '未限产' in (tag or ''):
        return 'unlimited_share'
    if '同比保留' in s or '保留水平' in s or '保留率' in txt:
        return 'yoy_retention'
    if '产量/' in s or '产量÷' in s:
        return 'output_to_cap'
    if '产能利用率' in s or '运行比例' in s or '熔融铝/铭牌' in s or '利用率' in s:
        return 'capacity_load'
    return 'capacity_load'
