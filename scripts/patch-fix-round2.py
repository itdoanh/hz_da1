import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent

def read(rel): return (R/rel).read_text(encoding='utf-8')
def write(rel,t): (R/rel).write_text(t,encoding='utf-8')
def rep(t,a,b,label):
    if a not in t:
        print('MISS',label); return t
    print('ok',label); return t.replace(a,b,1)

# ---------- 1) layout.css : nav alignment, mega bridge, single search button ----------
t = read('css/layout.css')
t = rep(t, ".hz-nav{display:flex;gap:4px;margin:0 auto}",
        ".hz-nav{display:flex;gap:4px;margin:0 auto;align-items:center;height:100%}", 'nav align')
t = rep(t, ".hz-nav__link{padding:8px 12px;font-size:15px;font-weight:600;color:var(--color-text-2);border-radius:var(--radius-sm);white-space:nowrap}",
        ".hz-nav__link{display:inline-flex;align-items:center;height:44px;padding:0 12px;font-size:15px;font-weight:600;color:var(--color-text-2);border-radius:var(--radius-sm);white-space:nowrap}", 'nav link height')
t = rep(t, ".hz-nav__item--mega{position:relative}",
        ".hz-nav__item--mega{position:relative;display:flex;align-items:center;height:100%}\n.hz-nav__item--mega .hz-nav__link{height:44px}", 'mega item flex')
t = rep(t, ".hz-mega{position:absolute;top:calc(100% + 8px);left:0;",
        ".hz-mega{position:absolute;top:100%;margin-top:8px;left:0;", 'mega top100')
# bridge the 8px gap so hover never drops between link and menu
t = rep(t, ".hz-nav__item--mega:hover .hz-mega,.hz-nav__item--mega:focus-within .hz-mega{display:grid}",
        ".hz-mega::before{content:'';position:absolute;left:0;right:0;top:-10px;height:10px}\n.hz-nav__item--mega:hover .hz-mega,.hz-nav__item--mega:focus-within .hz-mega{display:grid}", 'mega bridge')
# only ONE search button per breakpoint: toggle hidden on desktop, visible <=991px
t = rep(t, ".hz-hamburger{display:none}",
        ".hz-hamburger{display:none}\n.hz-search-toggle{display:none}", 'search toggle desktop hidden')
t = rep(t, ".hz-search{display:none}.hz-search.is-open{display:flex;",
        ".hz-search{display:none}.hz-search-toggle{display:grid}.hz-search.is-open{display:flex;", 'search toggle mobile shown')
write('css/layout.css', t)

# ---------- 2) pages.css : AI FAB icon (chat + sparkle) ----------
t = read('css/pages.css')
t = rep(t, ".hz-chat-fab{position:fixed;right:20px;bottom:20px;width:60px;height:60px;border-radius:50%;background:var(--color-primary);color:#fff;border:0;font-size:26px;box-shadow:0 10px 28px rgba(92,64,51,.35);z-index:300;cursor:pointer}",
        ".hz-chat-fab{position:fixed;right:20px;bottom:20px;width:60px;height:60px;border-radius:50%;background:linear-gradient(135deg,var(--color-primary),var(--color-accent-dark));color:#fff;border:0;box-shadow:0 10px 28px rgba(92,64,51,.35);z-index:300;cursor:pointer;display:grid;place-items:center}\n.hz-chat-fab svg{width:32px;height:32px;display:block}\n.hz-chat-fab::after{content:'';position:absolute;inset:-4px;border-radius:50%;border:2px solid var(--color-accent);opacity:0;pointer-events:none;animation:hzAiPulse 2.6s ease-out infinite}\n@keyframes hzAiPulse{0%{transform:scale(.92);opacity:.65}70%{transform:scale(1.14);opacity:0}100%{opacity:0}}", 'fab style')
write('css/pages.css', t)

# ---------- 3) hz-ai.js : SYN cleanup, structured retrieval, product context ----------
lines = read('js/hz-ai.js').split('\n')
for i,l in enumerate(lines):
    if l.startswith("var SYN="):
        lines[i] = "var SYN={'bn':['bao','nhieu'],'bao':['gia'],'tien':['gia'],'mac':['gia','cao'],'re':['gia','thap'],'sale':['khuyen','mai','giam'],'khuyen':['mai','sale'],'uu':['dai'],'ship':['giao','hang','van','chuyen'],'giao':['hang','ship'],'dat':['mua','hang'],'mua':['dat','hang'],'tim':['xem','kiem'],'kiem':['tim'],'xem':['tim'],'tra':['doi','hoan'],'hong':['loi'],'hu':['hong'],'vo':['hong'],'tre':['cham'],'cham':['tre'],'dep':['sang','trong'],'sang':['dep'],'ben':['chat','luong'],'chat':['lieu'],'go':['tu','nhien'],'sofaa':['sofa'],'bann':['ban'],'giong':['giuong'],'nho':['gon'],'hep':['nho','gon'],'lon':['to','dai'],'qua':['tang'],'tang':['qua'],'cot':['don'],'gia':['tien','bao']};"
        print('ok SYN cleaned'); break
t = '\n'.join(lines)

old_search = """function searchProducts(msg,limit){
  var prods=S().getProducts();
  global.HZVector.ensureIndex(prods);
  var res=global.HZVector.search(expandedText(msg),prods,{limit:(limit||4)*3});
  var bud=extractBudget(msg);
  var out=res.filter(function(r){return r.product.TrangThai==='Hoạt động';});
  if(bud){
    var filtered=out.filter(function(r){var v=priceOf(r.product); return bud.type==='max'?v<=bud.v:(v>=bud.min&&v<=bud.max);});
    if(filtered.length)out=filtered;
    else { /* keep vector results, but note budget */ }
  }
  return {results:out.slice(0,limit||4),budget:bud};
}"""
new_search = """var lastProduct=null;
var TYPE_PHRASES=['ban an','ban tra','ban lam viec','ban trang diem','giuong ngu','tu quan ao','den ban','den san','den tran','ke tivi','ke sach','ghe an','sofa goc','ban ghe'];
var TYPE_NOUNS=['sofa','ban','ghe','giuong','tu','ke','den','rem','nem','tham','tranh','guong','chau','bang','doi','bo'];
function detectTypeTokens(n){
  for(var i=0;i<TYPE_PHRASES.length;i++){var ph=TYPE_PHRASES[i]; if((' '+n+' ').indexOf(' '+ph+' ')>=0||n.indexOf(ph)>=0)return ph.split(' ');}
  for(var j=0;j<TYPE_NOUNS.length;j++){var w=TYPE_NOUNS[j]; var r=new RegExp('\\\\b'+w+'\\\\b'); if(r.test(n))return [w];}
  return null;
}
function detectRoomDM(n){
  if(/phong khach|khach/.test(n))return 'DM01';
  if(/phong ngu|giuong ngu/.test(n))return 'DM02';
  if(/phong an/.test(n))return 'DM03';
  if(/lam viec|van phong/.test(n))return 'DM04';
  if(/trang tri|decor/.test(n))return 'DM05';
  return null;
}
function detectMaterialPhrase(n){
  var mats=['go oc cho','go soi','go tu nhien','go cong nghiep','da that','da pu','vai nhung','vai linen','boucle','nhung','linen','tuan? lam'];
  for(var i=0;i<mats.length;i++){if(mats[i].indexOf('?')<0&&n.indexOf(mats[i])>=0)return mats[i];}
  return null;
}
function nameTokensOf(p){return global.HZVector?global.HZVector.tokens(p.TenSP):[];}
function structuredSearch(msg,limit){
  var n=norm(msg); var typeToks=detectTypeTokens(n); var roomDM=detectRoomDM(n);
  if(!typeToks&&!roomDM)return null;
  global.HZVector.ensureIndex(S().getProducts());
  var cands=global.HZSearchPool||S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});
  var pool=cands.slice();
  if(typeToks){
    var byName=pool.filter(function(p){var nt=nameTokensOf(p); return typeToks.every(function(w){return nt.indexOf(w)>=0;});});
    if(byName.length)pool=byName;
    else{var byKw=pool.filter(function(p){var kt=global.HZVector.tokens((p.TuKhoa||'')+' '+(p.TenDM||'')); return typeToks.every(function(w){return kt.indexOf(w)>=0;});}); if(byKw.length)pool=byKw;}
  }
  if(roomDM){var byRoom=pool.filter(function(p){return p.MaDM===roomDM;}); if(byRoom.length)pool=byRoom;}
  var mat=detectMaterialPhrase(n);
  if(mat){var byMat=pool.filter(function(p){return norm(global.HZVector.productText(p)).indexOf(mat)>=0;}); if(byMat.length)pool=byMat;}
  var bud=extractBudget(msg);
  if(bud){
    var inB=pool.filter(function(r){var v=priceOf(r); return bud.type==='max'?v<=bud.v:(v>=bud.min&&v<=bud.max);});
    if(inB.length)pool=inB;
    else pool=pool.slice().sort(function(a,b){var da=bud.type==='max'?Math.abs(priceOf(a)-bud.v):Math.max(0,(bud.min-priceOf(a))+(priceOf(a)-bud.max)); var db=bud.type==='max'?Math.abs(priceOf(b)-bud.v):Math.max(0,(bud.min-priceOf(b))+(priceOf(b)-bud.max)); return da-db;});
  }
  var scored={};
  try{global.HZVector.search(expandedText(msg),pool,{limit:pool.length}).forEach(function(r){scored[r.product.MaSP]=r.score;});}catch(e){}
  pool.sort(function(a,b){var d=(scored[b.MaSP]||0)-(scored[a.MaSP]||0); return d!==0?d:((b.LuotBan||0)-(a.LuotBan||0));});
  return pool.slice(0,limit||4).map(function(p){return {product:p,score:scored[p.MaSP]||0};});
}
function searchProducts(msg,limit){
  var structured=structuredSearch(msg,limit||4);
  if(structured&&structured.length){lastProduct=structured[0].product; return {results:structured,budget:extractBudget(msg)};}
  var prods=S().getProducts();
  global.HZVector.ensureIndex(prods);
  var res=global.HZVector.search(expandedText(msg),prods,{limit:(limit||4)*3});
  var bud=extractBudget(msg);
  var out=res.filter(function(r){return r.product.TrangThai==='Hoạt động';});
  if(bud){
    var filtered=out.filter(function(r){var v=priceOf(r.product); return bud.type==='max'?v<=bud.v:(v>=bud.min&&v<=bud.max);});
    if(filtered.length)out=filtered;
  }
  out=out.slice(0,limit||4);
  if(out.length)lastProduct=out[0].product;
  return {results:out,budget:bud};
}
function getCurrentProduct(ctx){
  try{
    if(ctx){
      if(ctx.currentId&&S().getProduct){var p0=S().getProduct(ctx.currentId); if(p0)return p0;}
      if(ctx.currentProductId&&S().getProduct){var p1=S().getProduct(ctx.currentProductId); if(p1)return p1;}
      if(ctx.product&&ctx.product.MaSP)return ctx.product;
      if(ctx.currentProduct&&ctx.currentProduct.MaSP)return ctx.currentProduct;
    }
  }catch(e){}
  try{var m=String(global.location&&global.location.search||'').match(/[?&]id=(SP\\d+)/i); if(m&&S().getProduct){var p2=S().getProduct(m[1].toUpperCase()); if(p2)return p2;}}catch(e){}
  return lastProduct;
}
function currentChips(){return ['Sản phẩm này giá bao nhiêu?','Mô tả sản phẩm này','Chất liệu sản phẩm này thế nào?','Sản phẩm này còn hàng không?','Sản phẩm tương tự với sản phẩm này'];}
function wantsCurrentProduct(n){
  var t=n.replace(/hom nay/g,' ');
  if(/san pham nay|cai nay|sp nay|mon nay|no nay|cai do|san pham do|sp do/.test(t))return true;
  if(/mo ta chi tiet|mo ta san pham|danh gia|review|co tot khong|tot khong|chat luong|co ben khong|dung co tot|sa dung|su dung the nao/.test(t))return true;
  if(/^(gia|bao nhieu|chat lieu|kich thuoc|mau sac|thanh phan|cong dung|bao hanh|con hang|het hang|ton kho)/.test(t.trim()))return true;
  if(/tuong tu voi|cung loai voi|lien quan toi/.test(t))return true;
  return false;
}
function currentAnswer(p,msg,n){
  lastProduct=p;
  var priceTxt=U().money(priceOf(p))+(p.GiaKhuyenMai&&p.GiaGoc>p.GiaKhuyenMai?(' (giảm từ '+U().money(p.GiaGoc)+', -'+Math.round((1-priceOf(p)/p.GiaGoc)*100)+'%)'):'');
  var stockTxt=p.TonKho<=0?'đã hết hàng':(p.TonKho<=5?'sắp hết, chỉ còn '+p.TonKho:'còn '+p.TonKho+' sản phẩm');
  var head='Về "'+p.TenSP+'" ('+p.MaSP+', '+p.TenDM+' • '+p.TenTH+'):\\n';
  if(/tuong tu|lien quan|cung loai/.test(n)){
    var sim=global.HZVector?global.HZVector.similar(p.MaSP,S().getProducts(),4):[];
    return {text:head+'Đây là các mẫu tương tự về kiểu dáng/chất liệu:',products:sim.map(function(r){return r.product;}),chips:currentChips()};
  }
  if(/danh gia|review|co tot khong|tot khong|chat luong|co ben/.test(n)){
    var pts=['Đã bán '+(p.LuotBan||0)+' lượt'+(p.LaBanChay?' (đang nằm trong nhóm bán chạy)':'')+(p.LaNoiBat?', được HZ xếp nổi bật':'')+'.','Tồn kho hiện '+stockTxt+'.','Khung bảo hành 5 năm, lỗi nhà sản xuất đổi trả trong 7 ngày đầu.'];
    return {text:head+'Website mô phỏng chưa có đánh giá dạng văn bản của khách cho mẫu này, nhưng tín hiệu tin cậy hiện có:\\n• '+pts.join('\\n• ')+'\\nBạn xem thêm phần mô tả chi tiết bên dưới hoặc hỏi mình về chất liệu/kích thước cụ thể nhé.',products:[p],chips:currentChips()};
  }
  if(/mo ta chi tiet|mo ta san pham|^mo ta/.test(n)||n.indexOf('mo ta')>=0){
    return {text:head+(p.MoTaChiTiet||p.MoTaNgan||p.CongDung||'Chưa có mô tả chi tiết.'),products:[p],chips:currentChips()};
  }
  if(/chat lieu|thanh phan|lam bang|go gi|vai gi|da gi/.test(n)){
    return {text:head+'Thành phần/chất liệu: '+(p.ThanhPhan||'Chưa ghi rõ.')+'\\nCông dụng: '+(p.CongDung||''),products:[p],chips:currentChips()};
  }
  if(/kich thuoc|so do|dai rong|rong bao nhieu|cao bao nhieu/.test(n)){
    var dm=String(p.MoTaChiTiet||'').match(/\\d+[.,]?\\d*\\s*(cm|mm|m)\\s*(x|×)\\s*\\d+[.,]?\\d*\\s*(cm|mm|m)[^.;]*/i);
    return {text:head+(dm?('Kích thước tham khảo trong mô tả: '+dm[0]+'.'):'Mẫu này chưa ghi kích thước dạng D×R×C trong dữ liệu mô tả — bạn xem mục "Kích thước" ở phần mô tả chi tiết của sản phẩm, hoặc cho mình số đo phòng/cửa để mình kiểm tra giúp.')+'\\nCông dụng: '+(p.CongDung||''),products:[p],chips:currentChips()};
  }
  if(/mau sac|mau gi|nhieu mau|co mau/.test(n)){
    return {text:head+'Màu sắc/hoàn thiện có sẵn: '+(((p.MauSac||[]).join(', '))||'chưa ghi màu cụ thể — xem ảnh sản phẩm để chọn tông màu.')+'.',products:[p],chips:currentChips()};
  }
  if(/bao hanh/.test(n)){
    return {text:head+'Khung sản phẩm bảo hành 5 năm, phụ kiện 12 tháng. Lỗi nhà sản xuất trong 7 ngày đầu được đổi trả — giữ mã đơn HZ-… để tra cứu.',products:[p],chips:currentChips()};
  }
  if(/cong dung|dung de lam gi|de lam gi/.test(n)){
    return {text:head+'Công dụng: '+(p.CongDung||'')+'\\nMô tả ngắn: '+(p.MoTaNgan||''),products:[p],chips:currentChips()};
  }
  if(/con hang|het hang|ton kho|con may/.test(n)){
    return {text:head+'Hiện '+stockTxt+', giá '+priceTxt+'.',products:[p],chips:currentChips()};
  }
  if(/gia|bao nhieu tien|bn tien|tien/.test(n)){
    return {text:head+'Giá hiện tại: '+priceTxt+'. '+stockTxt+'.',products:[p],chips:currentChips()};
  }
  return {text:head+'Giá '+priceTxt+' • '+stockTxt+' • Đã bán '+(p.LuotBan||0)+' lượt.\\n'+(p.MoTaNgan||p.CongDung||'')+'\\nChất liệu: '+(p.ThanhPhan||'')+'\\nBạn hỏi tiếp: "mô tả sản phẩm này", "chất liệu thế nào?", "còn hàng không?" hay "sản phẩm tương tự" nhé.',products:[p],chips:currentChips()};
}"""
t = rep(t, old_search, new_search, 'structured search + context helpers')

# stockAnswer remembers product
t = rep(t, "if(!p)return {text:'Bạn cho mình tên hoặc mã sản phẩm (ví dụ SP001) để mình kiểm tra tồn kho chính xác nhé.',products:[]};",
        "if(!p){var cp0=getCurrentProduct(null); if(cp0&&/cai nay|san pham nay|nay/.test(norm(msg))){p=cp0;} else return {text:'Bạn cho mình tên hoặc mã sản phẩm (ví dụ SP001) để mình kiểm tra tồn kho chính xác nhé.',products:[]};}\n  lastProduct=p;", 'stock remembers')

# answerCustomer signature + current product
t = rep(t, "function answerCustomer(rawMsg){",
        "function answerCustomer(rawMsg,ctx){\n  var currentP=getCurrentProduct(ctx);", 'answerCustomer ctx')

# budget branch: honest text when nearest-over
old_bud = """  if(budgetEarly&&hasProductNoun&&!isBestForMe&&!isBest){
    var srB=searchProducts(msg,4);
    if(srB.results.length)return {text:'Mình phân tích nhu cầu "'+msg+'" và lọc trong tầm '+budgetEarly.label+' cho bạn:'+(srB.results.length?'':' (chưa có mẫu đúng tầm giá này, đây là mẫu gần nhất)'),products:srB.results.map(function(r){return r.product;}),chips:suggestChips()};
  }"""
new_bud = """  if(budgetEarly&&hasProductNoun&&!isBestForMe&&!isBest&&!wantsCurrentProduct(n)){
    var srB=searchProducts(msg,4);
    if(srB.results.length){var anyOver=srB.results.some(function(r){var v=priceOf(r.product); return budgetEarly.type==='max'?v>budgetEarly.v:(v<budgetEarly.min||v>budgetEarly.max);}); return {text:'Mình lọc đúng loại'+(detectRoomDM(n)?' + không gian bạn nhắc':'')+' trong tầm '+budgetEarly.label+' cho bạn'+(anyOver?' (chưa có mẫu đúng tầm giá này, đây là mẫu gần nhất với nhu cầu):':':'),products:srB.results.map(function(r){return r.product;}),chips:suggestChips()};}
  }"""
t = rep(t, old_bud, new_bud, 'budget branch honest')

# insert context + structured routing before isRoom
anchor = "  var isRoom=/phong khach|phong ngu|phong an|phong lam viec|lam viec|trang tri/.test(n);"
insert = """  if(currentP&&(wantsCurrentProduct(n)||(top&&top.id==='current_product'))){
    var curA=currentAnswer(currentP,msg,n); return {text:curA.text,products:curA.products,chips:curA.chips};
  }
  if(top&&top.answer==='__STRUCTURED_SEARCH__'){
    var ss0=searchProducts(msg,4);
    if(ss0.results.length)return {text:'Mình lọc đúng loại'+(detectRoomDM(n)?' + không gian':'')+(budgetEarly?' trong tầm '+budgetEarly.label:'')+' bạn nhắc:',products:ss0.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
"""
t = rep(t, anchor, insert + anchor, 'context routing inserted')

# expose helpers + version
t = rep(t, "intentScores:intentScores,extractBudget:extractBudget,version:'hzai-v3-final-153sp'",
        "intentScores:intentScores,extractBudget:extractBudget,getCurrentProduct:getCurrentProduct,currentChips:currentChips,wantsCurrentProduct:wantsCurrentProduct,version:'hzai-v4-context-153sp'", 'version v4')
write('js/hz-ai.js', t)

# ---------- 4) hz-chat.js : AI icon, no auto-open, detail-page context ----------
t = read('js/hz-chat.js')
t = rep(t, "+'<img loading=\"lazy\" src=\"'+U.esc((p.DanhSachHinhAnh||[])[0]||'')+'\" alt=\"'+U.esc(p.TenSP)+'\">'",
        "+'<img loading=\"lazy\" aria-hidden=\"true\" src=\"'+U.esc((p.DanhSachHinhAnh||[])[0]||'')+'\" alt=\"\">'", 'chat thumb alt empty')
t = rep(t, """function send(text){
  var msg=String(text||'').trim(); if(!msg)return;
  addMsg('user',U.esc(msg));
  thinking();
  setTimeout(function(){
    unthink();
    try{
      var ans=isAdminPage()?global.HZAI.answerAdmin(msg):global.HZAI.answerCustomer(msg);""",
"""function currentProductId(){
  try{var m=String(location.search||'').match(/[?&]id=(SP\\d+)/i); return m?m[1].toUpperCase():null;}catch(e){return null;}
}
function send(text){
  var msg=String(text||'').trim(); if(!msg)return;
  addMsg('user',U.esc(msg));
  thinking();
  setTimeout(function(){
    unthink();
    try{
      var ans=isAdminPage()?global.HZAI.answerAdmin(msg):global.HZAI.answerCustomer(msg,{currentId:currentProductId()});""", 'send passes context')
ai_icon = """var AI_ICON='<svg viewBox="0 0 48 48" fill="none" aria-hidden="true" focusable="false"><path d="M9 7h25a7 7 0 0 1 7 7v13a7 7 0 0 1-7 7H23l-8.5 7.5V34H9a7 7 0 0 1-7-7V14a7 7 0 0 1 7-7Z" fill="#FFFFFF" fill-opacity="0.16" stroke="#FFFFFF" stroke-width="2.4" stroke-linejoin="round"/><path d="M23 11.5l1.9 5 5 1.9-5 1.9-1.9 5-1.9-5-5-1.9 5-1.9 1.9-5Z" fill="#FFD9A8"/><circle cx="13.5" cy="29.5" r="1.9" fill="#FFFFFF"/><circle cx="20" cy="29.5" r="1.9" fill="#FFFFFF"/><circle cx="26.5" cy="29.5" r="1.9" fill="#FFFFFF"/></svg>';
  var html='<button type="button" id="hz-chat-fab" class="hz-chat-fab" aria-label="Mở chat AI HZ">💬"""
t = rep(t, "var html='<button type=\"button\" id=\"hz-chat-fab\" class=\"hz-chat-fab\" aria-label=\"Mở chat AI HZ\">💬",
        ai_icon, 'fab svg icon')
# detail-page welcome + chips
old_welcome = """  var welcome=admin?'Chào quản trị viên! Mình phân tích trực tiếp dữ liệu cửa hàng. Hỏi "doanh thu thế nào?", "sắp hết hàng gì?", "nên nhập hàng gì?"'
    :'Xin chào! Mình là trợ lý AI siêu nhẹ chạy ngay trên trình duyệt. Nhắn nhu cầu tự nhiên, ví dụ: "sofa dưới 20 triệu", "tìm sản phẩm phù hợp với tôi", "phí ship thế nào?"';"""
new_welcome = """  var curId=currentProductId(); var curProd=null;
  try{curProd=(!admin&&curId&&global.HZStore&&global.HZStore.getProduct)?global.HZStore.getProduct(curId):null;}catch(e){}
  var welcome=admin?'Chào quản trị viên! Mình phân tích trực tiếp dữ liệu cửa hàng. Hỏi "doanh thu thế nào?", "sắp hết hàng gì?", "nên nhập hàng gì?"'
    :(curProd?('Bạn đang xem "'+curProd.TenSP+'" ('+curProd.MaSP+') — mình đã nhận diện sản phẩm này. Hỏi mình về giá, mô tả, chất liệu, đánh giá hay sản phẩm tương tự của nó nhé.')
    :'Xin chào! Mình là trợ lý AI siêu nhẹ chạy ngay trên trình duyệt. Nhắn nhu cầu tự nhiên, ví dụ: "sofa dưới 20 triệu", "tìm sản phẩm phù hợp với tôi", "phí ship thế nào?"');"""
t = rep(t, old_welcome, new_welcome, 'detail welcome')
t = rep(t, "addMsg('bot',U.esc(welcome),[],admin?global.HZAI.adminChips():global.HZAI.suggestChips());",
        "addMsg('bot',U.esc(welcome),[],admin?global.HZAI.adminChips():(curProd&&global.HZAI.currentChips?global.HZAI.currentChips():global.HZAI.suggestChips()));", 'detail chips')
# no auto-open: badge only
old_pro = """        if(ins&&ins.events>10&&!$('#hz-chat-panel').hasClass('is-open')){
          $('#hz-chat-badge').show(); shown=true; clearInterval(iv);
          // auto-open gentle suggestion only if user hasn't interacted
          if(!$('#hz-chat-log .hz-chat-msg--user').length){ toggle(true); }
        }"""
new_pro = """        if(ins&&ins.events>10&&!$('#hz-chat-panel').hasClass('is-open')){
          $('#hz-chat-badge').show(); shown=true; clearInterval(iv);
          // KHÔNG tự bật panel — chỉ hiện badge "!", khách tự bấm mở khi sẵn sàng
        }"""
t = rep(t, old_pro, new_pro, 'no auto-open')
write('js/hz-chat.js', t)

# ---------- 5) corpus: add context + structured intents, regenerate ----------
tf = read('scripts/train-final.py')
anchor_line_end = '"Mình lọc theo đúng không gian bạn nhắc ngay dưới đây:"),'
add_intents = anchor_line_end + """
 I("current_product",["san pham nay gia bao nhieu","mo ta san pham nay","danh gia san pham nay","chat lieu cua cai nay","cai nay co tot khong","kich thuoc cai nay","mau sac cua san pham nay","san pham nay con hang khong","cai nay bao nhieu tien","review cai nay di","noi ve san pham nay","thong tin san pham nay"], "__CURRENT_PRODUCT__"),
 I("structured_room_budget",["toi can sofa cho phong khach duoi 20 trieu","sofa phong khach tam 15 trieu","can mua sofa phong khach gia re","sofa cho phong khach duoi 10 trieu","tim sofa phong khach dep gia tot","ban an phong an duoi 15 trieu","giuong phong ngu duoi 20 trieu"], "__STRUCTURED_SEARCH__"),"""
if 'current_product' not in tf:
    tf = rep(tf, anchor_line_end, add_intents, 'corpus intents')
    write('scripts/train-final.py', tf)

# ---------- 6) docs/skills sync (brief) ----------
p11 = 'docs/11-ai-chat-sieu-nhe.md'; t11 = read(p11)
if 'v4 — ngữ cảnh sản phẩm' not in t11:
    t11 = t11.rstrip() + """

## 8. Cập nhật v4 — ngữ cảnh sản phẩm đang xem + truy hồi cấu trúc
- `HZAI.answerCustomer(msg, {currentId})`: `js/hz-chat.js` tự lấy `?id=SPxxx` ở `product-detail.html`, hiện lời chào nhận diện sản phẩm + chips riêng (giá/mô tả/chất liệu/tồn kho/tương tự). Engine trả lời theo khía cạnh: giá, tồn kho, mô tả chi tiết, chất liệu/thành phần, màu sắc, kích thước, công dụng, bảo hành, đánh giá (theo lượt bán/tín hiệu thật, nói rõ chưa có review văn bản), tương tự (HZVector.similar). Hỏi "sản phẩm này/cái này" ở bất kỳ trang nào dùng sản phẩm nhắc gần nhất trong phiên (`lastProduct`).
- Truy hồi cấu trúc `structuredSearch`: bóc loại sản phẩm (cụm 2 từ trước, vd "bàn ăn", "đèn bàn") + phòng (DM) + chất liệu + ngân sách rồi lọc cứng theo thứ tự đó, chỉ xếp hạng trong tập đã lọc — khắc phục lỗi lẫn loại như sofa trả đèn bàn học. Ngân sách không có mẫu đúng tầm thì báo rõ "mẫu gần nhất".
- Menu Sản phẩm: nav canh giữa theo chiều cao, mega menu `top:100%` + cầu nối `::before` 10px nên di chuột từ nút xuống menu không bị mất. Nút search: toggle kính lúp chỉ hiện ở mobile (≤991px), desktop chỉ còn ô search trong form — hết trùng 2 nút.
- FAB AI: icon SVG bong bóng chat + tia lửa AI trên nền gradient, vòng pulse nhẹ; proactive chỉ hiện badge "!", không tự bật panel.
"""
    write(p11, t11); print('ok docs11 v4')
for loc in ['.cursor/skills/hz-light-ai/SKILL.md', '.github/skills/hz-light-ai/SKILL.md']:
    tt = read(loc)
    if 'v4 — ngữ cảnh' not in tt:
        write(loc, tt.rstrip() + "\n## Cập nhật v4 — ngữ cảnh + truy hồi cấu trúc\n- `answerCustomer(msg,{currentId})`: detail page truyền `?id=`; `wantsCurrentProduct/currentAnswer` trả giá/tồn/mô tả/chất liệu/màu/kích thước/công dụng/bảo hành/đánh giá/tương tự cho \"sản phẩm này\", nhớ `lastProduct` trong phiên.\n- `structuredSearch`: lọc cứng loại (cụm 2 từ) → phòng DM → chất liệu → ngân sách, rồi mới xếp vector — câu sofa không còn trả đèn bàn/giường. Corpus thêm intent `current_product` + `structured_room_budget` (`scripts/train-final.py`).\n- FAB SVG chat+sparkle, proactive chỉ badge không auto-open. Menu mega: top:100% + ::before bridge; search toggle chỉ mobile.\n")
        print('ok', loc)

# ---------- 7) cache bust v6 ----------
for f in R.glob('*.html'):
    c = f.read_text(encoding='utf-8')
    c2 = re.sub(r'js/(ai-corpus|hz-ai|hz-chat)\.js\?v=\d+', r'js/\1.js?v=6', c)
    c2 = c2.replace('css/layout.css"', 'css/layout.css?v=6"').replace('css/pages.css"', 'css/pages.css?v=6"')
    if c2 != c: f.write_text(c2, encoding='utf-8')
print('cache v6 done')
print('PATCH DONE')
