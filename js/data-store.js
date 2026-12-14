(function(global){
'use strict';
var STORE_KEY='hz_store_v5', LEGACY_STORE_KEYS=['hz_store_v4','hz_store_v3','hz_store_v2','hz_store'], CART_KEY='hz_cart', ORDERS_KEY='hz_orders', CONTACTS_KEY='hz_contacts', RECENT_KEY='hz_recently_viewed', PROMO_KEY='hz_promo_suggestion';
var SHIP_FEE=30000, FREE_SHIP_THRESHOLD=5000000;
function loadStore(){
  try{ LEGACY_STORE_KEYS.forEach(function(k){global.localStorage.removeItem(k);}); }catch(e){}
  try{var raw=global.localStorage.getItem(STORE_KEY); if(raw){var s=JSON.parse(raw); if(s&&s.products&&s.categories&&s.brands&&s.promotions) return s;}}catch(e){}
  var seed=global.HZ_SEED||{categories:[],brands:[],products:[],promotions:[]};
  var store=JSON.parse(JSON.stringify(seed)); saveStore(store); return store;
}
function saveStore(store){try{global.localStorage.setItem(STORE_KEY,JSON.stringify(store));}catch(e){}}
function read(key,def){try{var v=global.localStorage.getItem(key); return v?JSON.parse(v):def;}catch(e){return def;}}
function write(key,val){try{global.localStorage.setItem(key,JSON.stringify(val));}catch(e){}}
function getProducts(){return loadStore().products;}
function getProduct(id){return getProducts().find(function(p){return p.MaSP===id;})||null;}
function getCategories(){return loadStore().categories;}
function getBrands(){return loadStore().brands;}
function getPromotions(){return loadStore().promotions;}
function updateProductStock(id,delta){var s=loadStore(); var p=s.products.find(function(x){return x.MaSP===id;}); if(!p)return; p.TonKho=Math.max(0,(p.TonKho||0)+delta); p.LuotBan=Math.max(0,(p.LuotBan||0)-delta); saveStore(s);}
function upsertProduct(prod){var s=loadStore(); var i=s.products.findIndex(function(x){return x.MaSP===prod.MaSP;}); if(i>=0)s.products[i]=prod; else s.products.unshift(prod); saveStore(s);}
function deleteProduct(id){var s=loadStore(); s.products=s.products.filter(function(x){return x.MaSP!==id;}); saveStore(s);}
function resetStore(){try{global.localStorage.removeItem(STORE_KEY);}catch(e){} return loadStore();}
function getCart(){return read(CART_KEY,[]);}
function setCart(cart){write(CART_KEY,cart); if(global.HZUI)global.HZUI.updateCartBadge(); try{document.dispatchEvent(new Event('hz:cart-changed'));}catch(e){}}
function addToCart(id,qty,variant){
  qty=Math.max(1,parseInt(qty,10)||1); var p=getProduct(id); if(!p)return {ok:false,msg:'Sản phẩm không tồn tại.'};
  if(p.TrangThai!=='Hoạt động')return {ok:false,msg:'Sản phẩm tạm ngừng bán.'};
  if(p.TonKho<=0)return {ok:false,msg:'Sản phẩm đã hết hàng.'};
  var cart=getCart(); var ex=cart.find(function(i){return i.MaSP===id&&i.BienTheMauSac===(variant||p.MauSac[0]);});
  var price=p.GiaKhuyenMai||p.GiaGoc;
  if(ex){ if(ex.SoLuong+qty>p.TonKho)return {ok:false,msg:'Chỉ còn '+p.TonKho+' sản phẩm trong kho.'}; ex.SoLuong+=qty; }
  else{ if(qty>p.TonKho)return {ok:false,msg:'Chỉ còn '+p.TonKho+' sản phẩm trong kho.'}; cart.push({MaSP:id,SoLuong:qty,BienTheMauSac:variant||p.MauSac[0],DonGiaTaiThoiDiem:price}); }
  setCart(cart); return {ok:true,msg:'Đã thêm vào giỏ hàng.'};
}
function cartCount(){return getCart().reduce(function(a,i){return a+i.SoLuong;},0);}
function validatePromo(code){
  var now=new Date(); var t=code?getPromotions().find(function(x){return x.CodeGiamGia.toUpperCase()===String(code).trim().toUpperCase();}):null;
  if(!t)return {ok:false,msg:'Mã giảm giá không tồn tại.'};
  if(now<new Date(t.NgayBatDau+'T00:00:00')||now>new Date(t.NgayKetThuc+'T23:59:59'))return {ok:false,msg:'Mã đã hết hạn hoặc chưa bắt đầu.'};
  return {ok:true,promo:t};
}
function calcCart(cart,promoCode,forceShip){
  cart=cart||getCart();
  var lines=cart.map(function(i){var p=getProduct(i.MaSP); var price=p?(p.GiaKhuyenMai||p.GiaGoc):i.DonGiaTaiThoiDiem; return {item:i,product:p,DonGia:price,ThanhTien:price*i.SoLuong};});
  var subtotal=lines.reduce(function(a,l){return a+l.ThanhTien;},0);
  var discount=0,freeship=false,promo=null;
  if(promoCode){var v=validatePromo(promoCode); if(v.ok){promo=v.promo;
    if(subtotal>=promo.DonToiThieu){ if(promo.LoaiGiam==='percent')discount=Math.min(subtotal,promo.GiaTriGiam/100*subtotal); else if(promo.LoaiGiam==='fixed')discount=Math.min(subtotal,promo.GiaTriGiam); else if(promo.LoaiGiam==='freeship')freeship=true; if(promo.DonToiDaGiam&&discount>promo.DonToiDaGiam)discount=promo.DonToiDaGiam; }
  }}
  var ship=0;
  if(lines.length){ ship=(freeship||subtotal-discount>=FREE_SHIP_THRESHOLD)?0:SHIP_FEE; if(forceShip!=null)ship=forceShip; }
  return {lines:lines,subtotal:subtotal,discount:Math.round(discount),ship:ship,total:Math.max(0,subtotal-Math.round(discount)+ship),promo:promo,freeship:freeship};
}
function getOrders(){return read(ORDERS_KEY,[]);}
function saveOrders(o){write(ORDERS_KEY,o);}
function genOrderCode(){var d=new Date(); var p=function(n){return String(n).padStart(2,'0');}; var rand=Math.random().toString(36).substring(2,6).toUpperCase(); return 'HZ-'+d.getFullYear()+p(d.getMonth()+1)+p(d.getDate())+'-'+rand;}
function createOrder(payload){
  var calc=payload.calc; var code=payload.code||genOrderCode(); var now=new Date();
  var order={MaDH:code,NgayDat:now.toISOString(),HoTenNguoiNhan:payload.customer.HoTen,SoDienThoai:payload.customer.SoDienThoai||'',Email:payload.customer.Email,DiaChiGiaoHang:payload.customer.DiaChi,GhiChu:payload.customer.GhiChu||'',TongTienHang:calc.subtotal,GiamGia:calc.discount,PhiVanChuyen:calc.ship,TongThanhToan:calc.total,TrangThaiDonHang:'Chờ xác nhận',CodeGiamGia:payload.promoCode||'',ChiTiet:calc.lines.map(function(l){return {MaSP:l.item.MaSP,TenSPLuuTru:l.product?l.product.TenSP:l.item.MaSP,SoLuong:l.item.SoLuong,DonGia:l.DonGia,ThanhTien:l.ThanhTien};}),ThanhToan:{MaTT:'TXN'+Date.now(),PhuongThuc:payload.paymentMethod,MaGiaoDich:'TXN'+Math.random().toString(36).substring(2,10).toUpperCase(),SoTien:calc.total,TrangThaiThanhToan:payload.paymentStatus||'Chưa thanh toán',ThoiGianThanhToan:payload.paymentStatus==='Đã thanh toán'?now.toISOString():null}};
  order.ChiTiet.forEach(function(c){updateProductStock(c.MaSP,-c.SoLuong);});
  var orders=getOrders(); orders.unshift(order); saveOrders(orders);
  setCart([]); write(PROMO_KEY,'');
  return order;
}
function cancelOrder(code){
  var orders=getOrders(); var o=orders.find(function(x){return x.MaDH===code;}); if(!o||o.TrangThaiDonHang!=='Chờ xác nhận')return false;
  o.TrangThaiDonHang='Đã hủy'; o.ChiTiet.forEach(function(c){updateProductStock(c.MaSP,c.SoLuong);});
  if(o.ThanhToan&&o.ThanhToan.TrangThaiThanhToan==='Đã thanh toán')o.ThanhToan.TrangThaiThanhToan='Hoàn tiền';
  saveOrders(orders); return true;
}
function getContacts(){return read(CONTACTS_KEY,[]);}
function addContact(c){var a=getContacts(); c.MaLH='LH'+Date.now(); c.NgayGui=new Date().toISOString(); c.TrangThaiXuLy='Chưa xử lý'; a.unshift(c); write(CONTACTS_KEY,a); return c;}
global.HZStore={STORE_KEY:STORE_KEY,CART_KEY:CART_KEY,ORDERS_KEY:ORDERS_KEY,CONTACTS_KEY:CONTACTS_KEY,RECENT_KEY:RECENT_KEY,PROMO_KEY:PROMO_KEY,SHIP_FEE:SHIP_FEE,FREE_SHIP_THRESHOLD:FREE_SHIP_THRESHOLD,loadStore:loadStore,getProducts:getProducts,getProduct:getProduct,getCategories:getCategories,getBrands:getBrands,getPromotions:getPromotions,updateProductStock:updateProductStock,upsertProduct:upsertProduct,deleteProduct:deleteProduct,resetStore:resetStore,getCart:getCart,setCart:setCart,addToCart:addToCart,cartCount:cartCount,validatePromo:validatePromo,calcCart:calcCart,getOrders:getOrders,saveOrders:saveOrders,genOrderCode:genOrderCode,createOrder:createOrder,cancelOrder:cancelOrder,getContacts:getContacts,addContact:addContact,read:read,write:write};
})(window);
