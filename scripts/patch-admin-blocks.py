from pathlib import Path
p=Path(r'C:\code\hz\js\hz-ai.js')
s=p.read_text(encoding='utf-8')
anchor="function answerAdmin(rawMsg){"
helper=r'''function adminMetricBlocks(k,st,money){
  var items=[
    {label:'Doanh thu',value:money(k.revenue)},
    {label:'Đơn hàng',value:String(k.orders)},
    {label:'Chờ xử lý',value:String(k.pending)},
    {label:'AOV',value:money(k.aov)},
    {label:'SP đang bán',value:String(k.products)},
    {label:'Tồn kho',value:String(k.stockUnits)}
  ];
  var out=[{kind:'metrics',title:'KPI cửa hàng',items:items}];
  if(st.revenueByDay&&st.revenueByDay.length){
    out.push({kind:'chart',title:'Doanh thu 7 ngày gần nhất',unit:'₫',series:st.revenueByDay.map(function(d){return {label:String(d.day).slice(5),value:d.value};})});
  }
  if(st.revenueByCategory&&st.revenueByCategory.length){
    out.push({kind:'chart',title:'Doanh thu theo danh mục',unit:'₫',series:st.revenueByCategory.slice().sort(function(a,b){return b.value-a.value;}).map(function(c){return {label:c.label,value:c.value};})});
  }
  return out;
}
'''
assert anchor in s
s=s.replace(anchor,helper+'\n'+anchor,1)
# attach blocks to 4 main branches
s=s.replace("return {text:'Doanh thu (đơn chưa huỷ): '+money(k.revenue)+' từ '+k.orders+' đơn'+(k.pending?', trong đó '+k.pending+' đơn đang chờ xác nhận':'')+'. AOV: '+money(k.aov)+'. Theo danh mục dẫn đầu: '+byCat.filter(function(c){return c.value>0;}).slice(0,3).map(function(c){return c.label+' '+money(c.value);}).join(' · ')+'.',products:[],chips:adminChips()};",
"return {text:'Doanh thu (đơn chưa huỷ): '+money(k.revenue)+' từ '+k.orders+' đơn'+(k.pending?', trong đó '+k.pending+' đơn đang chờ xác nhận':'')+'. AOV: '+money(k.aov)+'. Theo danh mục dẫn đầu: '+byCat.filter(function(c){return c.value>0;}).slice(0,3).map(function(c){return c.label+' '+money(c.value);}).join(' · ')+'.',products:[],chips:adminChips(),blocks:adminMetricBlocks(k,st,money)};",1)
s=s.replace("if(/cho xu ly|cho xac nhan|don cho|pending/.test(n))return {text:'Hiện có '+k.pending+' đơn \"Chờ xác nhận\" cần duyệt. Tổng đơn: '+k.orders+'. Trạng thái: '+st.ordersByStatus.map(function(d){return d.label+' '+d.value;}).join(' · ')+'.',products:[],chips:adminChips()};",
"if(/cho xu ly|cho xac nhan|don cho|pending/.test(n))return {text:'Hiện có '+k.pending+' đơn \"Chờ xác nhận\" cần duyệt. Tổng đơn: '+k.orders+'. Trạng thái: '+st.ordersByStatus.map(function(d){return d.label+' '+d.value;}).join(' · ')+'.',products:[],chips:adminChips(),blocks:[{kind:'metrics',title:'Trạng thái đơn',items:st.ordersByStatus.map(function(d){return {label:d.label,value:String(d.value)};})}]};",1)
s=s.replace("if(/tong quan|bao cao|hien trang|thong ke|kpi/.test(n))return {text:'Tổng quan: Doanh thu '+money(k.revenue)+' · '+k.orders+' đơn ('+k.pending+' chờ) · '+k.products+' SP đang bán · tồn kho '+k.stockUnits+' · AOV '+money(k.aov)+'.',products:[],chips:adminChips()};",
"if(/tong quan|bao cao|hien trang|thong ke|kpi/.test(n))return {text:'Tổng quan: Doanh thu '+money(k.revenue)+' · '+k.orders+' đơn ('+k.pending+' chờ) · '+k.products+' SP đang bán · tồn kho '+k.stockUnits+' · AOV '+money(k.aov)+'.',products:[],chips:adminChips(),blocks:adminMetricBlocks(k,st,money)};",1)
p.write_text(s,encoding='utf-8')
print('admin blocks added')
