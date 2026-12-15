(function(global,$){
'use strict';
var U=global.HZUI,S=global.HZStore;
function qs(k){return new URLSearchParams(location.search).get(k);}
function renderCards(el,list){ $(el).html(list.length?list.map(U.productCard).join(''):'<div class="hz-empty" style="grid-column:1/-1"><div class="hz-empty__icon">🪑</div><h2>Chưa có sản phẩm</h2><p>Phân khu này đang được cập nhật.</p></div>'); }
/* INDEX */
if($('#hz-home-featured').length){
  var all=S.getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});
  renderCards('#hz-home-featured',all.filter(function(p){return p.LaNoiBat;}).slice(0,4));
  renderCards('#hz-home-best',all.filter(function(p){return p.LaBanChay;}).sort(function(a,b){return b.LuotBan-a.LuotBan;}).slice(0,4));
  renderCards('#hz-home-promo',all.filter(function(p){return p.GiaKhuyenMai&&p.GiaKhuyenMai<p.GiaGoc;}).slice(0,4));
  $('#hz-cat-grid').html(S.getCategories().map(function(c){return '<a class="hz-cat-card" href="products.html?category='+encodeURIComponent(c.MaDM)+'"><img loading="lazy" src="'+U.esc(c.HinhAnh)+'" alt="Danh mục '+U.esc(c.TenDM)+'"><span class="hz-cat-card__label">'+U.esc(c.TenDM)+'</span></a>';}).join(''));
  $('#hz-brand-row').html(S.getBrands().map(function(b){return '<a href="products.html?brand='+encodeURIComponent(b.MaTH)+'" aria-label="Thương hiệu '+U.esc(b.TenTH)+'"><img loading="lazy" src="'+U.esc(b.Logo)+'" alt="Logo thương hiệu '+U.esc(b.TenTH)+'"></a>';}).join(''));
  // Hero slider
  var slides=$('.hz-hero__slide'),idx=0,timer;
  function go(n){idx=(n+slides.length)%slides.length; slides.removeClass('is-active').eq(idx).addClass('is-active'); $('.hz-hero__dot').removeClass('is-active').eq(idx).addClass('is-active');}
  window.HZHeroGo=go;
  $('.hz-hero__arrow--prev').on('click',function(){go(idx-1);reset();});
  $('.hz-hero__arrow--next').on('click',function(){go(idx+1);reset();});
  $('.hz-hero__dot').on('click',function(){go($(this).index());reset();});
  $('.hz-banner').on('mouseenter',function(){clearInterval(timer);}).on('mouseleave',function(){reset();});
  function reset(){clearInterval(timer); timer=setInterval(function(){go(idx+1);},5000);}
  if(slides.length>1)reset();
  // Countdown to Dec 31
  var end=new Date('2026-12-31T23:59:59'); 
  setInterval(function(){var d=Math.max(0,end-new Date()); var days=Math.floor(d/864e5),h=Math.floor(d/36e5)%24,m=Math.floor(d/6e4)%60,s=Math.floor(d/1e3)%60;
    $('#cd-d').text(days);$('#cd-h').text(String(h).padStart(2,'0'));$('#cd-m').text(String(m).padStart(2,'0'));$('#cd-s').text(String(s).padStart(2,'0'));},1000);
}
/* ABOUT reveal + counters */
if($('.hz-reveal').length){
  var ioObs=('IntersectionObserver' in window)?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){$(e.target).addClass('is-visible'); ioObs.unobserve(e.target); var $n=$(e.target).find('[data-count]'); $n.each(function(){var target=+$(this).data('count'); var $el=$(this); $({v:0}).animate({v:target},{duration:1400,step:function(){ $el.text(Math.round(this.v).toLocaleString('vi-VN'));}});});}});},{threshold:.15}):null;
  $('.hz-reveal').each(function(){ if(ioObs)ioObs.observe(this); else $(this).addClass('is-visible'); });
}
/* PRODUCTS */
if($('#hz-products-grid').length){
  var state={q:qs('q')||'',category:qs('category')||'',brands:qs('brand')?[qs('brand')]:[],promotion:qs('promotion')==='1',minPrice:qs('minPrice')||'',maxPrice:qs('maxPrice')||'',sort:qs('sort')||'new',page:parseInt(qs('page')||'1',10)};
  var PER=8;
  var cats=S.getCategories(),brands=S.getBrands();
  $('#hz-filter-cat').html('<label class="hz-check"><input type="radio" name="fcat" value="" '+(state.category?'':'checked')+'> Tất cả danh mục</label>'+cats.map(function(c){return '<label class="hz-check"><input type="radio" name="fcat" value="'+c.MaDM+'" '+(state.category===c.MaDM?'checked':'')+'> '+U.esc(c.TenDM)+'</label>';}).join(''));
  $('#hz-filter-brand').html(brands.map(function(b){return '<label class="hz-check"><input type="checkbox" class="fbrand" value="'+b.MaTH+'" '+(state.brands.indexOf(b.MaTH)>=0?'checked':'')+'> '+U.esc(b.TenTH)+'</label>';}).join(''));
  $('#hz-f-q').val(state.q); $('#hz-f-min').val(state.minPrice); $('#hz-f-max').val(state.maxPrice); $('#hz-f-promo').prop('checked',state.promotion); $('#hz-sort').val(state.sort);
  function syncURL(){
    var p=new URLSearchParams(); if(state.q)p.set('q',state.q); if(state.category)p.set('category',state.category); state.brands.forEach(function(b){p.append('brand',b);}); if(state.promotion)p.set('promotion','1'); if(state.minPrice)p.set('minPrice',state.minPrice); if(state.maxPrice)p.set('maxPrice',state.maxPrice); if(state.sort&&state.sort!=='new')p.set('sort',state.sort); if(state.page>1)p.set('page',state.page);
    global.history.replaceState(null,'',location.pathname+'?'+p.toString());
  }
  function chips(){
    var c=[]; 
    if(state.q)c.push({k:'q',label:'Tìm: '+state.q});
    if(state.category){var cc=cats.find(function(x){return x.MaDM===state.category;}); c.push({k:'category',label:cc?cc.TenDM:'Danh mục'});}
    state.brands.forEach(function(b){var bb=brands.find(function(x){return x.MaTH===b;}); c.push({k:'brand',v:b,label:bb?bb.TenTH:b});});
    if(state.minPrice||state.maxPrice)c.push({k:'price',label:'Giá: '+(state.minPrice?U.money(state.minPrice):'0')+' – '+(state.maxPrice?U.money(state.maxPrice):'∞')});
    if(state.promotion)c.push({k:'promotion',label:'Đang khuyến mãi'});
    $('#hz-chips').html(c.map(function(x){return '<span class="hz-chip">'+U.esc(x.label)+'<button type="button" data-chip="'+x.k+'" data-v="'+U.esc(x.v||'')+'" aria-label="Xóa bộ lọc '+U.esc(x.label)+'">×</button></span>';}).join(''));
    $('#hz-result-count').text('Đang tải...');
    return c;
  }
  function render(){
    syncURL(); chips();
    var list=global.HZSearch.applyFilters(S.getProducts(),state);
    var pages=Math.max(1,Math.ceil(list.length/PER)); if(state.page>pages)state.page=pages;
    var slice=list.slice((state.page-1)*PER,state.page*PER);
    $('#hz-result-count').text(list.length+' sản phẩm');
    if(!slice.length){ $('#hz-products-grid').html('<div class="hz-empty" style="grid-column:1/-1"><div class="hz-empty__icon">🔍</div><h2>Không tìm thấy sản phẩm phù hợp</h2><p>Hãy thử xóa bớt bộ lọc hoặc đổi từ khóa tìm kiếm.</p><br><button type="button" class="hz-btn hz-btn--primary" id="hz-clear-empty">Xóa tất cả bộ lọc</button></div>'); }
    else $('#hz-products-grid').html(slice.map(U.productCard).join(''));
    var pg=''; for(var i=1;i<=pages;i++)pg+='<button type="button" data-page="'+i+'" class="'+(i===state.page?'is-active':'')+'" aria-label="Trang '+i+'">'+i+'</button>'; if(pages>1)$('#hz-pagination').html('<button type="button" data-page="prev" '+(state.page<=1?'disabled':'')+'>Trước</button>'+pg+'<button type="button" data-page="next" '+(state.page>=pages?'disabled':'')+'>Sau</button>'); else $('#hz-pagination').html('');
    var title='Tất cả sản phẩm'; if(state.category){var cc=cats.find(function(x){return x.MaDM===state.category;}); if(cc)title=cc.TenDM;} if(state.q)title='Kết quả cho “'+state.q+'”'; $('#hz-products-title').text(title);
  }
  var deb; $('#hz-f-q').on('input',function(){clearTimeout(deb); var v=$(this).val(); deb=setTimeout(function(){state.q=v.trim();state.page=1;render();},220);});
  $(document).on('change','input[name="fcat"]',function(){state.category=$(this).val();state.page=1;render();});
  $(document).on('change','.fbrand',function(){state.brands=$('.fbrand:checked').map(function(){return $(this).val();}).get();state.page=1;render();});
  $('#hz-f-promo').on('change',function(){state.promotion=$(this).prop('checked');state.page=1;render();});
  $('#hz-f-min,#hz-f-max').on('change',function(){state.minPrice=$('#hz-f-min').val();state.maxPrice=$('#hz-f-max').val();state.page=1; if(state.minPrice&&state.maxPrice&&+state.minPrice>+state.maxPrice){U.toast('Giá tối thiểu không được lớn hơn giá tối đa.','error');return;} render();});
  $('#hz-sort').on('change',function(){state.sort=$(this).val();state.page=1;render();});
  function resetAll(){state={q:'',category:'',brands:[],promotion:false,minPrice:'',maxPrice:'',sort:'new',page:1}; $('#hz-f-q').val('');$('#hz-f-min,#hz-f-max').val('');$('#hz-f-promo').prop('checked',false);$('#hz-sort').val('new'); $('input[name="fcat"]').first().prop('checked',true); $('.fbrand').prop('checked',false); render();}
  $('#hz-clear-filters,#hz-clear-empty').on('click',resetAll); $(document).on('click','#hz-clear-empty',resetAll);
  $(document).on('click','[data-chip]',function(){var k=$(this).data('chip'),v=$(this).data('v'); if(k==='q'){state.q='';$('#hz-f-q').val('');} if(k==='category'){state.category='';$('input[name="fcat"]').first().prop('checked',true);} if(k==='brand'){state.brands=state.brands.filter(function(b){return b!==v;}); $('.fbrand[value="'+v+'"]').prop('checked',false);} if(k==='price'){state.minPrice='';state.maxPrice='';$('#hz-f-min,#hz-f-max').val('');} if(k==='promotion'){state.promotion=false;$('#hz-f-promo').prop('checked',false);} state.page=1; render();});
  $(document).on('click','#hz-pagination button',function(){var p=$(this).data('page'); if(p==='prev')state.page--; else if(p==='next')state.page++; else state.page=parseInt(p,10); render(); window.scrollTo({top:0,behavior:'smooth'});});
  $('#hz-filter-toggle').on('click',function(){$('#hz-filter-panel').addClass('is-open');});
  $('#hz-filter-apply').on('click',function(){$('#hz-filter-panel').removeClass('is-open');});
  render();
}
/* DETAIL */
if($('#hz-detail-wrap').length){
  var id=qs('id'),p=S.getProduct(id);
  if(!p||p.TrangThai!=='Hoạt động'){ $('#hz-detail-wrap').html('<div class="hz-empty"><div class="hz-empty__icon">⚠</div><h1>Không tìm thấy sản phẩm</h1><p>Sản phẩm có thể đã ngừng bán hoặc đường dẫn không đúng.</p><br><a class="hz-btn hz-btn--primary" href="products.html">Xem tất cả sản phẩm</a></div>'); }
  else{
    var recent=S.read(S.RECENT_KEY,[]); recent=[id].concat(recent.filter(function(x){return x!==id;})).slice(0,6); S.write(S.RECENT_KEY,recent);
    var pct=U.discountPct(p),st=U.stockInfo(p),price=p.GiaKhuyenMai||p.GiaGoc;
    document.title=p.TenSP+' | Nội thất HZ';
    $('#hz-detail-crumb').html('<a href="index.html">Trang chủ</a> / <a href="products.html?category='+p.MaDM+'">'+U.esc(p.TenDM)+'</a> / '+U.esc(p.TenSP));
    $('#hz-gallery-main img').attr('src',p.DanhSachHinhAnh[0]).attr('alt','Ảnh sản phẩm '+p.TenSP);
    $('#hz-gallery-thumbs').html(p.DanhSachHinhAnh.map(function(src,i){return '<button type="button" class="hz-gallery__thumb'+(i===0?' is-active':'')+'" data-src="'+U.esc(src)+'"><img loading="lazy" src="'+U.esc(src)+'" alt="Ảnh '+U.esc(p.TenSP)+' góc '+(i+1)+'"></button>';}).join(''));
    $('#hz-d-brand').text(p.TenTH); $('#hz-d-title').text(p.TenSP);
    $('#hz-d-meta').text('Mã SP: '+p.MaSP+' • Danh mục: '+p.TenDM+' • Đã bán: '+p.LuotBan);
    $('#hz-d-price').html('<span class="hz-price__sale">'+U.money(price)+'</span>'+(pct?'<span class="hz-price__old">'+U.money(p.GiaGoc)+'</span><span class="hz-tag">-'+pct+'%</span>':''));
    $('#hz-d-stock').html('<span class="hz-stock '+st.cls+'">'+st.text+'</span>'+(p.TonKho>0?' <span>• Còn '+p.TonKho+' sản phẩm</span>':''));
    $('#hz-d-variant').html(p.MauSac.map(function(m,i){return '<button type="button" class="'+(i===0?'is-active':'')+'" data-variant="'+U.esc(m)+'">'+U.esc(m)+'</button>';}).join(''));
    $('#hz-d-qty').val(1); if(p.TonKho<=0)$('#hz-d-add,#hz-d-buy').prop('disabled',true);
    $('#hz-tab1').html('<p>'+U.esc(p.MoTaChiTiet)+'</p><p><b>Kích thước:</b> 220 × 95 × 85 cm (tuỳ mẫu, vui lòng liên hệ để xác nhận số đo chính xác trước khi đặt).</p>');
    $('#hz-tab2').html('<p>'+U.esc(p.ThanhPhan)+'</p>');
    $('#hz-tab3').html('<p>'+U.esc(p.CongDung)+'</p><p>Hướng dẫn: đặt nơi khô ráo, tránh ánh nắng gắt; vệ sinh bằng khăn mềm ẩm và dung dịch trung tính.</p>');
    $('#hz-tab4').html('<p>'+U.esc(p.MoTaChiTiet)+'</p><p><b>Bảo hành:</b> khung 5 năm, phụ kiện 12 tháng. Đổi trả trong 7 ngày nếu lỗi từ nhà sản xuất (chưa qua sử dụng).</p><p class="hz-stars">★★★★★</p><p>Đánh giá trung bình 4.8/5 từ khách hàng HZ.</p>');
    $(document).on('click','.hz-gallery__thumb',function(){var src=$(this).data('src'); $('.hz-gallery__thumb').removeClass('is-active'); $(this).addClass('is-active'); var $im=$('#hz-gallery-main img'); $im.fadeOut(140,function(){ $(this).attr('src',src).fadeIn(140); });});
    $(document).on('click','#hz-d-variant button',function(){$('#hz-d-variant button').removeClass('is-active'); $(this).addClass('is-active');});
    $(document).on('click','.hz-tabs__btn',function(){ $('.hz-tabs__btn').removeClass('is-active'); $(this).addClass('is-active'); $('.hz-tab-panel').removeClass('is-active'); $($(this).data('target')).addClass('is-active'); });
    function curVariant(){return $('#hz-d-variant button.is-active').data('variant')||p.MauSac[0];}
    function checkQty(){var v=parseInt($('#hz-d-qty').val(),10)||1; if(v>p.TonKho){v=p.TonKho; $('#hz-d-qty').val(v); U.toast('Chỉ còn '+p.TonKho+' sản phẩm trong kho.','warning');} if(v<1)$('#hz-d-qty').val(1);}
    $('#hz-d-qty-minus').on('click',function(){var v=Math.max(1,(parseInt($('#hz-d-qty').val(),10)||1)-1); $('#hz-d-qty').val(v);});
    $('#hz-d-qty-plus').on('click',function(){$('#hz-d-qty').val((parseInt($('#hz-d-qty').val(),10)||1)+1); checkQty();});
    $('#hz-d-qty').on('change',checkQty);
    $('#hz-d-add').on('click',function(){checkQty(); var r=S.addToCart(p.MaSP,parseInt($('#hz-d-qty').val(),10),curVariant()); U.toast(r.msg,r.ok?'success':'error');});
    $('#hz-d-buy').on('click',function(){checkQty(); var r=S.addToCart(p.MaSP,parseInt($('#hz-d-qty').val(),10),curVariant()); if(r.ok){sessionStorage.setItem('hz_buy_now',JSON.stringify({MaSP:p.MaSP,SoLuong:parseInt($('#hz-d-qty').val(),10),BienTheMauSac:curVariant()})); location.href='checkout.html?buyNow=1';} else U.toast(r.msg,'error');});
    if(global.HZReco)global.HZReco.record('view',p.MaSP);
    var rel=[]; try{ if(global.HZVector){ rel=global.HZVector.similar(p.MaSP,S.getProducts(),4).map(function(r){return r.product;}); } }catch(e){}
    if(!rel.length)rel=S.getProducts().filter(function(x){return x.MaSP!==p.MaSP&&x.TrangThai==='Hoạt động'&&(x.MaDM===p.MaDM||x.MaTH===p.MaTH);}).slice(0,4);
    renderCards('#hz-related',rel);
  }
}
/* PROMOTIONS */
if($('#hz-voucher-grid').length){
  var now=new Date(); var promos=S.getPromotions().filter(function(x){return now>=new Date(x.NgayBatDau+'T00:00:00')&&now<=new Date(x.NgayKetThuc+'T23:59:59');});
  $('#hz-voucher-grid').html(promos.map(function(v){return '<div class="hz-voucher"><h3>'+U.esc(v.TenChuongTrinh)+'</h3><div class="hz-voucher__code">'+U.esc(v.CodeGiamGia)+'</div><p>'+U.esc(v.MoTa)+'</p><p>Hạn: '+v.NgayKetThuc+'</p><div style="display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-top:12px"><button type="button" class="hz-btn hz-copy-code" data-code="'+U.esc(v.CodeGiamGia)+'">Sao chép mã</button><a class="hz-btn hz-btn--primary" href="cart.html">Dùng ngay</a></div></div>';}).join('')||'<p>Chưa có chương trình khuyến mãi.</p>');
  renderCards('#hz-promo-products',S.getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&p.GiaKhuyenMai&&p.GiaKhuyenMai<p.GiaGoc;}));
  $(document).on('click','.hz-copy-code',function(){var code=$(this).data('code'); S.write(S.PROMO_KEY,code);
    function ok(){U.toast('Đã sao chép mã '+code+' — đã lưu sẵn cho trang giỏ hàng.','success');}
    if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(code).then(ok,function(){U.toast('Mã của bạn: '+code,'warning');});}
    else{var ta=document.createElement('textarea'); ta.value=code; document.body.appendChild(ta); ta.select(); try{document.execCommand('copy'); ok();}catch(e){U.toast('Mã của bạn: '+code,'warning');} ta.remove();}
  });
}
/* CART */
if($('#hz-cart-wrap').length){
  function renderCart(){
    var calc=S.calcCart(S.getCart(),$('#hz-cart-promo').data('applied')||'');
    var wrap=$('#hz-cart-wrap');
    if(!calc.lines.length){ wrap.html('<div class="hz-empty"><div class="hz-empty__icon">🛒</div><h2>Giỏ hàng trống</h2><p>Hãy khám phá các sản phẩm nội thất nổi bật của HZ.</p><br><a class="hz-btn hz-btn--primary" href="products.html">Tiếp tục mua sắm</a></div>'); $('#hz-cart-summary').hide(); return; }
    $('#hz-cart-summary').show();
    wrap.html('<div class="hz-panel" style="padding-top:8px;padding-bottom:8px">'+calc.lines.map(function(l,i){
      var p=l.product; var name=p?p.TenSP:l.item.MaSP; var img=p?p.DanhSachHinhAnh[0]:''; var bad=p&&p.TrangThai!=='Hoạt động';
      return '<div class="hz-cart-item"><a href="product-detail.html?id='+l.item.MaSP+'"><img loading="lazy" src="'+U.esc(img)+'" alt="Ảnh '+U.esc(name)+'"></a><div><a href="product-detail.html?id='+l.item.MaSP+'"><b style="color:var(--color-text)">'+U.esc(name)+'</b></a><div style="font-size:13px">'+U.esc(l.item.BienTheMauSac||'')+(bad?' • <span style="color:var(--color-danger);font-weight:700">Ngừng bán</span>':'')+'</div><div>'+U.money(l.DonGia)+'</div></div><div class="hz-cart-item__side" style="text-align:right"><div class="hz-qty"><button type="button" data-act="dec" data-i="'+i+'" aria-label="Giảm số lượng">−</button><input type="text" inputmode="numeric" data-i="'+i+'" class="hz-cart-qty" value="'+l.item.SoLuong+'"><button type="button" data-act="inc" data-i="'+i+'" aria-label="Tăng số lượng">+</button></div><div style="font-weight:800;color:var(--color-text);margin:6px 0">'+U.money(l.ThanhTien)+'</div><button type="button" class="hz-btn hz-btn--danger" style="min-height:36px;padding:4px 12px" data-act="del" data-i="'+i+'">Xóa</button></div></div>';
    }).join('')+'</div>');
    $('#hz-sum-sub').text(U.money(calc.subtotal)); $('#hz-sum-disc').text('-'+U.money(calc.discount)); $('#hz-sum-ship').text(calc.ship===0?'Miễn phí':U.money(calc.ship)); $('#hz-sum-total').text(U.money(calc.total));
    $('#hz-ship-hint').text(calc.ship===0?'🎉 Đơn của bạn được miễn phí vận chuyển!':'Miễn phí vận chuyển cho đơn từ '+U.money(S.FREE_SHIP_THRESHOLD));
  }
  var saved=S.read(S.PROMO_KEY,''); if(saved&&!$('#hz-cart-promo').val())$('#hz-cart-promo').val(saved);
  renderCart();
  function saveCartAndRender(){ renderCart(); U.updateCartBadge(); }
  $(document).on('click','#hz-cart-wrap [data-act]',function(){
    var act=$(this).data('act'),i=+$(this).data('i'),cart=S.getCart(),item=cart[i]; if(!item)return; var p=S.getProduct(item.MaSP);
    if(act==='inc'){ if(p&&item.SoLuong+1>p.TonKho){U.toast('Chỉ còn '+p.TonKho+' sản phẩm trong kho.','warning');return;} item.SoLuong++; }
    if(act==='dec'){ item.SoLuong--; if(item.SoLuong<=0)cart.splice(i,1); }
    if(act==='del'){cart.splice(i,1); U.toast('Đã xóa sản phẩm khỏi giỏ.','success');}
    S.setCart(cart); saveCartAndRender();
  });
  $(document).on('change','.hz-cart-qty',function(){var i=+$(this).data('i'),cart=S.getCart(),v=parseInt($(this).val(),10)||1; var p=S.getProduct(cart[i].MaSP); if(p&&v>p.TonKho){v=p.TonKho; U.toast('Chỉ còn '+p.TonKho+' sản phẩm trong kho.','warning');} cart[i].SoLuong=Math.max(1,v); S.setCart(cart); saveCartAndRender();});
  $('#hz-apply-promo').on('click',function(){
    var code=$('#hz-cart-promo').val().trim(); var calc0=S.calcCart(S.getCart(),null);
    if(!code)return; var v=S.validatePromo(code); var $err=$('#hz-promo-error');
    if(!v.ok){$err.text(v.msg).addClass('is-show'); $('#hz-cart-promo').addClass('is-invalid'); return;}
    if(calc0.subtotal<v.promo.DonToiThieu){$err.text('Đơn tối thiểu '+U.money(v.promo.DonToiThieu)+' để dùng mã này.').addClass('is-show'); return;}
    $err.removeClass('is-show'); $('#hz-cart-promo').removeClass('is-invalid'); $('#hz-cart-promo').data('applied',v.promo.CodeGiamGia); sessionStorage.setItem('hz_applied_promo',v.promo.CodeGiamGia); $('#hz-applied-code').html('Đã áp mã <b>'+U.esc(v.promo.CodeGiamGia)+'</b> <button type="button" class="hz-btn" style="min-height:30px;padding:2px 10px" id="hz-remove-promo">Hủy mã</button>'); renderCart(); U.toast('Đã áp dụng mã '+v.promo.CodeGiamGia+'.','success');
  });
  $(document).on('click','#hz-remove-promo',function(){$('#hz-cart-promo').data('applied','').val(''); $('#hz-applied-code').html(''); renderCart();});
  renderCards('#hz-cart-suggest',S.getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&p.LaBanChay;}).slice(0,4));
}
/* CHECKOUT */
if($('#hz-checkout-wrap').length){
  var buyNow=qs('buyNow')==='1'; var bn=null; try{bn=JSON.parse(sessionStorage.getItem('hz_buy_now')||'null');}catch(e){}
  var cartItems = (buyNow&&bn&&bn.MaSP)?[bn]:S.getCart();
  if(!cartItems.length){ location.href='cart.html'; }
  var savedCode=S.read('hz_applied_promo','')||S.read(S.PROMO_KEY,'');
  // promo applied in cart stored in sessionStorage by cart page (see below patch) — fallback memory:
  savedCode=sessionStorage.getItem('hz_applied_promo')||savedCode;
  function setAppliedCode(code){ savedCode=code||''; if(savedCode)sessionStorage.setItem('hz_applied_promo',savedCode); else sessionStorage.removeItem('hz_applied_promo'); }
  function activeVouchers(){ var now=new Date(); return S.getPromotions().filter(function(x){return new Date(x.NgayBatDau+'T00:00:00')<=now&&now<=new Date(x.NgayKetThuc+'T23:59:59');}); }
  function renderVoucherList(){
    var promos=activeVouchers();
    $('#hz-co-voucher-list').html(promos.length?('<div style="font-size:13px;color:var(--color-text-muted);margin-bottom:4px">Mã đang có hiệu lực — bấm để chọn:</div>'+promos.map(function(v){return '<button type="button" class="hz-btn hz-co-voucher" data-code="'+U.esc(v.CodeGiamGia)+'" style="min-height:30px;padding:3px 10px;margin:0 6px 6px 0;font-size:13px">'+U.esc(v.CodeGiamGia)+'</button>';}).join('')):'');
  }
  function applyCheckoutPromo(code){
    code=String(code||'').trim(); var $err=$('#hz-co-promo-error');
    if(!code){ $err.text('Vui lòng nhập mã giảm giá.').addClass('is-show'); $('#hz-co-promo').addClass('is-invalid'); return false; }
    var v=S.validatePromo(code);
    if(!v.ok){ $err.text(v.msg).addClass('is-show'); $('#hz-co-promo').addClass('is-invalid'); return false; }
    var subtotal=S.calcCart(cartItems,null).subtotal;
    if(subtotal<v.promo.DonToiThieu){ $err.text('Đơn tối thiểu '+U.money(v.promo.DonToiThieu)+' để dùng mã này.').addClass('is-show'); $('#hz-co-promo').addClass('is-invalid'); return false; }
    $err.removeClass('is-show').text(''); $('#hz-co-promo').removeClass('is-invalid').val(v.promo.CodeGiamGia);
    setAppliedCode(v.promo.CodeGiamGia); renderSummary(); U.toast('Đã áp dụng mã '+v.promo.CodeGiamGia+'.','success'); return true;
  }
  function clearCheckoutPromo(){ setAppliedCode(''); $('#hz-co-promo').val(''); $('#hz-co-promo-error').removeClass('is-show').text(''); renderSummary(); }
  renderVoucherList();
  $('#hz-co-apply-promo').on('click',function(){ applyCheckoutPromo($('#hz-co-promo').val()); });
  $('#hz-co-promo').on('keydown',function(e){ if(e.key==='Enter'){e.preventDefault(); applyCheckoutPromo($(this).val());} });
  $(document).on('click','.hz-co-voucher',function(){ applyCheckoutPromo($(this).data('code')); });
  $(document).on('click','#hz-co-remove-promo',function(){ clearCheckoutPromo(); });
  function calcNow(){ return S.calcCart(cartItems,savedCode||''); }
  function renderSummary(){
    var calc=calcNow();
    $('#hz-co-lines').html(calc.lines.map(function(l){return '<div class="hz-summary__row"><span>'+U.esc(l.product?l.product.TenSP:l.item.MaSP)+' × '+l.item.SoLuong+'</span><b>'+U.money(l.ThanhTien)+'</b></div>';}).join(''));
    $('#hz-co-sub').text(U.money(calc.subtotal)); $('#hz-co-disc').text('-'+U.money(calc.discount)); $('#hz-co-ship').text(calc.ship===0?'Miễn phí':U.money(calc.ship)); $('#hz-co-total').text(U.money(calc.total));
    $('#hz-co-promo-note').html(savedCode?('Mã đang áp dụng: <b>'+U.esc(savedCode)+'</b> <button type="button" class="hz-btn" style="min-height:26px;padding:2px 8px;font-size:12px" id="hz-co-remove-promo">Hủy mã</button>'):'');
    return calc;
  }
  renderSummary();
  // Payment select UI
  $(document).on('change','input[name="paymethod"]',function(){ $('.hz-pay-option').removeClass('is-selected'); $(this).closest('.hz-pay-option').addClass('is-selected'); });
  function fieldErr(id,msg){var $i=$('#'+id); $i.addClass('is-invalid'); $('#err-'+id).text(msg).addClass('is-show');}
  function clearErr(id){$('#'+id).removeClass('is-invalid'); $('#err-'+id).removeClass('is-show');}
  ['co-name','co-phone','co-email','co-province','co-district','co-address'].forEach(function(id){ $('#'+id).on('input change',function(){clearErr(id);}); });
  function validateCustomer(){
    var ok=true, first=null;
    function req(id,fn,msg){ if(!fn($('#'+id).val().trim())){fieldErr(id,msg); ok=false; if(!first)first=id;} }
    req('co-name',function(v){return v.length>=2;},'Vui lòng nhập họ tên (ít nhất 2 ký tự).');
    req('co-phone',function(v){return /^0[3-9]\d{8}$/.test(v);},'Số điện thoại Việt Nam không hợp lệ (10 số, bắt đầu 03–09).');
    req('co-email',function(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);},'Email không hợp lệ.');
    req('co-province',function(v){return !!v;},'Vui lòng chọn tỉnh/thành phố.');
    req('co-district',function(v){return !!v;},'Vui lòng nhập quận/huyện.');
    req('co-address',function(v){return v.length>=5;},'Vui lòng nhập địa chỉ chi tiết.');
    if(!$('#co-agree').prop('checked')){ $('#err-co-agree').text('Bạn cần đồng ý với điều khoản đặt hàng.').addClass('is-show'); ok=false; if(!first)first='co-agree'; } else $('#err-co-agree').removeClass('is-show');
    if(first)$('#'+first).focus();
    return ok;
  }
  function customer(){ return {HoTen:$('#co-name').val().trim(),SoDienThoai:$('#co-phone').val().trim(),Email:$('#co-email').val().trim(),DiaChi:$('#co-address').val().trim()+', '+$('#co-district').val().trim()+', '+$('#co-province').val().trim(),GhiChu:$('#co-note').val().trim()}; }
  function finishOrder(method,status){
    var calc=calcNow(); var code=S.genOrderCode();
    // stock double-check
    for(var i=0;i<calc.lines.length;i++){var l=calc.lines[i]; if(!l.product||l.product.TrangThai!=='Hoạt động'||l.item.SoLuong>l.product.TonKho){U.toast('Sản phẩm '+l.item.MaSP+' đã hết hàng hoặc ngừng bán. Vui lòng về giỏ hàng kiểm tra lại.','error'); return null;}}
    // createOrder uses cart-based calc; for buyNow force lines
    var prevCart=S.getCart().map(function(i){return {MaSP:i.MaSP,SoLuong:i.SoLuong,BienTheMauSac:i.BienTheMauSac,DonGiaTaiThoiDiem:i.DonGiaTaiThoiDiem};});
    var order=S.createOrder({customer:customer(),calc:calc,promoCode:savedCode||'',paymentMethod:method,paymentStatus:status,code:code});
    if(global.HZReco&&order&&order.ChiTiet){order.ChiTiet.forEach(function(c){global.HZReco.record('buy',c.MaSP);});}
    if(buyNow&&bn){ // Mua ngay: hoan lai gio cu (tru so luong vua mua khoi gio)
      var restored=prevCart.map(function(i){
        if(i.MaSP===bn.MaSP&&(i.BienTheMauSac||'')===(bn.BienTheMauSac||'')){ i.SoLuong-=bn.SoLuong; }
        return i;
      }).filter(function(i){return i.SoLuong>0;});
      S.setCart(restored);
    }
    sessionStorage.removeItem('hz_buy_now'); sessionStorage.removeItem('hz_applied_promo');
    location.href='orders.html?orderCode='+encodeURIComponent(order.MaDH);
    return order;
  }
  var countdownTimer=null;
  function startCountdown(){ var left=300; function tick(){var m=Math.floor(left/60),s=left%60; $('.hz-countdown-text').text('Phiên thanh toán còn: '+String(m).padStart(2,'0')+':'+String(s).padStart(2,'0')); if(left<=0){clearInterval(countdownTimer); $('.hz-gateway-body').html('<div class="hz-alert hz-alert--warning">Phiên thanh toán đã hết hạn. <button type="button" class="hz-btn hz-retry-gateway" style="min-height:34px">Thử lại</button></div>');} left--;} tick(); countdownTimer=setInterval(tick,1000); }
  function openGateway(method){
    var calc=calcNow(); var tmpCode=S.genOrderCode();
    var $m=$('#hz-gateway-modal'); var body='';
    if(method==='qr'){ body='<div class="hz-qr-box"><p>Quét mã bằng ứng dụng ngân hàng (mô phỏng) để thanh toán <b>'+U.money(calc.total)+'</b></p><div id="hz-qr-target" class="hz-qr-box"></div><p style="font-size:14px">Nội dung chuyển khoản: <b>'+tmpCode+'</b><br>Số tiền: <b>'+U.money(calc.total)+'</b></p><div class="hz-countdown-text">05:00</div><br><button type="button" class="hz-btn hz-btn--primary hz-gateway-confirm">Tôi đã chuyển khoản</button></div>'; }
    else if(method==='card'){ body='<form id="hz-card-form" novalidate><div class="hz-field"><label for="card-num">Số thẻ <b>*</b></label><input class="hz-input" id="card-num" inputmode="numeric" placeholder="4242 4242 4242 4242"><div class="hz-field__error" id="err-card-num"></div></div><div class="hz-form-grid"><div class="hz-field"><label for="card-exp">Hết hạn (MM/YY) <b>*</b></label><input class="hz-input" id="card-exp" placeholder="12/28"><div class="hz-field__error" id="err-card-exp"></div></div><div class="hz-field"><label for="card-cvc">CVC <b>*</b></label><input class="hz-input" id="card-cvc" inputmode="numeric" placeholder="123"><div class="hz-field__error" id="err-card-cvc"></div></div></div><p style="font-size:13px;color:var(--color-text-muted)">Dữ liệu thẻ chỉ được kiểm tra định dạng tại trình duyệt và không được lưu (mô phỏng).</p><button type="submit" class="hz-btn hz-btn--primary" style="width:100%">Thanh toán '+U.money(calc.total)+'</button></form>'; }
    else { body='<div class="hz-qr-box"><p>Xác nhận thanh toán qua ví điện tử (mô phỏng): <b>MoMo / VNPay</b></p><div style="font-size:52px;margin:12px 0">📱</div><div class="hz-countdown-text">05:00</div><br><button type="button" class="hz-btn hz-btn--primary hz-gateway-confirm">Xác nhận qua ứng dụng ví</button></div>'; }
    $m.find('.hz-gateway-body').html(body); $m.find('.hz-gateway-title').text('Cổng thanh toán trực tuyến (mô phỏng)');
    U.openModal($m); clearInterval(countdownTimer); startCountdown();
    if(method==='qr'){ var target=document.getElementById('hz-qr-target'); if(target&&window.QRCode){ target.innerHTML=''; new window.QRCode(target,{text:'HZSHOP|'+tmpCode+'|'+calc.total,width:220,height:220}); } else if(target){ target.innerHTML='<div style="font-size:64px">▦</div><p style="font-size:13px">[QR mô phỏng — thư viện QR chưa tải được]</p>'; } }
    $(document).off('click','.hz-gateway-confirm').on('click','.hz-gateway-confirm',function(){ clearInterval(countdownTimer); $(this).prop('disabled',true).html('<span class="hz-spinner"></span> Đang xác nhận...'); setTimeout(function(){ finishOrder(method,'Đã thanh toán'); },900); });
    $(document).off('click','.hz-retry-gateway').on('click','.hz-retry-gateway',function(){ openGateway(method); });
  }
  $('#hz-place-order').on('click',function(){
    if(!validateCustomer())return;
    var method=$('input[name="paymethod"]:checked').val()||'cod';
    var $btn=$(this);
    if(method==='cod'){ $btn.prop('disabled',true).html('<span class="hz-spinner"></span> Đang tạo đơn...'); setTimeout(function(){ finishOrder('COD','Chưa thanh toán'); },600); }
    else openGateway(method);
  });
  $('#hz-gateway-modal .hz-modal__close').on('click',function(e){e.stopPropagation(); clearInterval(countdownTimer); U.closeModal('#hz-gateway-modal'); var $b=$('#hz-place-order'); $b.prop('disabled',false).text('Hoàn tất đặt hàng');});
  $(document).on('submit','#hz-card-form',function(e){e.preventDefault(); var ok=true;
    var num=$('#card-num').val().replace(/\s/g,''); if(!/^\d{15,16}$/.test(num)){$('#err-card-num').text('Số thẻ phải gồm 15–16 chữ số.').addClass('is-show'); ok=false;} else $('#err-card-num').removeClass('is-show');
    var exp=$('#card-exp').val().trim(); var m=exp.match(/^(\d{2})\/(\d{2})$/); var expOk=false; if(m){var mm=+m[1],yy=2000+(+m[2]); var now=new Date(); expOk=mm>=1&&mm<=12&&(yy>now.getFullYear()||(yy===now.getFullYear()&&mm>=now.getMonth()+1));} if(!expOk){$('#err-card-exp').text('Hạn thẻ không hợp lệ (MM/YY).').addClass('is-show'); ok=false;} else $('#err-card-exp').removeClass('is-show');
    if(!/^\d{3,4}$/.test($('#card-cvc').val().trim())){$('#err-card-cvc').text('CVC phải gồm 3–4 chữ số.').addClass('is-show'); ok=false;} else $('#err-card-cvc').removeClass('is-show');
    if(!ok)return; var $b=$(this).find('button[type=submit]'); $b.prop('disabled',true).html('<span class="hz-spinner"></span> Đang xử lý...'); setTimeout(function(){ finishOrder('Thẻ','Đã thanh toán'); },1000);
  });
  $(document).on('input','#card-num',function(){ $(this).val($(this).val().replace(/\D/g,'').replace(/(.{4})/g,'$1 ').trim()); });
}
/* ORDERS */
if($('#hz-orders-list').length){
  var codeParam=qs('orderCode');
  function statusClass(s){return s==='Hoàn thành'?'hz-tag-status--done':(s==='Đã hủy'?'hz-tag-status--cancel':(s==='Đang giao'?'hz-tag-status--ship':(s==='Chờ xác nhận'?'hz-tag-status--pending':'hz-tag-status--done')));}
  function timeline(o){
    var steps=['Chờ xác nhận','Đã xác nhận','Đang giao','Hoàn thành']; var idx=steps.indexOf(o.TrangThaiDonHang);
    if(o.TrangThaiDonHang==='Đã hủy')return '<div class="hz-timeline is-cancelled">'+steps.map(function(s){return '<div class="hz-timeline__step">'+s+'</div>';}).join('')+'</div><p style="color:var(--color-danger);font-weight:700">Đơn đã hủy</p>';
    return '<div class="hz-timeline">'+steps.map(function(s,i){return '<div class="hz-timeline__step '+(i<idx?'is-done':(i===idx?'is-current':''))+'">'+s+'</div>';}).join('')+'</div>';
  }
  function renderOrders(list){
    if(!list.length){ $('#hz-orders-list').html('<div class="hz-empty"><div class="hz-empty__icon">📦</div><h2>Chưa có đơn hàng nào</h2><p>Khi đặt hàng, đơn của bạn sẽ xuất hiện tại đây.</p><br><a class="hz-btn hz-btn--primary" href="products.html">Mua sắm ngay</a></div>'); return; }
    $('#hz-orders-list').html(list.map(function(o){
      var canCancel=o.TrangThaiDonHang==='Chờ xác nhận';
      return '<div class="hz-order-card" data-code="'+U.esc(o.MaDH)+'"><div class="hz-order-head"><div><b style="color:var(--color-text);font-size:17px">'+U.esc(o.MaDH)+'</b> <span style="color:var(--color-text-muted);font-size:13px">'+new Date(o.NgayDat).toLocaleString('vi-VN')+'</span><div style="font-size:14px">'+U.esc(o.ChiTiet.map(function(c){return c.TenSPLuuTru+' ×'+c.SoLuong;}).join(', '))+'<br>Thanh toán: '+U.esc(o.ThanhToan?o.ThanhToan.PhuongThuc:'COD')+' • '+(o.ThanhToan?U.esc(o.ThanhToan.TrangThaiThanhToan):'')+'</div></div><div style="text-align:right"><span class="hz-tag-status '+statusClass(o.TrangThaiDonHang)+'">'+U.esc(o.TrangThaiDonHang)+'</span><div style="font-weight:800;color:var(--color-text);margin-top:6px">'+U.money(o.TongThanhToan)+'</div></div></div>'
      +timeline(o)
      +'<div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="hz-btn hz-toggle-order">Xem chi tiết</button>'+(canCancel?'<button type="button" class="hz-btn hz-btn--danger hz-cancel-order" data-code="'+U.esc(o.MaDH)+'">Hủy đơn hàng</button>':'')+'</div>'
      +'<div class="hz-order-detail"><p><b>Người nhận:</b> '+U.esc(o.HoTenNguoiNhan)+' • '+U.esc(o.SoDienThoai)+'</p><p><b>Địa chỉ:</b> '+U.esc(o.DiaChiGiaoHang)+'</p>'+(o.GhiChu?'<p><b>Ghi chú:</b> '+U.esc(o.GhiChu)+'</p>':'')
      +'<table class="hz-table"><thead><tr><th>Sản phẩm</th><th>SL</th><th>Đơn giá</th><th>Thành tiền</th></tr></thead><tbody>'+o.ChiTiet.map(function(c){return '<tr><td>'+U.esc(c.TenSPLuuTru)+'</td><td>'+c.SoLuong+'</td><td>'+U.money(c.DonGia)+'</td><td>'+U.money(c.ThanhTien)+'</td></tr>';}).join('')+'</tbody></table><p>Tạm tính: '+U.money(o.TongTienHang)+' • Giảm giá: -'+U.money(o.GiamGia||0)+' • Phí vận chuyển: '+U.money(o.PhiVanChuyen||0)+'</p></div></div>';
    }).join(''));
  }
  function allOrders(){return S.getOrders();}
  renderOrders(allOrders());
  if(codeParam){var found=allOrders().find(function(o){return o.MaDH===codeParam;}); if(found){$('#hz-order-banner').html('<div class="hz-alert hz-alert--success"><b>🎉 Đặt hàng thành công!</b><br>Mã đơn hàng của bạn là <b>'+U.esc(found.MaDH)+'</b>. Phương thức: '+U.esc(found.ThanhToan.PhuongThuc)+' • Trạng thái thanh toán: '+U.esc(found.ThanhToan.TrangThaiThanhToan)+'.<br>Hãy lưu mã đơn này để tra cứu khi cần.</div>').show();} }
  $('#hz-search-order').on('click',function(){var q=$('#hz-order-query').val().trim(); if(!q){renderOrders(allOrders()); return;} var nq=U.removeAccents(q); var list=allOrders().filter(function(o){return U.removeAccents(o.MaDH)===nq||String(o.SoDienThoai||'').replace(/\s/g,'')===q.replace(/\s/g,'');}); if(!list.length){$('#hz-orders-list').html('<div class="hz-alert hz-alert--warning">Không tìm thấy đơn hàng phù hợp. Vui lòng kiểm tra lại mã đơn hoặc số điện thoại.</div>');} else renderOrders(list);});
  $(document).on('click','.hz-toggle-order',function(){$(this).closest('.hz-order-card').toggleClass('is-open'); $(this).text($(this).closest('.hz-order-card').hasClass('is-open')?'Ẩn chi tiết':'Xem chi tiết');});
  $(document).on('click','.hz-cancel-order',function(){var code=$(this).data('code'); $('#hz-cancel-code').text(code); $('#hz-confirm-cancel').data('code',code); U.openModal('#hz-cancel-modal');});
  $('#hz-confirm-cancel').on('click',function(){var code=$(this).data('code'); if(S.cancelOrder(code)){U.closeModal('#hz-cancel-modal'); U.toast('Đã hủy đơn '+code+'. Số lượng tồn kho đã được hoàn lại.','success'); renderOrders(allOrders());} else U.toast('Không thể hủy đơn này.','error');});
}
/* CONTACT */
if($('#hz-contact-form').length){
  $('#hz-contact-form').on('submit',function(e){e.preventDefault(); var ok=true;
    function req(id,fn,msg){var $i=$('#'+id); if(!fn($i.val().trim())){$i.addClass('is-invalid'); $('#err-'+id).text(msg).addClass('is-show'); ok=false;} else {$i.removeClass('is-invalid'); $('#err-'+id).removeClass('is-show');}}
    req('ct-name',function(v){return v.length>=2;},'Vui lòng nhập họ tên.');
    req('ct-email',function(v){return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v);},'Email không hợp lệ.');
    req('ct-content',function(v){return v.length>=10;},'Nội dung cần ít nhất 10 ký tự.');
    var phone=$('#ct-phone').val().trim(); if(phone&&!/^0[3-9]\d{8}$/.test(phone)){$('#ct-phone').addClass('is-invalid'); $('#err-ct-phone').text('Số điện thoại không hợp lệ.').addClass('is-show'); ok=false;}
    if(!ok)return; var $b=$('#hz-contact-form button[type=submit]'); $b.prop('disabled',true).html('<span class="hz-spinner"></span> Đang gửi...');
    setTimeout(function(){ S.addContact({HoTen:$('#ct-name').val().trim(),Email:$('#ct-email').val().trim(),SoDienThoai:phone,ChuDe:$('#ct-topic').val(),NoiDung:$('#ct-content').val().trim()}); $('#hz-contact-success').html('<div class="hz-alert hz-alert--success">Cảm ơn bạn! Yêu cầu đã được tiếp nhận, HZ sẽ phản hồi sớm nhất có thể.</div>').show(); $('#hz-contact-form')[0].reset(); $b.prop('disabled',false).text('Gửi yêu cầu'); },500);
  });
  $(document).on('click','.hz-faq-q',function(){var $a=$(this).next('.hz-faq-a'); var was=$a.is(':visible'); $('.hz-faq-a').slideUp(200); $('.hz-faq-q span:last-child').text('+'); if(!was){$a.slideDown(200); $(this).find('span:last-child').text('−');}});
}
/* ADMIN */
if($('#hz-admin-login').length||$('#hz-admin-app').length){
  var ADMIN_USER='admin',ADMIN_PASS='hz123';
  function isAdmin(){return sessionStorage.getItem('hz_admin')==='1';}
  function showApp(){$('#hz-admin-login').hide(); $('#hz-admin-app').show(); renderAdmin();}
  if(isAdmin())showApp(); else {$('#hz-admin-login').show(); $('#hz-admin-app').hide();}
  $('#hz-login-form').on('submit',function(e){e.preventDefault(); var u=$('#ad-user').val().trim(),p=$('#ad-pass').val(); if(u===ADMIN_USER&&p===ADMIN_PASS){sessionStorage.setItem('hz_admin','1'); U.toast('Đăng nhập quản trị thành công (mô phỏng).','success'); showApp();} else $('#hz-login-error').html('<div class="hz-alert hz-alert--error">Tài khoản hoặc mật khẩu không đúng. (Bản đồ án: admin / hz123)</div>');});
  $('#hz-logout').on('click',function(){sessionStorage.removeItem('hz_admin'); location.reload();});
  function statusClass2(s){return s==='Hoàn thành'?'hz-tag-status--done':(s==='Đã hủy'?'hz-tag-status--cancel':(s==='Đang giao'?'hz-tag-status--ship':(s==='Chờ xác nhận'?'hz-tag-status--pending':'hz-tag-status--done')));}
  var nextStates={'Chờ xác nhận':['Đã xác nhận','Đã hủy'],'Đã xác nhận':['Đang giao'],'Đang giao':['Hoàn thành'],'Hoàn thành':[],'Đã hủy':[]};
  function renderAdmin(){
    var prods=S.getProducts(),orders=S.getOrders(),contacts=S.getContacts();
    var revenue=orders.filter(function(o){return o.TrangThaiDonHang!=='Đã hủy';}).reduce(function(a,o){return a+(o.TongThanhToan||0);},0);
    $('#hz-stat-products').text(prods.filter(function(p){return p.TrangThai==='Hoạt động';}).length);
    $('#hz-stat-orders').text(orders.length);
    $('#hz-stat-revenue').text(U.money(revenue));
    // products
    var q=U.removeAccents($('#hz-admin-product-search').val()||'');
    var list=prods.filter(function(p){return !q||U.removeAccents(p.TenSP+' '+p.MaSP).indexOf(q)>=0;});
    $('#hz-admin-products-body').html(list.map(function(p){var price=p.GiaKhuyenMai||p.GiaGoc; return '<tr><td><img loading="lazy" src="'+U.esc(p.DanhSachHinhAnh[0])+'" alt="'+U.esc(p.TenSP)+'" style="width:56px;height:56px;object-fit:cover;border-radius:6px"></td><td><b>'+U.esc(p.TenSP)+'</b><br><span style="color:var(--color-text-muted)">'+p.MaSP+'</span></td><td>'+U.esc(p.TenDM||'')+'<br>'+U.esc(p.TenTH||'')+'</td><td>'+U.money(p.GiaGoc)+(p.GiaKhuyenMai?'<br><span style="color:var(--color-accent-dark);font-weight:700">'+U.money(p.GiaKhuyenMai)+'</span>':'')+'</td><td>'+p.TonKho+'</td><td>'+(p.LaNoiBat?'Nổi bật ':'')+(p.LaBanChay?'Bán chạy':'')+'</td><td><span class="hz-tag-status '+(p.TrangThai==='Hoạt động'?'hz-tag-status--done':'hz-tag-status--cancel')+'">'+U.esc(p.TrangThai)+'</span></td><td style="white-space:nowrap"><button type="button" class="hz-btn hz-admin-edit" data-id="'+p.MaSP+'" style="min-height:36px;padding:4px 10px">Sửa</button> <button type="button" class="hz-btn hz-btn--danger hz-admin-del" data-id="'+p.MaSP+'" style="min-height:36px;padding:4px 10px">Xóa</button></td></tr>';}).join('')||'<tr><td colspan="8">Chưa có sản phẩm.</td></tr>');
    // orders
    var fs=$('#hz-admin-order-filter').val()||'';
    var olist=orders.filter(function(o){return !fs||o.TrangThaiDonHang===fs;});
    $('#hz-admin-orders-body').html(olist.map(function(o){return '<tr><td><b>'+U.esc(o.MaDH)+'</b><br><span style="color:var(--color-text-muted)">'+new Date(o.NgayDat).toLocaleString('vi-VN')+'</span></td><td>'+U.esc(o.HoTenNguoiNhan)+'<br>'+U.esc(o.SoDienThoai)+'</td><td>'+U.money(o.TongThanhToan)+'<br><span style="font-size:12px">'+U.esc(o.ThanhToan?o.ThanhToan.PhuongThuc+' • '+o.ThanhToan.TrangThaiThanhToan:'')+'</span></td><td><span class="hz-tag-status '+statusClass2(o.TrangThaiDonHang)+'">'+U.esc(o.TrangThaiDonHang)+'</span></td><td><button type="button" class="hz-btn hz-admin-order-view" data-code="'+U.esc(o.MaDH)+'" style="min-height:36px;padding:4px 10px">Xem</button></td></tr>';}).join('')||'<tr><td colspan="5">Chưa có đơn hàng.</td></tr>');
    // contacts
    $('#hz-admin-contacts-body').html(contacts.map(function(c){return '<tr><td>'+U.esc(c.HoTen)+'<br>'+U.esc(c.Email)+(c.SoDienThoai?'<br>'+U.esc(c.SoDienThoai):'')+'</td><td>'+U.esc(c.ChuDe)+'</td><td style="max-width:320px">'+U.esc(c.NoiDung)+'</td><td><span class="hz-tag-status '+(c.TrangThaiXuLy==='Đã xử lý'?'hz-tag-status--done':'hz-tag-status--pending')+'">'+U.esc(c.TrangThaiXuLy)+'</span></td><td>'+(c.TrangThaiXuLy!=='Đã xử lý'?'<button type="button" class="hz-btn hz-admin-contact-done" data-id="'+c.MaLH+'" style="min-height:36px;padding:4px 10px">Đánh dấu đã xử lý</button>':'')+'</td></tr>';}).join('')||'<tr><td colspan="5">Chưa có tin nhắn liên hệ.</td></tr>');
  }
  // panes
  $(document).on('click','.hz-admin-side [data-pane]',function(){ $('.hz-admin-side [data-pane]').removeClass('is-active'); $(this).addClass('is-active'); $('.hz-admin-pane').removeClass('is-active'); $('#pane-'+$(this).data('pane')).addClass('is-active'); });
  $('#hz-admin-product-search').on('input',function(){renderAdmin();});
  $('#hz-admin-order-filter').on('change',function(){renderAdmin();});
  $(document).on('click','.hz-admin-contact-done',function(){var id=$(this).data('id'); var cs=S.getContacts(); var c=cs.find(function(x){return x.MaLH===id;}); if(c){c.TrangThaiXuLy='Đã xử lý'; S.write(S.CONTACTS_KEY,cs); renderAdmin(); U.toast('Đã đánh dấu tin nhắn đã xử lý.','success');}});
  // product form
  function fillProductForm(p){
    var cats=S.getCategories(),brands=S.getBrands();
    $('#hz-pf-cat').html(cats.map(function(c){return '<option value="'+c.MaDM+'" '+((p&&p.MaDM===c.MaDM)?'selected':'')+'>'+U.esc(c.TenDM)+'</option>';}).join(''));
    $('#hz-pf-brand').html(brands.map(function(b){return '<option value="'+b.MaTH+'" '+((p&&p.MaTH===b.MaTH)?'selected':'')+'>'+U.esc(b.TenTH)+'</option>';}).join(''));
    $('#pf-id').val(p?p.MaSP:''); $('#pf-name').val(p?p.TenSP:''); $('#pf-price').val(p?p.GiaGoc:''); $('#pf-sale').val(p&&p.GiaKhuyenMai?p.GiaKhuyenMai:''); $('#pf-stock').val(p?p.TonKho:10); $('#pf-comp').val(p?p.ThanhPhan:''); $('#pf-use').val(p?p.CongDung:''); $('#pf-desc').val(p?p.MoTaChiTiet:''); $('#pf-img').val(p?p.DanhSachHinhAnh[0]:''); $('#pf-feat').prop('checked',p?!!p.LaNoiBat:false); $('#pf-best').prop('checked',p?!!p.LaBanChay:false); $('#pf-status').val(p?p.TrangThai:'Hoạt động');
    $('#hz-product-form-title').text(p?'Sửa sản phẩm '+p.MaSP:'Thêm sản phẩm mới'); U.openModal('#hz-product-modal');
  }
  $(document).on('click','#hz-admin-add-product,.hz-admin-add-product',function(){fillProductForm(null);});
  $(document).on('click','.hz-admin-edit',function(){fillProductForm(S.getProduct($(this).data('id')));});
  $(document).on('click','.hz-admin-del',function(){var id=$(this).data('id'); if(confirm('Xóa sản phẩm '+id+' khỏi danh mục bán? Đơn hàng cũ vẫn giữ nguyên thông tin đã mua.')){S.deleteProduct(id); var cart=S.getCart().filter(function(i){return i.MaSP!==id;}); S.setCart(cart); renderAdmin(); U.toast('Đã xóa sản phẩm '+id+'.','success');}});
  $('#hz-product-form').on('submit',function(e){e.preventDefault();
    var id=$('#pf-id').val().trim()||('SP'+String(Date.now()).slice(-4)); var goc=parseInt($('#pf-price').val(),10)||0; var sale=$('#pf-sale').val()?parseInt($('#pf-sale').val(),10):null; var ten=$('#pf-name').val().trim();
    function ferr(mid,msg){$('#err-'+mid).text(msg).addClass('is-show');}
    ['pf-name','pf-price','pf-comp','pf-use','pf-desc'].forEach(function(x){$('#err-'+x).removeClass('is-show');});
    var ok=true; if(ten.length<3){ferr('pf-name','Tên sản phẩm cần ít nhất 3 ký tự.'); ok=false;} if(goc<=0){ferr('pf-price','Giá gốc phải lớn hơn 0.'); ok=false;} if(sale!=null&&(sale<=0||sale>goc)){ferr('pf-sale','Giá khuyến mãi phải > 0 và ≤ giá gốc.'); ok=false;} if(!$('#pf-comp').val().trim()){ferr('pf-comp','Vui lòng nhập thành phần/chất liệu.'); ok=false;} if(!$('#pf-use').val().trim()){ferr('pf-use','Vui lòng nhập công dụng.'); ok=false;} if(!$('#pf-desc').val().trim()){ferr('pf-desc','Vui lòng nhập mô tả chi tiết.'); ok=false;}
    if(!ok)return;
    var cat=S.getCategories().find(function(c){return c.MaDM===$('#pf-cat').val();}); var br=S.getBrands().find(function(b){return b.MaTH===$('#pf-brand').val();});
    var img=$('#pf-img').val().trim()||'assets/images/products/real/sp001-1.jpg';
    var existing=S.getProduct(id);
    var prod={MaSP:id,TenSP:ten,MaDM:$('#pf-cat').val(),MaTH:$('#pf-brand').val(),TenDM:cat?cat.TenDM:'',TenTH:br?br.TenTH:'',GiaGoc:goc,GiaKhuyenMai:sale,DanhSachHinhAnh:existing?existing.DanhSachHinhAnh.filter(function(x){return x!==existing.DanhSachHinhAnh[0];}).concat([img]).reverse() : [img],ThanhPhan:$('#pf-comp').val().trim(),CongDung:$('#pf-use').val().trim(),MoTaChiTiet:$('#pf-desc').val().trim(),TonKho:Math.max(0,parseInt($('#pf-stock').val(),10)||0),LuotBan:existing?existing.LuotBan||0:0,LaNoiBat:$('#pf-feat').prop('checked'),LaBanChay:$('#pf-best').prop('checked'),TrangThai:$('#pf-status').val(),MauSac:existing?existing.MauSac:['Gỗ óc chó'],NgayThem:existing?existing.NgayThem:new Date().toISOString().slice(0,10)};
    if(existing&&prod.DanhSachHinhAnh[0]!==img)prod.DanhSachHinhAnh=[img].concat(existing.DanhSachHinhAnh.slice(1));
    S.upsertProduct(prod); U.closeModal('#hz-product-modal'); renderAdmin(); U.toast('Đã lưu sản phẩm '+id+'. Phía khách hàng sẽ cập nhật ngay.','success');
  });
  $('#hz-reset-data').on('click',function(){if(confirm('Khôi phục toàn bộ dữ liệu mẫu? Đơn hàng và giỏ hiện tại sẽ được giữ nguyên ở localStorage khác, nhưng danh mục sản phẩm sẽ về mặc định.')){S.resetStore(); renderAdmin(); U.toast('Đã khôi phục dữ liệu mẫu.','success');}});
  // order detail / status
  $(document).on('click','.hz-admin-order-view',function(){var code=$(this).data('code'); var o=S.getOrders().find(function(x){return x.MaDH===code;}); if(!o)return;
    var nx=nextStates[o.TrangThaiDonHang]||[];
    $('#hz-admin-order-body').html('<p><b>'+U.esc(o.MaDH)+'</b> • '+new Date(o.NgayDat).toLocaleString('vi-VN')+' • <span class="hz-tag-status '+statusClass2(o.TrangThaiDonHang)+'">'+U.esc(o.TrangThaiDonHang)+'</span></p><p>Khách: '+U.esc(o.HoTenNguoiNhan)+' • '+U.esc(o.SoDienThoai)+' • '+U.esc(o.Email)+'</p><p>Địa chỉ: '+U.esc(o.DiaChiGiaoHang)+'</p><table class="hz-table"><thead><tr><th>Sản phẩm</th><th>SL</th><th>Thành tiền</th></tr></thead><tbody>'+o.ChiTiet.map(function(c){return '<tr><td>'+U.esc(c.TenSPLuuTru)+'</td><td>'+c.SoLuong+'</td><td>'+U.money(c.ThanhTien)+'</td></tr>';}).join('')+'</tbody></table><p>Tổng thanh toán: <b>'+U.money(o.TongThanhToan)+'</b> • '+U.esc(o.ThanhToan.PhuongThuc)+' • '+U.esc(o.ThanhToan.TrangThaiThanhToan)+'</p>'
    +(nx.length?'<label style="font-weight:700">Chuyển trạng thái:</label> <select id="hz-order-next" class="hz-select" style="width:auto;display:inline-block;min-width:200px">'+nx.map(function(s){return '<option>'+U.esc(s)+'</option>';}).join('')+'</select> <button type="button" class="hz-btn hz-btn--primary" id="hz-order-apply" data-code="'+U.esc(o.MaDH)+'">Áp dụng</button>':'<p>Đơn đã ở trạng thái cuối.</p>'));
    U.openModal('#hz-admin-order-modal');
  });
  $(document).on('click','#hz-order-apply',function(){var code=$(this).data('code'),nx=$('#hz-order-next').val(); var orders=S.getOrders(); var o=orders.find(function(x){return x.MaDH===code;}); if(!o)return;
    if(nx==='Đã hủy'){ if(!S.cancelOrder(code)){U.toast('Không thể hủy đơn ở trạng thái này.','error'); return;} }
    else { o.TrangThaiDonHang=nx; if(nx==='Hoàn thành'&&o.ThanhToan&&o.ThanhToan.PhuongThuc==='COD'&&o.ThanhToan.TrangThaiThanhToan==='Chưa thanh toán'){ /* COD thu khi giao: đánh dấu đã thanh toán khi hoàn thành */ o.ThanhToan.TrangThaiThanhToan='Đã thanh toán'; o.ThanhToan.ThoiGianThanhToan=new Date().toISOString(); } S.saveOrders(orders); }
    U.closeModal('#hz-admin-order-modal'); renderAdmin(); U.toast('Đã cập nhật đơn '+code+' thành “'+nx+'”.','success');
  });
  if(isAdmin())renderAdmin();
}
})(window,jQuery);
