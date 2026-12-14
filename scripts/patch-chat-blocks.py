from pathlib import Path
p=Path(r'C:\code\hz\js\hz-brain.js')
s=p.read_text(encoding='utf-8')
start=s.index('function compareAnswer(raw){')
end=s.index('function money(v){',start)
new=r'''function compareAnswer(raw){
  var list=resolveProducts(raw,2);
  if(list.length<2){
    return {text:'Bạn gửi mình 2 tên/mã sản phẩm để so sánh, ví dụ: "so sánh giường gỗ Mori Base và giường gỗ Quinn". Mình sẽ đối chiếu giá, chất liệu, tồn kho và lượt bán.',products:list,chips:suggest(),intent:'compare'};
  }
  var rows=[
    {label:'Giá hiện tại',key:'price',values:list.map(function(p){return {text:money(price(p)),raw:price(p)};}),better:'min'},
    {label:'Giá gốc',key:'origin',values:list.map(function(p){return {text:money(p.GiaGoc||price(p)),raw:p.GiaGoc||price(p)};}),better:'min'},
    {label:'Đã bán',key:'sales',values:list.map(function(p){return {text:(p.LuotBan||0)+' lượt',raw:p.LuotBan||0};}),better:'max'},
    {label:'Tồn kho',key:'stock',values:list.map(function(p){return {text:String(p.TonKho)+' cái',raw:p.TonKho};}),better:'max'},
    {label:'Chất liệu',key:'material',values:list.map(function(p){return {text:String(p.ThanhPhan||'—').replace(/^Chất liệu:\s*/,'').slice(0,70)};})},
    {label:'Danh mục',key:'category',values:list.map(function(p){return {text:p.TenDM||'—'};})},
    {label:'Thương hiệu',key:'brand',values:list.map(function(p){return {text:p.TenTH||'—'};})}
  ];
  var cheaper=price(list[0])<=price(list[1])?list[0]:list[1];
  var hotter=(list[0].LuotBan||0)>=(list[1].LuotBan||0)?list[0]:list[1];
  var verdict='"' + cheaper.TenSP + '" rẻ hơn; "' + hotter.TenSP + '" bán chạy hơn. ' +
    (cheaper.MaSP===hotter.MaSP?'Mẫu này vừa rẻ vừa được mua nhiều — đáng ưu tiên.':'Bạn ưu tiên ngân sách hay độ phổ biến? Mình chốt giúp.');
  return {
    text:'Mình đối chiếu 2 mẫu bạn hỏi — bảng so sánh bên dưới:',
    products:list,
    chips:['Tìm mẫu tương tự '+list[0].MaSP,'Tìm mẫu tương tự '+list[1].MaSP,'Sản phẩm đang giảm giá'],
    intent:'compare',
    blocks:[
      {kind:'compare',title:'Bảng so sánh nhanh',products:list.map(function(p){return {ma:p.MaSP,name:p.TenSP,image:(p.DanhSachHinhAnh||[])[0]||'',price:price(p)};}),rows:rows},
      {kind:'chart',title:'Lượt bán',unit:'lượt',series:list.map(function(p){return {label:p.TenSP.split(' ').slice(-2).join(' '),value:p.LuotBan||0};})},
      {kind:'insight',title:'Kết luận',text:verdict}
    ]
  };
}
'''
s=s[:start]+new+s[end:]
p.write_text(s,encoding='utf-8')
print('compare blocks added')
