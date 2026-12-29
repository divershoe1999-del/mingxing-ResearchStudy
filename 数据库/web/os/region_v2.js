/* Phase 3 海外子页新渲染器（region_v2.js）：国家为主语、安全加总、区间时间轴、就近来源摘录。
 * 数据只读 window.OS_VIEW_DATA（regions[slug].v2 为 Phase 3 契约，其余键兼容旧版）。
 * 容器 ID 与旧版保持一一对应，因此任一页把 <script src="region_v2.js"> 改回 region.js 即可原样回滚。 */
(function(){
  var slug = document.body.dataset.region || '';
  var root = (window.OS_VIEW_DATA && window.OS_VIEW_DATA.regions) || {};
  var REG = root[slug];
  if(!REG || !REG.v2){ return; }
  var V = REG.v2, K = V.kpi;
  var $ = function(id){ return document.getElementById(id); };

  function esc(s){
    return String(s == null ? '' : s).replace(/[&<>"]/g, function(c){
      return {'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;'}[c];
    });
  }
  function fmt(v, dp){
    if(v == null || v === '' || typeof v === 'number' && !isFinite(v)) return '—';
    var n = Number(v);
    if(dp != null) return n.toFixed(dp);
    if(Math.abs(n - Math.round(n)) < 1e-9) return String(Math.round(n));
    return String(Number(n.toFixed(2)));
  }
  function pct(v, dp){
    if(v == null) return '—';
    var n = Number(v);
    return (n > 0 ? '+' : '') + n.toFixed(dp == null ? 1 : dp) + '%';
  }
  function linkBtn(url, text){
    return url ? '<a href="'+esc(url)+'" target="_blank" rel="noopener">'+esc(text || '原文')+'</a>' : '<span class="dim">—</span>';
  }

  window.__REGION_RENDERER__ = 'region_v2';
  if(document.body.dataset){ document.body.dataset.renderer = 'region_v2'; }

  /* ---------------- 基础表与 SVG 工具 ---------------- */
  function renderTable(id, cols, rows){
    var h = '<thead><tr>';
    for(var i=0;i<cols.length;i++) h += '<th style="text-align:left">'+esc(cols[i])+'</th>';
    h += '</tr></thead><tbody>';
    if(!rows || !rows.length){
      h += '<tr><td colspan="'+cols.length+'" class="dim" style="text-align:center;padding:12px">本类暂无已落库行（不填 0 不拼其他口径）</td></tr>';
    }else{
      for(var r=0;r<rows.length;r++){
        h += rows[r] || '<tr></tr>';
      }
    }
    $(id).innerHTML = h + '</tbody>';
  }
  function fitX(x, str, size, anchor, W){
    var est = String(str).length * size * 0.78;
    var xx = x;
    if(anchor === 'end' && xx - est < 2) xx = est + 2;
    if(anchor !== 'end' && xx + est > W - 2) xx = W - 2 - est;
    if(anchor === 'end' && xx > W - 2) xx = W - 2;
    if(anchor !== 'end' && xx < 2) xx = 2;
    return Math.round(Math.max(2, Math.min(W - 2, xx)));
  }
  function txt(W, H, x, y, str, size, fill, anchor, extra){
    var s = String(str == null ? '—' : str);
    var xx = fitX(x, s, size || 11, anchor, W);
    var yy = Math.round(Math.max(10, Math.min(H - 3, y)));
    return '<text x="'+xx+'" y="'+yy+'" font-size="'+(size||11)+'" fill="'+(fill||'#4b5a6a')+'"'+
      (anchor ? ' text-anchor="'+anchor+'"' : '')+(extra||'')+'>'+esc(s)+'</text>';
  }
  function svgNote(W, H, lines, color){
    var s = '<rect x="14" y="18" width="'+(W-28)+'" height="'+(H-36)+'" rx="8" fill="#f8fafc" stroke="#e2e8f0"/>';
    for(var i=0;i<lines.length;i++){
      s += txt(W, H, W/2, 52 + i*24, lines[i], i===0 ? 14 : 12, i===0 ? (color||'#0d7d73') : '#4b5a6a', 'middle', i===0?' font-weight="600"':'');
    }
    return s;
  }
  function niceScale(vals, padRatio){
    var nums = [];
    for(var i=0;i<vals.length;i++) if(typeof vals[i] === 'number' && isFinite(vals[i])) nums.push(vals[i]);
    if(!nums.length) return {min:0, max:1};
    var mn = Math.min.apply(null, nums), mx = Math.max.apply(null, nums);
    var span = (mx - mn) || Math.abs(mx) || 1;
    return {min: mn - span*(padRatio == null ? 0.08 : padRatio), max: mx + span*(padRatio == null ? 0.12 : padRatio)};
  }

  /* ---------------- 头部与 KPI（含到期提醒条） ---------------- */
  function renderHeaderAndKpis(){
    $('rName').textContent = REG.name;
    $('rMetric').innerHTML = '国家主语 · 厂址 100% 物理原铝量 · IAI 至 '+esc(V.dataAsOf);
    $('rLead').innerHTML = '国家是展示主语：产能按厂址所在国 100% 物理口径（非股权折算），IAI 月度区域锚与 USGS 年度分国锚分区展示不混算。';
    $('rSub').innerHTML = '数值与分类小计由 SQLite 规则视图计算；事件吨数按性质六类隔离，只有「当期已兑现子集」在同性质内汇总且明确标注非全量净平衡。';

    var dueBanner = '';
    if(V.reviewDue && V.reviewDue.length){
      var top3 = V.reviewDue.slice(0, 3).map(function(d){
        var tag = (d.days_delta == null) ? '待复核' : (d.due_type === 'project_target_window' ? (d.days_delta <= 0 ? '目标窗已过 '+Math.abs(d.days_delta)+' 天待核' : '计划窗口剩 '+d.days_delta+' 天') : (d.days_delta < 0 ? '节点已过 '+Math.abs(d.days_delta)+' 天' : '距节点 '+d.days_delta+' 天'));
        return '<span class="tag" style="margin-right:8px;background:#fef3c7;color:#92400e">'+esc(tag)+'</span>'+esc(d.title.slice(0, 42))+(d.title.length>42?'…':'')+'（'+esc(d.due_date)+'）';
      });
      dueBanner = '<div class="box warn" style="margin:0 0 10px;padding:8px 12px;font-size:12px"><b>到期与复核提醒（本区共 '+V.reviewDueTotal+' 项）</b><br>'+
        top3.map(function(t){ return '<div style="margin-top:3px">'+t+'</div>'; }).join('')+
        (V.reviewDue.length > 3 ? '<details style="margin-top:4px"><summary>更多近期节点（前 '+V.reviewDue.length+' 项）</summary><ul style="margin:4px 0;padding-left:18px">'+
          V.reviewDue.slice(3).map(function(d){ return '<li>'+esc(d.due_date)+'　'+esc(d.title.slice(0,50))+'</li>'; }).join('')+'</ul></details>' : '')+'</div>';
    }

    var cards = '';
    // 卡1
    cards += '<div class="card" style="padding:12px 14px"><div class="subnote" style="margin:0">卡1 · IAI 区域月度流量锚</div>'+
      '<div style="font-size:24px;font-weight:700;color:var(--os);margin:4px 0 2px">'+esc(fmt(K.m_val,1))+'<span style="font-size:12px;font-weight:500;color:var(--muted);margin-left:4px">万吨</span></div>'+
      '<div class="subnote" style="margin:0 0 6px">'+esc(K.m_period)+' 当月同比 '+esc(pct(K.m_yoy))+'；'+esc(K.ytd_label)+'累计 '+esc(fmt(K.ytd_val,1))+' 万吨（同比 '+esc(pct(K.ytd_yoy,2))+'）</div>'+
      linkBtn(K.iai_url, 'IAI 官方来源')+'</div>';
    // 卡2
    var covPct = K.same_cov_ratio;
    cards += '<div class="card" style="padding:12px 14px"><div class="subnote" style="margin:0">卡2 · 国家一手产能合计</div>'+
      '<div style="font-size:24px;font-weight:700;color:#0f766e;margin:4px 0 2px">'+esc(fmt(K.cap_sum,2))+'<span style="font-size:12px;font-weight:500;color:var(--muted);margin-left:4px">万吨/年</span></div>'+
      '<div class="subnote" style="margin:0 0 6px">已核 '+K.cap_n+' 国（一手建成 curCap 锚）；时点 '+esc(K.cap_pmin)+'—'+esc(K.cap_pmax)+'<br>缺一手吨数国家未计入、不当 0</div></div>';
    // 卡3
    cards += '<div class="card" style="padding:12px 14px"><div class="subnote" style="margin:0">卡3 · 闲置与重启弹性</div>'+
      '<div style="font-size:18px;font-weight:700;color:#b45309;margin:6px 0 3px">可重启参考 '+esc(fmt(K.reboot_idle,1))+' 万吨/年</div>'+
      '<div class="subnote" style="margin:0 0 6px">已永久退出闲置（如改数据中心）：'+esc(fmt(K.perm_idle_exit,1))+' 万吨/年（从可重启中剔除）<br>进行中名义规模：'+esc(fmt(K.ongoing_sum,1))+' 万吨/年（单列不与流量混加）</div></div>';
    // 卡4：并列两小格，不输出全量净总额
    cards += '<div class="card" style="padding:10px 12px;border:1.5px solid #0d9488"><div class="subnote" style="margin:0">卡4 · 已核供给变动子集（万吨/年）</div>'+
      '<div style="display:grid;grid-template-columns:1fr 1fr;gap:6px;margin:5px 0 4px">'+
        '<div style="background:#f0fdfa;border-radius:6px;padding:6px"><div style="font-size:11px;color:#0f766e">已核已兑现子集</div><div style="font-size:20px;font-weight:700;color:#0f766e">'+esc(fmt(K.realized_sum,1))+'</div><div style="font-size:10px;color:#64748b">非全量净额</div></div>'+
        '<div style="background:#fff7ed;border-radius:6px;padding:6px"><div style="font-size:11px;color:#b45309">时点冲击规模</div><div style="font-size:20px;font-weight:700;color:#b45309">'+esc(fmt(K.shock_sum,1))+'</div><div style="font-size:10px;color:#64748b">另列跟踪不叠加</div></div>'+
      '</div><div class="subnote" style="margin:0">两格各属不同性质，禁止相加；“—”表示本地区该类暂无带吨数已核行</div></div>';

    $('rKpis').innerHTML = dueBanner + '<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));gap:10px">'+cards+'</div>';
  }

  /* ---------------- 00/01 国家产能横条与矩阵 ---------------- */
  function renderCountryCap(){
    var rows = V.countryCap || [];
    $('sec1Title').textContent = '国家产能分布与一手覆盖';
    $('sec1Lead').textContent = '默认按国家展示一手建成产能横条（Q1=A）；国家锚与厂级明细分层展开，不把国家级合成行伪拆成单厂。';
    $('capChartTitle').textContent = '各国已核一手产能横条（万吨/年，按国家排序）';
    $('capChartSub').textContent = '已核 '+K.cap_n+' 国合计 '+fmt(K.cap_sum,2)+' 万吨/年；时点范围 '+K.cap_pmin+'—'+K.cap_pmax;

    var W = 960, H = 430, L = 128, R = 96, top = 34;
    var n = rows.length;
    var rowH = n ? Math.min(35, (H - top - 28) / n) : 30;
    var bh = Math.min(20, rowH * 0.62);
    var maxV = niceScale(rows.map(function(r){return r.value;}), 0.05).max || 1;
    maxV = maxV * 1.12;
    var maxW = W - L - R;
    var s = txt(W, H, L, 18, '横条颜色：绿=在产段 蓝=重启/爬坡段 橙=闲置段 灰=未细分余量（万吨/年）', 11, '#4b5a6a', 'start');
    if(!n){
      s += svgNote(W, H, ['暂无国家一手产能数据'], '#64748b');
    }else{
      for(var i=0;i<n;i++){
        var r = rows[i];
        var y = top + i*rowH;
        s += txt(W, H, L - 8, y + bh*0.78, r.name, 11.5, '#1d2530', 'end', ' font-weight="600"');
        var segs = [];
        if(r.seg_run != null || r.seg_restart != null || r.seg_idle != null){
          segs = [{v:r.seg_run||0, c:'#0d9488', t:'在产'}, {v:r.seg_restart||0, c:'#0284c7', t:'重启/爬坡'}, {v:r.seg_idle||0, c:'#d97706', t:'闲置'}];
          var used = 0; segs.forEach(function(g){ used += g.v; });
          if(r.value - used > 0.05) segs.push({v: r.value - used, c:'#94a3b8', t:'未细分余量'});
        }else{
          segs = [{v:r.value, c:'#0d9488', t:'国家产能锚（未细分段）'}];
        }
        var cx = L;
        for(var j=0;j<segs.length;j++){
          var sv = segs[j].v;
          if(sv <= 0.001) continue;
          var w = sv / maxV * maxW;
          s += '<rect x="'+cx.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+w.toFixed(1)+'" height="'+bh.toFixed(1)+'" fill="'+segs[j].c+'" rx="1">'+
               '<title>'+esc(r.name+' '+segs[j].t+'：'+fmt(sv,2)+' 万吨/年（时点 '+r.period+'）')+'</title></rect>';
          cx += w;
        }
        var labX = Math.min(cx + 6, W - 10);
        s += txt(W, H, labX, y + bh*0.78, fmt(r.value,1), 11, '#1d2530', 'start', ' font-weight="600"');
      }
    }
    $('chartCurCap').innerHTML = s;

    $('capLegend').innerHTML = '<span><i style="background:#0d9488"></i>在产段</span><span><i style="background:#0284c7"></i>重启/爬坡段</span><span><i style="background:#d97706"></i>闲置段</span><span><i style="background:#94a3b8"></i>未细分余量</span>';
    var covPct = K.same_cov_ratio;
    $('capChartNote').innerHTML = '国家覆盖：已核到一手产能吨数的 <b>'+K.cap_n+'</b> 国；'+
      (covPct != null ? ('在有 USGS 同国年末产能对照的 <b>'+K.same_cov_n+'</b> 个交集国家中，一手建成产能 / USGS 同国年末产能比值 = <b>'+covPct+'%</b>（同 '+K.same_cov_n+' 个交集国家、同为万吨/年；USGS 参考时点见矩阵右列、一手 curCap 时点见 asof 列，仅作两套来源量级对照，非覆盖率也非产能利用率）') : '本区暂无可配 USGS 年末产能国家') +
      '。缺一手吨数国家未计入合计、不当 0；时点差异见矩阵「时点 asof」列（时点偏旧请结合时点阅读）。';

    $('capCaliber').innerHTML = '<b>国家口径说明</b>：全部按厂址国 100% 物理原铝量；库内 32 行国家基准多为国家合成披露值，未硬拆为虚构单厂；权益比例与集团全球口径不进入本加总。'+
      (K.usgs_cap_n ? ('USGS 年末产能参考（'+V.usgsChartRows.length+' 个 USGS 对照国样本产能合计 '+fmt(K.usgs_cap_sum,1)+' 万吨/年）在右列独立对照，绝不与一手 curCap 行相加。') : 'USGS MCS 对照未单列本区国家，下方产量锚改用 USGS 年鉴补充并标年份。');

    var trs = rows.map(function(r){
      var segTxt = (r.seg_run != null || r.seg_restart != null || r.seg_idle != null)
        ? ('在产 '+fmt(r.seg_run,1)+' / 重启 '+fmt(r.seg_restart,1)+' / 闲置 '+fmt(r.seg_idle,1)) : '未细分段';
      var detailHtml = '<details><summary>展开明细与来源</summary><ul style="margin:4px 0;padding-left:16px;font-weight:400;font-size:11.5px;line-height:1.5">'+
        '<li><b>原表口径标签</b>：'+esc(r.source_label || r.caliber || '—')+'</li>'+
        (r.assets.length ? r.assets.map(function(a){
            return '<li><b>资产档案</b> '+esc(a.name_zh)+'（'+esc(a.operator_label||'—')+'｜'+esc(a.power_type||'—')+'｜'+esc(a.status||'—')+'）'+
              (a.ref_cap != null ? ('参考值 '+esc(a.ref_cap)+'（'+esc(a.ref_period||'—')+'）') : '')+'<br>'+esc(a.brief_zh||'')+' '+linkBtn(a.url,'来源')+'</li>';
          }).join('') : '<li class="dim">库内暂未建本区单厂 asset 档案（国家锚值仍如上表，不强行拆厂）</li>')+
        '</ul></details>';
      return '<tr><td style="font-weight:600;text-align:left">'+esc(r.name)+'</td><td style="text-align:left"><b>'+esc(fmt(r.value,1))+'</b></td>'+
        '<td style="text-align:left">'+esc(r.period)+'</td><td style="text-align:left">'+(r.usgs_cap != null ? esc(fmt(r.usgs_cap,1))+'（'+esc(String(r.usgs_cap_period || '').slice(0,7))+'）' : '—')+'</td>'+
        '<td style="text-align:left">'+esc(segTxt)+'</td><td style="text-align:left">'+detailHtml+' '+linkBtn(r.url,'锚来源')+'</td></tr>';
    });
    renderTable('tblCurCap', ['国家', '一手建成产能（万吨/年）', '时点 asof', 'USGS 年末产能参考（格内标时点）', '分段（在产/重启/闲置）', '厂明细与锚来源'], trs);
  }

  /* ---------------- 02 产量双锚：IAI 月度柱线图 + USGS 横条 ---------------- */
  function drawMonthlyChart(){
    var ms = REG.monthly || [];
    var W = 600, H = 330, L = 42, R = 40, top = 32, plotH = 205;
    var maxV = 1;
    ms.forEach(function(d){ if(d.v > maxV) maxV = d.v; });
    maxV = maxV * 1.12;
    var ys = niceScale(ms.map(function(d){return d.yoy;}).concat([0]), 0.15);
    if(ys.max === ys.min) ys.max = ys.min + 1;
    var step = ms.length ? (W - L - R) / ms.length : 20;
    var bw = Math.max(4, Math.min(18, step * 0.62));
    var yV = function(v){ return top + plotH - (v / maxV) * plotH; };
    var yY = function(v){ return top + plotH - ((v - ys.min) / (ys.max - ys.min)) * plotH; };
    var s = txt(W, H, L, 18, '柱：月产量（万吨，左轴）　线：当月同比（%，右轴）', 11, '#4b5a6a', 'start');
    for(var i=0;i<ms.length;i++){
      var d = ms[i];
      var x = L + i*step + (step - bw)/2;
      var y = yV(d.v);
      s += '<rect x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+Math.max(0.5, top+plotH-y).toFixed(1)+'" fill="#0d9488" rx="1.5">'+
           '<title>'+esc(d.period)+'：'+esc(d.v)+' 万吨，同比 '+esc(pct(d.yoy))+'</title></rect>';
      if(i % 4 === 0 || i === ms.length - 1){
        s += txt(W, H, x + bw/2, top + plotH + 18, String(d.period).slice(2), 9.5, '#6b7684', 'middle');
      }
    }
    var pts = [];
    for(var k=0;k<ms.length;k++) if(typeof ms[k].yoy === 'number') pts.push({i:k, v:ms[k].yoy});
    if(pts.length > 1){
      s += '<path d="'+pts.map(function(p,k){ return (k?'L':'M')+(L+p.i*step+step/2).toFixed(1)+' '+yY(p.v).toFixed(1); }).join(' ')+'" fill="none" stroke="#d97706" stroke-width="2"/>';
    }
    s += '<line x1="'+L+'" y1="'+(top+plotH)+'" x2="'+(W-R)+'" y2="'+(top+plotH)+'" stroke="#cbd5e1"/>';
    $('chartMonthly').innerHTML = s;
  }

  function renderUsgsChart(){
    var rows = V.usgsChartRows || [], mode = V.usgsChartMode;
    $('usgsTitle').textContent = mode === 'comparison'
      ? ('USGS 同年分国产量与年末产能对照（'+(V.comparisonYear || '各自共同年')+'）')
      : (mode === 'myb_supplement' ? 'USGS 年鉴（MYB）补充对照（各年分别标注）' : 'USGS 年度国家对照');
    $('usgsSub').textContent = mode === 'comparison'
      ? '统一参考年/各国共同年口径；e 为 USGS 初步估计值。USGS 年度值独立展示，不与 IAI 区域月度量混加。'
      : 'USGS MCS 初步估计未单列本区足够国家，改列 USGS 年鉴补充；每条标签自带统计年份，不跨年份求和。';

    var W = 600, H = 330, L = 98, R = 86, top = 30;
    var n = rows.length;
    if(!n){
      $('chartUsgs').innerHTML = svgNote(W, H, ['本区暂无 USGS 可比吨数行', '不拆分 IAI 区域总量，不用其他口径顶替'], '#64748b');
    }else{
      var rowH = Math.min(62, (H - top - 24) / n), bh = Math.min(17, rowH * 0.32);
      var maxV = niceScale(rows.map(function(r){ return r.out_value || 0; }).concat(rows.map(function(r){ return r.cap_value || 0; })), 0.05).max || 1;
      maxV *= 1.12;
      var maxW = W - L - R;
      var hasCapBars = (mode === 'comparison');
      var s = txt(W, H, L, 18, hasCapBars ? '浅蓝=年末产能（万吨/年）　青=年度产量（万吨）；年份/e 见国名后标签' : '青=USGS 年鉴年度产量（万吨）；国名后标各自年份与 e（无产能对照条）', 10.5, '#4b5a6a', 'start');
      for(var i=0;i<n;i++){
        var r = rows[i];
        var y = top + i*rowH;
        var yrTag = r.comparison_year + (r.out_is_estimate ? 'e' : '');
        s += txt(W, H, L - 8, y + rowH*0.58, r.name + ' '+yrTag, 10.5, '#1d2530', 'end', ' font-weight="600"');
        if(r.cap_value != null){
          var wc = r.cap_value / maxV * maxW;
          s += '<rect x="'+L+'" y="'+y.toFixed(1)+'" width="'+wc.toFixed(1)+'" height="'+bh.toFixed(1)+'" fill="#a7ded8" rx="1">'+
               '<title>'+esc(r.name+' 年末产能：'+r.cap_value+' 万吨/年（'+r.cap_period+'）')+'</title></rect>';
        }
        if(r.out_value != null){
          var wo = r.out_value / maxV * maxW;
          s += '<rect x="'+L+'" y="'+(y+bh+3).toFixed(1)+'" width="'+wo.toFixed(1)+'" height="'+bh.toFixed(1)+'" fill="#0d9488" rx="1">'+
               '<title>'+esc(r.name+' '+yrTag+' 原铝产量：'+r.out_value+' 万吨（'+r.out_period+'）')+'</title></rect>';
          s += txt(W, H, Math.min(L + wo + 6, W - 6), y + bh + 3 + bh*0.8, fmt(r.out_value,1), 10, '#0f766e', 'start', ' font-weight="600"');
        }
      }
      $('chartUsgs').innerHTML = s;
    }
    $('usgsLegend').innerHTML = hasCapBars ? '<span><i style="background:#a7ded8"></i>年末产能（万吨/年）</span><span><i style="background:#0d9488"></i>年度原铝产量（万吨）</span>' : '<span><i style="background:#0d9488"></i>USGS 年鉴年度原铝产量（万吨；无产能对照条）</span>';
    var mybNote = (V.usgsMybExtra && V.usgsMybExtra.length) ? ('另有 '+V.usgsMybExtra.length+' 条 USGS 其他年份/年鉴补充行已列于下方产量核对表。') : '';
    $('usgsCaliber').innerHTML = '<b>为什么用 USGS 及 e 是什么？</b> USGS 是公开可在线核对的全球统一分国年度锚，用来补足 IAI 未单列国家；`e` 表示 MCS 年初发布时的初步估计（非“年份未结束”），后续年鉴终值另存版本不覆盖旧行。'+mybNote;

    // 产量核对表：IAI 锚 3 行 + USGS 同年/年鉴行（不跨口径合计；列 2 固定放主数值）
    var outTrs = [];
    var iaiFirst3 = (REG.curOut || []).slice(0, 3);
    for(var i=0;i<iaiFirst3.length;i++){
      var a = iaiFirst3[i];
      outTrs.push('<tr><td style="text-align:left">IAI 锚 · '+esc(a.metric)+'</td><td style="text-align:left">'+esc(a.period)+'</td><td style="text-align:left"><b>'+esc(fmt(a.num,1))+'</b></td><td style="text-align:left">万吨</td><td style="text-align:left">'+esc(a.caliber)+'</td><td style="text-align:left">'+linkBtn(a.url,'原文')+'</td></tr>');
    }
    var allU = (mode === 'comparison' ? (V.usgsAnnual || []) : []).concat(V.usgsMybExtra || []);
    for(var j=0;j<allU.length;j++){
      var u = allU[j];
      var tag = u.comparison_year + (u.out_is_estimate ? 'e' : '');
      outTrs.push('<tr><td style="text-align:left">USGS · '+esc(u.name)+'</td><td style="text-align:left">'+esc(u.period || u.out_period || tag)+'</td><td style="text-align:left"><b>'+esc(fmt(u.out_value,1))+'</b></td><td style="text-align:left">万吨</td><td style="text-align:left">USGS 年度分国产量（'+esc(tag)+'；独立口径不混 IAI）</td><td style="text-align:left">'+linkBtn(u.url,'原文')+'</td></tr>');
    }
    var nonIaiCur = (REG.curOut || []).slice(3);
    for(var n2=0;n2<nonIaiCur.length;n2++){
      var c2 = nonIaiCur[n2];
      outTrs.push('<tr><td style="text-align:left">旁证 · '+esc(c2.metric)+'</td><td style="text-align:left">'+esc(c2.period)+'</td><td style="text-align:left">'+esc(fmt(c2.num,1))+'</td><td style="text-align:left">'+esc(c2.unit || '万吨')+'</td><td style="text-align:left">'+esc(c2.caliber || '')+'（旁证不纳入国家产量合计）</td><td style="text-align:left">'+linkBtn(c2.url,'原文')+'</td></tr>');
    }
    renderTable('tblCurOut', ['口径与项目', '统计期间', '产量数值', '单位', '口径与估计标识说明', '来源'], outTrs);
  }

  function renderOutputModule(){
    $('sec2Lead').textContent = REG.texts && REG.texts.sec2Lead ? REG.texts.sec2Lead : ('左图为 IAI 月度序列，右图为 USGS 年度国家对照，窗口截至 '+V.dataAsOf);
    $('monthlyTitle').textContent = REG.texts && REG.texts.monthlyTitle ? REG.texts.monthlyTitle : ('月度产量与同比（至 '+V.dataAsOf+'）');
    $('monthlySub').textContent = (REG.texts && REG.texts.monthlySub) || ('柱为月产量（万吨）、线为当月同比（%），最新期 '+V.dataAsOf);
    $('monthlyLegend').innerHTML = '<span><i style="background:#0d9488"></i>月产量（万吨）</span><span><i style="background:#d97706"></i>当月同比（%）</span>';
    $('outCaliber').innerHTML = (REG.outCaliber && REG.outCaliber[0]) ? '<b>IAI 口径要点</b><ul style="margin:4px 0;padding-left:18px">'+REG.outCaliber.slice(0, 2).map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>' : 'IAI 区域月度产量来自官方序列 SQL 视图。';
    drawMonthlyChart();
    renderUsgsChart();
  }

  /* ---------------- 03 规划弹性、电力约束、影响账与时间轴 ---------------- */
  function renderPlan(){
    $('sec3Title').textContent = '规划弹性、电力约束与分类影响账';
    $('sec3Lead').textContent = '在建与远期规划按吨数性质分开显示；事件影响账按六类吨数性质各算各的，禁止跨类求净合计。';
    $('planTitle').textContent = '进行中名义 vs 远期条件规划（分组横条，万吨/年）';
    $('planSub').textContent = '蓝=进行中/在建名义（ongoing_nominal），橙=远期/条件性（conditional_future）；两类独立显示不相加';

    // 按国家组织两列细条（值取自 SQL 预聚合 planCountry）
    var countries = [], seen = {};
    (V.planCountry || []).forEach(function(r){ if(r.country_code && !seen[r.country_code]){ seen[r.country_code] = true; countries.push({cc:r.country_code, name:r.name}); } });
    var maxV = 1;
    (V.planCountry || []).forEach(function(r){ if(r.sum_value > maxV) maxV = r.sum_value; });
    maxV *= 1.18;
    var W = 600, H = 300, L = 98, R = 70, top = 36;
    var rowH = countries.length ? Math.min(40, (H - top - 26) / countries.length) : 30;
    var s = txt(W, H, L, 18, '每组上下两条：蓝=进行中名义　橙=远期条件（分开不合并）', 10.5, '#4b5a6a', 'start');
    if(!countries.length){
      s += svgNote(W, H, ['本区暂无带吨数的在建/远期条件规划行', '可查看下方影响表或事件时间线'], '#64748b');
    }else{
      var map = {};
      (V.planCountry || []).forEach(function(r){ map[r.country_code + '|' + r.tonnage_kind] = r; });
      for(var i=0;i<countries.length;i++){
        var c = countries[i], y = top + i*rowH;
        var a = map[c.cc + '|ongoing_nominal'], b = map[c.cc + '|conditional_future'];
        s += txt(W, H, L - 8, y + rowH*0.58, c.name, 11, '#1d2530', 'end', ' font-weight="600"');
        if(a){
          var wa = a.sum_value / maxV * (W - L - R);
          s += '<rect x="'+L+'" y="'+y.toFixed(1)+'" width="'+wa.toFixed(1)+'" height="'+Math.min(11, rowH*0.3).toFixed(1)+'" fill="#0284c7" rx="1"><title>'+esc(c.name+' 进行中名义：'+a.sum_value+' 万吨/年（'+a.n+' 项）')+'</title></rect>';
        }
        if(b){
          var wb = b.sum_value / maxV * (W - L - R);
          s += '<rect x="'+L+'" y="'+(y+rowH*0.42).toFixed(1)+'" width="'+wb.toFixed(1)+'" height="'+Math.min(11, rowH*0.3).toFixed(1)+'" fill="#d97706" rx="1"><title>'+esc(c.name+' 远期条件性：'+b.sum_value+' 万吨/年（'+b.n+' 项）')+'</title></rect>';
        }
      }
    }
    $('chartPlanCap').innerHTML = s;
    $('planLegend').innerHTML = '<span><i style="background:#0284c7"></i>进行中/在建名义</span><span><i style="background:#d97706"></i>远期/条件性规划</span>';
    var shellTxt = (V.inShellRefSum != null) ? ('装机内爬坡/项目内置换参考合计 '+fmt(V.inShellRefSum,1)+' 万吨/年已含于现有装机或项目内，<b>不再外推为新增</b>') : '本区暂无装机内爬坡/项目内置换带吨数记录';
    $('planCaliber').innerHTML = '<b>规划口径纪律</b>：已兑现量只作对照不计未来新增；'+shellTxt+'。缺吨数项目见下方折叠核对表。';

    var planTrs = (V.planItems || []).map(function(p){
      return '<tr><td style="text-align:left">'+esc(p.country_name)+'</td><td style="text-align:left">'+esc(p.item)+'</td>'+
        '<td style="text-align:left">'+esc(TK_LABEL_SHORT[p.tonnage_kind] || p.tonnage_kind)+'</td><td style="text-align:left"><b>'+esc(fmt(p.value,1))+'</b></td>'+
        '<td style="text-align:left">'+esc(p.display_period || p.period)+'</td><td style="text-align:left">'+linkBtn(p.url,'原文')+'</td></tr>';
    });
    renderTable('tblPlanCap', ['国家', '项目 / 事项', '吨数性质', '规模（万吨/年）', '期间', '来源'], planTrs);

    var poRows = (REG.planOut || []).map(function(o){
      return '<tr><td style="text-align:left">'+esc(o.org)+'</td><td style="text-align:left">'+esc(o.horizon)+'</td><td style="text-align:left">'+esc(o.value)+'</td><td style="text-align:left">'+esc(o.unit)+'</td><td style="text-align:left">'+esc(o.assumption || o.note || '')+'</td><td style="text-align:left">'+linkBtn(o.url,'原文')+'</td></tr>';
    });
    renderTable('tblPlanOut', ['机构 / 口径', '预测期', '产量指引', '单位', '假设与说明', '来源'], poRows);
  }

  var TK_LABEL_SHORT = {
    'realized_delta': '已兑现子集', 'ongoing_nominal': '进行中名义', 'stock_base': '存量/闲置退出',
    'snapshot_shock': '时点冲击', 'in_shell': '装机内/置换', 'conditional_future': '远期条件',
  };

  function renderPower(){
    var hasOfficial = V.powerPrices && V.powerPrices.length;
    $('powerTitle').textContent = hasOfficial ? '欧洲同档官方电价（Eurostat IG，含税）' : '电力供应与成本约束（不跨国比零售电价）';
    $('powerSub').textContent = hasOfficial ? 'Eurostat band IG 标准档位（同档同税费口径仅在欧洲区内比较；EU 均值仅作参考线）' : '本地区多为自备气电/煤电或水电，无统一零售电价序列；改列电源结构标签与电力约束事件';
    $('powerLegend').innerHTML = hasOfficial ? '<span><i style="background:#0d9488"></i>国家含税电价（EUR/MWh）</span>' : '<span>电价三类形态分开展示，不做跨国单轴排名</span>';

    var W = 600, H = 300;
    if(hasOfficial){
      var vals = V.powerPrices.filter(function(p){ return p.country_code != null; });
      var euRef = null;
      for(var i=0;i<V.powerPrices.length;i++) if(V.powerPrices[i].country_code == null) euRef = V.powerPrices[i].value;
      var maxV = niceScale(vals.map(function(p){return p.value;}), 0.05).max || 100;
      maxV *= 1.15;
      var L = 46, R = 24, top = 28, plotH = 210, step = (W - L - R) / Math.max(1, vals.length), bw = Math.min(38, step*0.6);
      var s = txt(W, H, L, 17, '单位：EUR/MWh（含税 band IG）' + (euRef != null ? ('；虚线 = EU 参考值 '+fmt(euRef,1)) : ''), 10.5, '#4b5a6a', 'start');
      vals.forEach(function(p, k){
        var h = p.value / maxV * plotH, x = L + k*step + (step - bw)/2, y = top + plotH - h;
        s += '<rect x="'+x.toFixed(1)+'" y="'+y.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+h.toFixed(1)+'" fill="#0d9488" rx="2"><title>'+esc(p.label+'：'+p.value+' EUR/MWh（'+p.period+'）')+'</title></rect>';
        s += txt(W, H, x + bw/2, top + plotH + 16, p.label.slice(0, 4), 10, '#1d2530', 'middle');
      });
      if(euRef != null){
        var ey = top + plotH - (euRef / maxV) * plotH;
        s += '<line x1="'+L+'" y1="'+ey.toFixed(1)+'" x2="'+(W-R)+'" y2="'+ey.toFixed(1)+'" stroke="#64748b" stroke-width="1.5" stroke-dasharray="4 3"/>'+
             txt(W, H, W - R - 2, ey - 5, 'EU 参考 '+fmt(euRef,1), 10, '#64748b', 'end');
      }
      s += '<line x1="'+L+'" y1="'+(top+plotH)+'" x2="'+(W-R)+'" y2="'+(top+plotH)+'" stroke="#cbd5e1"/>';
      $('chartPower').innerHTML = s;
      $('powerCaliber').innerHTML = '<b>电力形态 A（官方序列）</b>：以上为 Eurostat 同口径非居民电价，只用于欧洲区内同档对比；企业长协价/自备电成本另见下方说明，不混入本图。';
    }else{
      var mixTxt = (V.powerMix || []).map(function(m){ return esc(m.power_type) + ' '+m.n+' 项'; }).join('、');
      var powerEvs = (V.lanes && V.lanes[2]) ? V.lanes[2].items.slice(0, 3) : [];
      var s2 = txt(W, H, W/2, 46, '本区电力约束：以电源结构、合同锚点与事件为主', 14, '#0f766e', 'middle', ' font-weight="600"');
      s2 += txt(W, H, W/2, 86, '为什么不跨国画电价柱：自备气电、自备煤电、水电与网电成本口径不可比', 11.5, '#4b5a6a', 'middle');
      s2 += txt(W, H, W/2, 112, mixTxt ? ('库内已核项目电源类型档案：'+mixTxt) : '库内电源类型档案逐步补充中', 11, '#64748b', 'middle');
      for(var j=0;j<powerEvs.length;j++){
        var e = powerEvs[j];
        var label = e.start_date + ' ' + e.title.slice(0, 22) + (e.title.length > 22 ? '…' : '');
        s2 += txt(W, H, 40, 156 + j*32, label, 11, '#1d2530', 'start');
      }
      $('chartPower').innerHTML = s2;
      $('powerCaliber').innerHTML = '<b>电力形态 B/C</b>：企业电力合同/自备电结构作文字锚点展示（不连线不求均值）；上方及下方时间线列出本区电力约束事件原文链接。';
    }
  }

  function renderImpactLedger(){
    var rows = [];
    (V.impactByKind || []).forEach(function(g){
      var detail = '<details><summary>展开 '+g.items.length+' 条明细</summary><ul style="margin:4px 0;padding-left:16px;font-weight:400;font-size:11.5px;line-height:1.5">';
      if(!g.items.length) detail += '<li class="dim">本地区该性质暂无带吨数记录</li>';
      for(var i=0;i<g.items.length;i++){
        var it = g.items[i];
        detail += '<li>'+esc(it.country_name)+'｜'+esc(it.item.slice(0, 38))+(it.item.length>38?'…':'')+'：<b>'+esc(fmt(it.value,1))+'</b> 万吨/年（'+esc(it.display_period || it.period)+'）'+linkBtn(it.url,'原文')+'</li>';
      }
      detail += '</ul></details>';
      rows.push('<tr data-kind="'+esc(g.tonnage_kind)+'"><td style="text-align:left;font-weight:600">'+esc(g.label)+'</td>'+
        '<td style="text-align:left">'+g.row_count+'</td><td style="text-align:left"><b>'+esc(fmt(g.sum_value,1))+'</b></td>'+
        '<td style="text-align:left">'+esc(g.note)+'</td><td style="text-align:left">'+detail+'</td></tr>');
    });
    renderTable('tblCapPolicy', ['吨数性质（六类隔离）', '带数值行数', '组内小计（万吨/年）', '加总口径说明', '逐条明细与原文链接'], rows);
    $('capPolicyNote').innerHTML = '<b>安全加总规则</b>：本表只有 6 行、每组一个性质，<b>刻意不提供跨组总计</b>。单位均为年化产能口径（万吨/年）而非月度少产累计；只有第一类为「已核已兑现子集」，且不代表全区域完整净平衡。';
  }

  function renderTimeline(){
    var lanes = V.lanes || [];
    var dirMap = {cut:['收缩方向','#1e8449'], restore:['恢复方向','#0d9488'], mixed:['混合方向','#d97706'], neutral:['中性/框架','#64748b']};
    var sp = V.timelineSpan || {};
    var t0 = sp.min ? Date.parse(sp.min + 'T00:00:00') : 0, t1 = sp.max ? Date.parse(sp.max + 'T00:00:00') : 1;
    var spanMs = (t1 > t0 && !isNaN(t0) && !isNaN(t1)) ? (t1 - t0) : 1;

    var h = '<div class="subnote" style="margin-bottom:6px">方向色仅代表物理供给变化客观方向（收缩=绿、恢复=青、混合=橙、框架中性=灰），<b>不代表价格利好/利空</b>。日期按真实区间绘制位置，非日精度画区间带并标原精度。</div>';
    for(var l=0;l<lanes.length;l++){
      var ln = lanes[l];
      h += '<div style="margin-bottom:10px;padding:8px 10px;background:#fff;border:1px solid #e2e8f0;border-radius:8px">'+
           '<b style="font-size:12.5px">'+esc(ln.label)+'（'+ln.items.length+' 项）</b>';
      if(!ln.items.length){
        h += '<div class="dim" style="font-size:12px;margin-top:4px">本区该泳道暂无已落库事件</div>';
      }else{
        var show = ln.items.slice(0, 24);
        for(var i=0;i<show.length;i++){
          var ev = show[i], dc = dirMap[ev.direction] || dirMap.neutral;
          var dtLabel = ev.date_precision === 'day' ? ev.start_date : (ev.start_date + ' 至 ' + ev.end_date);
          var leftPct = 0, widthPct = 100;
          var ts = Date.parse(ev.start_date + 'T00:00:00'), te = Date.parse(ev.end_date + 'T00:00:00');
          if(!isNaN(ts) && !isNaN(te) && t1 > t0){
            leftPct = Math.max(0, Math.min(96, (ts - t0) / spanMs * 100));
            widthPct = Math.max(3, Math.min(100 - leftPct, Math.max((te - ts) / spanMs * 100, ev.date_precision === 'day' ? 1.5 : 4)));
          }
          var beyondRight = te > t1;
          if(beyondRight){ leftPct = 91; widthPct = 9; }
          h += '<div style="margin-top:6px;padding-top:4px;border-top:1px dashed #eef2f6;font-size:12px">'+
            '<span class="tag" style="background:#f1f5f9;color:#334155">'+esc(dtLabel)+'</span> '+
            '<span class="tag" style="background:'+dc[1]+'22;color:'+dc[1]+'">'+esc(dc[0])+'</span>'+
            (beyondRight ? ' <span class="dim" style="font-size:11px;color:#b45309">[远期框架超出主比例尺]</span>' : '')+
            (ev.affected_name ? ' <span class="dim" style="font-size:11px">影响：'+esc(ev.affected_name)+'</span>' : '')+
            '<div style="margin:2px 0">'+esc(ev.title)+(ev.shock_sum != null ? ' <b class="dim">（时点规模 '+esc(fmt(ev.shock_sum,1))+' 万吨/年）</b>' : '')+' '+linkBtn(ev.url,'原文')+'</div>'+
            '<div style="height:5px;background:#f1f5f9;border-radius:3px;position:relative;max-width:320px"><div style="position:absolute;left:'+leftPct.toFixed(1)+'%;width:'+widthPct.toFixed(1)+'%;height:5px;background:'+dc[1]+';border-radius:3px;opacity:.75"></div></div>'+
          '</div>';
        }
        if(ln.items.length > show.length){
          h += '<div class="subnote">另 '+ (ln.items.length - show.length) +' 项已收录于下方事件核对表。</div>';
        }
      }
      h += '</div>';
    }
    if(V.ownershipItems && V.ownershipItems.length){
      h += '<details style="margin-top:6px"><summary>经营与股权动态（不改变物理供给，共 '+V.ownershipItems.length+' 项，折叠备查）</summary><ul style="margin:6px 0;padding-left:18px;font-size:12px;line-height:1.6">';
      for(var j=0;j<V.ownershipItems.length;j++){
        var ow = V.ownershipItems[j];
        h += '<li>'+esc(ow.start_date)+'　'+esc(ow.title)+' '+linkBtn(ow.url,'原文')+'</li>';
      }
      h += '</ul></details>';
    }
    $('rEventsTimeline').innerHTML = h;

    var allEv = [];
    lanes.forEach(function(ln){ ln.items.forEach(function(e){ allEv.push({e:e, kindLabel:ln.label}); }); });
    allEv.sort(function(a, b){ return String(a.e.start_date).localeCompare(String(b.e.start_date)); });
    var evTrs = allEv.map(function(x){
      var e = x.e;
      return '<tr><td style="text-align:left">'+esc(e.start_date + ' / ' + e.end_date)+'</td><td style="text-align:left">'+esc(x.kindLabel.slice(5))+'</td>'+
        '<td style="text-align:left">'+esc(e.title)+'</td><td style="text-align:left">'+esc(e.direction)+'</td><td style="text-align:left">'+linkBtn(e.url,'原文')+'</td></tr>';
    });
    renderTable('tblEvents', ['起止日期', '泳道分类', '事件要点', '客观方向码', '来源'], evTrs);
  }

  function renderSources(){
    $('rRule').innerHTML = '<b>来源与追溯纪律</b><br>1. 每条数值都有主来源链接（单主来源 `source_id`），二手未追溯一律不可引用；<br>2. 本地不囤大体积原始 PDF；已核信源台账摘录就近展示，未核到页码的条目不编造页码；<br>3. 链接巡检状态以库内最近记录为准（当前多数来源尚未跑定期巡检，标 NULL 如实显示待巡检）。';
    var routeHtml = (REG.routeTitle ? ('<b>'+esc(REG.routeTitle)+'</b>') : '<b>口径与追溯路线</b>') + (REG.route && REG.route.length ? '<ul style="margin:4px 0;padding-left:18px">'+REG.route.map(function(t){ return '<li>'+esc(t)+'</li>'; }).join('')+'</ul>' : '<div class="subnote">来源 URL → 原文定位/摘录 → 数据点 ID，全部落库可回查。</div>');
    $('rRoute').innerHTML = routeHtml;

    var cards = V.sourceCards || [];
    function cardHtml(sc){
      var exHtml = '';
      if(sc.excerpts && sc.excerpts.length){
        exHtml = '<details style="margin-top:4px"><summary>已核要点摘录（来自信源核对台账，非逐行页码承诺）</summary><ul style="margin:4px 0;padding-left:16px;font-size:11.5px;line-height:1.5">'+
          sc.excerpts.map(function(e){ return '<li>'+esc(e.quote).replace(/\n/g, '<br>• ')+'</li>'; }).join('')+'</ul></details>';
      }
      return '<div class="panel" style="padding:10px 12px;margin-bottom:8px">'+
        '<b>'+esc(sc.org)+'</b>｜'+esc(sc.title)+'<br><span class="dim" style="font-size:11.5px">发布/日期：'+esc(sc.pub_date || '未注明')+'　·　支撑本区 '+sc.dp_count+' 个数据点　·　巡检：'+esc(sc.last_checked_on || '待定期巡检')+'</span><br>'+
        '<a href="'+esc(sc.url)+'" target="_blank" rel="noopener" style="font-size:12px">打开一手原文链接</a>'+exHtml+'</div>';
    }
    var firstN = cards.slice(0, 10).map(cardHtml).join('');
    var restN = cards.length > 10 ? ('<details><summary>展开其余 '+(cards.length - 10)+' 条来源（共 '+cards.length+' 条去重来源）</summary>'+cards.slice(10).map(cardHtml).join('')+'</details>') : '';
    $('rSourceLinks').innerHTML = firstN + restN;
  }

  function renderFoldFills(){
    var ids = ['tblCurCap', 'tblCurOut', 'tblPlanCap', 'tblPlanOut', 'tblEvents'];
    ids.forEach(function(id){ var el = $(id); if(el && !el.innerHTML) renderTable(id, ['说明'], []); });
  }

  renderHeaderAndKpis();
  renderCountryCap();
  renderOutputModule();
  renderPlan();
  renderPower();
  renderImpactLedger();
  renderTimeline();
  renderSources();
  renderFoldFills();
})();
