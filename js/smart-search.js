(function(global,$){
'use strict';
var U=global.HZUI,S=global.HZStore;
function money(n){return U?U.money(n):Number(n).toLocaleString('vi-VN')+'đ';}
function itemHTML(r){
  var p=r.product;
  return '<button type="button" class="hz-ac__item" data-id="'+U.esc(p.MaSP)+'" role="option">'
   +'<img src="'+U.esc(p.DanhSachHinhAnh[0])+'" alt="">'
   +'<span style="flex:1;min-width:0"><b style="display:block;color:var(--color-text);font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">'+U.esc(p.TenSP)+'</b>'
   +'<span style="font-size:12.5px;color:var(--color-text-muted)">'+U.esc(p.TenDM||'')+' • '+U.esc(p.TenTH||'')+'</span></span>'
   +'<span style="color:var(--color-accent-dark);font-weight:800;font-size:13.5px;white-space:nowrap">'+money(p.GiaKhuyenMai||p.GiaGoc)+'</span></button>';
}
function trendingHTML(){
  var t=(global.HZReco?global.HZReco.trendingQueries(6):[]);
  var recoTxt='';
  if(global.HZReco){var ins=global.HZReco.insights(S.getProducts()); if(ins.events>0){
    var cats=S.getCategories(); var hit=cats.find(function(c){return c.MaDM===ins.topCategoryId;});
    if(hit)recoTxt='<div class="hz-ac__head">Dựa trên lượt xem của bạn: '+U.esc(hit.TenDM)+'</div>';
  }}
  var chips=t.length?('<div class="hz-ac__head">Đang được tìm nhiều</div><div class="hz-ac__trend">'+t.map(function(x){return '<button type="button" class="hz-ac__chip" data-trend="'+U.esc(x.q)+'">🔥 '+U.esc(x.q)+'</button>';}).join('')+'</div>'):'';
  return recoTxt+chips;
}
function renderRecoGrids(){
  if(!global.HZReco||!global.HZVector)return;
  var products=S.getProducts();
  var recos=global.HZReco.recommend(products,{limit:8});
  var grids=['#hz-reco-grid'].map(function(s){return $(s);}).filter(function($g){return $g.length;});
  if(!grids.length)return;
  var html=recos.map(function(r){
    var p=r.product;
    var card=U.productCard(p).replace('</article>','<div style="padding:0 16px 12px" class="hz-reco-reason">✦ '+U.esc(r.reasons[0]||'Gợi ý cho bạn')+'</div></article>');
    return card;
  }).join('');
  grids.forEach(function($g){$g.html(html);});
  var sec=$('#hz-reco-section'); if(sec.length&&recos.length)sec.show();
  var row=$('#hz-reco-row'); if(row.length&&recos.length)row.show();
}
global.HZRenderReco=renderRecoGrids;
$(function(){
  // Auto-build index on first interaction (hash auto-rebuild)
  try{ if(global.HZVector)global.HZVector.ensureIndex(S.getProducts()); }catch(e){}
  renderRecoGrids();
  var $wrap=$('.hz-search-wrap'), $ac=$('#hz-ac-global'), $input=$('.hz-search input').first();
  if(!$wrap.length||!$input.length)return;
  var activeIdx=-1;
  function openAC(html){$ac.html(html).addClass('is-open'); activeIdx=-1;}
  function closeAC(){$ac.removeClass('is-open'); activeIdx=-1;}
  function go(q){ if(global.HZReco)global.HZReco.recordSearch(q); closeAC(); location.href='products.html'+(q?'?q='+encodeURIComponent(q):''); }
  $input.on('focus input',function(){
    var q=$(this).val().trim();
    if(!q){ var h=trendingHTML(); if(h)openAC(h); else closeAC(); return; }
    var res=[]; try{res=global.HZVector.suggest(q,S.getProducts(),6);}catch(e){}
    var html='<div class="hz-ac__head">✦ Sản phẩm phù hợp nhất</div>';
    html+=res.length?res.map(itemHTML).join(''):'<div style="padding:14px;font-size:14px">Chưa có gợi ý khớp — nhấn Enter để tìm sâu.</div>';
    html+=trendingHTML();
    html+='<button type="button" class="hz-ac__item" data-all="1" style="justify-content:center;font-weight:700;color:var(--color-primary)">Xem tất cả kết quả cho “'+U.esc(q)+'” →</button>';
    openAC(html);
  });
  $input.on('keydown',function(e){
    var items=$ac.find('.hz-ac__item');
    if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault(); if(!items.length)return; activeIdx=e.key==='ArrowDown'?Math.min(items.length-1,activeIdx+1):Math.max(0,activeIdx-1); items.removeClass('is-active'); $(items[activeIdx]).addClass('is-active');}
    else if(e.key==='Escape'){closeAC();}
  });
  $input.on('blur',function(){setTimeout(closeAC,180);});
  $(document).on('click','.hz-ac__item',function(){
    var id=$(this).data('id'); if(id){ if(global.HZReco)global.HZReco.record('search_click',id); location.href='product-detail.html?id='+encodeURIComponent(id); return;}
    if($(this).data('all')){go($input.val().trim());}
  });
  $(document).on('click','.hz-ac__chip',function(){var q=$(this).data('trend'); $input.val(q); go(q);});
  // record searches from products page q param
  var params=new URLSearchParams(location.search); var qq=params.get('q'); if(qq&&global.HZReco)global.HZReco.recordSearch(qq);
  document.addEventListener('hz:cart-changed',renderRecoGrids);
});
})(window,jQuery);
