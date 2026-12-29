# -*- coding: utf-8 -*-
"""Phase 1 结构迁移与后置回填（与 build_db.py 重建共用同一确定性逻辑）。

特性：
- 幂等：表用 CREATE TABLE IF NOT EXISTS，列先查 PRAGMA table_info 再 ALTER TABLE ADD COLUMN；
  维表/事件表按主键或 UNIQUE 键 upsert（保留已分配 id，避免重跑时外键悬空），datapoint 按 fact_key 定位回填。
- 新触发器全部成对（INSERT + UPDATE）且只在回填校验通过后创建；build_db.py 在全部数据插完、自检回滚完成后调用本模块。
- 不改 extra_json、不改 additivity_group、不改 value/source_id/fact_key、不改 os_rules.sql 任何视图，保证 os_view.js 与页面零变化。
"""
import calendar
import json
import os
import re
import sqlite3
from collections import Counter, defaultdict

import phase1_plan as P

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCHEMA_PATH = os.path.join(BASE, 'schema.sql')
PHASE0_DIR = os.path.join(BASE, 'data', 'phase0_audit')

NEW_TABLES = ('country', 'source_locator', 'asset', 'supply_event', 'region_module', 'asset_alias')
NEW_COLUMNS = {
    'datapoint': {
        'asset_id': 'INTEGER REFERENCES asset(id)',
        'event_id': 'INTEGER REFERENCES supply_event(id)',
        'tonnage_kind': 'TEXT',
        'series_key': 'TEXT',
        'locator_id': 'INTEGER REFERENCES source_locator(id)',
    },
    'source': {
        'last_checked_on': 'TEXT',
        'http_status': 'TEXT',
    },
    'viewpoint': {
        'window_start': 'TEXT',
        'window_end': 'TEXT',
        'scope_key': 'TEXT',
        'invalid_if': 'TEXT',
        'status': "TEXT DEFAULT 'active'",
    },
}

COUNTRY_META = {
    'AE': ('阿联酋', 'United Arab Emirates', 'gcc'),
    'AR': ('阿根廷', 'Argentina', 'southAmerica'),
    'AU': ('澳大利亚', 'Australia', 'oceania'),
    'BH': ('巴林', 'Bahrain', 'gcc'),
    'BR': ('巴西', 'Brazil', 'southAmerica'),
    'CA': ('加拿大', 'Canada', 'northAmerica'),
    'CM': ('喀麦隆', 'Cameroon', 'africa'),
    'CN': ('中国', 'China', 'cn'),
    'DE': ('德国', 'Germany', 'europe'),
    'EG': ('埃及', 'Egypt', 'africa'),
    'ES': ('西班牙', 'Spain', 'europe'),
    'FR': ('法国', 'France', 'europe'),
    'GH': ('加纳', 'Ghana', 'africa'),
    'GR': ('希腊', 'Greece', 'europe'),
    'ID': ('印度尼西亚', 'Indonesia', 'asiaExCn'),
    'IN': ('印度', 'India', 'asiaExCn'),
    'IR': ('伊朗', 'Iran', 'asiaExCn'),
    'IS': ('冰岛', 'Iceland', 'europe'),
    'IT': ('意大利', 'Italy', 'europe'),
    'KZ': ('哈萨克斯坦', 'Kazakhstan', 'asiaExCn'),
    'MY': ('马来西亚', 'Malaysia', 'asiaExCn'),
    'MZ': ('莫桑比克', 'Mozambique', 'africa'),
    'NG': ('尼日利亚', 'Nigeria', 'africa'),
    'NL': ('荷兰', 'Netherlands', 'europe'),
    'NO': ('挪威', 'Norway', 'europe'),
    'NZ': ('新西兰', 'New Zealand', 'oceania'),
    'OM': ('阿曼', 'Oman', 'gcc'),
    'QA': ('卡塔尔', 'Qatar', 'gcc'),
    'RO': ('罗马尼亚', 'Romania', 'europe'),
    'RU': ('俄罗斯', 'Russia', 'europe'),
    'SA': ('沙特阿拉伯', 'Saudi Arabia', 'gcc'),
    'SE': ('瑞典', 'Sweden', 'europe'),
    'SK': ('斯洛伐克', 'Slovakia', 'europe'),
    'TJ': ('塔吉克斯坦', 'Tajikistan', 'asiaExCn'),
    'TR': ('土耳其', 'Turkey', 'europe'),
    'US': ('美国', 'United States', 'northAmerica'),
    'VE': ('委内瑞拉', 'Venezuela', 'southAmerica'),
    'ZA': ('南非', 'South Africa', 'africa'),
}
EU_CODES = {'DE', 'ES', 'FR', 'IT', 'NL', 'RO', 'SK'}


def ensure_schema(conn):
    text = open(SCHEMA_PATH, encoding='utf-8').read()
    for tbl in NEW_TABLES:
        m = re.search(r'(CREATE TABLE IF NOT EXISTS ' + tbl + r'\s*\(.*?\n\);)', text, re.S)
        if not m:
            raise RuntimeError('schema.sql 中未找到建表语句: ' + tbl)
        conn.execute(m.group(1))
    for tbl, cols in NEW_COLUMNS.items():
        existing = {r[1] for r in conn.execute(f'PRAGMA table_info({tbl})')}
        for col, decl in cols.items():
            if col not in existing:
                conn.execute(f'ALTER TABLE {tbl} ADD COLUMN {col} {decl}')
    for idx_sql in (
        'CREATE INDEX IF NOT EXISTS idx_dp_asset_id ON datapoint(asset_id)',
        'CREATE INDEX IF NOT EXISTS idx_dp_event_id ON datapoint(event_id)',
        'CREATE INDEX IF NOT EXISTS idx_dp_locator_id ON datapoint(locator_id)',
        'CREATE INDEX IF NOT EXISTS idx_dp_series_key ON datapoint(series_key)',
        'CREATE INDEX IF NOT EXISTS idx_se_region ON supply_event(region_code)',
    ):
        conn.execute(idx_sql)


def _month_last_day(y, m):
    return f'{y:04d}-{m:02d}-{calendar.monthrange(y, m)[1]:02d}'


def to_date_span(period, period_start, period_end, time_kind=None):
    period = str(period or '')
    ps = (period_start or '').strip() or None
    pe = (period_end or '').strip() or None
    prec = 'day'

    def expand_start(s):
        if len(s) == 7:
            return s + '-01'
        return s

    def expand_end(s):
        if len(s) == 7:
            y, m = int(s[:4]), int(s[5:7])
            return _month_last_day(y, m)
        return s

    if ps and pe and re.match(r'^\d{4}-\d{2}(-\d{2})?$', ps) and re.match(r'^\d{4}-\d{2}(-\d{2})?$', pe):
        sd, ed = expand_start(ps), expand_end(pe)
        if time_kind == 'month':
            prec = 'month'
        elif time_kind == 'quarter':
            prec = 'quarter'
        elif time_kind in ('calendar_year', 'fiscal_year'):
            prec = 'year'
        elif sd != ed:
            days = (int(ed[8:10]) - int(sd[8:10])) if sd[:7] == ed[:7] else 99
            prec = 'day' if days <= 0 else 'month'
        return sd, ed, prec

    # fallback：从自由文本 period 解析季度/半年/年月/多个日期
    q = re.search(r'(20\d{2})\s*[-年]?\s*Q([1-4])', period, re.I)
    if q:
        y, qq = int(q.group(1)), int(q.group(2))
        m1, m2 = 3 * (qq - 1) + 1, 3 * qq
        sd, ed = f'{y:04d}-{m1:02d}-01', _month_last_day(y, m2)
        return sd, ed, 'quarter'
    h = re.search(r'(20\d{2})\s*[-年]?\s*H([12])', period, re.I)
    if h:
        y, hh = int(h.group(1)), int(h.group(2))
        m1, m2 = (1, 6) if hh == 1 else (7, 12)
        return f'{y:04d}-{m1:02d}-01', _month_last_day(y, m2), 'quarter'
    dates = re.findall(r'(?<!\d)(20\d{2}-(?:0[1-9]|1[0-2])(?:-(?:0[1-9]|[12]\d|3[01]))?)(?![-\d])', period)
    years = re.findall(r'20\d{2}', period)
    if len(dates) >= 2:
        return expand_start(dates[0]), expand_end(dates[-1]), 'month'
    if len(dates) == 1:
        sd = expand_start(dates[0])
        ed = expand_end(dates[0])
        return sd, ed, ('day' if len(dates[0]) == 10 else 'month')
    if years:
        y = int(years[0])
        y2 = int(years[-1]) if len(years) > 1 else y
        return f'{y:04d}-01-01', f'{y2:04d}-12-31', 'year'
    raise ValueError('无法规范日期区间: ' + period)


def to_date_span_safe(period, period_start, period_end, time_kind=None, added_on=None):
    try:
        return to_date_span(period, period_start, period_end, time_kind), True
    except ValueError:
        d = (added_on or '2026-12-29')[:10]
        return (d, d, 'day'), False


def _load_disposition():
    p = os.path.join(PHASE0_DIR, 'region_280_disposition.json')
    rows = json.load(open(p, encoding='utf-8'))
    return {r['fact_key']: r for r in rows if r.get('fact_key')}


def _classify_qual_category(text):
    t = text or ''
    if any(k in t for k in ('收购', '出售', '股权', '股东', '合资', '并购', '出售给', '转让')):
        return 'ownership_business'
    if any(k in t for k in ('CBAM', '关税', '法案', '法规', '政策', '欧盟', '制裁', '批准', '议会', '行政令')):
        return 'policy_regulation'
    if any(k in t for k in ('电价', '电力', '水电', '气价', '电网', '限电', '煤电', '天然气', '能源')):
        return 'power_cost'
    return 'physical_supply'


def apply_phase1(conn, write_report=False):
    """在事务内执行建表/加列、确定性回填、启用成对触发器与强校验；失败整体回滚。返回报告 dict。"""
    ensure_schema(conn)

    before_dp_cnt = conn.execute('SELECT COUNT(*) FROM datapoint').fetchone()[0]
    cap_cols = 'id, metric_id, record_type, value, unit, period, source_id, fact_key, additivity_group, extra_json'
    before_cap_rows = [tuple(r) for r in conn.execute(f'SELECT {cap_cols} FROM datapoint WHERE metric_id=? ORDER BY id', ('os.supply.region.capImpact',))]
    before_sub28 = [tuple(r) for r in conn.execute('SELECT region_code, grp, display_subtotal, numeric_count, row_count, sum_value FROM v_os_cap_impact_summary ORDER BY region_code, grp')]

    old_factory = conn.row_factory
    conn.row_factory = sqlite3.Row
    rows = [dict(r) for r in conn.execute('SELECT * FROM datapoint WHERE metric_id LIKE ?', ('os.supply.region.%',))]

    by_fk = {}
    for r in rows:
        if r['fact_key']:
            assert r['fact_key'] not in by_fk
            by_fk[r['fact_key']] = r

    # 0. 全部非目标 tonnage_kind 清空（幂等；planCap 与非 23 行 capImpact 保持 NULL）
    conn.execute('UPDATE datapoint SET tonnage_kind = NULL WHERE tonnage_kind IS NOT NULL')

    # 1. 国码与 entity_level 修正（不动 region_code / additivity_group / value / extra_json）
    country_changes = []
    for fk, new_cc in P.CC_FIX_BY_FACT.items():
        r = by_fk.get(fk)
        assert r is not None, f'未找到 fact_key 对应行: {fk}'
        old_cc = r['country_code']
        if old_cc != new_cc:
            country_changes.append({'id': r['id'], 'fact_key': fk, 'old_country_code': old_cc, 'new_country_code': new_cc, 'label': (json.loads(r['extra_json'] or '{}').get('item') or json.loads(r['extra_json'] or '{}').get('title') or '')[:50]})
            conn.execute('UPDATE datapoint SET country_code=? WHERE id=?', (new_cc, r['id']))
            r['country_code'] = new_cc

    power_fixes = []
    for r in rows:
        if r['metric_id'] == 'os.supply.region.powerPrice':
            geo = (json.loads(r['extra_json'] or '{}').get('geo') or '')
            new_cc = geo if geo in COUNTRY_META else None
            new_el = 'country' if new_cc else 'region'
            if r['country_code'] != new_cc or r['entity_level'] != new_el:
                power_fixes.append({'id': r['id'], 'old_country_code': r['country_code'], 'new_country_code': new_cc, 'old_entity_level': r['entity_level'], 'new_entity_level': new_el})
                conn.execute('UPDATE datapoint SET country_code=?, entity_level=? WHERE id=?', (new_cc, new_el, r['id']))
                r['country_code'] = new_cc
                r['entity_level'] = new_el

    for fk, new_el in P.EL_FIX_BY_FACT.items():
        r = by_fk[fk]
        conn.execute('UPDATE datapoint SET entity_level=? WHERE id=?', (new_el, r['id']))
        r['entity_level'] = new_el

    # 2. 收集所有将写入事件的国家码，填充 country 维表（不引用未入库国家码）
    disp_by_fk = _load_disposition()

    # 3. 组装事件分组与事件元数据（先算完再插 country，保证事件 origin/affected 国家码都在 country 中）
    cap_rows = [r for r in rows if r['metric_id'] == 'os.supply.region.capImpact']
    q_event_rows = [r for r in rows if r['metric_id'] == 'os.supply.region.qualitative' and r['record_type'] == 'event']
    plan_rows = [r for r in rows if r['metric_id'] == 'os.supply.region.planCap']

    row_group_key = {}  # row id -> group primary fact_key
    for r in cap_rows:
        row_group_key[r['id']] = r['fact_key']
    for r in q_event_rows:
        row_group_key[r['id']] = r['fact_key']
    for r in plan_rows:
        pfk = r['fact_key']
        row_group_key[r['id']] = P.PLAN_TO_CAP_BY_FACT.get(pfk, pfk)
    for r in rows:
        if r['fact_key'] in P.EXTRA_MERGE_EVENT_BY_FACT:
            row_group_key[r['id']] = P.EXTRA_MERGE_EVENT_BY_FACT[r['fact_key']]

    groups = defaultdict(list)
    for r in rows:
        if r['id'] in row_group_key:
            groups[row_group_key[r['id']]].append(r)

    asset_by_code = {}
    seed_by_fk = {}
    for s in P.ASSET_SEEDS:
        asset_by_code[s['code']] = s
        for lfk in s['link_fks']:
            seed_by_fk[lfk] = s

    # 先确定每个事件的基础元数据与所用国家码
    planned_events = []
    used_codes = {'CN'}
    for gkey, members in groups.items():
        members_sorted = sorted(members, key=lambda x: (0 if x['metric_id'] == 'os.supply.region.capImpact' else 1, x['id']))
        primary = members_sorted[0]
        ex = json.loads(primary['extra_json'] or '{}')
        title = ex.get('item') or ex.get('title') or ex.get('project') or (primary['value_text'] if primary['value_text'] and len(str(primary['value_text'])) < 60 and 'metric_id' not in str(primary['value_text']) else None) or str(primary['fact_key'])

        ov = None
        for m in members_sorted:
            if m['fact_key'] in P.EVENT_OVERRIDE_BY_FACT:
                ov = P.EVENT_OVERRIDE_BY_FACT[m['fact_key']]
                break

        disp = disp_by_fk.get(primary['fact_key'], {})
        cat = (ov or {}).get('category') or disp.get('suggested_event_category') or _classify_qual_category(title)
        if cat == 'NO_VALUE':
            cat = _classify_qual_category(title)

        # 方向：仅物理供给类按数值正负/文本客观方向判定
        if (ov or {}).get('direction'):
            direction = ov['direction']
        elif cat == 'physical_supply':
            vals = [m['value'] for m in members_sorted if m['metric_id'] == 'os.supply.region.capImpact' and m['value'] is not None]
            if vals:
                s = round(sum(vals), 6)
                direction = 'cut' if s < 0 else ('restore' if s > 0 else 'neutral')
            elif any(k in title for k in ('停产', '减产', '削减', '关停', '受损', '维护')):
                direction = 'cut'
            elif any(k in title for k in ('复产', '重启', '恢复', '增产', '扩建', '新线')):
                direction = 'restore'
            else:
                direction = 'neutral'
        else:
            direction = 'neutral'

        jur = (ov or {}).get('jurisdiction_scope') or ('country' if primary['country_code'] else 'region')
        origin = (ov or {}).get('origin_country_code') if ov and 'origin_country_code' in ov else None
        if ov and 'affected_country_code' in ov:
            affected = ov['affected_country_code']
        else:
            affected = primary['country_code'] if jur == 'country' else None

        if origin:
            used_codes.add(origin)
        if affected:
            used_codes.add(affected)
        if primary['country_code']:
            used_codes.add(primary['country_code'])

        # 同组多行时取组内最早起点与最晚终点；无法解析日期的行以入库核对日落点并标 review
        parsed = [to_date_span_safe(m['period'], m['period_start'], m['period_end'], m['time_kind'], m['added_on']) for m in members_sorted]
        spans = [p[0] for p in parsed]
        sd = min(s[0] for s in spans)
        ed = max(s[1] for s in spans)
        prec = parsed[0][0][2]
        all_dated = all(p[1] for p in parsed)
        ev_status = 'active' if all_dated else 'review'
        ev_note = 'Phase 1 生成；吨数仅存 datapoint' if all_dated else f'period 原文含「{primary["period"]}」无确定日期，暂按核对日 {sd} 落点并标 review 待核'

        # 事件上 asset_id 只在 affected 非空且与某链接资产国一致时绑定，保证触发器恒通过
        ev_asset_code = None
        for m in members_sorted:
            s = seed_by_fk.get(m['fact_key'])
            if s and affected and s['country_code'] == affected:
                ev_asset_code = s['code']
                break

        planned_events.append({
            'event_key': ('EVT_INOLA' if any(m['id'] == 1496 for m in members_sorted) else 'SE_' + primary['fact_key']),
            'group_key': gkey,
            'region_code': primary['region_code'],
            'origin_country_code': origin,
            'affected_country_code': affected,
            'jurisdiction_scope': jur,
            'asset_code': ev_asset_code,
            'category': cat,
            'direction': direction,
            'title': title[:200],
            'start_date': sd,
            'end_date': ed,
            'date_precision': prec,
            'status': ev_status,
            'source_id': primary['source_id'],
            'asof': primary['period_end'] or primary['period'],
            'note': ev_note,
        })

    # country 维表 upsert（覆盖全部 datapoint.country_code 与事件国码，保证维表外键与中文名完整）
    used_codes.update(r['country_code'] for r in rows if r.get('country_code'))
    for cc in sorted(used_codes):
        assert cc in COUNTRY_META, f'缺少国家元数据: {cc}'
        zh, en, reg = COUNTRY_META[cc]
        conn.execute(
            """INSERT INTO country (code, name_zh, name_en, region_code, iai_reported, coverage_state, in_eu, usgs_name, sort, note)
               VALUES (?,?,?,?,0,NULL,?,?,0,?)
               ON CONFLICT(code) DO UPDATE SET name_zh=excluded.name_zh, name_en=excluded.name_en, region_code=excluded.region_code, in_eu=excluded.in_eu""",
            (cc, zh, en, reg, 1 if cc in EU_CODES else 0, zh, 'Phase 1 国家维表；IAI 单列标识待 Phase 2 按 IAI 报告国别表核对')
        )

    # asset upsert（source_id 取锚点行来源）
    for s in P.ASSET_SEEDS:
        ar = by_fk[s['anchor_fk']]
        assert ar, s['code']
        conn.execute(
            """INSERT INTO asset (code, country_code, name_zh, name_en, operator_label, asset_type, power_type, status, brief_zh, source_id, note)
               VALUES (?,?,?,?,?,?,?,?,?,?,?)
               ON CONFLICT(code) DO UPDATE SET country_code=excluded.country_code, name_zh=excluded.name_zh, name_en=excluded.name_en,
                 operator_label=excluded.operator_label, asset_type=excluded.asset_type, power_type=excluded.power_type,
                 status=excluded.status, brief_zh=excluded.brief_zh, source_id=excluded.source_id""",
            (s['code'], s['country_code'], s['name_zh'], s['name_en'], s['name_en'], s['asset_type'], s['power_type'], s['status'], s['brief_zh'], ar['source_id'], 'Phase 1 人工确认单厂/单项目资产')
        )
    asset_ids = {r[0]: r[1] for r in conn.execute('SELECT code, id FROM asset')}

    # supply_event upsert
    for ev in planned_events:
        acode = ev['asset_code']
        aid = asset_ids[acode] if acode else None
        if aid is not None and ev['affected_country_code']:
            assert conn.execute('SELECT country_code FROM asset WHERE id=?', (aid,)).fetchone()[0] == ev['affected_country_code']
        conn.execute(
            """INSERT INTO supply_event (event_key, region_code, origin_country_code, affected_country_code, jurisdiction_scope, asset_id,
                     category, direction, title, start_date, end_date, date_precision, status, source_id, locator_id, asof, note)
               VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,NULL,?,?)
               ON CONFLICT(event_key) DO UPDATE SET region_code=excluded.region_code, origin_country_code=excluded.origin_country_code,
                 affected_country_code=excluded.affected_country_code, jurisdiction_scope=excluded.jurisdiction_scope,
                 asset_id=excluded.asset_id, category=excluded.category, direction=excluded.direction, title=excluded.title,
                 start_date=excluded.start_date, end_date=excluded.end_date, date_precision=excluded.date_precision,
                 status=excluded.status, source_id=excluded.source_id, asof=excluded.asof, note=excluded.note""",
            (ev['event_key'], ev['region_code'], ev['origin_country_code'], ev['affected_country_code'], ev['jurisdiction_scope'],
             aid, ev['category'], ev['direction'], ev['title'], ev['start_date'], ev['end_date'], ev['date_precision'],
             ev['status'], ev['source_id'], ev['asof'], ev['note'])
        )
    ev_ids_by_gkey = {}
    for ev in planned_events:
        ev_ids_by_gkey[ev['group_key']] = conn.execute('SELECT id FROM supply_event WHERE event_key=?', (ev['event_key'],)).fetchone()[0]

    # region_module 默认槽位配置（'*' 通用默认骨架；各地区特殊挂载在 Phase 3 启用）
    default_slots = [
        ('*', 'kpi_1', 'kpi_iai_monthly', None, 1, 1),
        ('*', 'kpi_2', 'kpi_country_cap', None, 1, 2),
        ('*', 'kpi_3', 'kpi_idle_restart', None, 1, 3),
        ('*', 'kpi_4', 'kpi_realized_subset', None, 1, 4),
        ('*', 'energy', 'energy_three_forms', None, 1, 5),
        ('*', 'events', 'event_ledger_timeline', None, 1, 6),
        ('*', 'custom_1', 'region_specific_slot', None, 1, 7),
    ]
    for rm in default_slots:
        conn.execute(
            'INSERT INTO region_module (region_code, slot, module_key, payload_ref, enabled, sort) VALUES (?,?,?,?,?,?) '
            'ON CONFLICT(region_code, slot) DO UPDATE SET module_key=excluded.module_key, sort=excluded.sort',
            rm
        )

    # Phase 2 非数值展示模板种子入 region_module.payload_ref（导出器只读库、不再 Node eval JS 模板）
    tpl_seed_path = os.path.join(BASE, 'data', 'phase2_template_seed.json')
    if os.path.exists(tpl_seed_path):
        tpl_seed = json.load(open(tpl_seed_path, encoding='utf-8'))
        conn.execute(
            """INSERT INTO region_module (region_code, slot, module_key, payload_ref, enabled, sort)
               VALUES ('_tpl_overview', 'main', 'overview_template', ?, 1, 100)
               ON CONFLICT(region_code, slot) DO UPDATE SET payload_ref=excluded.payload_ref""",
            (json.dumps(tpl_seed['overview'], ensure_ascii=False),)
        )
        for slug, reg_tpl in tpl_seed['regions'].items():
            conn.execute(
                """INSERT INTO region_module (region_code, slot, module_key, payload_ref, enabled, sort)
                   VALUES ('_tpl_region', ?, 'region_template', ?, 1, 100)
                   ON CONFLICT(region_code, slot) DO UPDATE SET payload_ref=excluded.payload_ref""",
                (slug, json.dumps(reg_tpl, ensure_ascii=False))
            )

    # source_locator：用各地区 source_register.json 中真实已核 key_facts 填充（按精确 URL 匹配 source.id，不编造页码）
    import glob as _glob
    reg_loc_facts = {}
    for reg_file in sorted(_glob.glob(os.path.join(BASE, 'data', 'raw', '*', 'source_register.json'))):
        reg_name = os.path.basename(os.path.dirname(reg_file))
        reg_data = json.load(open(reg_file, encoding='utf-8'))
        for item in reg_data.get('sources', []):
            u = item.get('url')
            kf = item.get('key_facts') or []
            if isinstance(kf, str):
                kf = [kf]
            if not u or not kf:
                continue
            row_s = conn.execute('SELECT id FROM source WHERE url=?', (u,)).fetchall()
            for (sid,) in row_s:
                key = (sid, f'信源台账已核要点（{reg_name}）')
                lst = reg_loc_facts.setdefault(key, [])
                for fact in kf:
                    fact_s = str(fact)
                    if fact_s not in lst:
                        lst.append(fact_s)
    # 重建本模块负责的摘录行（幂等，杜绝旧未带地区标签行残留覆盖）
    conn.execute("DELETE FROM source_locator WHERE locator LIKE '信源台账已核要点%'")
    reg_loc_map = {k: '\n'.join(v) for k, v in reg_loc_facts.items()}
    for (sid, loc_label), quote_txt in reg_loc_map.items():
        conn.execute(
            """INSERT INTO source_locator (source_id, locator, quote, quote_zh)
               VALUES (?,?,?,NULL)
               ON CONFLICT(source_id, locator) DO UPDATE SET quote=excluded.quote""",
            (sid, loc_label, quote_txt)
        )

    # asset_alias（confirmed=1 仅限单厂绑定行中直接出现的字符串；其余多厂合成/集团字符串 confirmed=0）
    conn.execute('DELETE FROM asset_alias')
    alias_map = {}
    for lfk, s in seed_by_fk.items():
        r = by_fk[lfk]
        ex = json.loads(r['extra_json'] or '{}')
        for k in ('company', 'project'):
            raw = ex.get(k)
            if raw and isinstance(raw, str):
                alias_map[raw] = (asset_ids[s['code']], 1, '单厂/单项目行直接对应')
    all_company_strings = set()
    for r in rows:
        ex = json.loads(r['extra_json'] or '{}')
        for k in ('company', 'project'):
            v = ex.get(k)
            if v and isinstance(v, str):
                all_company_strings.add(v)
    for raw in sorted(all_company_strings):
        aid, conf, note = alias_map.get(raw, (None, 0, '国家汇总合成/多厂或跨行字符串，Phase 1 不静默绑定单厂'))
        conn.execute('INSERT INTO asset_alias (raw_text, candidate_asset_id, confirmed, reviewed_note) VALUES (?,?,?,?)', (raw, aid, conf, note))

    # datapoint event_id / asset_id / tonnage_kind / series_key 回填
    for r in rows:
        rid = r['id']
        fk = r['fact_key']
        gid = row_group_key.get(rid)
        eid = ev_ids_by_gkey[gid] if gid in ev_ids_by_gkey else None
        s = seed_by_fk.get(fk)
        aid = asset_ids[s['code']] if s else None
        tk = P.TONNAGE_KIND_BY_FACT.get(fk)
        if r['metric_id'] != 'os.supply.region.capImpact' or r['value'] is None:
            tk = None
        if aid is not None:
            assert r['country_code'] == conn.execute('SELECT country_code FROM asset WHERE id=?', (aid,)).fetchone()[0], (rid, r['country_code'], s['code'])
        series_key = r['series_key']
        if r['scope_basis'] in ('usgs_est', 'usgs_myb_est', 'usgs_myb_reported') and r['country_code']:
            prefix = 'usgs_cap:' if r['metric_id'] == 'os.supply.region.builtCap' else 'usgs_out:'
            m = re.search(r'20\d{2}', r['period'])
            yr = ('FY' + m.group(0)) if r['period'].startswith('FY') else (m.group(0) if m else r['period'])
            series_key = f'{prefix}{r["country_code"]}:{yr}'
        elif r['metric_id'] != 'os.supply.region.builtCap' or r['record_type'] != 'usgsCompare':
            series_key = None
        conn.execute('UPDATE datapoint SET event_id=?, asset_id=?, tonnage_kind=?, series_key=? WHERE id=?', (eid, aid, tk, series_key, rid))

    _install_triggers(conn)
    report = _verify_gates(conn, before_dp_cnt, before_cap_rows, before_sub28, cap_cols, country_changes, power_fixes)
    conn.row_factory = old_factory
    if write_report:
        out = os.path.join(BASE, 'data', 'phase1_migration_report.json')
        json.dump(report, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    return report


def _install_triggers(conn):
    tk_list = ','.join("'" + x + "'" for x in P.TONNAGE_KIND_VALUES)
    trigger_bodies = {
        'trg_p1_asset_country_ins': ('INSERT', 'datapoint', """
BEFORE INSERT ON datapoint
WHEN NEW.asset_id IS NOT NULL AND COALESCE((SELECT country_code FROM asset WHERE id=NEW.asset_id), '#MISSING_ASSET#') <> COALESCE(NEW.country_code, '#NULL_COUNTRY#')
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：datapoint.country_code 必须等于关联 asset 的厂址国（且不得为空）');
END"""),
        'trg_p1_asset_country_upd': ('UPDATE', 'datapoint', """
BEFORE UPDATE ON datapoint
WHEN NEW.asset_id IS NOT NULL AND COALESCE((SELECT country_code FROM asset WHERE id=NEW.asset_id), '#MISSING_ASSET#') <> COALESCE(NEW.country_code, '#NULL_COUNTRY#')
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：datapoint.country_code 必须等于关联 asset 的厂址国（且不得为空）');
END"""),
        'trg_p1_impact_tk_ins': ('INSERT', 'datapoint', f"""
BEFORE INSERT ON datapoint
WHEN (NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND (NEW.tonnage_kind IS NULL OR NEW.tonnage_kind NOT IN ({tk_list})))
  OR (NEW.metric_id='os.supply.region.planCap' AND NEW.tonnage_kind IS NOT NULL)
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：capImpact 带数值行必须填六类合法 tonnage_kind，planCap 行 tonnage_kind 必须留 NULL');
END"""),
        'trg_p1_impact_tk_upd': ('UPDATE', 'datapoint', f"""
BEFORE UPDATE ON datapoint
WHEN (NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND (NEW.tonnage_kind IS NULL OR NEW.tonnage_kind NOT IN ({tk_list})))
  OR (NEW.metric_id='os.supply.region.planCap' AND NEW.tonnage_kind IS NOT NULL)
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：capImpact 带数值行必须填六类合法 tonnage_kind，planCap 行 tonnage_kind 必须留 NULL');
END"""),
        'trg_p1_ownership_ton_ins': ('INSERT', 'datapoint', """
BEFORE INSERT ON datapoint
WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND NEW.event_id IS NOT NULL
 AND COALESCE((SELECT category FROM supply_event WHERE id=NEW.event_id), '') = 'ownership_business'
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：股权经营事件不改变物理产能，不得挂带数值的 capImpact 吨数行');
END"""),
        'trg_p1_ownership_ton_upd': ('UPDATE', 'datapoint', """
BEFORE UPDATE ON datapoint
WHEN NEW.metric_id='os.supply.region.capImpact' AND NEW.value IS NOT NULL AND NEW.event_id IS NOT NULL
 AND COALESCE((SELECT category FROM supply_event WHERE id=NEW.event_id), '') = 'ownership_business'
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：股权经营事件不改变物理产能，不得挂带数值的 capImpact 吨数行');
END"""),
        'trg_p1_group_global_cc_ins': ('INSERT', 'datapoint', """
BEFORE INSERT ON datapoint
WHEN NEW.metric_id LIKE 'os.supply.region.%' AND NEW.scope_basis IN ('group_global','global_total') AND NEW.country_code IS NOT NULL
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：跨国集团/全球口径行 country_code 必须为 NULL');
END"""),
        'trg_p1_group_global_cc_upd': ('UPDATE', 'datapoint', """
BEFORE UPDATE ON datapoint
WHEN NEW.metric_id LIKE 'os.supply.region.%' AND NEW.scope_basis IN ('group_global','global_total') AND NEW.country_code IS NOT NULL
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：跨国集团/全球口径行 country_code 必须为 NULL');
END"""),
        'trg_p1_se_dates_ins': ('INSERT', 'supply_event', """
BEFORE INSERT ON supply_event
WHEN length(NEW.start_date) <> 10 OR length(NEW.end_date) <> 10 OR NEW.end_date < NEW.start_date
  OR NEW.date_precision NOT IN ('day','month','quarter','year')
  OR (NEW.asset_id IS NOT NULL AND (NEW.affected_country_code IS NULL OR COALESCE((SELECT country_code FROM asset WHERE id=NEW.asset_id), '#MISSING#') <> NEW.affected_country_code))
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：事件日期区间不合法或事件厂址资产与受影响国不一致');
END"""),
        'trg_p1_se_dates_upd': ('UPDATE', 'supply_event', """
BEFORE UPDATE ON supply_event
WHEN length(NEW.start_date) <> 10 OR length(NEW.end_date) <> 10 OR NEW.end_date < NEW.start_date
  OR NEW.date_precision NOT IN ('day','month','quarter','year')
  OR (NEW.asset_id IS NOT NULL AND (NEW.affected_country_code IS NULL OR COALESCE((SELECT country_code FROM asset WHERE id=NEW.asset_id), '#MISSING#') <> NEW.affected_country_code))
BEGIN
  SELECT RAISE(ABORT, 'Phase1约束：事件日期区间不合法或事件厂址资产与受影响国不一致');
END"""),
    }
    for name, (ev, tbl, body) in trigger_bodies.items():
        conn.execute(f'DROP TRIGGER IF EXISTS {name}')
        conn.execute(f'CREATE TRIGGER {name} {body}')


def _verify_gates(conn, before_dp_cnt, before_cap_rows, before_sub28, cap_cols, country_changes, power_fixes):
    after_dp_cnt = conn.execute('SELECT COUNT(*) FROM datapoint').fetchone()[0]
    assert after_dp_cnt == before_dp_cnt, (before_dp_cnt, after_dp_cnt)

    after_cap_rows = [tuple(r) for r in conn.execute(f'SELECT {cap_cols} FROM datapoint WHERE metric_id=? ORDER BY id', ('os.supply.region.capImpact',))]
    assert len(before_cap_rows) == 52 and len(after_cap_rows) == 52
    assert before_cap_rows == after_cap_rows, 'capImpact 原有核心字段/value/fact_key/additivity_group/extra_json 发生变化！'

    after_sub28 = [tuple(r) for r in conn.execute('SELECT region_code, grp, display_subtotal, numeric_count, row_count, sum_value FROM v_os_cap_impact_summary ORDER BY region_code, grp')]
    assert after_sub28 == before_sub28 and len(after_sub28) == 28, '28 组小计等价锁失败！'

    # Phase 0 基线文件对拍（若存在）
    b28_path = os.path.join(PHASE0_DIR, 'baseline_cap_impact_28groups.json')
    if os.path.exists(b28_path):
        base_rows = json.load(open(b28_path, encoding='utf-8'))['rows']
        live = [dict(r) for r in conn.execute('SELECT region_code, grp, display_subtotal, numeric_count, row_count, sum_value FROM v_os_cap_impact_summary ORDER BY region_code, grp')]
        assert len(live) == len(base_rows) == 28
        bmap = {(b['region_code'], b['grp']): b for b in base_rows}
        lmap = {(l['region_code'], l['grp']): l for l in live}
        assert set(bmap) == set(lmap), '28 组键集合不一致'
        for key in bmap:
            b, l = bmap[key], lmap[key]
            for k in ('display_subtotal', 'numeric_count', 'row_count', 'sum_value'):
                assert b[k] == l[k], f'Phase0 28组基线不一致 {key} {k}: {b[k]} vs {l[k]}'

    assert conn.execute('PRAGMA foreign_key_check').fetchall() == []
    assert conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id LIKE 'os.supply.region.%'").fetchone()[0] == 280
    assert conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND tonnage_kind IS NOT NULL").fetchone()[0] == 23
    assert conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.planCap' AND tonnage_kind IS NOT NULL").fetchone()[0] == 0
    cur_cap_n, cur_cap_cc = conn.execute("SELECT COUNT(*), COUNT(DISTINCT country_code) FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND record_type='curCap' AND usable=1").fetchone()
    assert (cur_cap_n, cur_cap_cc) == (32, 32), (cur_cap_n, cur_cap_cc)
    usgs_pair_2025 = conn.execute("SELECT COUNT(*) FROM datapoint b JOIN datapoint o ON o.country_code=b.country_code AND o.scope_basis='usgs_est' AND o.period='2025' AND o.usable=1 WHERE b.metric_id='os.supply.region.builtCap' AND b.record_type='usgsCompare' AND substr(b.period,1,4)='2025' AND b.usable=1").fetchone()[0]
    assert usgs_pair_2025 == 11, usgs_pair_2025
    assert conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND value IS NULL AND tonnage_kind IS NOT NULL").fetchone()[0] == 0
    assert conn.execute("SELECT COUNT(*) FROM datapoint d JOIN asset a ON a.id=d.asset_id WHERE d.country_code <> a.country_code").fetchone()[0] == 0
    assert conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND value IS NOT NULL AND tonnage_kind='realized_delta'").fetchone()[0] == 2
    assert conn.execute("SELECT COUNT(*) FROM datapoint d JOIN source s ON s.id=d.source_id WHERE s.tier='secondary' AND d.usable=1").fetchone()[0] == 0
    for v in ('v_os_quality_gate', 'v_os_iai_vs_datapoint_check', 'v_os_iai_yoy_vs_datapoint_check'):
        assert conn.execute(f'SELECT COUNT(*) FROM {v}').fetchone()[0] == 0, v

    assert conn.execute('SELECT COUNT(*) FROM source_locator').fetchone()[0] >= 100, 'source_locator 应由真实信源台账播种'
    trig_count = conn.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='trigger' AND name LIKE 'trg_p1_%'").fetchone()[0]
    assert trig_count == 10, trig_count

    tk_stats = []
    for kind in P.TONNAGE_KIND_VALUES:
        r = conn.execute("SELECT COUNT(*), ROUND(SUM(value),4) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND tonnage_kind=?", (kind,)).fetchone()
        ids = [x[0] for x in conn.execute("SELECT id FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND tonnage_kind=? ORDER BY id", (kind,))]
        tk_stats.append({'tonnage_kind': kind, 'row_count': r[0], 'sum_value': r[1], 'ids': ids})
    null_cnt = conn.execute("SELECT COUNT(*) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND tonnage_kind IS NULL").fetchone()[0]
    tk_stats.append({'tonnage_kind': None, 'row_count': null_cnt, 'sum_value': None})

    # 检查修正后非主导国家-区域一致性
    mismatches = conn.execute("""
      SELECT d.id, d.country_code, d.region_code, c.region_code FROM datapoint d JOIN country c ON c.code=d.country_code
      WHERE d.metric_id LIKE 'os.supply.region.%' AND d.entity_level IN ('country','plant') AND d.country_code IS NOT NULL AND d.region_code IS NOT NULL AND d.region_code <> c.region_code
    """).fetchall()

    return {
        'phase': 'Phase 1 schema + backfill + paired triggers',
        'datapoint_total': after_dp_cnt,
        'region_280_rows': 280,
        'capImpact_rows': 52,
        'baseline_28groups_equivalent': True,
        'fk_violations': 0,
        'secondary_usable_violations': 0,
        'p1_triggers_installed': trig_count,
        'total_triggers': conn.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='trigger'").fetchone()[0],
        'views_count': conn.execute("SELECT COUNT(*) FROM sqlite_master WHERE type='view'").fetchone()[0],
        'country_rows': conn.execute('SELECT COUNT(*) FROM country').fetchone()[0],
        'asset_rows': conn.execute('SELECT COUNT(*) FROM asset').fetchone()[0],
        'asset_alias_rows': conn.execute('SELECT COUNT(*) FROM asset_alias').fetchone()[0],
        'asset_alias_confirmed': conn.execute('SELECT COUNT(*) FROM asset_alias WHERE confirmed=1').fetchone()[0],
        'region_module_rows': conn.execute('SELECT COUNT(*) FROM region_module').fetchone()[0],
        'usgs_2025_paired_countries': 11,
        'curCap_national_anchor_countries': 32,
        'supply_event_rows': conn.execute('SELECT COUNT(*) FROM supply_event').fetchone()[0],
        'datapoint_linked_asset': conn.execute('SELECT COUNT(*) FROM datapoint WHERE asset_id IS NOT NULL').fetchone()[0],
        'datapoint_linked_event': conn.execute('SELECT COUNT(*) FROM datapoint WHERE event_id IS NOT NULL').fetchone()[0],
        'datapoint_series_key_set': conn.execute('SELECT COUNT(*) FROM datapoint WHERE series_key IS NOT NULL').fetchone()[0],
        'source_locator_rows': conn.execute('SELECT COUNT(*) FROM source_locator').fetchone()[0],
        'tk_stats': tk_stats,
        'country_fix_count': len(country_changes),
        'country_fixes': country_changes,
        'power_price_fixes': power_fixes,
        'country_level_region_mismatch_rows': [list(x) for x in mismatches],
    }


def migrate_db_file(db_path, report_path=None):
    uri = 'file:' + db_path.replace(os.sep, '/') + '?mode=rw'
    conn = sqlite3.connect(uri, uri=True)
    try:
        conn.execute('PRAGMA foreign_keys = ON')
        before_views = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='view' ORDER BY name")]
        report = apply_phase1(conn, write_report=False)
        after_views = [r[0] for r in conn.execute("SELECT name FROM sqlite_master WHERE type='view' ORDER BY name")]
        assert set(before_views) <= set(after_views), 'Phase 1 不得删除既有视图'
        conn.commit()
        if report_path:
            json.dump(report, open(report_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        return report
    except Exception:
        conn.rollback()
        raise
    finally:
        conn.close()


def run_mutation_tests(db_path):
    """在 Temp 副本上对全部 5 对触发器做 INSERT 与 UPDATE 正反两向测试，绝不在正式库留测试数据。"""
    import shutil, tempfile
    results = []
    with tempfile.TemporaryDirectory(prefix='phase1_mut_') as td:
        copy_db = os.path.join(td, 'test_al.db')
        shutil.copy2(db_path, copy_db)
        conn = sqlite3.connect(copy_db)
        try:
            conn.execute('PRAGMA foreign_keys = ON')
            sid = conn.execute("SELECT id FROM source WHERE tier='primary' LIMIT 1").fetchone()[0]
            mid = 'os.supply.region.capImpact'
            aid_sk = conn.execute("SELECT id FROM asset WHERE code='SK_SLOVALCO'").fetchone()[0]
            e_own = conn.execute("SELECT id FROM supply_event WHERE category='ownership_business' LIMIT 1").fetchone()[0]
            dp_tk = conn.execute("SELECT id FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND value IS NOT NULL LIMIT 1").fetchone()[0]
            se1 = conn.execute('SELECT id, asset_id, affected_country_code FROM supply_event WHERE id IS NOT NULL LIMIT 1').fetchone()[0]
            us_sid = conn.execute("SELECT id FROM source WHERE tier='primary' LIMIT 1").fetchone()[0]

            cases = []
            # 1. asset_country：错误国家码 / UPDATE 绕过 / 正例
            cases.append(('asset_country_ins_bad', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,asset_id,country_code) VALUES (?,?,1,'2099-01','t','official',1,'2026-12-29',?,'US')", (mid, sid, aid_sk), True))
            cases.append(('asset_country_ins_ok', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,asset_id,country_code,tonnage_kind) VALUES (?,?,1,'2099-01','t','official',1,'2026-12-29',?,'SK','realized_delta')", (mid, sid, aid_sk), False))
            cases.append(('asset_country_upd_ok', "UPDATE datapoint SET tonnage_kind='ongoing_nominal' WHERE id=?", (dp_tk,), False))
            cases.append(('asset_country_upd_bad2', "UPDATE datapoint SET asset_id=?, country_code='US' WHERE id=?", (aid_sk, dp_tk), True))
            # 2. impact_tk：漏填 / 非法值 / UPDATE 置 NULL / planCap 填值 / 正例
            cases.append(('impact_tk_ins_null', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on) VALUES (?,?,1,'2099-01','t','official',1,'2026-12-29')", (mid, sid), True))
            cases.append(('impact_tk_ins_bad_enum', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,tonnage_kind) VALUES (?,?,1,'2099-01','t','official',1,'2026-12-29','bogus')", (mid, sid), True))
            cases.append(('impact_tk_upd_null', "UPDATE datapoint SET tonnage_kind=NULL WHERE id=?", (dp_tk,), True))
            plan_id = conn.execute("SELECT id FROM datapoint WHERE metric_id='os.supply.region.planCap' LIMIT 1").fetchone()[0]
            cases.append(('impact_tk_upd_plancap', "UPDATE datapoint SET tonnage_kind='realized_delta' WHERE id=?", (plan_id,), True))
            # 3. ownership 禁吨数
            cases.append(('ownership_ton_ins', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,tonnage_kind,event_id) VALUES (?,?,1,'2099-01','t','official',1,'2026-12-29','realized_delta',?)", (mid, sid, e_own), True))
            cases.append(('ownership_ton_upd_link', "UPDATE datapoint SET event_id=?, tonnage_kind='realized_delta' WHERE id=?", (e_own, dp_tk), True))
            # 4. group_global 禁国码
            cases.append(('group_global_ins', "INSERT INTO datapoint (metric_id,source_id,value,period,caliber,origin,usable,added_on,scope_basis,country_code) VALUES ('os.supply.region.qualitative',?,'','2099-01','t','official',1,'2026-12-29','group_global','US')", (sid,), True))
            cases.append(('group_global_upd', "UPDATE datapoint SET scope_basis='group_global' WHERE id=?", (dp_tk,), True))
            # 5. supply_event 日期与资产-受影响国
            cases.append(('se_dates_ins_bad', "INSERT INTO supply_event (event_key,origin_country_code,jurisdiction_scope,category,direction,title,start_date,end_date,date_precision,source_id) VALUES ('mut_bad_1','US','country','physical_supply','cut','t','2026-09-30','2026-07-01','quarter',?)", (sid,), True))
            se_id = conn.execute('SELECT id FROM supply_event LIMIT 1').fetchone()[0]
            cases.append(('se_dates_upd_bad_prec', "UPDATE supply_event SET date_precision='quarter', start_date='2026-01-01', end_date='2026-01-15' WHERE id=?", (se_id,), False))
            cases.append(('se_asset_affected_mismatch_upd', "UPDATE supply_event SET asset_id=?, affected_country_code='CA' WHERE id=?", (aid_sk, se_id), True))

            for name, sql, params, expect_block in cases:
                conn.execute('SAVEPOINT sp_case')
                try:
                    conn.execute(sql, params)
                    blocked = False
                    err = None
                except sqlite3.IntegrityError as e:
                    blocked = True
                    err = str(e)
                finally:
                    conn.execute('ROLLBACK TO sp_case')
                    conn.execute('RELEASE sp_case')
                if expect_block is True:
                    ok = blocked
                elif expect_block is False:
                    ok = not blocked
                else:
                    ok = True
                results.append({'case': name, 'blocked': blocked, 'ok': ok, 'err': err})
                if not ok:
                    raise AssertionError(f'变异测试失败: {name} blocked={blocked} err={err}')
        finally:
            conn.close()
    return results


if __name__ == '__main__':
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument('--db', default=os.path.join(BASE, 'al.db'))
    ap.add_argument('--report', default=os.path.join(BASE, 'data', 'phase1_migration_report.json'))
    ap.add_argument('--with-mutation-tests', action='store_true')
    args = ap.parse_args()
    rep = migrate_db_file(args.db, args.report)
    print(json.dumps({k: v for k, v in rep.items() if k not in ('country_fixes', 'power_price_fixes')}, ensure_ascii=False, indent=2))
    if args.with_mutation_tests:
        mres = run_mutation_tests(args.db)
        print('mutation tests passed:', sum(1 for r in mres if r['ok']), '/', len(mres))
        out_mut = os.path.join(BASE, 'data', 'phase1_mutation_tests.json')
        json.dump(mres, open(out_mut, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
