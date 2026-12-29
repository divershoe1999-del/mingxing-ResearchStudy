// 用 Node + 轻量 DOM 桩校验 cn.html、os.html 与七个海外地区子页面
const fs = require('fs');
const path = require('path');
const base = 'C:/Users/diver/Desktop/行业研究学习/数据库/web/';

const REGION_SLUGS = ['europe', 'gcc', 'asiaExCn', 'northAmerica', 'southAmerica', 'africa', 'oceania'];

function checkPage(pageFile, dataFiles, segId, years, extraSegs, bodyRegion) {
  const html = fs.readFileSync(base + pageFile, 'utf8');
  const dir = path.posix.dirname(pageFile) === '.' ? '' : path.posix.dirname(pageFile) + '/';
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  const els = {};
  for (const id of ids) {
    els[id] = {
      id, innerHTML: '', textContent: '', _listeners: {},
      addEventListener(ev, fn) { this._listeners[ev] = fn; },
      querySelectorAll() { return []; },
      classList: { toggle() {} }
    };
  }
  global.window = {};
  global.document = {
    body: { dataset: { region: bodyRegion || '' } },
    getElementById: (id) => els[id] || (els[id] = { innerHTML: '', addEventListener() {} }),
    querySelectorAll: () => []
  };

  for (const df of dataFiles) eval(fs.readFileSync(base + df, 'utf8'));
  for (const m of html.matchAll(/<script\s+src="([^"]+)"><\/script>/g)) {
    eval(fs.readFileSync(base + dir + m[1], 'utf8'));
  }
  const scriptParts = html.split('<script>').slice(1).map(s => s.split('</script>')[0]).filter(s => s.includes('function'));
  for (const s of scriptParts) eval(s);

  let fail = 0;
  for (const id of ids) {
    const v = els[id].innerHTML || '';
    if (v.includes('undefined') || v.includes('NaN') || v.includes('[object Object]')) {
      console.log(`[${pageFile}] BAD CONTENT in`, id, v.slice(0, 160));
      fail++;
    }
  }

  function checkSvg(id) {
    const s = els[id].innerHTML || '';
    if (!s) { console.log(`[${pageFile}] EMPTY SVG`, id); fail++; return; }
    const vb = html.match(new RegExp('id="' + id + '"[^>]*viewBox="([^"]+)"'))[1].split(/\s+/).map(Number);
    const [W, H] = [vb[2], vb[3]];
    const texts = [...s.matchAll(/<text[^>]*x="([\d.-]+)"[^>]*y="([\d.-]+)"[^>]*>([^<]*)<\/text>/g)];
    let out = 0;
    for (const t of texts) {
      const x = Number(t[1]), y = Number(t[2]);
      if (x < 0 || x > W || y < 0 || y > H || t[3].includes('NaN') || t[3].includes('undefined')) {
        console.log(`[${pageFile}] OUT OF BOUNDS in`, id, t[0]); out++;
      }
    }
    if (out > 0) console.log(`[${pageFile}] ${id}: ${out} out of bounds`);
    fail += out;
  }

  for (const id of ids) if (id.startsWith('chart')) checkSvg(id);

  if (segId) {
    const segs = [{ id: segId, years }].concat(extraSegs || []);
    for (const seg of segs) {
      const segHandler = els[seg.id] && els[seg.id]._listeners['click'];
      if (segHandler) {
        for (const y of seg.years) {
          const btn = { dataset: { y }, classList: { toggle() {} } };
          segHandler({ target: { closest: () => btn } });
          for (const id of ids) if (id.startsWith('chart')) checkSvg(id);
          for (const id of ids) {
            const v = els[id].innerHTML || '';
            if (v.includes('NaN') || v.includes('undefined')) { console.log(`[${pageFile}] NaN after switch ${y} in ${id}`); fail++; }
          }
        }
      } else {
        console.log(`[${pageFile}] ${seg.id} click listener NOT found`); fail++;
      }
    }
  }

  if (bodyRegion) {
    for (const id of ['tblCurCap', 'tblCurOut', 'tblPlanCap', 'tblPlanOut', 'tblEvents']) {
      if (!(els[id].innerHTML || '').includes('<thead>')) { console.log(`[${pageFile}] MISSING table head`, id); fail++; }
    }
    for (const id of ['rName', 'rLead', 'rSub', 'rMetric', 'capCaliber', 'outCaliber', 'usgsCaliber', 'planCaliber', 'powerCaliber', 'rRoute', 'rRule']) {
      const content = (els[id].innerHTML || '') + (els[id].textContent || '');
      if (!content.trim()) { console.log(`[${pageFile}] EMPTY block`, id); fail++; }
    }
    const expName = ((global.window.OS_VIEW_DATA && global.window.OS_VIEW_DATA.regions[bodyRegion]) || {}).name;
    if (els['rName'].textContent !== expName) {
      console.log(`[${pageFile}] rName mismatch`); fail++;
    }
    // 第三步单源纪律：子页不应再加载 regions.js（window.OS_REGIONS 应为 undefined）
    if (global.window.OS_REGIONS !== undefined) {
      console.log(`[${pageFile}] still loads legacy OS_REGIONS / regions.js`); fail++;
    }
  }
  console.log(`[${pageFile}] checked ${ids.length} ids ->`, fail === 0 ? 'ALL CHECKS PASSED' : ('FAILURES: ' + fail));
  return fail;
}

let total = 0;
total += checkPage('cn.html', ['data/cn.js'], 'yearSeg', ['2023', '2024', '2025', '2026', 'cmp']);
total += checkPage('os.html', ['data/os.js'], 'osYearSeg', ['2024', '2025', '2026', 'cmp'],
  [{ id: 'osGeoYearSeg', years: ['2019', '2020', '2021', '2022', '2023', '2024', '2025', '2026'] }]);

// os.html 世界地图：中国气泡存在 + 拖动时间轴 input 事件全行程测试
{
  const pageFile = 'os.html';
  const html = fs.readFileSync(base + pageFile, 'utf8');
  const ids = [...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]);
  const els = {};
  for (const id of ids) {
    els[id] = { id, innerHTML: '', textContent: '', value: '', _listeners: {},
      addEventListener(ev, fn) { this._listeners[ev] = fn; }, querySelectorAll() { return []; }, classList: { toggle() {} } };
  }
  global.window = {};
  global.document = { body: { dataset: {} }, getElementById: (id) => els[id] || (els[id] = { innerHTML: '', textContent: '', addEventListener() {} }), querySelectorAll: () => [] };
  eval(fs.readFileSync(base + 'data/os_view.js', 'utf8'));
  for (const m of html.matchAll(/<script\s+src="([^"]+)"><\/script>/g)) eval(fs.readFileSync(base + m[1], 'utf8'));
  if (global.window.OS_DATA !== undefined) { console.log('[os.html] still loads legacy OS_DATA / os.js'); total++; }
  for (const s of html.split('<script>').slice(1).map(s => s.split('</script>')[0]).filter(s => s.includes('function'))) eval(s);
  function checkWorldSvgAll() {
    for (const id of ['chartOsWorld', 'chartOsGeoRank', 'chartOsGeoPie']) {
      const s = els[id].innerHTML || '';
      if (s.includes('NaN') || s.includes('undefined')) { console.log('[os.html] slider NaN in', id); total++; }
      const vb = html.match(new RegExp('id="' + id + '"[^>]*viewBox="([^"]+)"'))[1].split(/\s+/).map(Number);
      for (const t of s.matchAll(/<text[^>]*x="([\d.-]+)"[^>]*y="([\d.-]+)"[^>]*>([^<]*)<\/text>/g)) {
        if (Number(t[1]) < 0 || Number(t[1]) > vb[2] || Number(t[2]) < 0 || Number(t[2]) > vb[3]) { console.log('[os.html] slider out of bounds', id, t[0]); total++; }
      }
    }
  }
  checkWorldSvgAll();
  if (!els['chartOsWorld'].innerHTML.includes('中国') || !els['chartOsWorld'].innerHTML.includes('wb-c-china')) {
    console.log('[os.html] China bubble missing from world map'); total++;
  }
  function checkPieAndRankScope() {
    if (els['chartOsGeoRank'].innerHTML.includes('中国(IAI)')) { console.log('[os.html] China should NOT be in rank bars'); total++; }
    if (!els['chartOsGeoPie'].innerHTML.includes('中国(IAI)')) { console.log('[os.html] China missing from pie legend'); total++; }
  }
  checkPieAndRankScope();
  const rh = els['osGeoYearRange'] && els['osGeoYearRange']._listeners['input'];
  if (!rh) { console.log('[os.html] osGeoYearRange input listener NOT found'); total++; }
  else {
    for (let i = 0; i <= 7; i++) {
      rh({ target: { value: String(i) } });
      checkWorldSvgAll();
      checkPieAndRankScope();
      if (els['osGeoBigYear'].innerHTML.includes('NaN') || els['osGeoCnCard'].innerHTML.includes('NaN')) { console.log('[os.html] slider NaN in info cards at', i); total++; }
    }
  }
  console.log('os.html world map + timeline slider check done');
}

for (const slug of REGION_SLUGS) {
  total += checkPage('os/' + slug + '.html', ['data/os_view.js'], null, null, null, slug);
}

// 地区数据与 IAI 七区域键一一对应（第三步：读自 SQL 视图导出 OS_VIEW_DATA）
global.window = {};
eval(fs.readFileSync(base + 'data/os_view.js', 'utf8'));
const reg = global.window.OS_VIEW_DATA.regions;
for (const slug of REGION_SLUGS) {
  if (!reg || !reg[slug]) { console.log('MISSING region data', slug); total++; }
  else for (const k of ['curCap', 'curOut', 'planCap', 'planOut', 'events']) {
    if (!Array.isArray(reg[slug][k])) { console.log('BAD data array', slug, k); total++; }
  }
}
if (reg && Object.keys(reg).length !== REGION_SLUGS.length) {
  console.log('REGION COUNT MISMATCH', Object.keys(reg).length); total++;
}

// 新增骨架页（价格与价差、上游）基础检查
total += checkPage('price.html', [], null, null);
total += checkPage('upstream.html', [], null, null);

// 行业和公司页：三种视图与未知 hash 回退
const coFailsBefore = total;
checkPage('company.html', ['data/companies.js'], null, null);
const routeCo = global.window.routeCompanyHtml;
if (typeof routeCo !== 'function') {
  console.log('[company.html] routeCompanyHtml not exposed'); total++;
} else {
  const cases = [
    ['', ['行业格局', '公司横向对比总表', '中国宏桥']],
    ['#overview', ['行业格局', '公司横向对比总表']],
    ['#hongqiao', ['中国宏桥', '分基地', '成本与上游配套', '财务与分红', '原始文件索引']],
    ['#compare=hongqiao,chalco,yunlv', ['中国宏桥', '中国铝业', '云铝股份', '并排对比']],
    ['#unknown_key_xyz', ['行业格局']]
  ];
  for (const [h, must] of cases) {
    const html = routeCo(h);
    for (const m of must) {
      if (!html.includes(m)) { console.log(`[company.html] route "${h}" missing "${m}"`); total++; }
    }
    if (html.includes('undefined') || html.includes('NaN') || html.includes('[object Object]')) {
      console.log(`[company.html] route "${h}" BAD content`); total++;
    }
  }
}

// 全站顶栏统一 4 入口检查（不允许残留旧的「国内/海外」顶层标签）
const allPages = ['index.html', 'cn.html', 'os.html', 'price.html', 'upstream.html', 'company.html']
  .concat(REGION_SLUGS.map(s => 'os/' + s + '.html'));
for (const f of allPages) {
  const h = fs.readFileSync(base + f, 'utf8');
  const m = h.match(/<nav>([\s\S]*?)<\/nav>/);
  if (!m) { console.log(`[${f}] missing top nav`); total++; continue; }
  for (const label of ['架构树', '电解铝', '上游', '行业和公司']) {
    if (!m[1].includes(label)) { console.log(`[${f}] top nav missing ${label}`); total++; }
  }
  if (m[1].includes('>国内</a>') || m[1].includes('>海外</a>')) {
    console.log(`[${f}] stale top nav label found`); total++;
  }
}

// 架构树新主题与产业链字段检查 + metric_stats.js 存在性
{
  const idx = fs.readFileSync(base + 'index.html', 'utf8');
  const s = idx.indexOf('const TOPICS = [');
  const e = idx.indexOf('\n];', s) + 2;
  const TOPICS = eval('(' + idx.slice(s + 'const TOPICS = '.length, e).trim() + ')');
  for (const id of ['cn.bauxite.supply', 'os.bauxite.supply', 'cn.alumina.supply', 'cn.alumina.trade', 'cn.structure']) {
    if (!TOPICS.some(t => t.id === id && t.chain && Array.isArray(t.metrics))) {
      console.log('[index.html] missing chain topic', id); total++;
    }
  }
  if (!fs.existsSync(base + 'data/metric_stats.js')) { console.log('missing metric_stats.js'); total++; }
  if (!idx.includes('data-mode="chain"')) { console.log('missing chain mode button'); total++; }
}

console.log('TOTAL ->', total === 0 ? 'ALL PAGES PASSED' : ('FAILURES: ' + total));
process.exit(total === 0 ? 0 : 1);
