(function(global,$){
'use strict';
var U=global.HZUI;
function isAdminPage(){return /admin\.html/.test(location.pathname);}
function money(n){return U?U.money(n):n;}
function productMini(p){
  return '<a class="hz-chat-prod" href="product-detail.html?id='+encodeURIComponent(p.MaSP)+'">'
   +'<img loading="lazy" aria-hidden="true" src="'+U.esc((p.DanhSachHinhAnh||[])[0]||'')+'" alt="">'
   +'<span><b>'+U.esc(p.TenSP)+'</b><small>'+U.esc(p.TenDM||'')+' • '+U.esc(p.TenTH||'')+'</small></span>'
   +'<span class="hz-chat-prod__price">'+money(p.GiaKhuyenMai||p.GiaGoc)+'</span></a>';
}
function addMsg(role,text,products,chips,blocks){
  var $log=$('#hz-chat-log'); if(!$log.length)return;
  var wrap=$('<div class="hz-chat-msg hz-chat-msg--'+role+'"></div>');
  var clean=String(text||'').replace(/\n/g,'<br>');
  wrap.append('<div class="hz-chat-msg__bubble">'+clean+'</div>');
  if(products&&products.length&&!(blocks&&blocks.some(function(b){return b.kind==='compare';}))){var $box=$('<div class="hz-chat-prods"></div>'); products.forEach(function(p){$box.append(productMini(p));}); wrap.append($box);}
  renderBlocks(wrap,blocks);
  if(chips&&chips.length){var $ch=$('<div class="hz-chat-chips"></div>'); chips.forEach(function(c){$ch.append('<button type="button" class="hz-chip hz-chat-chip">'+U.esc(c)+'</button>');}); wrap.append($ch);}
  $log.append(wrap); $log.scrollTop($log[0].scrollHeight);
}
function esc(v){return String(v==null?'':v);}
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
      +'<span class="hz-bar-value">'+U.esc(x.display!=null?x.display:x.value)+'</span></div>';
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

function thinking(){
  var $log=$('#hz-chat-log'); var $t=$('<div class="hz-chat-msg hz-chat-msg--bot" id="hz-chat-thinking"><div class="hz-chat-msg__bubble hz-chat-thinking"><span></span><span></span><span></span> AI đang phân tích…</div></div>');
  $log.append($t); $log.scrollTop($log[0].scrollHeight);
}
function unthink(){$('#hz-chat-thinking').remove();}
function currentProductId(){
  try{var m=String(location.search||'').match(/[?&]id=(SP\d+)/i); return m?m[1].toUpperCase():null;}catch(e){return null;}
}
function send(text){
  var msg=String(text||'').trim(); if(!msg)return;
  addMsg('user',U.esc(msg));
  thinking();
  setTimeout(function(){
    unthink();
    try{
      var ans=isAdminPage()?global.HZAI.answerAdmin(msg):global.HZAI.answerCustomer(msg,{currentId:currentProductId()});
      addMsg('bot',U.esc(ans.text),ans.products,ans.chips,ans.blocks);
      if(global.HZReco)global.HZReco.recordSearch(msg);
    }catch(e){ addMsg('bot','Xin lỗi, mình gặp lỗi khi phân tích. Bạn thử lại câu ngắn gọn hơn nhé.',[],global.HZAI?global.HZAI.suggestChips():[]); }
  },450);
}
function proactiveCheck(force){
  if(isAdminPage())return;
  if($('#hz-chat-log .hz-chat-msg').length&&!force)return;
  var pro=global.HZAI?global.HZAI.proactive():null;
  if(pro)addMsg('bot',U.esc(pro.text),[],pro.chips);
}
function toggle(open){
  var $p=$('#hz-chat-panel'); var willOpen=(typeof open==='boolean')?open:!$p.hasClass('is-open');
  $p.toggleClass('is-open',willOpen);
  if(willOpen){ proactiveCheck(); setTimeout(function(){$('#hz-chat-input').focus();},120); }
}
function buildWidget(target){
  if($('#hz-chat-fab').length)return;
  var admin=isAdminPage();
  var title=admin?'AI Quản trị HZ — phân tích cửa hàng':'Trợ lý AI HZ — chạy trên trình duyệt';
  var sub=admin?'Hỏi doanh thu, tồn kho, đơn chờ, xu hướng tìm kiếm…':'Hỏi đáp & gợi ý sản phẩm theo nhu cầu của bạn';
  var curId=currentProductId(); var curProd=null;
  try{curProd=(!admin&&curId&&global.HZStore&&global.HZStore.getProduct)?global.HZStore.getProduct(curId):null;}catch(e){}
  var welcome=admin?'Chào quản trị viên! Mình phân tích trực tiếp dữ liệu cửa hàng. Hỏi "doanh thu thế nào?", "sắp hết hàng gì?", "nên nhập hàng gì?"'
    :(curProd?('Bạn đang xem "'+curProd.TenSP+'" ('+curProd.MaSP+') — mình đã nhận diện sản phẩm này. Hỏi mình về giá, mô tả, chất liệu, đánh giá hay sản phẩm tương tự của nó nhé.')
    :'Xin chào! Mình là trợ lý AI siêu nhẹ chạy ngay trên trình duyệt. Nhắn nhu cầu tự nhiên, ví dụ: "sofa dưới 20 triệu", "tìm sản phẩm phù hợp với tôi", "phí ship thế nào?"');
  var AI_ICON='<svg viewBox="0 0 48 48" fill="none" aria-hidden="true" focusable="false"><path d="M9 7h25a7 7 0 0 1 7 7v13a7 7 0 0 1-7 7H23l-8.5 7.5V34H9a7 7 0 0 1-7-7V14a7 7 0 0 1 7-7Z" fill="#FFFFFF" fill-opacity="0.16" stroke="#FFFFFF" stroke-width="2.4" stroke-linejoin="round"/><path d="M23 11.5l1.9 5 5 1.9-5 1.9-1.9 5-1.9-5-5-1.9 5-1.9 1.9-5Z" fill="#FFD9A8"/><circle cx="13.5" cy="29.5" r="1.9" fill="#FFFFFF"/><circle cx="20" cy="29.5" r="1.9" fill="#FFFFFF"/><circle cx="26.5" cy="29.5" r="1.9" fill="#FFFFFF"/></svg>';
  var html='<button type="button" id="hz-chat-fab" class="hz-chat-fab" aria-label="Mở chat AI HZ">'+AI_ICON+'<span id="hz-chat-badge" class="hz-chat-badge" style="display:none">!</span></button>'
   +'<section id="hz-chat-panel" class="hz-chat-panel" aria-label="Chat AI HZ">'
   +'<header class="hz-chat-head"><div><b>'+title+'</b><small>'+sub+'</small></div><button type="button" id="hz-chat-close" class="hz-icon-btn" aria-label="Đóng chat">✕</button></header>'
   +'<div id="hz-chat-log" class="hz-chat-log" aria-live="polite"></div>'
   +'<form id="hz-chat-form" class="hz-chat-form"><input id="hz-chat-input" type="text" placeholder="'+(admin?'Hỏi về doanh số, tồn kho, đơn hàng…':'Nhắn nhu cầu của bạn…')+'" aria-label="Nội dung chat" autocomplete="off"><button type="submit" class="hz-btn hz-btn--primary" aria-label="Gửi">Gửi</button></form>'
   +'</section>';
  $(target||'body').append(html);
  addMsg('bot',U.esc(welcome),[],admin?global.HZAI.adminChips():(curProd&&global.HZAI.currentChips?global.HZAI.currentChips():global.HZAI.suggestChips()));
  $('#hz-chat-fab').on('click',function(){toggle(); $('#hz-chat-badge').hide();});
  $('#hz-chat-close').on('click',function(){toggle(false);});
  $('#hz-chat-form').on('submit',function(e){e.preventDefault(); var v=$('#hz-chat-input').val(); $('#hz-chat-input').val(''); send(v);});
  $(document).on('click','.hz-chat-chip',function(){send($(this).text());});
  // proactive badge after >10 behaviour events (once per session)
  if(!admin){
    var shown=false;
    var iv=setInterval(function(){
      if(shown){clearInterval(iv);return;}
      try{
        var ins=global.HZReco?global.HZReco.insights(global.HZStore.getProducts()):null;
        if(ins&&ins.events>10&&!$('#hz-chat-panel').hasClass('is-open')){
          $('#hz-chat-badge').show(); shown=true; clearInterval(iv);
          // KHÔNG tự bật panel — chỉ hiện badge "!", khách tự bấm mở khi sẵn sàng
        }
      }catch(e){}
    },1500);
    setTimeout(function(){clearInterval(iv);},60000);
  }
}
function injectAdminBox(){
  if(!isAdminPage())return;
  var $host=$('#hz-admin-ai-box');
  if($host.length||!$('#pane-analytics').length)return;
  var box=$('<div class="hz-chart-card" id="hz-admin-ai-box" style="margin-top:16px"><h3>💬 AI Quản trị — chat phân tích trực tiếp</h3>'
    +'<div id="hz-admin-ai-log" class="hz-chat-log hz-chat-log--inline" aria-live="polite"></div>'
    +'<form id="hz-admin-ai-form" class="hz-chat-form"><input id="hz-admin-ai-input" type="text" placeholder="Hỏi: doanh thu? sắp hết hàng? nên nhập gì?" aria-label="Hỏi AI quản trị" autocomplete="off"><button type="submit" class="hz-btn hz-btn--primary">Hỏi AI</button></form></div>');
  $('#pane-analytics').append(box);
  function aMsg(role,text,chips,blocks){
    var $log=$('#hz-admin-ai-log'); var $w=$('<div class="hz-chat-msg hz-chat-msg--'+role+'"><div class="hz-chat-msg__bubble">'+String(text||'').replace(/\n/g,'<br>')+'</div></div>');
    renderBlocks($w,blocks);
    if(chips&&chips.length){var $ch=$('<div class="hz-chat-chips"></div>'); chips.forEach(function(c){$ch.append('<button type="button" class="hz-chip hz-admin-ai-chip">'+U.esc(c)+'</button>');}); $w.append($ch);}
    $log.append($w); $log.scrollTop($log[0].scrollHeight);
  }
  function aSend(txt){
    var m=String(txt||'').trim(); if(!m)return; aMsg('user',U.esc(m));
    setTimeout(function(){ try{var a=global.HZAI.answerAdmin(m); aMsg('bot',U.esc(a.text),a.chips,a.blocks);}catch(e){aMsg('bot','Xin lỗi, đang lỗi phân tích.',[]);} },350);
  }
  global.HZAdminAISend=aSend; global.HZAdminAIMsg=aMsg;
  aMsg('bot','Chào quản trị viên! Mình kết nối dữ liệu sản phẩm, đơn hàng và biểu đồ hiện tại. Thử hỏi nhanh bên dưới:',global.HZAI.adminChips());
  $('#hz-admin-ai-form').on('submit',function(e){e.preventDefault(); var v=$('#hz-admin-ai-input').val(); $('#hz-admin-ai-input').val(''); aSend(v);});
  $(document).on('click','.hz-admin-ai-chip',function(){aSend($(this).text());});
}
$(function(){
  if(!global.HZAI||!global.HZUI)return;
  buildWidget('body');
  injectAdminBox();
  // re-check proactive when cart/search behaviour grows
  document.addEventListener('hz:cart-changed',function(){ if($('#hz-chat-panel').hasClass('is-open'))proactiveCheck(true); });
});
global.HZChat={send:send,toggle:toggle,proactiveCheck:proactiveCheck};
})(window,jQuery);
