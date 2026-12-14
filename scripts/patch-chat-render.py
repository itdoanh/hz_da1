from pathlib import Path
p=Path(r'C:\code\hz\js\hz-chat.js')
s=p.read_text(encoding='utf-8')
anchor="function thinking(){"
renderer=r'''function esc(v){return String(v==null?'':v);}
function blockCompare(b){
  var heads=(b.products||[]).map(function(p){
    return '<th scope="col"><div class="hz-cmp-head">'
      +(p.image?'<img src="'+U.esc(p.image)+'" alt="" loading="lazy">':'')
      +'<div><b>'+U.esc(p.name)+'</b><small>'+U.esc(p.ma)+'</small></div></div></th>';
  }).join('');
  var body=(b.rows||[]).map(function(r){
    var bestIdx=-1;
    if(r.better){var vals=(r.values||[]).map(function(v){return Number(v.raw)||0;});
      bestIdx=r.better==='min'?vals.indexOf(Math.min.apply(null,vals)):vals.indexOf(Math.max.apply(null,vals));}
    var cells=(r.values||[]).map(function(v,i){
      var cls=i===bestIdx?' hz-cmp-cell--best':'';
      var tag=i===bestIdx?' <span class="hz-cmp-badge">'+(r.better==='min'?'Rẻ hơn':'Tốt hơn')+'</span>':'';
      return '<td class="hz-cmp-cell'+cls+'">'+U.esc(v.text)+tag+'</td>';
    }).join('');
    return '<tr><th scope="row">'+U.esc(r.label)+'</th>'+cells+'</tr>';
  }).join('');
  return '<div class="hz-block hz-block--compare"><div class="hz-block__title"><span aria-hidden="true">⚖️</span> '+U.esc(b.title||'So sánh')+'</div>'
    +'<div class="hz-cmp-scroll"><table class="hz-cmp-table"><thead><tr><th scope="col">Tiêu chí</th>'+heads+'</tr></thead><tbody>'+body+'</tbody></table></div></div>';
}
function blockChart(b){
  var max=Math.max.apply(null,(b.series||[]).map(function(x){return Number(x.value)||0;}))||1;
  var bars=(b.series||[]).map(function(x){
    var pct=Math.max(3,Math.round((Number(x.value)||0)/max*100));
    return '<div class="hz-bar-row"><span class="hz-bar-label" title="'+U.esc(x.label)+'">'+U.esc(x.label)+'</span>'
      +'<div class="hz-bar-track" role="img" aria-label="'+U.esc(x.label)+': '+U.esc(x.value)+' '+(b.unit||'')+'"><div class="hz-bar-fill" style="width:'+pct+'%"></div></div>'
      +'<span class="hz-bar-value">'+U.esc(x.value)+'</span></div>';
  }).join('');
  return '<div class="hz-block hz-block--chart"><div class="hz-block__title"><span aria-hidden="true">📊</span> '+U.esc(b.title||'Biểu đồ')+'</div>'+bars+'</div>';
}
function blockMetrics(b){
  var cards=(b.items||[]).map(function(x){
    return '<div class="hz-metric"><small>'+U.esc(x.label)+'</small><b>'+U.esc(x.value)+'</b></div>';
  }).join('');
  return '<div class="hz-block hz-block--metrics"><div class="hz-block__title"><span aria-hidden="true">✨</span> '+U.esc(b.title||'Thông số')+'</div><div class="hz-metrics-grid">'+cards+'</div></div>';
}
function blockSpecs(b){
  var rows=(b.items||[]).map(function(x){
    return '<div class="hz-spec"><dt>'+U.esc(x.label)+'</dt><dd>'+U.esc(x.value)+'</dd></div>';
  }).join('');
  return '<div class="hz-block hz-block--specs"><div class="hz-block__title"><span aria-hidden="true">🎯</span> '+U.esc(b.title||'Thông số')+'</div><dl class="hz-specs-grid">'+rows+'</dl></div>';
}
function blockInsight(b){
  return '<div class="hz-block hz-block--insight"><div class="hz-block__title"><span aria-hidden="true">💡</span> '+U.esc(b.title||'Ghi chú')+'</div><p>'+U.esc(b.text||'')+'</p></div>';
}
function renderBlocks($wrap,blocks){
  if(!blocks||!blocks.length)return;
  var $host=$('<div class="hz-chat-blocks"></div>');
  blocks.forEach(function(b){
    var html='';
    if(b.kind==='compare')html=blockCompare(b);
    else if(b.kind==='chart')html=blockChart(b);
    else if(b.kind==='metrics')html=blockMetrics(b);
    else if(b.kind==='specs')html=blockSpecs(b);
    else if(b.kind==='insight')html=blockInsight(b);
    if(html)$host.append(html);
  });
  $wrap.append($host);
}
'''
assert anchor in s
s=s.replace(anchor,renderer+'\n'+anchor,1)
old="""  if(products&&products.length){var $box=$('<div class="hz-chat-prods"></div>'); products.forEach(function(p){$box.append(productMini(p));}); wrap.append($box);}"""
new="""  if(products&&products.length&&!(blocks&&blocks.some(function(b){return b.kind==='compare';}))){var $box=$('<div class="hz-chat-prods"></div>'); products.forEach(function(p){$box.append(productMini(p));}); wrap.append($box);}
  renderBlocks(wrap,blocks);"""
assert old in s
s=s.replace(old,new,1)
s=s.replace('function addMsg(role,text,products,chips){','function addMsg(role,text,products,chips,blocks){',1)
s=s.replace("addMsg('bot',U.esc(ans.text),ans.products,ans.chips);","addMsg('bot',U.esc(ans.text),ans.products,ans.chips,ans.blocks);",1)
p.write_text(s,encoding='utf-8')
print('renderer installed')
