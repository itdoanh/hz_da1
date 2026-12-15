(function(global,$){
'use strict';
function esc(s){return String(s==null?'':s).replace(/[&<>"']/g,function(c){return {'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c];});}
function money(n){return Number(n||0).toLocaleString('vi-VN')+'₫';}
function discountPct(p){return p.GiaKhuyenMai&&p.GiaGoc>p.GiaKhuyenMai?Math.round((1-p.GiaKhuyenMai/p.GiaGoc)*100):0;}
function removeAccents(s){return String(s||'').normalize('NFD').replace(/[\u0300-\u036f]/g,'').replace(/đ/g,'d').replace(/Đ/g,'D').toLowerCase();}
function stockInfo(p){if(!p||p.TonKho<=0)return {cls:'hz-stock--out',text:'Hết hàng'}; if(p.TonKho<=5)return {cls:'hz-stock--low',text:'Sắp hết — còn '+p.TonKho}; return {cls:'hz-stock--ok',text:'Còn hàng'};}
function toast(msg,type){
  var zone=$('.hz-toast-zone'); if(!zone.length)return;
  var icon=type==='error'?'✕':(type==='warning'?'⚠':'✓');
  var cls=type==='error'?'hz-toast--error':(type==='warning'?'':'hz-toast--success');
  var $t=$('<div class="hz-toast '+cls+'"><span aria-hidden="true">'+icon+'</span><span>'+esc(msg)+'</span></div>');
  zone.append($t); setTimeout(function(){$t.fadeOut(300,function(){$(this).remove();});},3200);
}
function updateCartBadge(){var n=global.HZStore?global.HZStore.cartCount():0; $('.hz-cart-count').text(n).toggle(n>0); }
function productCard(p){
  var pct=discountPct(p), st=stockInfo(p), price=p.GiaKhuyenMai||p.GiaGoc;
  var badges=''; if(pct)badges+='<span class="hz-tag">-'+pct+'%</span>'; if(p.LaBanChay)badges+='<span class="hz-tag hz-tag--best">Bán chạy</span>'; if(p.LaNoiBat)badges+='<span class="hz-tag hz-tag--feat">Nổi bật</span>';
  var old=pct?'<span class="hz-price__old">'+money(p.GiaGoc)+'</span>':'';
  var dis=p.TonKho<=0?'disabled':'';
  return '<article class="hz-card" data-id="'+esc(p.MaSP)+'">'
   +'<a class="hz-card__media" href="product-detail.html?id='+encodeURIComponent(p.MaSP)+'" aria-label="Xem chi tiết '+esc(p.TenSP)+'"><img loading="lazy" src="'+esc(p.DanhSachHinhAnh[0])+'" alt="Ảnh sản phẩm '+esc(p.TenSP)+'"><span class="hz-card__badge">'+badges+'</span></a>'
   +'<div class="hz-card__body"><span class="hz-card__brand">'+esc(p.TenTH||'')+'</span>'
   +'<h3 class="hz-card__title"><a href="product-detail.html?id='+encodeURIComponent(p.MaSP)+'">'+esc(p.TenSP)+'</a></h3>'
   +'<div class="hz-price"><span class="hz-price__sale">'+money(price)+'</span>'+old+'</div>'
   +'<span class="hz-stock '+st.cls+'">'+st.text+'</span>'
   +'<div class="hz-card__actions"><button type="button" class="hz-btn hz-btn--primary hz-quick-add" data-id="'+esc(p.MaSP)+'" '+dis+'>Thêm vào giỏ</button>'
   +'<a class="hz-btn" href="product-detail.html?id='+encodeURIComponent(p.MaSP)+'">Chi tiết</a></div></div></article>';
}
function openModal(sel){$(sel).addClass('is-open');}
function closeModal(sel){$(sel).removeClass('is-open');}
global.HZUI={esc:esc,money:money,discountPct:discountPct,removeAccents:removeAccents,stockInfo:stockInfo,toast:toast,updateCartBadge:updateCartBadge,productCard:productCard,openModal:openModal,closeModal:closeModal};
$(function(){
  // Drawer
  $('.hz-hamburger').on('click',function(){$('.hz-drawer,.hz-drawer-overlay').addClass('is-open');});
  $('.hz-drawer-overlay,.hz-drawer__close').on('click',function(){$('.hz-drawer,.hz-drawer-overlay').removeClass('is-open');});
  // Mobile search toggle
  $('.hz-search-toggle').on('click',function(e){e.preventDefault();var $f=$('.hz-search').first(),$w=$f.closest('.hz-search-wrap'),open=$f.toggleClass('is-open').hasClass('is-open');$w.toggleClass('is-open',open);this.setAttribute('aria-expanded',open);this.setAttribute('aria-label',open?'Đóng tìm kiếm':'Mở tìm kiếm');if(open){var inp=$f.find('input')[0];if(inp){inp.focus();if(inp.setSelectionRange)try{inp.setSelectionRange(inp.value.length,inp.value.length)}catch(err){}}}});
  // Header search submit
  $('.hz-search form, form.hz-search').on('submit',function(e){e.preventDefault(); var q=$('.hz-search input').first().val().trim(); location.href='products.html'+(q?'?q='+encodeURIComponent(q):'');});
  var s=$('.hz-search input').first(); if(s.length&&!s.closest('form').length){s.on('keydown',function(e){if(e.key==='Enter'){e.preventDefault(); var q=$(this).val().trim(); location.href='products.html'+(q?'?q='+encodeURIComponent(q):'');}});}
  // Quick add (delegated)
  $(document).on('click','.hz-quick-add',function(){
    var id=$(this).data('id'); var r=global.HZStore.addToCart(id,1); if(r.ok&&global.HZReco)global.HZReco.record('quick_add',id); if(r.ok){toast(r.msg,'success');}else toast(r.msg,'error');
  });
  // Modal generic close
  $(document).on('click','.hz-modal__close,.hz-modal-overlay',function(e){ if($(e.target).is('.hz-modal-overlay')||$(this).is('.hz-modal__close')){ $(this).closest('.hz-modal-overlay').removeClass('is-open'); }});
  $(document).on('keydown',function(e){if(e.key==='Escape')$('.hz-modal-overlay.is-open').removeClass('is-open');});
  updateCartBadge();
});
})(window,jQuery);
