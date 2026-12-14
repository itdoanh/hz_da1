import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
def patch(rel, pairs):
    p=R/rel; t=p.read_text(encoding='utf-8')
    for a,b in pairs:
        if a not in t: print('MISS',rel,a[:80])
        else: t=t.replace(a,b,1)
    p.write_text(t,encoding='utf-8')

# ---- vector-search: include colors in product text so color questions retrieve correctly ----
patch('js/vector-search.js', [(
 "function productText(p){return [p.MaSP,p.TenSP,p.TenDM,p.TenTH,p.ThanhPhan,p.CongDung,p.TuKhoa,p.MoTaChiTiet,p.MoTaNgan].join(' ');}",
 "function productText(p){return [p.MaSP,p.TenSP,p.TenDM,p.TenTH,p.ThanhPhan,p.CongDung,p.TuKhoa,p.MoTaChiTiet,p.MoTaNgan,(p.MauSac||[]).join(' ')].join(' ');}"
)])

# ---- hz-ai v3 engine upgrades ----
patch('js/hz-ai.js', [
# 1) synonym / teencode expansion in tokens()
("""function tokens(s){return global.HZVector?global.HZVector.tokens(s):[];}""",
"""var SYN={'bn':['bao','nhieu'],'bao':['gia'],'tien':['gia'],'mac':['gia','cao'],'re':['gia','thap'],'sale':['khuyen','mai','giam'],'khuyen':['mai','sale'],'uu':['dai'],'ship':['giao','hang','van','chuyen'],'giao':['hang','ship'],'dat':['mua','hang'],'mua':['dat','hang'],'xem':['tim'],'tim':['xem','kiem'],'kiem':['tim'],'tra':['doi','hoan'],'hong':['loi'],'hu':['hong'],'vo':['hong'],'tre':['cham'],'cham':['tre'],'dep':['sang','trong'],'sang':['dep'],'ben':['chat','luong'],'tot':['chat','luong','ban','chay'],'chat':['lieu'],'go':['tu','nhien'],'sofaa':['sofa'],'bann':['ban'],'ghe':['ghe'],'giuong':['giuong'],'giong':['giuong'],'phong':['phong'],'khach':['khach'],'ngu':['ngu'],'an':['an'],'lam':['viec'],'viec':['lam'],'lam':['viec'],'dep':['sang'],'xau':['khong','dep'],'nho':['gon','nho'],'be':['nho'],'lon':['to','dai'],'rong':['dai'],'hep':['nho','gon'],'am':['cung'],'cung':['am'],'ngat':['xinh'],'xinh':['dep'],'qua':['tang'],'tang':['qua'],'sinh':['nhat'],'nhat':['sinh'],'cot':['don'],'gia':['tien','bao']};
function tokens(s){
  var t=String(s||'').replace(/\\bbn\\b/g,' bao nhieu ').replace(/\\bdc\\b/g,' duoc ').replace(/\\bk\\b/g,' ');
  var base=global.HZVector?global.HZVector.tokens(t):[];
  var out=base.slice();
  base.forEach(function(w){var syn=SYN[w]; if(syn)syn.forEach(function(x){if(out.indexOf(x)<0)out.push(x);});});
  return out;
}
function expandedText(s){return tokens(s).join(' ');}"""),
# 2) use expanded text in product search so synonyms actually retrieve
("""function searchProducts(msg,limit){
  var prods=S().getProducts();
  global.HZVector.ensureIndex(prods);
  var res=global.HZVector.search(msg,prods,{limit:(limit||4)*3});""",
"""function searchProducts(msg,limit){
  var prods=S().getProducts();
  global.HZVector.ensureIndex(prods);
  var res=global.HZVector.search(expandedText(msg),prods,{limit:(limit||4)*3});"""),
# 3) helper functions before answerCustomer
("""function answerCustomer(rawMsg){""",
"""function activeProds(){return S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});}
function stockAnswer(msg){
  var m=String(msg).match(/SP\\d{3,4}/i); var p=null;
  if(m)p=S().getProduct(m[0].toUpperCase());
  if(!p){var sr=searchProducts(msg,1); if(sr.results.length)p=sr.results[0].product;}
  if(!p)return {text:'Bạn cho mình tên hoặc mã sản phẩm (ví dụ SP001) để mình kiểm tra tồn kho chính xác nhé.',products:[]};
  var st=p.TonKho<=0?'đã hết hàng':(p.TonKho<=5?'sắp hết, chỉ còn '+p.TonKho:'còn '+p.TonKho);
  return {text:'Sản phẩm "'+p.TenSP+'" ('+p.MaSP+') hiện '+st+', giá '+U().money(priceOf(p))+(p.GiaKhuyenMai?' (giảm từ '+U().money(p.GiaGoc)+')':'')+'.',products:[p]};
}
function roomProducts(msg){
  var n=norm(msg); var map=[[/phong khach|khach/,'DM01'],[/phong ngu|ngu/,'DM02'],[/phong an|an uong/,'DM03'],[/lam viec|van phong|work/,'DM04'],[/trang tri|decor/,'DM05']];
  var dm=null; for(var i=0;i<map.length;i++){if(map[i][0].test(n)){dm=map[i][1];break;}}
  if(!dm)return null;
  var list=activeProds().filter(function(p){return p.MaDM===dm;}).sort(function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);});
  return {dm:dm,products:list.slice(0,4)};
}
function compareAnswer(msg){
  var codes=String(msg).toUpperCase().match(/SP\\d{3,4}/g)||[];
  var list=[]; codes.forEach(function(c){var p=S().getProduct(c); if(p&&list.indexOf(p)<0)list.push(p);});
  if(list.length<2)return {text:'Bạn gửi mình mã 2 sản phẩm muốn so (ví dụ "so sánh SP001 và SP009"), mình đối chiếu giá, chất liệu, tồn kho và lượt bán ngay.',products:list};
  var lines=list.map(function(p){return '• '+p.TenSP+' ('+p.MaSP+'): '+U().money(priceOf(p))+' • '+p.TenDM+' • '+(p.ThanhPhan||'').slice(0,60)+' • còn '+p.TonKho+' • đã bán '+(p.LuotBan||0);});
  return {text:'Mình so sánh giúp bạn:\\n'+lines.join('\\n')+'\\nNhắn "chọn '+list[0].MaSP+' cho tôi" nếu bạn muốn mình ưu tiên mẫu này nhé.',products:list};
}
function answerCustomer(rawMsg){"""),
# 4) new intent handling before generic retrieval
("""  // Generic retrieval over 153-product corpus""",
"""  if(top&&top.id==='stock'&&top.score>0.3){var sa=stockAnswer(msg); return {text:sa.text,products:sa.products,chips:['Tìm những sản phẩm tốt','Sản phẩm đang giảm giá']};}
  if(top&&top.id==='new_arrival'&&top.score>0.3){
    var fresh=activeProds().slice().sort(function(a,b){return String(b.NgayThem||'').localeCompare(String(a.NgayThem||''))||String(b.MaSP).localeCompare(String(a.MaSP));});
    return {text:'Đây là các mẫu mới hơn trong danh mục hiện tại:',products:fresh.slice(0,4),chips:suggestChips()};
  }
  if(top&&top.id==='compare_words'&&top.score>0.3){var ca=compareAnswer(msg); return {text:ca.text,products:ca.products,chips:suggestChips()};}
  if(top&&top.id==='location_rooms'&&top.score>0.3){var rp=roomProducts(msg); if(rp)return {text:'Mình lọc các mẫu '+catName(rp.dm)+' bán tốt cho bạn:',products:rp.products,chips:suggestChips()};}
  if(top&&top.id==='gift'&&top.score>0.25){
    var gs=searchProducts(msg+' qua tang decor trang tri',4);
    if(gs.results.length)return {text:'Mua làm quà thì các mẫu này rất hợp (gọn, dễ tặng):',products:gs.results.map(function(r){return r.product;}),chips:suggestChips()};
    var decor=activeProds().filter(function(p){return p.MaDM==='DM05';}).sort(function(a,b){return priceOf(a)-priceOf(b);});
    return {text:'Gợi ý quà tặng dễ chọn nhất là nhóm đồ trang trí giá tốt:',products:decor.slice(0,4),chips:suggestChips()};
  }
  if(top&&top.id==='color'&&top.score>0.25){
    var cs=searchProducts(msg,4);
    if(cs.results.length)return {text:'Mình lọc theo màu/chất liệu bạn nhắc:',products:cs.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  // Generic retrieval over 153-product corpus"""),
# 5) remove dead duplicate admin branch (the second 'nen nhap' without low-stock detail, kept first enhanced one)
("""  if(/nen nhap|nhap gi|goi y nhap|ke hoach|tiep theo|loi nhuan|tang truong/.test(n)){
    var bc2=st.revenueByCategory.slice().sort(function(a,b){return b.value-a.value;});
    var lowTxt=st.lowStock.length?('Ưu tiên nhập gấp: '+st.lowStock.slice(0,3).map(function(p){return p.TenSP;}).join(', ')+'. '):'';
    return {text:'Đề xuất quản trị: '+lowTxt+'Danh mục dẫn doanh thu là '+(bc2[0]?bc2[0].label:'—')+' — cân nhắc giữ đủ tồn các mẫu bán chạy nhóm này. Có '+k.pending+' đơn chờ xác nhận cần xử lý hôm nay để tránh tồn đọng. Xem thêm biểu đồ 7 ngày ở pane Thống kê.',products:[],chips:adminChips()};
  }
""", ""),
# 6) admin: today revenue + out-of-stock + undelivered + largest order, inserted before revenue branch
("""  if(/doanh thu|bao nhieu tien|tien ban|revenue/.test(n)){""",
"""  if(/hom nay|today|ngay nay/.test(n)&&/doanh thu|tien|ban duoc/.test(n)){
    var today=new Date().toISOString().slice(0,10); var trow=st.revenueByDay.filter(function(d){return d.day===today;})[0];
    return {text:'Doanh thu hôm nay ('+today+'): '+money(trow?trow.value:0)+' (7 ngày gần nhất: '+st.revenueByDay.map(function(d){return d.day.slice(5)+' '+money(d.value);}).join(' · ')+').',products:[],chips:adminChips()};
  }
  if(/het hang|ton kho = 0|sold out/.test(n)){
    var out0=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&p.TonKho<=0;});
    return {text:out0.length?('Hiện có '+out0.length+' sản phẩm đã hết hàng (tồn = 0), ví dụ: '+out0.slice(0,5).map(function(p){return p.TenSP+' ('+p.MaSP+')';}).join(', ')+'.'):'Không có sản phẩm nào hết hàng (tồn = 0).',products:[],chips:adminChips()};
  }
  if(/chua giao|dang cho giao|chua den tay|sap giao|dang giao/.test(n)){
    var undel=st.ordersByStatus.filter(function(d){return d.label==='Đã xác nhận'||d.label==='Đang giao';});
    return {text:'Đơn chưa giao tới khách: '+(undel[0]?undel[0].value:0)+' đã xác nhận + '+(undel[1]?undel[1].value:0)+' đang giao. Còn '+k.pending+' đơn chờ xác nhận cần duyệt hôm nay.',products:[],chips:adminChips()};
  }
  if(/doanh thu|bao nhieu tien|tien ban|revenue/.test(n)){"""),
# 7) fix admin greeting regex (word boundary, still at end)
("""  if(/hi|chao|xin chao|hello/.test(n))return {text:'Chào quản trị viên!""",
"""  if(/^(hi|hello|chao.*|xin chao.*)$/.test(n.trim()))return {text:'Chào quản trị viên!"""),
# 8) version bump
("version:'hzai-v2-153sp'", "version:'hzai-v3-final-153sp'"),
])

# ---- cache-bust AI scripts on all pages ----
import glob
for f in glob.glob(str(R/'*.html')):
    p=pathlib.Path(f); t=p.read_text(encoding='utf-8')
    t=t.replace('src="js/ai-corpus.js"','src="js/ai-corpus.js?v=3"').replace('src="js/hz-ai.js"','src="js/hz-ai.js?v=3"').replace('src="js/hz-chat.js"','src="js/hz-chat.js?v=3"')
    p.write_text(t,encoding='utf-8')
print('v3 patched')
