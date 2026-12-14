(function(global){
'use strict';
function compute(){
  var S=global.HZStore; if(!S)return null;
  var products=S.getProducts(), orders=S.getOrders(), cats=S.getCategories();
  var active=orders.filter(function(o){return o.TrangThaiDonHang!=='Đã hủy';});
  var revenue=active.reduce(function(a,o){return a+(o.TongThanhToan||0);},0);
  var byDayMap={}; var now=new Date();
  for(var i=6;i>=0;i--){var d=new Date(now); d.setDate(d.getDate()-i); byDayMap[d.toISOString().slice(0,10)]=0;}
  active.forEach(function(o){var day=String(o.NgayDat||'').slice(0,10); if(day in byDayMap)byDayMap[day]+=(o.TongThanhToan||0);});
  var revenueByDay=Object.keys(byDayMap).sort().map(function(day){return {day:day,value:byDayMap[day]};});
  var statuses=['Chờ xác nhận','Đã xác nhận','Đang giao','Hoàn thành','Đã hủy'];
  var ordersByStatus=statuses.map(function(s){return {label:s,value:orders.filter(function(o){return o.TrangThaiDonHang===s;}).length};});
  var revCat={},stockCat={};
  cats.forEach(function(c){revCat[c.MaDM]=0;stockCat[c.MaDM]=0;});
  products.forEach(function(p){ if(stockCat.hasOwnProperty(p.MaDM))stockCat[p.MaDM]+=Math.max(0,p.TonKho||0); });
  active.forEach(function(o){ (o.ChiTiet||[]).forEach(function(c){ var p=null; products.forEach(function(x){if(x.MaSP===c.MaSP)p=x;}); var dm=p?p.MaDM:null; if(dm&&revCat.hasOwnProperty(dm))revCat[dm]+=(c.ThanhTien||0); }); });
  var revenueByCategory=cats.map(function(c){return {label:c.TenDM,value:revCat[c.MaDM]||0};});
  var stockByCategory=cats.map(function(c){return {label:c.TenDM,value:stockCat[c.MaDM]||0};});
  var topProducts=products.slice().sort(function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);}).slice(0,6).map(function(p){return {TenSP:p.TenSP,MaSP:p.MaSP,TenDM:p.TenDM,LuotBan:p.LuotBan||0,HinhAnh:(p.DanhSachHinhAnh||[])[0]||''};});
  var lowStock=products.filter(function(p){return p.TrangThai==='Hoạt động'&&p.TonKho<=5;}).sort(function(a,b){return a.TonKho-b.TonKho;}).map(function(p){return {TenSP:p.TenSP,MaSP:p.MaSP,TenDM:p.TenDM,TonKho:p.TonKho};});
  return {
    kpis:{revenue:revenue,orders:orders.length,pending:orders.filter(function(o){return o.TrangThaiDonHang==='Chờ xác nhận';}).length,products:products.filter(function(p){return p.TrangThai==='Hoạt động';}).length,stockUnits:products.reduce(function(a,p){return a+Math.max(0,p.TonKho||0);},0),aov:orders.length?Math.round(revenue/Math.max(1,active.length)):0},
    revenueByDay:revenueByDay,ordersByStatus:ordersByStatus,revenueByCategory:revenueByCategory,stockByCategory:stockByCategory,topProducts:topProducts,lowStock:lowStock
  };
}
global.HZStats={compute:compute};
})(window);
