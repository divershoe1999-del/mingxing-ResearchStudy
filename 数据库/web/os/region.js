/* 海外分地区子页面通用渲染器：数据只读 window.OS_VIEW_DATA（由 scripts/build_os_view.py 从 al.db 规则视图导出）
 * 主视觉为国家整合图表 + KPI 卡 + 事件时间线卡片 + 来源链接墙；
 * 行式明细表保留在 <details> 折叠区内供核对（tblCurCap 等 ID 保持稳定供校验脚本检查）。 */
(function(){
  var REG = (window.OS_VIEW_DATA && window.OS_VIEW_DATA.regions) ? window.OS_VIEW_DATA.regions[document.body.dataset.region] : null;
  var $ = function(id){ return document.getElementById(id); };
  function esc(s){ return String(s==null?'':s).replace(/[&<>"]/g,function(c){
    return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]; }); }

  function linkBtn(url, text){
    return url ? '<a href="'+esc(url)+'" target="_blank" rel="noopener">'+(text||'核对原文')+'</a>' : '<span class="dim">无链接</span>';
  }

  /* ---------------- 折叠核对表 ---------------- */
  var BASE_TABLES = [
    { id:'tblCurCap',  cols:['企业 / 项目','国家','在产产能','建成产能','状态','口径','时点','来源'],
      keys:['company','country','operating','built','status','caliber','asof','url'] },
    { id:'tblCurOut',  cols:['指标','期间','数值','单位','口径','来源'],
      keys:['metric','period','value','unit','caliber','url'] },
    { id:'tblPlanCap', cols:['项目','国家','规划新增','计划投产','状态','来源'],
      keys:['project','country','addition','start','status','url'] },
    { id:'tblPlanOut', cols:['机构 / 口径','预测年份','预测产量','单位','假设说明','来源'],
      keys:['org','horizon','value','unit','assumption','url'] },
    { id:'tblEvents',  cols:['日期','主体 / 机构','类型','事件要点','影响方向','来源'],
      keys:['date','org','type','title','impact','url'] }
  ];
  var DATA_KEYS = ['curCap','curOut','planCap','planOut','events'];

  function renderTable(spec, rows, emptyNote){
    var h = '<thead><tr>';
    spec.cols.forEach(function(c){ h += '<th style="text-align:left">'+esc(c)+'</th>'; });
    h += '</tr></thead><tbody>';
    if(!rows || !rows.length){
      h += '<tr><td colspan="'+spec.cols.length+'" class="dim" style="text-align:center;padding:14px;white-space:normal">'+
           esc(emptyNote || '暂无已落库数据 · 待从一手来源填入')+'</td></tr>';
    } else {
      rows.forEach(function(r){
        h += '<tr>';
        spec.keys.forEach(function(k){
          var v = r[k];
          if(k === 'value' && (v == null || v === '') && r.num != null) v = r.num;
          if(k === 'url'){
            h += '<td style="text-align:left;white-space:normal">'+linkBtn(v, '打开原文')+'</td>';
          } else {
            h += '<td style="text-align:left;white-space:normal">'+esc(v)+'</td>';
          }
        });
        h += '</tr>';
      });
    }
    $(spec.id).innerHTML = h + '</tbody>';
  }

  /* ---------------- SVG 工具（保证 text x/y 在 viewBox 内） ---------------- */
  function svgEmpty(id, msg){
    $(id).innerHTML = '<rect x="0" y="0" width="10" height="10" fill="none"></rect>'+
      '<text x="30" y="80" font-size="13" fill="#9aa3af">'+esc(msg || '暂无已落库图表数据 · 待一手来源填入')+'</text>';
  }
  function txt(x, y, str, size, fill, anchor, extra){
    return '<text x="'+Math.round(x)+'" y="'+Math.round(y)+'" font-size="'+(size||11)+'" fill="'+(fill||'#4b5a6a')+'"'+
           (anchor ? ' text-anchor="'+anchor+'"' : '')+(extra||'')+'>'+esc(str)+'</text>';
  }

  function setLegend(id, items){
    if(!items || !items.length || !$(id)) return;
    $(id).innerHTML = items.map(function(it){
      return '<span><i class="'+(it.line?'ln':'')+'" style="background:'+it.color+'"></i>'+esc(it.label)+'</span>';
    }).join('');
  }
  function niceAxis(maxVal, targetCount, steps){
    steps = steps || [5,10,20,25,50,100,200];
    var maxS = maxVal*1.08, step = steps[steps.length-1];
    for(var i=0;i<steps.length;i++){
      if(maxS/steps[i] <= (targetCount||4) + 1){ step = steps[i]; break; }
    }
    var max = Math.ceil(maxVal*1.05/step)*step;
    var ticks = [];
    for(var t=0; t<=max+step*0.001 && ticks.length<9; t+=step){ ticks.push(Math.round(t*100)/100); }
    return {max:max, ticks:ticks};
  }
  function segSpec(){
    return REG.capSegments || [
      {k:'capRun', color:'#0d9488', label:'正常运营 / 在产'},
      {k:'capRestart', color:'#0284c7', label:'重启推进中'},
      {k:'capIdle', color:'#d97706', label:'停产闲置 / 条件性待定'}
    ];
  }

  /* 1. 国家现有产能堆叠条形图（viewBox 0 0 960 430） */
  function drawCapChart(){
    var rows = (REG.curCap || []).filter(function(r){ return r.builtNum != null; });
    var spec = segSpec();
    if(!rows.length){ svgEmpty('chartCurCap', REG.curCap && REG.curCap.length ? '产能数据暂为行式展示，图表待按国家整合字段填入' : '暂无已落库国家产能数据'); return; }
    var extraUn = rows.some(function(r){
      var sum = spec.reduce(function(a,s){ return a+(r[s.k]||0); }, 0);
      return r.builtNum - sum > 0.05;
    });
    var legendItems = spec.map(function(s){ return {color:s.color, label:s.label}; });
    if(extraUn) legendItems.push({color:'#94a3b8', label:REG.capUnsplitLabel || '其余未精确拆分产能'});
    setLegend('capLegend', legendItems);

    var x0 = 118, maxW = 690;
    var axis = niceAxis(Math.max.apply(null, rows.map(function(r){return r.builtNum;})), 5, [20,50,100,200]);
    var maxV = axis.max;
    var n = rows.length, yStart = 36, rowH = n <= 5 ? 44 : 33, bh = n <= 5 ? 26 : 22;
    var gridBot = Math.min(364, Math.max(300, yStart + n*rowH));
    var s = '';
    axis.ticks.forEach(function(t){
      var gx = x0 + t/maxV*maxW;
      s += '<line x1="'+Math.round(gx)+'" y1="24" x2="'+Math.round(gx)+'" y2="'+Math.round(gridBot)+'" stroke="#e5edf3" stroke-width="1"/>';
      s += txt(gx, Math.round(gridBot)+20, t, 10, '#8a97a5', 'middle');
    });
    rows.forEach(function(r, i){
      var y = yStart + i*rowH;
      var segs = spec.map(function(sp){ return {v:r[sp.k]||0, color:sp.color, name:sp.label}; });
      if(extraUn){
        var used = segs.reduce(function(a,sg){ return a+sg.v; },0);
        var rem = r.builtNum - used;
        if(rem > 0.05) segs.push({v:Math.round(rem*100)/100, color:'#94a3b8', name:REG.capUnsplitLabel || '其余未精确拆分产能'});
      }
      var cx = x0;
      var tip = r.country + '：建成口径 ' + r.built + ' 万吨/年；' + r.status + '（时点：' + r.asof + '）';
      s += txt(x0 - 8, y + bh*0.68, r.country, 12, '#1d2530', 'end', ' font-weight="600"');
      segs.forEach(function(sg){
        if(sg.v > 0.001){
          var w = sg.v/maxV*maxW;
          s += '<rect x="'+cx.toFixed(1)+'" y="'+y+'" width="'+w.toFixed(1)+'" height="'+bh+'" fill="'+sg.color+'" rx="1">'+
               '<title>'+esc(tip + '｜' + sg.name + '：' + sg.v + ' 万吨/年')+'</title></rect>';
          if(w > 38){
            s += txt(cx + w/2, y + bh*0.68, sg.v, 10.5, '#ffffff', 'middle', ' font-weight="600"');
          }
          cx += w;
        }
      });
      var endX = Math.min(x0 + maxW + 4, cx + 6);
      s += txt(endX, y + bh*0.68, String(r.built).replace(/\s+/g,''), 11, '#1d2530', 'start', ' font-weight="600"');
    });
    s += txt(x0 + maxW/2, 414, REG.capAxisNote || '建成 / 名义原铝产能（万吨/年，公司披露加总或官方产能口径；详见下方口径框）', 11, '#6b7684', 'middle');
    $('chartCurCap').innerHTML = s;
    $('capChartNote').textContent = REG.capChartNote || '注：色块含义见上方图例；悬停色块或展开下方核对表可查看逐条来源与口径。';
  }

  /* 2. IAI 月度产量柱线组合图（viewBox 0 0 600 330），支持全负同比 */
  function drawMonthlyChart(){
    var ms = REG.monthly || [];
    if(ms.length){ setLegend('monthlyLegend', [{color:'#8fd8d1', label:String(ms[0].period).slice(0,4)+' 月度产量'}, {color:'#0d9488', label:String(ms[ms.length-1].period).slice(0,4)+' 月度产量'}]); }
    if(!ms.length){ svgEmpty('chartMonthly'); return; }
    var maxVraw = Math.max.apply(null, ms.map(function(d){ return d.v; }));
    var maxV = niceAxis(maxVraw, 3, [10,20,25,50]).max;
    var yBase = 270, plotH = 214, topY = yBase - plotH, x0 = 46, totalW = 496;
    var yoys = ms.map(function(d){ return d.yoy; }).filter(function(v){ return typeof v === 'number'; });
    var lo = yoys.length ? Math.min.apply(null, yoys) : 0;
    var hi = yoys.length ? Math.max.apply(null, yoys) : 10;
    var minY = lo < 0 ? lo*1.12 : 0;
    var maxY = hi > 0 ? hi*1.08 + 0.3 : 2;
    var ySpan = maxY - minY || 10;
    function yOfYoy(v){ return yBase - ((v - minY)/ySpan)*plotH; }
    var yZero = yOfYoy(0);
    var axis = niceAxis(maxVraw, 3, [10,20,25,50]);
    maxV = axis.max;
    var s = '';
    axis.ticks.forEach(function(t){
      var gy = yBase - t/maxV*plotH;
      s += '<line x1="'+x0+'" y1="'+gy.toFixed(1)+'" x2="'+(x0+totalW)+'" y2="'+gy.toFixed(1)+'" stroke="#e5edf3" stroke-width="1"/>';
      s += txt(x0 - 6, gy + 4, t, 10, '#8a97a5', 'end');
    });
    if(lo < 0){
      s += '<line x1="'+x0+'" y1="'+yZero.toFixed(1)+'" x2="'+(x0+totalW)+'" y2="'+yZero.toFixed(1)+'" stroke="#d97706" stroke-width="1" stroke-dasharray="3 3" opacity="0.55"/>';
    }
    var yTicks = [];
    [10,5,2,1].forEach(function(step){
      if(yTicks.length) return;
      var cand = [];
      for(var t=Math.ceil((minY+0.5)/step)*step; t<=maxY-0.5; t+=step){ cand.push(Math.round(t*100)/100); }
      if(cand.length < 3) return;
      var ok = true;
      for(var j=1;j<cand.length;j++){ if(yOfYoy(cand[j-1]) - yOfYoy(cand[j]) < 22){ ok = false; break; } }
      if(ok) yTicks = cand;
    });
    yTicks.forEach(function(t){
      var gy = yOfYoy(t);
      s += txt(x0 + totalW + 6, gy + 4, t + '%', 9.5, '#b45309', 'start');
    });
    var step = totalW / ms.length, bw = step*0.62;
    var pts = [];
    var lastTickIdx = -99;
    ms.forEach(function(d, i){
      var bx = x0 + i*step + (step-bw)/2;
      var bh = (d.v/maxV)*plotH, by = yBase - bh;
      var curY4 = ms.length ? String(ms[ms.length-1].period).slice(0,4) : '';
      var col = String(d.period).slice(0,4) === curY4 ? '#0d9488' : '#8fd8d1';
      var yoyTxt = (typeof d.yoy === 'number') ? ('同比 '+(d.yoy>0?'+':'')+d.yoy+'%') : '同比暂缺';
      s += '<rect x="'+bx.toFixed(1)+'" y="'+by.toFixed(1)+'" width="'+bw.toFixed(1)+'" height="'+bh.toFixed(1)+'" fill="'+col+'" rx="1">'+
           '<title>'+d.period+'：'+d.v+' 万吨，'+yoyTxt+'</title></rect>';
      if(i - lastTickIdx >= 2 && (i % 2 === 0 || i === ms.length-1)){
        s += txt(bx + bw/2, 286, d.period.slice(2), 9.5, '#6b7684', 'middle');
        lastTickIdx = i;
      }
      if(typeof d.yoy === 'number'){
        var ly = Math.max(topY + 4, Math.min(yBase - 2, yOfYoy(d.yoy)));
        pts.push([bx + bw/2, ly, d.yoy]);
      }
      if(i === ms.length - 1){
        s += txt(bx + bw/2, by - 6, d.v, 10, '#0d9488', 'middle', ' font-weight="600"');
      }
    });
    if(pts.length){
      var path = pts.map(function(p, i){ return (i?'L':'M') + p[0].toFixed(1) + ' ' + p[1].toFixed(1); }).join(' ');
      s += '<path d="'+path+'" fill="none" stroke="#d97706" stroke-width="2"/>';
      pts.forEach(function(p, idx){ if(idx % 3 === 0 || idx === pts.length-1){ s += '<circle cx="'+p[0].toFixed(1)+'" cy="'+p[1].toFixed(1)+'" r="2.4" fill="#d97706"/>'; } });
      var last = pts[pts.length-1];
      var lyoy = last[2];
      var lastD = ms[ms.length - 1];
      var barLabelBaseY = (yBase - (lastD.v / maxV) * plotH) - 6;
      var labelY = (last[1] < topY + 45) ? (last[1] + 20) : (last[1] - 12);
      if(Math.abs(labelY - barLabelBaseY) < 18){
        labelY = last[1] + 22;
      }
      labelY = Math.max(topY + 14, Math.min(yBase - 8, labelY));
      var labelX = Math.min(x0 + totalW - 2, Math.max(x0 + 50, last[0]));
      s += '<rect x="'+(labelX - 50).toFixed(1)+'" y="'+(labelY - 11).toFixed(1)+'" width="52" height="15" fill="#ffffff" opacity="0.92" rx="2"/>';
      s += txt(labelX - 2, labelY, (lyoy > 0 ? '+' : '') + lyoy + '%', 10, '#b45309', 'end', ' font-weight="600"');
    }
    s += txt(x0, 24, '柱：万吨/月（左 0—'+maxV+'）', 10, '#0d7d73');
    s += txt(x0 + totalW, 24, '线：同比 %（右轴）', 10, '#b45309', 'end');
    s += txt(x0 + totalW/2, 318, REG.monthlyNote || '月份（按库内序列动态排列；来源：IAI 官方月度导出）', 10, '#6b7684', 'middle');
    $('chartMonthly').innerHTML = s;
  }

  /* 3. USGS 同口径国家对照双柱图（viewBox 0 0 600 330），组数自适应 */
  function drawUsgsChart(){
    var rows = REG.usgsCompare || [];
    if(!rows.length){ svgEmpty('chartUsgs', REG.usgsNa || '暂无已落库图表数据 · 待一手来源填入'); return; }
    var maxVraw = Math.max.apply(null, rows.map(function(r){ return Math.max(r.cap||0, r.out||0); }));
    var axis = niceAxis(maxVraw, 4, [50,100,150,200]);
    var maxV = axis.max, yBase = 266, plotH = 210, xL = 44, xR = 566;
    var s = '';
    axis.ticks.forEach(function(t){
      var gy = yBase - t/maxV*plotH;
      s += '<line x1="'+xL+'" y1="'+gy.toFixed(1)+'" x2="'+xR+'" y2="'+gy.toFixed(1)+'" stroke="#e5edf3" stroke-width="1"/>';
      s += txt(xL - 6, gy + 4, t, 10, '#8a97a5', 'end');
    });
    var n = rows.length, bw = n >= 4 ? 38 : (n === 2 ? 58 : 50);
    rows.forEach(function(r, i){
      var c = xL + (xR - xL)*(i + 0.5)/n;
      var h1 = (r.cap||0)/maxV*plotH, h2 = (r.out==null ? 0 : r.out/maxV*plotH);
      s += '<rect x="'+(c - bw - 4).toFixed(1)+'" y="'+(yBase - h1).toFixed(1)+'" width="'+bw+'" height="'+h1.toFixed(1)+'" fill="#7ccbc3" rx="2">'+
           '<title>'+esc(r.country + ' 年末产能：' + r.cap + ' 万吨/年')+'</title></rect>';
      s += '<rect x="'+(c + 4).toFixed(1)+'" y="'+(yBase - h2).toFixed(1)+'" width="'+bw+'" height="'+h2.toFixed(1)+'" fill="#0d9488" rx="2">'+
           '<title>'+esc(r.country + ' ' + (REG.usgsOutYearLabel || 'USGS 对照年') + ' 产量：' + (r.out==null ? '缺同年数据' : r.out) + ' 万吨（USGS 口径）')+'</title></rect>';
      s += txt(c - bw/2 - 4, yBase - h1 - 7, r.cap.toFixed(1), 10.5, '#0d7d73', 'middle', ' font-weight="600"');
      s += txt(c + bw/2 + 4, yBase - h2 - 7, (r.out==null ? '—' : r.out.toFixed(1)), 10.5, '#0d9488', 'middle', ' font-weight="600"');
      s += txt(c, yBase + 22, r.country, 12, '#1d2530', 'middle', ' font-weight="600"');
    });
    s += txt(300, 316, REG.usgsAxisNote || 'USGS MCS 同一表国家口径（e 为估计值、三位有效数字舍入）', 10.5, '#6b7684', 'middle');
    $('chartUsgs').innerHTML = s;
  }

  /* 4. 复产与规划项目分级条形图（viewBox 0 0 600 300） */
  function drawPlanChart(){
    var bars = REG.planBars || [];
    if(!bars.length){
      var hasP = (REG.planCap || []).length > 0;
      svgEmpty('chartPlanCap', hasP ? '规划项目见下方折叠核对表' : '暂无已核实的规划/复产产能项目');
      return;
    }
    var colors = {done:'#0d9488', ongoing:'#0284c7', cond:'#d97706'};
    var maxB = Math.max.apply(null, bars.map(function(b){ return b.v; }));
    var axis = niceAxis(maxB, 4, [10,15,20,25,50,100]);
    var maxV = axis.max, x0 = 176, maxW = 262;
    var s = '';
    axis.ticks.forEach(function(t){
      var gx = x0 + t/maxV*maxW;
      s += '<line x1="'+Math.round(gx)+'" y1="24" x2="'+Math.round(gx)+'" y2="242" stroke="#e5edf3" stroke-width="1"/>';
      s += txt(gx, 260, t, 10, '#8a97a5', 'middle');
    });
    bars.forEach(function(b, i){
      var y = 30 + i*50, bh = 24;
      var w = b.v/maxV*maxW;
      s += txt(x0 - 8, y + 16, String(b.label).split('（')[0], 10.8, '#1d2530', 'end');
      s += '<rect x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="'+bh+'" fill="'+(colors[b.kind]||'#94a3b8')+'" rx="2">'+
           '<title>'+esc(b.label + '：' + b.v + ' 万吨/年（' + b.tag + '）。' + b.note)+'</title></rect>';
      s += txt(Math.min(592, x0 + w + 6), y + 16, b.v + '（' + b.tag + '）', 10, '#1d2530', 'start', ' font-weight="600"');
    });
    s += txt(x0 + maxW/2, 286, REG.planAxisNote || '产能规模（万吨/年）：条件性规划未批准动工前不计入供给', 10, '#6b7684', 'middle');
    $('chartPlanCap').innerHTML = s;
  }

  /* 5. 右下槽位：欧洲画电价；若提供 progressBars 则画官方披露的进度（%） */
  function drawPowerChart(){
    if(REG.progressBars && REG.progressBars.length){ drawProgressChart(); return; }
    var ps = REG.powerPrices || [];
    if(!ps.length){
      if(REG.powerNa){
        var raw = String(REG.powerNa), clauses = raw.split(/(?<=[，。：；、])/), lines = [], buf = '';
        clauses.forEach(function(cl){
          if((buf + cl).length > 36 && buf){ lines.push(buf); buf = ''; }
          while(cl.length > 36){ lines.push(cl.slice(0,36)); cl = cl.slice(36); }
          buf += cl;
        });
        if(buf) lines.push(buf);
        var s0 = '<rect x="0" y="0" width="600" height="300" rx="6" fill="#f8fafc"/>';
        s0 += '<rect x="24" y="34" width="552" height="232" rx="8" fill="#ffffff" stroke="#e2e8f0" stroke-width="1"/>';
        lines.slice(0,7).forEach(function(ln, li){
          s0 += txt(42, 68 + li*27, ln, 11.5, li === 0 ? '#1d2530' : '#4b5a6a', null, li === 0 ? ' font-weight="600"' : '');
        });
        $('chartPower').innerHTML = s0;
      } else svgEmpty('chartPower');
      return;
    }
    var x0 = 118, maxW = 400, maxV = 180;
    var s = '', meanX = null;
    ps.forEach(function(p, i){
      if(p.geo === 'EU27_2020') meanX = x0 + p.eurKwh*1000/maxV*maxW;
    });
    [0,60,120,180].forEach(function(t){
      var gx = x0 + t/maxV*maxW;
      s += '<line x1="'+Math.round(gx)+'" y1="14" x2="'+Math.round(gx)+'" y2="252" stroke="#e5edf3" stroke-width="1"/>';
      s += txt(gx, 268, t, 9.5, '#8a97a5', 'middle');
    });
    ps.forEach(function(p, i){
      var y = 18 + i*29, bh = 18, v = p.eurKwh*1000;
      var w = v/maxV*maxW;
      var name = p.geo === 'EU27_2020' ? '欧盟均值' : p.name;
      var col = p.geo === 'EU27_2020' ? '#64748b' : '#0d9488';
      s += txt(x0 - 8, y + 14, name, 10.5, '#1d2530', 'end');
      s += '<rect x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="'+bh+'" fill="'+col+'" rx="2">'+
           '<title>'+esc(p.name + '：含税 ' + p.eurKwh + ' EUR/kWh（' + v.toFixed(1) + ' EUR/MWh），不含税 X_TAX ' + p.xTaxKwh + ' EUR/kWh')+'</title></rect>';
      s += txt(x0 + w + 5, y + 14, v.toFixed(1), 10, '#1d2530', 'start');
    });
    if(meanX != null){
      s += '<line x1="'+meanX.toFixed(1)+'" y1="14" x2="'+meanX.toFixed(1)+'" y2="252" stroke="#64748b" stroke-width="1.2" stroke-dasharray="4 3"/>';
    }
    s += txt(x0 + maxW/2, 290, '欧元 / 兆瓦时（含税 I_TAX；Eurostat band IG 半年度）', 10, '#6b7684', 'middle');
    $('chartPower').innerHTML = s;
  }

  function drawProgressChart(){
    var ps = REG.progressBars || [];
    setLegend('powerLegend', ps.map(function(p){ return {color:p.color||'#0284c7', label:p.legend || p.short}; }));
    var maxRaw = Math.max.apply(null, ps.map(function(p){ return p.v || 0; }).concat([100]));
    var maxV = maxRaw <= 100 ? 100 : Math.ceil(maxRaw / 25) * 25;
    var x0 = 168, maxW = 330;
    var s = '', t;
    for(t = 0; t <= maxV; t += 25){
      var gx = x0 + t/maxV*maxW;
      s += '<line x1="'+gx+'" y1="18" x2="'+gx+'" y2="236" stroke="#e5edf3" stroke-width="1"/>';
      s += txt(gx, 253, t + '%', 10, '#8a97a5', 'middle');
    }
    ps.forEach(function(p, i){
      var y = 30 + i*62, bh = 26, col = p.color || '#0284c7';
      var w = p.v/maxV*maxW, valStr = String(p.v) + '%';
      s += txt(x0 - 8, y + 18, p.label, 10.8, '#1d2530', 'end', ' font-weight="600"');
      s += '<rect x="'+x0+'" y="'+y+'" width="'+w.toFixed(1)+'" height="'+bh+'" fill="'+col+'" rx="2">'+
           '<title>'+esc(p.short + '：' + p.v + '%（' + p.tag + '，时点 ' + p.period + '）。' + p.note)+'</title></rect>';
      s += txt(x0 + w + 6, y + 18, valStr, 12, col, 'start', ' font-weight="700"');
      if(p.tag && p.tag.length <= 16){
        var tagX = x0 + w + 14 + valStr.length * 7.5;
        if(tagX + p.tag.length * 10.2 > 592){
          s += txt(x0 + w + 6, y + 39, p.tag, 9.5, '#6b7684', 'start');
        } else {
          s += txt(tagX, y + 18, p.tag, 9.5, '#6b7684', 'start');
        }
      }
    });
    s += txt(x0 + maxW/2, 286, REG.progressAxisNote || '官方披露比例（%）：各条统计定义不同，详见下方口径框', 10, '#6b7684', 'middle');
    $('chartPower').innerHTML = s;
  }

  /* ---------------- KPI / 时间线 / 来源墙 ---------------- */
  function renderKpis(){
    var ks = REG.kpis || [];
    if(!ks.length){
      $('rKpis').innerHTML = '<div class="subnote">本页尚未填入国家整合数据；已落库区域总量序列请见海外总览页。</div>';
      return;
    }
    $('rKpis').innerHTML = '<div class="grid" style="grid-template-columns:repeat(4,minmax(0,1fr));gap:10px">'+
      ks.map(function(k){
        return '<div class="card" style="padding:12px 14px">'+
          '<div class="subnote" style="margin:0">'+esc(k.label)+'</div>'+
          '<div style="font-size:24px;font-weight:700;color:var(--os);margin:4px 0 2px">'+esc(k.value)+
            '<span style="font-size:12px;font-weight:500;color:var(--muted);margin-left:4px">'+esc(k.unit)+'</span></div>'+
          '<div class="subnote" style="margin:0 0 6px">'+esc(k.sub)+'</div>'+
          linkBtn(k.url, '查看一手来源')+'</div>';
      }).join('') + '</div>';
  }

  function renderCapPolicy(){
    var rows = REG.capPolicy || [];
    var cols = ['日期', '影响分组', '新闻 / 政策事项', '影响产能（万吨/年）', '关键条件与口径说明', '发布主体', '原文链接'];
    var h = '<thead><tr>' + cols.map(function(c, i){ return '<th style="text-align:'+(i===3?'right':'left')+'">'+esc(c)+'</th>'; }).join('') + '</tr></thead><tbody>';
    if(!rows.length){
      h += '<tr><td colspan="'+cols.length+'" class="dim" style="text-align:center;padding:14px">暂无规划建设/减少产能的新闻与政策记录</td></tr></tbody>';
      $('tblCapPolicy').innerHTML = h;
      $('capPolicyNote').textContent = '';
      return;
    }
    rows.forEach(function(r){
      var numStr = (r.capNum != null && typeof r.capNum === 'number') ? String(r.capNum) : (r.valueText || '—');
      var numCol = r.capNum < 0 ? 'color:#b42318;font-weight:600' : (r.capNum > 0 ? 'color:#0d7d73;font-weight:600' : 'color:#9aa3af');
      h += '<tr>'+
        '<td style="text-align:left;min-width:96px;white-space:normal">'+esc(r.date)+'</td>'+
        '<td style="text-align:left;white-space:normal">'+esc(r.group)+'</td>'+
        '<td style="text-align:left;white-space:normal;font-weight:500">'+esc(r.item)+'</td>'+
        '<td style="white-space:nowrap;text-align:right;'+numCol+'">'+esc(numStr)+'</td>'+
        '<td style="text-align:left;white-space:normal">'+esc(r.condition)+'</td>'+
        '<td style="text-align:left;white-space:normal">'+esc(r.org)+'</td>'+
        '<td style="text-align:left;white-space:nowrap">'+linkBtn(r.url, '原文链接')+'</td></tr>';
    });
    // 分组小计：优先直接显示 SQL 视图 v_os_cap_impact_summary 算好的小计（页面只显示，不在前端另算一套）
    if(REG.capPolicyGroups && REG.capPolicyGroups.length){
      REG.capPolicyGroups.forEach(function(g){
        h += '<tr style="background:#f8fafc;font-weight:600">'+
          '<td style="text-align:left">小计</td><td style="text-align:left">'+esc(g.group)+'</td><td style="text-align:left">'+esc(g.caption || ('本组数值行加总（共 '+g.numericCount+' 行带数字）'))+'</td>'+
          '<td style="text-align:right;color:'+(g.sumValue<0?'#b42318':'#1d2530')+'">'+esc(g.subtotal)+'</td>'+
          '<td colspan="3" class="dim" style="text-align:left;font-weight:400">单位：万吨/年'+(g.numericCount>0?'':'（本组官方未披露精确产能吨数，不以 0 代替）')+'</td></tr>';
      });
    } else {
      var order = [];
      var sums = {}, cnts = {};
      rows.forEach(function(r){
        if(order.indexOf(r.group) < 0){ order.push(r.group); sums[r.group] = 0; cnts[r.group] = 0; }
        if(typeof r.capNum === 'number'){ sums[r.group] += r.capNum; cnts[r.group] += 1; }
      });
      order.forEach(function(g){
        var txtVal = cnts[g] > 0 ? String(Math.round(sums[g]*10000)/10000) : '—';
        h += '<tr style="background:#f8fafc;font-weight:600">'+
          '<td style="text-align:left">小计</td><td style="text-align:left">'+esc(g)+'</td><td style="text-align:left">本组数值行加总（共 '+cnts[g]+' 行带数字）</td>'+
          '<td style="text-align:right;color:'+(sums[g]<0?'#b42318':'#1d2530')+'">'+esc(txtVal)+'</td>'+
          '<td colspan="3" class="dim" style="text-align:left;font-weight:400">单位：万吨/年'+(cnts[g]>0?'':'（本组官方未披露精确产能吨数，不以 0 代替）')+'</td></tr>';
      });
    }
    h += '</tbody>';
    $('tblCapPolicy').innerHTML = h;
    $('capPolicyNote').textContent = REG.capPolicyNoteText || '加总说明：数字列可直接复制到 Excel 求和（单元格内无中文单位，正数为产能增加/复产方向、负数为停产/闲置方向）。由于「已兑现」「进行中」「条件性规划」「存量闲置基数」兑现确定性完全不同，底部只按组给算术小计，不提供跨组混合净合计。无精确吨数的事件（如官方只披露比例或槽台数）一律记「—」不参与加总。';
  }

  function renderTimeline(){
    var es = REG.events || [];
    if(!es.length){ $('rEventsTimeline').innerHTML = '<div class="subnote">暂无已落库事件记录</div>'; return; }
    var clsMap = {good:'tag pri', policy:'tag os', warn:'tag warn', neutral:''};
    $('rEventsTimeline').innerHTML = es.map(function(e){
      var tc = clsMap[e.tone] || '';
      return '<div class="card" style="padding:10px 13px;border-left:3px solid '+
        (e.tone==='good' ? '#0d9488' : (e.tone==='warn' ? '#d97706' : (e.tone==='policy' ? '#0284c7' : '#94a3b8')))+'">'+
        '<div style="display:flex;justify-content:space-between;gap:6px;align-items:center;flex-wrap:wrap">'+
          '<span style="font-weight:600;font-size:12px;color:var(--text)">'+esc(e.date)+'</span>'+
          '<span class="tag '+tc+'" style="font-size:10.5px">'+esc(e.type)+'</span></div>'+
        '<div style="font-weight:600;font-size:12.5px;margin:5px 0 4px;line-height:1.5">'+esc(e.title)+'</div>'+
        '<div class="subnote" style="margin:0 0 5px">影响：'+esc(e.impact)+'</div>'+
        '<div style="display:flex;justify-content:space-between;font-size:11.5px;color:var(--muted)"><span>'+esc(e.org)+'</span>'+
        linkBtn(e.url, '原文链接 →')+'</div></div>';
    }).join('');
  }

  function renderSources(){
    var gs = REG.sourceGroups || [];
    if(!gs.length){ $('rSourceLinks').innerHTML = ''; return; }
    var chipStyle = 'display:inline-block;margin:4px 8px 4px 0;padding:4px 10px;border:1px solid var(--line);border-radius:6px;font-size:12px;background:#f8fafc;color:var(--os);text-decoration:none';
    $('rSourceLinks').innerHTML = gs.map(function(g){
      return '<div class="panel" style="margin-top:8px;padding:10px 14px"><div style="font-weight:600;font-size:12.5px;margin-bottom:4px">'+esc(g.group)+'</div><div>'+
        g.items.map(function(it){
          return '<a href="'+esc(it.url)+'" target="_blank" rel="noopener" style="'+chipStyle+'" title="'+esc(it.url)+'">'+esc(it.label)+' ↗</a>';
        }).join('') + '</div></div>';
    }).join('');
  }

  if(!REG) return;
  document.title = REG.name + ' · 海外地区子页 · 电解铝研究库';
  $('rName').textContent = REG.name;
  $('rSub').textContent = 'IAI 区域列：' + REG.iaiCol;
  $('rMetric').textContent = REG.metricId;
  $('rLead').textContent = REG.lead;
  function fillBox(id, title, arr, fallback){
    var list = (arr && arr.length) ? arr : (REG.caliber && REG.caliber.length && id === 'outCaliber' ? REG.caliber : [fallback]);
    $(id).innerHTML = '<b>'+esc(title)+'</b><ul class="plain" style="margin:4px 0 0;padding-left:16px">'+
      list.map(function(x){ return '<li style="margin-bottom:3px">'+esc(x)+'</li>'; }).join('')+'</ul>';
  }
  var bt = REG.boxTitles || {};
  fillBox('capCaliber', bt.capCaliber || '现有产能口径要点', REG.capCaliber, '现有产能表/图尚未按国家填入；下方折叠表将在填入后显示口径与来源链接。');
  fillBox('outCaliber', bt.outCaliber || '月度产量口径要点（IAI）', REG.outCaliber, '本模块记录 IAI 官方月度原铝产量口径；填入数据后在此列出具体口径说明。');
  fillBox('usgsCaliber', bt.usgsCaliber || '为什么这里有 USGS 数据，以及 2025e 是什么？', REG.usgsCaliber, '外部官方对照锚点模块：用于引入免费公开的国家年末产能统计作交叉验证，当前地区尚未填入对照数据。');
  fillBox('planCaliber', bt.planCaliber || '规划与复产图口径要点', REG.planCaliber, '规划与条件性项目须与已实现供给分开；本模块填入后在此说明各项目条件。');
  fillBox('powerCaliber', bt.powerCaliber || '电价图口径要点（Eurostat）', REG.powerCaliber, '标准档位非居民电价仅作区域成本背景，不等于电解铝厂专属长期电力合同实际结算价。');
  Object.keys(REG.texts || {}).forEach(function(id){
    if($(id) && REG.texts[id] != null) $(id).textContent = REG.texts[id];
  });
  if(REG.planLegend){ setLegend('planLegend', REG.planLegend); }
  $('rRoute').innerHTML = '<b>' + esc(REG.routeTitle || '一手来源路线（待补数据）') + '</b><ul class="plain" style="margin-top:4px">'+
    (REG.route||[]).map(function(x){ return '<li>'+esc(x)+'</li>'; }).join('')+'</ul>';
  $('rRule').innerHTML = '<b>落库与链接追溯纪律</b>　每条数据与每张图都对应可追溯的原始链接（已同步进数据库 source.url）；'+
    '本地不保存大体积原始文件副本，只保留链接、来源元数据与关键数值摘录。计划/条件性产能与已实现分开，二手转引比例不作一手可用值。';

  renderKpis();
  drawCapChart();
  drawMonthlyChart();
  drawUsgsChart();
  drawPlanChart();
  drawPowerChart();
  renderCapPolicy();
  renderTimeline();
  renderSources();

  var capSpec = REG.capByCountry ?
    { id:'tblCurCap', cols:['国家','整合主体与构成','在产情况','建成（万吨/年）','状态与闲置','国家口径要点','时点','来源'],
      keys:['country','company','operating','built','status','caliber','asof','url'] } : BASE_TABLES[0];
  var specs = [capSpec].concat(BASE_TABLES.slice(1)).map(function(spec){
    var over = (REG.tableCols || {})[spec.id];
    return over ? { id:spec.id, cols:over, keys:spec.keys } : spec;
  });
  specs.forEach(function(spec, i){
    var emptyNote = DATA_KEYS[i] === 'planOut' ? REG.planOutNote : '';
    renderTable(spec, REG[DATA_KEYS[i]], emptyNote);
  });

  var filled = DATA_KEYS.some(function(k){ return (REG[k]||[]).length > 0; });
  if(filled){
    [].forEach.call(document.querySelectorAll('.tag.skeleton'), function(x){ x.textContent='已落库'; x.className='tag pri'; });
  }
})();
