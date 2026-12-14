(function(global,$){
'use strict';
var U=global.HZUI,S=global.HZStore;
var charts={};
var COLORS=['#5C4033','#C87D55','#8A9A5B','#5B7FA6','#B56576','#6D597A','#43AA8B','#F2CC8F'];
function destroy(id){if(charts[id]){charts[id].destroy();delete charts[id];}}
function make(id,cfg){var el=document.getElementById(id); if(!el||!global.Chart)return; destroy(id); charts[id]=new Chart(el,cfg);}
function last7DaysLabels(){var out=[];for(var i=6;i>=0;i--){var d=new Date();d.setDate(d.getDate()-i);out.push(d.toISOString().slice(0,10));}return out;}
function render(){
  if(!$('#pane-analytics').length)return;
  var stats=global.HZStats?global.HZStats.compute():null; if(!stats)return;
  var k=stats.kpis;
  $('#hz-kpis').html(
   '<div class="hz-kpi"><b>'+U.esc(U.money(k.revenue))+'</b><span>Doanh thu (chưa hủy)</span></div>'
  +'<div class="hz-kpi"><b>'+k.orders+'</b><span>Đơn hàng • '+k.pending+' chờ xử lý</span></div>'
  +'<div class="hz-kpi"><b>'+k.products+'</b><span>Sản phẩm đang bán • '+k.stockUnits+' tồn kho</span></div>'
  +'<div class="hz-kpi"><b>'+U.money(k.aov||0)+'</b><span>Giá trị đơn trung bình</span></div>');
  // revenue chart
  make('hz-chart-revenue',{type:'bar',data:{labels:stats.revenueByDay.map(function(d){return d.day.slice(5);}),datasets:[{label:'Doanh thu (₫)',data:stats.revenueByDay.map(function(d){return d.value;}),backgroundColor:'#C87D55',borderRadius:6}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},scales:{y:{ticks:{callback:function(v){return (v/1e6)+'tr';}}}}}});
  make('hz-chart-orders',{type:'doughnut',data:{labels:stats.ordersByStatus.map(function(d){return d.label;}),datasets:[{data:stats.ordersByStatus.map(function(d){return d.value;}),backgroundColor:COLORS}]},options:{responsive:true,maintainAspectRatio:false}});
  make('hz-chart-category',{type:'bar',data:{labels:stats.revenueByCategory.map(function(d){return d.label;}),datasets:[{label:'Doanh thu (₫)',data:stats.revenueByCategory.map(function(d){return d.value;}),backgroundColor:COLORS,borderRadius:6}]},options:{indexAxis:'y',responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}},scales:{x:{ticks:{callback:function(v){return (v/1e6)+'tr';}}}}}});
  make('hz-chart-stock',{type:'bar',data:{labels:stats.stockByCategory.map(function(d){return d.label;}),datasets:[{label:'Tồn kho',data:stats.stockByCategory.map(function(d){return d.value;}),backgroundColor:'#5C4033',borderRadius:6}]},options:{responsive:true,maintainAspectRatio:false,plugins:{legend:{display:false}}}});
  $('#hz-top-products').html(stats.topProducts.map(function(p,i){return '<div style="padding:8px 0;border-bottom:1px solid var(--color-border);display:flex;align-items:center;gap:8px"><span class="hz-rank-num">'+(i+1)+'</span><img loading="lazy" src="'+U.esc(p.HinhAnh||'')+'" alt="" style="width:42px;height:42px;object-fit:cover;border-radius:6px"><span style="flex:1;min-width:0"><b style="display:block;color:var(--color-text);font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">'+U.esc(p.TenSP)+'</b><span style="font-size:12.5px;color:var(--color-text-muted)">'+U.esc(p.TenDM||'')+'</span></span><b>'+p.LuotBan+'</b></div>';}).join('')||'<p>Chưa có dữ liệu bán.</p>');
  $('#hz-low-stock').html(stats.lowStock.map(function(p){return '<div style="padding:8px 0;border-bottom:1px solid var(--color-border);display:flex;justify-content:space-between;gap:8px"><span><b style="color:var(--color-warning)">⚠ '+p.TonKho+'</b> • '+U.esc(p.TenSP)+' <span style="color:var(--color-text-muted)">('+U.esc(p.MaSP)+')</span></span><span>'+U.esc(p.TenDM||'')+'</span></div>';}).join('')||'<p>✓ Không có sản phẩm sắp hết.</p>');
  var ins=global.HZReco?global.HZReco.insights(S.getProducts()):null;
  var trend=(ins&&ins.trending&&ins.trending.length)?ins.trending.map(function(t){return '<span class="hz-chip">🔥 '+U.esc(t.q)+' <b>×'+t.count+'</b></span>';}).join(' '):'<p>Chưa có lượt tìm kiếm nào trên thiết bị này.</p>';
  $('#hz-trending').html(trend+'<p style="font-size:13px;color:var(--color-text-muted);margin-top:10px">Sự kiện hành vi đã học: <b>'+(ins?ins.events:0)+'</b> lượt xem/thêm giỏ/mua; hồ sơ sở thích gồm <b>'+(ins?ins.profileSize:0)+'</b> đặc trưng từ/khái niệm.</p>');
  var idx=global.HZVector?global.HZVector.getIndex():null;
  $('#hz-vector-status').html(idx&&idx.hash?('<p>✓ Index đang hoạt động tại trình duyệt</p><p style="font-size:14px">Sản phẩm đã lập chỉ mục: <b>'+idx.count+'</b> • Từ vựng: <b>'+idx.vocab+'</b> từ • Mã băm danh mục: <code>'+U.esc(String(idx.hash).slice(0,36))+'…</code></p><p style="font-size:13px;color:var(--color-success)">Tự nạp lại khi danh mục thay đổi (thêm/sửa/xóa SP ở Admin) — không cần tải lại trang.</p>'):'<p>Chưa dựng index — hãy bấm “Nạp lại index ngay”.</p>');
}
global.HZRenderAdminStats=render;
$(function(){
  $(document).on('click','#hz-rebuild-vector',function(){
    if(global.HZVector){global.HZVector.buildIndex(S.getProducts()); U.toast('Đã nạp lại chỉ mục vector ('+global.HZVector.getIndex().count+' sản phẩm).','success'); render();}
  });
  $(document).on('click','#hz-export-csv',function(){
    var stats=global.HZStats?global.HZStats.compute():null; if(!stats)return;
    var rows=[['Chỉ số','Giá trị'],['Doanh thu',stats.kpis.revenue],['Đơn hàng',stats.kpis.orders],['Giá trị đơn TB',stats.kpis.aov],['Sản phẩm đang bán',stats.kpis.products],[],['Ngày','Doanh thu']];
    stats.revenueByDay.forEach(function(d){rows.push([d.day,d.value]);});
    rows.push([]); rows.push(['Danh mục','Doanh thu','Tồn kho']);
    stats.revenueByCategory.forEach(function(d,i){rows.push([d.label,d.value,stats.stockByCategory[i]?stats.stockByCategory[i].value:'']);});
    var csv='\ufeff'+rows.map(function(r){return r.map(function(c){return '"'+String(c==null?'':c).replace(/"/g,'""')+'"';}).join(',');}).join('\n');
    var a=document.createElement('a'); a.href=URL.createObjectURL(new Blob([csv],{type:'text/csv'})); a.download='hz-bao-cao.csv'; a.click(); setTimeout(function(){URL.revokeObjectURL(a.href);},2000);
    U.toast('Đã xuất báo cáo CSV.','success');
  });
  // re-render when analytics pane becomes visible (click on its sidebar button)
  $(document).on('click','[data-pane="analytics"]',function(){setTimeout(render,60);});
  if($('#pane-analytics').is(':visible'))render();
});
})(window,jQuery);
