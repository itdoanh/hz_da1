(function(global){
'use strict';
function applyFilters(products,state){
  var q=global.HZUI?global.HZUI.removeAccents(state.q||''):String(state.q||'').toLowerCase();
  var vectorRank=null;
  if(state.q&&global.HZVector){ try{ var vr=global.HZVector.search(state.q,products,{limit:200,includeZero:false}); vectorRank={}; vr.forEach(function(r,i){vectorRank[r.product.MaSP]=vr.length-i;}); }catch(e){} }
  var list=products.filter(function(p){
    if(p.TrangThai&&p.TrangThai!=='Hoạt động')return false;
    if(q&&vectorRank){ if(!(p.MaSP in vectorRank))return false; }
    else if(q){var hay=global.HZUI.removeAccents((p.TenSP||'')+' '+(p.TenTH||'')+' '+(p.TenDM||'')+' '+(p.MaSP||'')+' '+(p.ThanhPhan||'')+' '+(p.CongDung||'')+' '+(p.TuKhoa||'')); if(hay.indexOf(q)===-1)return false;}
    if(state.category&&p.MaDM!==state.category)return false;
    if(state.brands&&state.brands.length&&state.brands.indexOf(p.MaTH)===-1)return false;
    var price=p.GiaKhuyenMai||p.GiaGoc;
    if(state.minPrice!=null&&state.minPrice!==''&&price<Number(state.minPrice))return false;
    if(state.maxPrice!=null&&state.maxPrice!==''&&price>Number(state.maxPrice))return false;
    if(state.promotion&&!(p.GiaKhuyenMai&&p.GiaKhuyenMai<p.GiaGoc))return false;
    return true;
  });
  var priceOf=function(p){return p.GiaKhuyenMai||p.GiaGoc;};
  if(state.sort==='sold')list.sort(function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);});
  else if(state.sort==='price-asc')list.sort(function(a,b){return priceOf(a)-priceOf(b);});
  else if(state.sort==='price-desc')list.sort(function(a,b){return priceOf(b)-priceOf(a);});
  else if(state.sort==='relevance'&&vectorRank){ list.sort(function(a,b){return (vectorRank[b.MaSP]||0)-(vectorRank[a.MaSP]||0);}); }
  else if(state.sort==='new'||!state.sort){ if(state.q&&vectorRank){ list.sort(function(a,b){return ((vectorRank[b.MaSP]||0)-(vectorRank[a.MaSP]||0))||String(b.NgayThem||b.MaSP).localeCompare(String(a.NgayThem||a.MaSP));}); } else list.sort(function(a,b){return String(b.NgayThem||b.MaSP).localeCompare(String(a.NgayThem||a.MaSP));}); }
  return list;
}
global.HZSearch={applyFilters:applyFilters};
})(window);
