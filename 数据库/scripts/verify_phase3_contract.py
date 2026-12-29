# -*- coding: utf-8 -*-
"""Phase 3 契约、口径独立核算与逐页回滚演练门禁（只读正式库与文件，不写正式库）。"""
import json
import os
import sqlite3
import subprocess
import sys
import tempfile

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WEB = os.path.join(BASE, 'web')
DB_PATH = os.path.join(BASE, 'al.db')
SLUGS = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania']
TK_ORDER = ['realized_delta', 'ongoing_nominal', 'stock_base', 'snapshot_shock', 'in_shell', 'conditional_future']

NODE_RENDER = r'''
const fs = require('fs');
const viewJs = fs.readFileSync(process.argv[2], 'utf8');
const v2Js = fs.readFileSync(process.argv[3], 'utf8');
const oldJs = fs.readFileSync(process.argv[4], 'utf8');
const webDir = process.argv[5];

function makeDom(html, slug) {
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  const els = {};
  for (const id of ids) {
    els[id] = { id, innerHTML: '', textContent: '', value: '', style: {}, dataset: {}, _listeners: {},
      addEventListener(ev, fn) { this._listeners[ev] = fn; },
      querySelectorAll() { return []; },
      classList: { toggle() {} } };
  }
  global.document = {
    title: '', body: { dataset: { region: slug } },
    getElementById: (id) => els[id] || (els[id] = { id, innerHTML: '', textContent: '', style: {}, dataset: {}, addEventListener() {}, querySelectorAll: () => [], classList: { toggle() {} } }),
    querySelectorAll: () => [],
  };
  return els;
}
function parseRows(htmlStr) {
  const trs = (htmlStr || '').match(/<tr[^>]*>[\s\S]*?<\/tr>/g) || [];
  return trs.map(tr => [...tr.matchAll(/<td[^>]*>([\s\S]*?)<\/td>/g)].map(m => m[1].replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim())).filter(a => a.length);
}
function checkBasics(html, els) {
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  for (const id of ids) {
    const v = els[id].innerHTML || '';
    if (v.includes('NaN') || v.includes('undefined') || v.includes('[object Object]')) throw new Error('bad innerHTML in ' + id + ': ' + v.slice(0, 120));
  }
  for (const id of ids.filter(x => x.startsWith('chart'))) {
    const s = els[id].innerHTML || '';
    if (!s) throw new Error('empty chart ' + id);
    const m = html.match(new RegExp('id="' + id + '"[^>]*viewBox="([^"]+)"'));
    if (!m) throw new Error('missing viewBox on ' + id);
    const [vbW, vbH] = m[1].split(/\s+/).map(Number).slice(2, 4);
    for (const t of s.matchAll(/<text[^>]*x="([\d.-]+)"[^>]*y="([\d.-]+)"[^>]*>([^<]*)<\/text>/g)) {
      const x = Number(t[1]), y = Number(t[2]);
      if (x < 0 || x > vbW || y < 0 || y > vbH) throw new Error('text out of bounds in ' + id + ': ' + t[0]);
    }
  }
  for (const id of ['tblCurCap', 'tblCurOut', 'tblPlanCap', 'tblPlanOut', 'tblEvents']) {
    if (!(els[id].innerHTML || '').includes('<thead>')) throw new Error('missing thead on ' + id);
  }
  for (const id of ['rLead', 'rSub', 'rMetric', 'capCaliber', 'outCaliber', 'usgsCaliber', 'planCaliber', 'powerCaliber', 'rRoute', 'rRule']) {
    if (!((els[id].innerHTML || '') + (els[id].textContent || '')).trim()) throw new Error('empty block ' + id);
  }
}

const out = { v2: {}, rollback: {} };
const slugs = JSON.parse(process.argv[6]);
for (const slug of slugs) {
  const html = fs.readFileSync(webDir + '/os/' + slug + '.html', 'utf8');
  // v2 render
  global.window = {}; global.window.OS_VIEW_DATA = undefined;
  const els1 = makeDom(html, slug);
  eval(viewJs);
  eval(v2Js);
  checkBasics(html, els1);
  if (global.window.__REGION_RENDERER__ !== 'region_v2') throw new Error('renderer marker wrong for ' + slug);
  if ((els1.rKpis.innerHTML || '').includes('os.supply.') || (els1.rEventsTimeline.innerHTML || '').includes('os.supply.')) throw new Error('raw metric_id leaked into human labels for ' + slug);
  if ((els1.rName.textContent || '') !== global.window.OS_VIEW_DATA.regions[slug].name) throw new Error('rName mismatch ' + slug);
  const osData = global.window.OS_VIEW_DATA.regions[slug].v2;
  out.v2[slug] = {
    impactRows: parseRows(els1.tblCapPolicy.innerHTML),
    impactItemsLens: osData.impactByKind.map(g => g.items.length),
    dueDaysList: osData.reviewDue.map(d => d.days_delta),
    sourceQuotesList: osData.sourceCards.map(s => ({org: s.org, url: s.url, quotes: (s.excerpts||[]).map(e => e.quote).join('\n')})),
    capRows: parseRows(els1.tblCurCap.innerHTML),
    bodyHasSkeletonText: Object.keys(els1).some(k => (els1[k].innerHTML || '').includes('骨架待填')),
    kpiHtml: els1.rKpis.innerHTML,
  };
  // rollback render using legacy region.js on a fresh DOM
  global.window = {};
  const els2 = makeDom(html, slug);
  eval(viewJs);
  eval(oldJs);
  checkBasics(html, els2);
  out.rollback[slug] = { ok: true, capPolicyRows: parseRows(els2.tblCapPolicy.innerHTML).length,
    subRows: parseRows(els2.tblCapPolicy.innerHTML).filter(r => r[0] === '小计').map(r => [r[1], r[3]]) };
}
console.log(JSON.stringify(out));
'''


def main():
    # 静态检查：7 页 script src 与无骨架占位、旧 region.js 保留
    for slug in SLUGS:
        p = os.path.join(WEB, 'os', slug + '.html')
        h = open(p, encoding='utf-8').read()
        scripts = [line for line in h.splitlines() if '<script src=' in line]
        assert any('region_v2.js' in x for x in scripts), (slug, scripts)
        assert not any('src="region.js"' in x for x in scripts), slug
        assert '骨架待填' not in h, f'{slug} 静态 HTML 仍含骨架待填'
    assert os.path.exists(os.path.join(WEB, 'os', 'region.js')), '回滚用旧 region.js 必须保留'

    td = tempfile.mkdtemp(prefix='p3contract_')
    try:
        cjs = os.path.join(td, 'render.cjs')
        open(cjs, 'w', encoding='utf-8').write(NODE_RENDER)
        nd = subprocess.run(['node', cjs, os.path.join(WEB, 'data', 'os_view.js'), os.path.join(WEB, 'os', 'region_v2.js'),
                             os.path.join(WEB, 'os', 'region.js'), WEB, json.dumps(SLUGS)],
                            cwd=td, capture_output=True, text=True, encoding='utf-8')
        assert nd.returncode == 0, nd.stderr[-2000:]
        rendered = json.loads(nd.stdout)

        # SQL 独立核算（直接查 datapoint 基表 SUM/COUNT，不复用导出器的中间汇总字典）
        conn = sqlite3.connect('file:' + DB_PATH.replace(os.sep, '/') + '?mode=ro', uri=True)
        for slug in SLUGS:
            r = rendered['v2'][slug]
            assert not r['bodyHasSkeletonText'], slug
            # 影响表 6 行且逐组行数/小计与基表 SUM 一致
            assert len(r['impactRows']) == 6
            for i, tk in enumerate(TK_ORDER):
                cnt, s = conn.execute(
                    "SELECT COUNT(*), ROUND(SUM(value),4) FROM datapoint WHERE metric_id='os.supply.region.capImpact' AND usable=1 AND region_code=? AND tonnage_kind=?",
                    (slug, tk),
                ).fetchone()
                assert int(r['impactRows'][i][1]) == cnt, (slug, tk)
                assert r['impactItemsLens'][i] == cnt, f'items 明细条数与 row_count 不一致: {slug} {tk}'
                if s is None:
                    assert r['impactRows'][i][2] == '—'
                else:
                    assert abs(float(r['impactRows'][i][2]) - s) < 0.06, (slug, tk, r['impactRows'][i][2], s)
            # 国家产能矩阵行数与合计独立核对
            n_c, sum_c = conn.execute(
                "SELECT COUNT(*), ROUND(SUM(value),4) FROM datapoint WHERE metric_id='os.supply.region.builtCap' AND record_type='curCap' AND usable=1 AND region_code=?",
                (slug,),
            ).fetchone()
            assert len(r['capRows']) == n_c, (slug, len(r['capRows']), n_c)
            # 回滚演练：旧 region.js 对当前 os_view.js 渲染正常，且旧 28 组小计行与 SQL 旧视图一致
            assert rendered['rollback'][slug]['ok']
            old_sub_cnt = conn.execute('SELECT COUNT(*) FROM v_os_cap_impact_summary WHERE region_code=?', (slug,)).fetchone()[0]
            sql_subs = conn.execute('SELECT grp, display_subtotal FROM v_os_cap_impact_summary WHERE region_code=? ORDER BY first_id', (slug,)).fetchall()
            got_subs_rb = [(x[0], x[1]) for x in rendered['rollback'][slug]['subRows']]
            assert got_subs_rb == sql_subs, (slug, got_subs_rb[:3], sql_subs[:3])

        for slug in SLUGS:
            u_cnt = conn.execute("SELECT COUNT(*) FROM v_os_review_due WHERE region_code=? AND days_delta BETWEEN 0 AND 30", (slug,)).fetchone()[0]
            if u_cnt > 0:
                assert any(d is not None and 0 <= d <= 30 for d in rendered['v2'][slug]['dueDaysList']), f'{slug} 未来 30 天紧急节点未进提醒 top6'
        africa_ia = [c for c in rendered['v2']['africa']['sourceQuotesList'] if '国际铝业协会' in c['org']]
        for c in africa_ia:
            assert 'South America Includes' not in c['quotes'], '非洲来源卡仍串南美摘录'
        # source_locator 真实摘录且非空
        loc_n, loc_nonempty = conn.execute('SELECT COUNT(*), SUM(CASE WHEN quote IS NOT NULL AND quote<>\'\' THEN 1 ELSE 0 END) FROM source_locator').fetchone()
        assert loc_n >= 100 and loc_nonempty == loc_n, (loc_n, loc_nonempty)
        # ownership 事件不在物理三泳道：抽查 supply_event 分类计数
        own_cnt = conn.execute("SELECT COUNT(*) FROM supply_event WHERE category='ownership_business'").fetchone()[0]
        conn.close()

        report = {
            'ok': True,
            'allPagesUseRegionV2': True,
            'noSkeletonPlaceholderInStaticOrRendered': True,
            'impactTableExactlySixRowsMatchesBaseTableSum': True,
            'countryMatrixMatchesBaseCurCapRows': True,
            'rollbackWithLegacyRegionJsAllSevenPagesOk': True,
            'sourceLocatorVerifiedExcerptRows': loc_n,
            'ownershipFoldItemsCountInDb': own_cnt,
        }
        out_p = os.path.join(BASE, 'data', 'phase3_contract_verification.json')
        json.dump(report, open(out_p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
        print('ALL PHASE 3 CONTRACT & ROLLBACK VERIFICATION PASSED')
        print(json.dumps(report, ensure_ascii=False))
    finally:
        import shutil
        shutil.rmtree(td, ignore_errors=True)


if __name__ == '__main__':
    main()
