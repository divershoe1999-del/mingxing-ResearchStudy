# -*- coding: utf-8 -*-
"""海外地区子页复核修订公共工具（北美洲 / 非洲 / 大洋洲复核专用，2026-12-28）。

纪律：
1. 台账 URL 与页面实际引用 URL 严格一一相等，全部 tier='primary' 且 pub_date 非空；
2. 只替换 regions.js 中目标区键，其余六区从磁盘现读后逐键比对严格不变；
3. 图表、图例、文本键与落库映射按 region.js / build_db.py 实际逻辑做前置断言，提前拦截空图例、假文本键、重复落库。
"""
import csv
import glob
import json
import os
import re
import shutil
import subprocess
import tempfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REGIONS_JS = os.path.join(ROOT, 'web', 'os', 'data', 'regions.js')
IAI_CSV = os.path.join(ROOT, 'data', 'raw', 'iai', 'IAI_primary_aluminium_all_data.csv')
PLAN_KIND_COLOR = {'done': '#0d9488', 'ongoing': '#0284c7', 'cond': '#d97706'}


def load_iai_series(col_name):
    """从 IAI 官方 CSV 读 2024-01 起月度值（kt），返回 23 个月 monthly 列表与年度/累计合计。"""
    vals = {}
    with open(IAI_CSV, encoding='utf-8-sig', newline='') as f:
        for row in csv.DictReader(f, delimiter=';'):
            if row.get('Row') != 'Data':
                continue
            per = row['Period from'][:7]
            v = row.get(col_name, '').strip()
            if v and per >= '2024-01':
                vals[per] = float(v)
    months = [f'2025-{m:02d}' for m in range(1, 13)] + [f'2026-{m:02d}' for m in range(1, 12)]
    monthly = []
    for p in months:
        y, m = int(p[:4]), int(p[5:])
        prev_p = f'{y - 1}-{m:02d}'
        assert p in vals and prev_p in vals, f'IAI 缺月 {p} 或 {prev_p} ({col_name})'
        kt, prev = vals[p], vals[prev_p]
        monthly.append({'period': p, 'v': round(kt / 10.0, 2), 'yoy': round((kt / prev - 1.0) * 100.0, 1)})
    sums = {
        '2024': sum(vals[f'2024-{m:02d}'] for m in range(1, 13)),
        '2025': sum(vals[f'2025-{m:02d}'] for m in range(1, 13)),
        '25_11': sum(vals[f'2025-{m:02d}'] for m in range(1, 12)),
        '26_11': sum(vals[f'2026-{m:02d}'] for m in range(1, 12)),
        '2026_11': vals['2026-11'],
        '2025_11': vals['2025-11'],
    }
    return monthly, sums, vals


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


def expected_db_count(R):
    exp = 0
    for r in R.get('curCap', []):
        n = (1 if r.get('builtNum') is not None else 0) + (1 if r.get('opNum') is not None else 0)
        exp += n if n > 0 else 1
    exp += len(R.get('curOut', []))
    exp += sum(1 for u in R.get('usgsCompare', []) if u.get('url'))
    exp += len(R.get('planCap', [])) + len(R.get('planOut', [])) + len(R.get('progressBars', []))
    exp += len(R.get('capPolicy', [])) + len(R.get('events', []))
    return exp


def group_sums(rows):
    order, sums, cnts = [], {}, {}
    for r in rows:
        g = r['group']
        if g not in sums:
            order.append(g)
            sums[g], cnts[g] = 0.0, 0
        if isinstance(r.get('capNum'), (int, float)):
            sums[g] += r['capNum']
            cnts[g] += 1
    res = {}
    for g in order:
        if cnts[g] == 0:
            res[g] = None
        else:
            v = round(sums[g], 4)
            res[g] = int(v) if float(v).is_integer() else v
    return res


def clear_legend(s, lid):
    new_s, n = re.subn(r'<div class="legend" id="' + re.escape(lid) + r'">.*?</div>',
                       f'<div class="legend" id="{lid}"></div>', s, flags=re.S)
    assert n == 1, f'清空图例 {lid} 匹配次数异常: {n}'
    return new_s


def apply_html_static(reg_key, replacements, clear_legend_ids=()):
    html_path = os.path.join(ROOT, 'web', 'os', f'{reg_key}.html')
    s = open(html_path, encoding='utf-8').read()
    for old, new in replacements:
        if s.count(old) == 0 and s.count(new) >= 1:
            continue  # 幂等：上次已替换过
        assert s.count(old) == 1, f'{html_path} 静态替换目标不唯一或不存在（{s.count(old)} 次）：{old[:70]}'
        s = s.replace(old, new)
    for lid in clear_legend_ids:
        s = clear_legend(s, lid)
    with open(html_path, 'w', encoding='utf-8') as f:
        f.write(s)
    # 断言不再有任何「欧洲」残留（导航栏「欧洲」链接文字除外——那是去欧洲页的合法导航）
    nav_clean = re.sub(r'<a href="europe\.html"[^>]*>欧洲</a>', '', s)
    assert '欧洲' not in nav_clean, f'{reg_key}.html 仍残留「欧洲」字样'
    print(f'{reg_key}.html 静态标题/导语/aria-label 已清理，无欧洲模板残留。')


def make_source(key, org, title, pub_date, url, access_way, key_facts, caliber_risk):
    assert pub_date and str(pub_date).strip(), f'pub_date 为空: {key}'
    return {
        'key': key, 'org': org, 'title': title, 'pub_date': str(pub_date),
        'url': url, 'access_way': access_way, 'tier': 'primary',
        'key_facts': list(key_facts), 'caliber_risk': caliber_risk,
    }


def finalize_review(reg_key, R, SOURCES, corrections_md, extra_checks=None, expected_sums=None):
    # region.js 以 textContent 纯文本渲染列表与卡片，去掉 Markdown 加粗符号避免页面出现字面 ** 号
    def strip_md(obj):
        if isinstance(obj, str):
            return obj.replace('**', '')
        if isinstance(obj, dict):
            return {k: strip_md(v) for k, v in obj.items()}
        if isinstance(obj, list):
            return [strip_md(v) for v in obj]
        return obj
    R = strip_md(R)
    # ---- 1. 台账与页面 URL 严格对齐、全部 primary ----
    reg_urls = [s['url'] for s in SOURCES]
    assert len(reg_urls) == len(set(reg_urls)), 'SOURCES 存在重复 URL'
    assert all(s['tier'] == 'primary' for s in SOURCES)
    assert all(s.get('pub_date') and s.get('key_facts') and s.get('access_way') for s in SOURCES)
    used_urls = set()
    collect_urls(R, used_urls)
    assert used_urls == set(reg_urls), f'URL 不一致：页面多出 {used_urls - set(reg_urls)}；台账多余 {set(reg_urls) - used_urls}'

    for other_path in glob.glob(os.path.join(ROOT, 'data', 'raw', '*', 'source_register.json')):
        other = json.load(open(other_path, encoding='utf-8'))
        for s in other.get('sources', []):
            if s['url'] in used_urls:
                assert s.get('tier', 'primary') == 'primary', f'共享 URL 在其他台账非 primary: {other_path} {s["url"]}'

    # ---- 2. texts 键名必须对应 HTML 真实存在的 id（防止假键导致欧洲模板标题真显示） ----
    html = open(os.path.join(ROOT, 'web', 'os', f'{reg_key}.html'), encoding='utf-8').read()
    html_ids = set(re.findall(r'id="([^"]+)"', html))
    fake_text_keys = set(R['texts'].keys()) - html_ids
    assert not fake_text_keys, f'texts 含 HTML 不存在的假 id 键: {fake_text_keys}'
    assert 'powerLegend' not in R['texts'], '不要在 texts 里写 powerLegend（由 progressBars 自动生成）'
    assert not R.get('powerPrices'), '非欧洲区不应有 powerPrices（会误落 Eurostat 电价）'

    # ---- 3. 产能色段与图例一致性 ----
    segs = R.get('capSegments', [])
    seg_keys = [s['k'] for s in segs]
    assert len(seg_keys) == len(set(seg_keys)), 'capSegments 键重复'
    for s in segs:
        assert any(r.get(s['k'], 0) > 0 for r in R['curCap']), f'色段 {s["k"]} 全为 0 却列进图例'
    for r in R['curCap']:
        used = sum(r.get(k, 0) or 0 for k in seg_keys)
        if r.get('builtNum') is None:
            assert used == 0, '无 builtNum 的定性行不应有色段数值'
        else:
            assert used <= r['builtNum'] + 0.051, f'{r["country"]} 色段和超过柱长'
        assert all(w not in r['status'] for w in ('绿段', '蓝段', '橙段', '灰段')), 'status 不要用文字描述颜色，交给图例'

    # ---- 4. 规划图与比例图图例精确对应（无空图例、不超 3 条比例条） ----
    bar_colors = [PLAN_KIND_COLOR[b['kind']] for b in R.get('planBars', [])]
    leg_colors = [it['color'] for it in R.get('planLegend', [])]
    assert sorted(bar_colors) == sorted(leg_colors), f'planLegend 与 planBars 颜色不一一对应: {bar_colors} vs {leg_colors}'
    for b in R.get('planBars', []):
        short_lbl = b['label'].split('（')[0]
        w_units = sum(2 if ord(ch) > 0x2E80 else 1 for ch in short_lbl)
        assert w_units <= 28, f'规划图左标签过长可能越界: {short_lbl}'
    assert len(R.get('progressBars', [])) <= 3, 'progressBars 最多 3 条（防第 4 条撞横轴）'
    assert len(set(p.get('color') for p in R['progressBars'])) == len(R['progressBars']), 'progressBars 颜色应互异'
    if R.get('usgsCompare'):
        assert not R.get('usgsNa'), '有 usgsCompare 数据行时不需要 usgsNa'
        assert not any(r.get('pkey', '') == '2025e' for r in R['curOut']), 'curOut 不应再放 2025e USGS 产量（会与 usgsCompare 重复落库）'
    else:
        usgs_na = R.get('usgsNa', '')
        assert 0 < len(usgs_na) <= 38, f'usgsNa 单行显示需控制在 38 字内: {len(usgs_na)}'

    # ---- 5. 明细表落库字段完整性与影响表分组小计 ----
    assert all(isinstance(r.get('num'), (int, float)) for r in R['curOut']), 'curOut 存在空 num'
    assert all(r.get('pkey') and r.get('ptype') and r.get('caliber') for r in R['curOut']), 'curOut 缺 pkey/ptype/caliber'
    seen_out = set()
    for r in R['curOut']:
        k = (r['metric'], r['pkey'], r['period'])
        assert k not in seen_out, f'curOut 重复行: {k}'
        seen_out.add(k)
    assert all(r['capNum'] is None or isinstance(r['capNum'], (int, float)) for r in R['capPolicy'])
    gs = group_sums(R['capPolicy'])
    if expected_sums is not None:
        assert gs == expected_sums, f'影响表分组小计不符预期: {gs} != {expected_sums}'

    if extra_checks:
        extra_checks(R)

    print(f'[{reg_key}] 前置断言全部通过：URL {len(used_urls)} 个全 primary 且与台账一一对应；影响表分组小计 = {gs}')

    # ---- 6. 只替换 regions.js 目标区键，其余严格不变 ----
    node_bin = shutil.which('node.cmd') or shutil.which('node')
    raw_text = open(REGIONS_JS, encoding='utf-8').read()
    idx_marker = raw_text.index('window.OS_REGIONS = {')
    head = raw_text[:idx_marker]
    tail_pos = raw_text.rfind('};')
    assert tail_pos > idx_marker
    tail = raw_text[tail_pos + 1:]

    with tempfile.TemporaryDirectory(dir=os.path.join(ROOT, 'data', 'raw')) as td:
        reader_js = os.path.join(td, 'read.js')
        with open(reader_js, 'w', encoding='utf-8') as f:
            f.write("const fs=require('fs'); global.window={}; eval(fs.readFileSync(process.argv[2],'utf8')); "
                    "fs.writeFileSync(process.argv[3], JSON.stringify(window.OS_REGIONS),'utf8');\n")
        dump_before = os.path.join(td, 'before.json')
        subprocess.run(['cmd.exe', '/c', node_bin, reader_js, REGIONS_JS, dump_before], check=True, capture_output=True)
        all_regions = json.load(open(dump_before, encoding='utf-8'))
        before_other = {k: v for k, v in all_regions.items() if k != reg_key}
        all_regions[reg_key] = R
        out_json = os.path.join(td, 'out.json')
        with open(out_json, 'w', encoding='utf-8') as f:
            json.dump(all_regions, f, ensure_ascii=False, indent=2)
        new_text = head + 'window.OS_REGIONS = ' + open(out_json, encoding='utf-8').read() + tail
        with open(REGIONS_JS, 'w', encoding='utf-8') as f:
            f.write(new_text)
        dump_after = os.path.join(td, 'after.json')
        subprocess.run(['cmd.exe', '/c', node_bin, reader_js, REGIONS_JS, dump_after], check=True, capture_output=True)
        after_all = json.load(open(dump_after, encoding='utf-8'))
        assert after_all[reg_key] == R
        for k, v in before_other.items():
            assert after_all[k] == v, f'非目标地区 {k} 被改动！'
        print(f'regions.js 仅更新 {reg_key}；其余 {len(before_other)} 区逐键比对完全不变。')

    # ---- 7. 写台账与摘录 ----
    raw_dir = os.path.join(ROOT, 'data', 'raw', reg_key)
    os.makedirs(raw_dir, exist_ok=True)
    payload = {
        'region': reg_key,
        'generated_on': '2026-12-28',
        'scope': f'{R["name"]}（{reg_key}）子页复核修订版一手信源台账（与 regions.js 引用 URL 一一对应）',
        'storage_policy': '链接追溯模式：本地不保留大体积 PDF/HTML 原件，只保留官方原文链接、来源元数据与关键数值摘录；全部 tier=primary。',
        'sources': SOURCES,
    }
    with open(os.path.join(raw_dir, 'source_register.json'), 'w', encoding='utf-8') as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    lines = [
        f'# {R["name"]}（{reg_key}）一手信源核验摘录与台账（2026-12-28 复核修订版）',
        '',
        f'- 复核方式：在 Hy 初稿基础上独立重核一手原文，修订脚本为 `scripts/build_{reg_key}_review.py`（Hy 原脚本保留未动）。',
        f'- 存储纪律：本地不保存大体积 PDF/HTML 原件，只保留官方链接、元数据、页码/表名定位与关键原文句；本表 {len(SOURCES)} 个 URL 与 `regions.js` 中 `{reg_key}` 实际引用 URL **严格一一相等**，全部 `tier=primary`，无二手数值落库。',
        '- 追溯方式：点击页面图下核对表「打开原文」、影响表「原文链接」、事件卡「原文链接」或底部来源墙标签即可在线打开官方原文；数据库 `source.url` 与之一致。',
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
    lines += ['## 二、本次复核纠正/补充 Hy 初稿的关键事项对照', ''] + [f'{i}. {c}' for i, c in enumerate(corrections_md, 1)] + ['']
    with open(os.path.join(raw_dir, 'verified_web_excerpts.md'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    exp_n = expected_db_count(R)
    print(f'已写 source_register.json 与 verified_web_excerpts.md；预期 [reg:{reg_key}] 落库条数 = {exp_n}')
    return exp_n, gs
