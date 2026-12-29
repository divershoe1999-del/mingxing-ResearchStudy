# -*- coding: utf-8 -*-
"""用真实 Microsoft Edge headless 渲染海外页面并截图（file:// 纯静态双击等价场景），另测浏览器级切回 region.js 回滚。"""
import glob
import json
import os
import re
import shutil
import subprocess
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(BASE, 'web')
OUT_DIR = os.path.join(BASE, 'data', 'phase3_screenshots')
SLUGS = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']


def find_edge():
    for p in [
        r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
        r'C:\Program Files\Microsoft\Edge\Application\msedge.exe',
    ]:
        if os.path.exists(p):
            return p
    w = shutil.which('msedge')
    if w:
        return w
    raise RuntimeError('未找到 Microsoft Edge 可执行文件')


def run_edge_dump(edge, file_path):
    uri = 'file:///' + file_path.replace(os.sep, '/')
    r = subprocess.run(
        [edge, '--headless=new', '--disable-gpu', '--no-first-run', '--disable-extensions', '--virtual-time-budget=4000', '--dump-dom', uri],
        capture_output=True, timeout=60,
    )
    out = r.stdout.decode('utf-8', errors='ignore')
    i, j = out.find('<html'), out.rfind('</html>')
    if i >= 0 and j > i:
        return out[i:j + 7]
    raise RuntimeError('Edge dump-dom 未返回完整 HTML: ' + out[:300])


def body_no_script(html):
    h = re.sub(r'<script[\s\S]*?</script>', '', html)
    return h


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    edge = find_edge()
    report = {'edgeBinary': edge, 'pages': {}, 'browserRollbackTest': {}}

    for slug in SLUGS:
        dom = run_edge_dump(edge, os.path.join(WEB, 'os', slug + '.html'))
        b = body_no_script(dom)
        assert 'data-renderer="region_v2"' in dom, slug + ' 未由 region_v2 渲染'
        assert '骨架待填' not in b, slug + ' 渲染后仍有骨架待填'
        assert 'NaN' not in b and 'undefined' not in b and '[object Object]' not in b, slug + ' 渲染后含异常字符串'
        # 影响账 tbody 恰好 6 行
        m = re.search(r'<table[^>]*id="tblCapPolicy"[^>]*>.*?<tbody>([\s\S]*?)</tbody>', dom)
        assert m, slug + ' 未找到 tblCapPolicy tbody'
        tr_n = len(re.findall(r'<tr[^>]*>', m.group(1)))
        assert tr_n == 6, (slug, tr_n)
        report['pages'][slug] = {'renderer': 'region_v2', 'impactBodyRows': tr_n, 'hasSixKindText': ('当期已兑现增减' in b)}

    # 总览页检查（保留内联脚本剥离后正文检查）
    dom_os = run_edge_dump(edge, os.path.join(WEB, 'os.html'))
    b_os = body_no_script(dom_os)
    assert 'tblContrib' in dom_os and '区域供给贡献事件台账' in b_os
    assert 'NaN' not in b_os and '骨架待填' not in b_os
    report['overviewContribTableRendered'] = ('tblContrib' in dom_os and '<td' in re.search(r'id="tblContrib"[\s\S]*?</tbody>', dom_os).group(0))

    # 浏览器级回滚：复制完整 web/ 到临时目录，把 7 个子页 script 改回 region.js，用 Edge 渲染
    td = tempfile.mkdtemp(prefix='p3edge_rb_')
    try:
        web_copy = os.path.join(td, 'web')
        shutil.copytree(WEB, web_copy)
        for slug in SLUGS:
            p = os.path.join(web_copy, 'os', slug + '.html')
            h = open(p, encoding='utf-8').read().replace('<script src="region_v2.js"></script>', '<script src="region.js"></script>')
            open(p, 'w', encoding='utf-8').write(h)
            dom_rb = run_edge_dump(edge, p)
            assert 'data-renderer="region_v2"' not in dom_rb, slug + ' 回滚后仍由 v2 渲染'
            rb_b = body_no_script(dom_rb)
            assert 'NaN' not in rb_b and 'undefined' not in rb_b and '骨架待填' not in rb_b
            import sqlite3
            m_rb = re.search(r'<table[^>]*id="tblCapPolicy"[^>]*>.*?<tbody>([\s\S]*?)</tbody>', dom_rb)
            assert m_rb and len(re.findall(r'<tr[^>]*>', m_rb.group(1))) >= 6, slug + ' 回滚后 tblCapPolicy tbody 行不足（旧渲染器未真正运行）'
            import html as _html
            got_subs = []
            for tr in re.findall(r'<tr[^>]*>([\s\S]*?)</tr>', m_rb.group(1)):
                cells = [_html.unescape(re.sub(r'<[^>]+>', '', x)).strip() for x in re.findall(r'<td[^>]*>([\s\S]*?)</td>', tr)]
                if cells and cells[0] == '小计':
                    got_subs.append((cells[1], cells[3]))
            c_ro = sqlite3.connect('file:' + os.path.join(BASE, 'al.db').replace(os.sep, '/') + '?mode=ro', uri=True)
            sql_subs = c_ro.execute('SELECT grp, display_subtotal FROM v_os_cap_impact_summary WHERE region_code=? ORDER BY first_id', (slug,)).fetchall()
            c_ro.close()
            assert got_subs == sql_subs, (slug, '回滚后小计与 SQL 逐行不符', got_subs[:3], sql_subs[:3])
            report['browserRollbackTest'][slug] = {'scriptSwitchedBackTo': 'region.js', 'edgeRenderOk': True}

        # 回滚一页再切回 v2 也测（模拟逐页灰度混存期：europe 用旧版、gcc 用 v2，互不影响）
        p_eu = os.path.join(web_copy, 'os', 'europe.html')
        h_eu = open(p_eu, encoding='utf-8').read().replace('<script src="region.js"></script>', '<script src="region_v2.js"></script>')
        open(p_eu, 'w', encoding='utf-8').write(h_eu)
        dom_eu_v2 = run_edge_dump(edge, p_eu)
        dom_gcc_rb = run_edge_dump(edge, os.path.join(web_copy, 'os', 'gcc.html'))
        assert 'data-renderer="region_v2"' in dom_eu_v2 and 'data-renderer="region_v2"' not in dom_gcc_rb
        report['mixedGrayStateEurV2GccLegacyOk'] = True
    finally:
        shutil.rmtree(td, ignore_errors=True)

    # 截图三个代表页面（真实版式供审阅）
    shot_slugs = {'europe': 'europe_v2.png', 'gcc': 'gcc_v2.png', 'africa': 'africa_v2_myb.png', 'os_overview': 'overview.png'}
    for name, fn in shot_slugs.items():
        target_html = os.path.join(WEB, 'os.html') if name == 'os_overview' else os.path.join(WEB, 'os', name + '.html')
        uri = 'file:///' + target_html.replace(os.sep, '/')
        shot_path = os.path.join(OUT_DIR, fn)
        subprocess.run(
            [edge, '--headless=new', '--disable-gpu', '--no-first-run', '--hide-scrollbars', '--window-size=1440,3200',
             '--virtual-time-budget=4000', '--screenshot=' + shot_path, uri],
            capture_output=True, timeout=60,
        )
        assert os.path.exists(shot_path) and os.path.getsize(shot_path) > 10000, fn + ' 截图失败'

    out_json = os.path.join(BASE, 'data', 'phase3_edge_headless_verification.json')
    json.dump(report, open(out_json, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('EDGE HEADLESS VERIFICATION & ROLLBACK PASSED')
    print(json.dumps(report, ensure_ascii=False))


if __name__ == '__main__':
    main()
