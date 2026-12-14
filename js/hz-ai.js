(function(global){
'use strict';
/* HZ Light AI — intent classifier (TF-IDF over training examples) + retrieval over product corpus.
   Runs 100% on-device. No server, no external model. Corpus: window.HZ_AI_CORPUS (data/ai-corpus.json). */
function U(){return global.HZUI;}
function S(){return global.HZStore;}
function norm(s){return global.HZVector?global.HZVector.stripAccents(s):String(s||'').toLowerCase();}
var SYN={'bn':['bao','nhieu'],'bao':['gia'],'tien':['gia'],'mac':['gia','cao'],'re':['gia','thap'],'sale':['khuyen','mai','giam'],'khuyen':['mai','sale'],'uu':['dai'],'ship':['giao','hang','van','chuyen'],'giao':['hang','ship'],'dat':['mua','hang'],'mua':['dat','hang'],'tim':['xem','kiem'],'kiem':['tim'],'xem':['tim'],'tra':['doi','hoan'],'hong':['loi'],'hu':['hong'],'vo':['hong'],'tre':['cham'],'cham':['tre'],'dep':['sang','trong'],'sang':['dep'],'ben':['chat','luong'],'chat':['lieu'],'go':['tu','nhien'],'sofaa':['sofa'],'bann':['ban'],'giong':['giuong'],'nho':['gon'],'hep':['nho','gon'],'lon':['to','dai'],'qua':['tang'],'tang':['qua'],'cot':['don'],'gia':['tien','bao']};
function tokens(s){
  var t=String(s||'').replace(/\bbn\b/g,' bao nhieu ').replace(/\bdc\b/g,' duoc ').replace(/\bk\b/g,' ');
  var base=global.HZVector?global.HZVector.tokens(t):[];
  var out=base.slice();
  base.forEach(function(w){var syn=SYN[w]; if(syn)syn.forEach(function(x){if(out.indexOf(x)<0)out.push(x);});});
  return out;
}
function expandedText(s){return tokens(s).join(' ');}
function corpus(){return global.HZ_AI_CORPUS||{intents:[],faq:{}};}
function faqAnswer(key){var f=corpus().faq||{}; return f[key]||'';}

function intentScores(msg){
  var q=tokens(msg); if(!q.length)return [];
  var out=[];
  (corpus().intents||[]).forEach(function(it){
    var best=0;
    (it.examples||[]).forEach(function(ex){
      var et=tokens(ex); var hit=0;
      et.forEach(function(t){if(q.indexOf(t)>=0)hit++;});
      var score=et.length?hit/et.length:0;
      // boost exact phrase containment (normalized) — only for reasonably long examples to avoid "hi"/"ban" false hits
      if(norm(ex).length>=6&&norm(msg).indexOf(norm(ex))>=0)score=Math.max(score,0.95);
      if(score>best)best=score;
    });
    out.push({id:it.id,score:best,answer:it.answer});
  });
  out.sort(function(a,b){return b.score-a.score;});
  return out;
}
function extractBudget(msg){
  var t=norm(msg); var m;
  m=t.match(/(\d+[.,]?\d*)\s*(trieu|tr|trieu dong)/); if(m)return {type:'max',v:parseFloat(m[1].replace(',','.'))*1e6,label:m[0]};
  m=t.match(/duoi\s*(\d+[.,]?\d*)\s*(tr|k|trieu)?/); if(m&&m[1])return {type:'max',v:parseFloat(m[1].replace(',','.'))*((m[2]==='k')?1e3:(m[2]?1e6:1e6)),label:m[0]};
  m=t.match(/tan\s*(\d+[.,]?\d*)\s*(tr|k|trieu)/); if(m)return {type:'max',v:parseFloat(m[1].replace(',','.'))*(m[2]==='k'?1e3:1e6),label:m[0]};
  m=t.match(/khoang\s*(\d+[.,]?\d*)\s*(tr|k|trieu)/); if(m){var v=parseFloat(m[1].replace(',','.'))*(m[2]==='k'?1e3:1e6); return {type:'range',min:v*0.6,max:v*1.4,label:m[0]};}
  m=t.match(/tu\s*(\d+[.,]?\d*)\s*(tr|k|trieu)?\s*den\s*(\d+[.,]?\d*)\s*(tr|k|trieu)/); if(m){var f=(m[2]==='k'?1e3:1e6),f2=(m[4]==='k'?1e3:1e6);return{type:'range',min:parseFloat(m[1].replace(',','.'))*f,max:parseFloat(m[3].replace(',','.'))*f2,label:m[0]};}
  return null;
}
function priceOf(p){return p.GiaKhuyenMai||p.GiaGoc;}
function topBy(list,fn,n){return list.slice().sort(fn).slice(0,n||4);}
function personalizedProducts(n){
  var prods=S().getProducts();
  if(global.HZReco){
    var ins=global.HZReco.insights(prods);
    if(ins.events>=2){
      var rec=global.HZReco.recommend(prods,{limit:n||4});
      return {products:rec.map(function(r){return r.product;}),reasons:rec.map(function(r){return r.reasons[0];}),ins:ins};
    }
    if(ins.events===1){ /* fallthrough to popular */ }
  }
  return {products:topBy(prods.filter(function(p){return p.TrangThai==='Hoạt động';}),function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);},n||4),reasons:[],ins:null};
}
function bestProducts(n){var p=S().getProducts().filter(function(x){return x.TrangThai==='Hoạt động';}); return topBy(p,function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);},n||4);}

var lastProduct=null;
// --- Semantic furniture type classifier -----------------------------------
// "sofa" (bare / ghế sofa / sofa băng / sofa góc) = chỗ ngồi.
// "bàn sofa" / "bàn trà" = BÀN, không phải sofa. Phân loại theo HEAD NOUN.
var QUERY_TYPE_RULES=[
  {re:/\bban sofa\b|\bban tra\b|\bban ghe\b/, type:'ban-sofa'},
  {re:/\bsofa goc\b|\bsofa bo goc\b|\bghe sofa goc\b|\bsofa góc\b/, type:'sofa'},
  {re:/\bsofa\b|\bghe sofa\b|\bsofa băng\b|\bsofa bang\b|\bsofa don\b|\bsofa đơn\b|\bghe thu gian\b/, type:'sofa'},
  {re:/\bban an\b|\bban ghe an\b|\bban ăn\b/, type:'ban-an'},
  {re:/\bban lam viec\b|\bban học\b|\bvăn phòng\b/, type:'ban'},
  {re:/\bban\b/, type:'ban'},
  {re:/\bghe an\b|\bghe ăn\b/, type:'ghe-an'},
  {re:/\bghe\b|\bdao\b/, type:'ghe'},
  {re:/\bgiuong\b|\bgiường\b/, type:'giuong'},
  {re:/\btu\b|\btủ\b/, type:'tu'},
  {re:/\bke\b|\bkệ\b/, type:'ke'},
  {re:/\bden\b|\bđèn\b/, type:'den'},
  {re:/\btham\b|\bthảm\b|\brem\b|\brèm\b|\btranh\b|\bguong\b|\bgương\b|\bchau\b|\bchậu\b/, type:'decor'},
  {re:/\bnem\b|\bnệm\b|\bgối\b|\bgoi\b/, type:'nem'}
];
function detectType(n){
  // Bỏ các vế phủ định: "sofa không phải bàn sofa" → chỉ còn "sofa".
  var clean=String(n||'').replace(/khong\s*(phai|muon|lay|can|ung y)[^,.!?]*/g,' ')
                         .replace(/loai\s*(bo|trung)[^,.!?]*/g,' ')
                         .replace(/chi\s*(lay|can|muon)\s*(ban|ghe|sofa|giuong|tu|ke|den)[^,.!?]*/g,' ');
  for(var i=0;i<QUERY_TYPE_RULES.length;i++){if(QUERY_TYPE_RULES[i].re.test(clean))return QUERY_TYPE_RULES[i].type;}
  return null;
}
// Backward-compatible wrapper (used by older call sites).
function detectTypeTokens(n){var t=detectType(n); if(!t)return null; return t==='ban-sofa'?['ban']:t.split('-');}
// Classify a product by its NAME (title), not by keywords — keywords of a
// "Bàn sofa Chandler" contain "sofa" but it is still a table.
function productType(p){
  var t=norm(p.TenSP||'');
  if(/^ban sofa\b|^ban tra\b/.test(t))return 'ban-sofa';
  if(/^sofa\b|^ghe sofa\b|^ghế sofa\b/.test(t))return 'sofa';
  if(/^ban an\b|^ban ghe an\b/.test(t))return 'ban-an';
  if(/^ghe an\b/.test(t))return 'ghe-an';
  if(/^ban\b/.test(t))return 'ban';
  if(/^ghe\b|^dao\b/.test(t))return 'ghe';
  if(/^giuong\b|^combo giuong\b/.test(t))return 'giuong';
  if(/^tu\b|^tủ\b/.test(t))return 'tu';
  if(/^ke\b|^kệ\b/.test(t))return 'ke';
  if(/^den\b|^đèn\b/.test(t))return 'den';
  if(/^nem\b|^gối\b|^goi\b/.test(t))return 'nem';
  if(/^tham\b|^rem\b|^tranh\b|^guong\b|^gương\b|^chau\b/.test(t))return 'decor';
  return 'other';
}
function typeMatches(qt,pt){
  if(!qt||!pt)return true;
  if(qt==='sofa')return pt==='sofa';                      // TUYỆT ĐỐI không lấy bàn sofa
  if(qt==='ban-sofa')return pt==='ban-sofa'||pt==='ban';
  if(qt==='ban')return pt==='ban'||pt==='ban-sofa'||pt==='ban-an';
  if(qt==='ban-an')return pt==='ban-an';
  if(qt==='ghe-an')return pt==='ghe-an';
  if(qt==='ghe')return pt==='ghe'||pt==='ghe-an';
  return qt===pt;
}
function structuredSearch(msg,limit){
  var n=norm(msg); var qt=detectType(n); var roomDM=detectRoomDM(n);
  if(!qt&&!roomDM)return null;
  global.HZVector.ensureIndex(S().getProducts());
  var cands=global.HZSearchPool||S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});
  var pool=cands.slice();
  if(qt){
    var byType=pool.filter(function(p){return typeMatches(qt,productType(p));});
    if(byType.length)pool=byType;
    else { // fallback only via precise title tokens, never via generic keyword blob
      var words=qt==='ban-sofa'?['ban','sofa']:qt.split('-');
      var byTitle=pool.filter(function(p){var nt=nameTokensOf(p);return words.every(function(w){return nt.indexOf(w)>=0;});});
      if(byTitle.length)pool=byTitle;
    }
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
  try{var m=String(global.location&&global.location.search||'').match(/[?&]id=(SP\d+)/i); if(m&&S().getProduct){var p2=S().getProduct(m[1].toUpperCase()); if(p2)return p2;}}catch(e){}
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
  var head='Về "'+p.TenSP+'" ('+p.MaSP+', '+p.TenDM+' • '+p.TenTH+'):\n';
  if(/tuong tu|lien quan|cung loai/.test(n)){
    var sim=global.HZVector?global.HZVector.similar(p.MaSP,S().getProducts(),4):[];
    return {text:head+'Đây là các mẫu tương tự về kiểu dáng/chất liệu:',products:sim.map(function(r){return r.product;}),chips:currentChips()};
  }
  if(/danh gia|review|co tot khong|tot khong|chat luong|co ben/.test(n)){
    var pts=['Đã bán '+(p.LuotBan||0)+' lượt'+(p.LaBanChay?' (đang nằm trong nhóm bán chạy)':'')+(p.LaNoiBat?', được HZ xếp nổi bật':'')+'.','Tồn kho hiện '+stockTxt+'.','Khung bảo hành 5 năm, lỗi nhà sản xuất đổi trả trong 7 ngày đầu.'];
    return {text:head+'Website mô phỏng chưa có đánh giá dạng văn bản của khách cho mẫu này, nhưng tín hiệu tin cậy hiện có:\n• '+pts.join('\n• ')+'\nBạn xem thêm phần mô tả chi tiết bên dưới hoặc hỏi mình về chất liệu/kích thước cụ thể nhé.',products:[p],chips:currentChips()};
  }
  if(/mo ta chi tiet|mo ta san pham|^mo ta/.test(n)||n.indexOf('mo ta')>=0){
    return {text:head+(p.MoTaChiTiet||p.MoTaNgan||p.CongDung||'Chưa có mô tả chi tiết.'),products:[p],chips:currentChips()};
  }
  if(/chat lieu|thanh phan|lam bang|go gi|vai gi|da gi/.test(n)){
    return {text:head+'Thành phần/chất liệu: '+(p.ThanhPhan||'Chưa ghi rõ.')+'\nCông dụng: '+(p.CongDung||''),products:[p],chips:currentChips()};
  }
  if(/kich thuoc|so do|dai rong|rong bao nhieu|cao bao nhieu/.test(n)){
    var dm=String(p.MoTaChiTiet||'').match(/\d+[.,]?\d*\s*(?:×|x)\s*\d+[.,]?\d*\s*(?:×|x)\s*\d+[.,]?\d*\s*(cm|mm|m)?/i);
    return {text:head+(dm?('Kích thước tham khảo trong mô tả: '+dm[0]+'.'):'Dòng kích thước hiển thị trên trang chi tiết sản phẩm này là: 220 × 95 × 85 cm (tùy mẫu, vui lòng liên hệ để xác nhận số đo chính xác trước khi đặt) — dữ liệu mô tả gốc không ghi số đo riêng theo từng mẫu nên mình không khẳng định đây là số đo chính xác của "'+p.TenSP+'" '+p.MaSP+'. Bạn cho mình số đo phòng/cửa, mình đối chiếu giúp.')+'\nCông dụng: '+(p.CongDung||''),products:[p],chips:currentChips()};
  }
  if(/mau sac|mau gi|nhieu mau|co mau/.test(n)){
    return {text:head+'Màu sắc/hoàn thiện có sẵn: '+(((p.MauSac||[]).join(', '))||'chưa ghi màu cụ thể — xem ảnh sản phẩm để chọn tông màu.')+'.',products:[p],chips:currentChips()};
  }
  if(/bao hanh/.test(n)){
    return {text:head+'Khung sản phẩm bảo hành 5 năm, phụ kiện 12 tháng. Lỗi nhà sản xuất trong 7 ngày đầu được đổi trả — giữ mã đơn HZ-… để tra cứu.',products:[p],chips:currentChips()};
  }
  if(/cong dung|dung de lam gi|de lam gi/.test(n)){
    return {text:head+'Công dụng: '+(p.CongDung||'')+'\nMô tả ngắn: '+(p.MoTaNgan||''),products:[p],chips:currentChips()};
  }
  if(/con hang|het hang|ton kho|con may/.test(n)){
    return {text:head+'Hiện '+stockTxt+', giá '+priceTxt+'.',products:[p],chips:currentChips()};
  }
  if(/gia|bao nhieu tien|bn tien|tien/.test(n)){
    return {text:head+'Giá hiện tại: '+priceTxt+'. '+stockTxt+'.',products:[p],chips:currentChips()};
  }
  return {text:head+'Giá '+priceTxt+' • '+stockTxt+' • Đã bán '+(p.LuotBan||0)+' lượt.\n'+(p.MoTaNgan||p.CongDung||'')+'\nChất liệu: '+(p.ThanhPhan||'')+'\nBạn hỏi tiếp: "mô tả sản phẩm này", "chất liệu thế nào?", "còn hàng không?" hay "sản phẩm tương tự" nhé.',products:[p],chips:currentChips()};
}

function activeProds(){return S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});}
function stockAnswer(msg){
  var m=String(msg).match(/SP\d{3,4}/i); var p=null;
  if(m)p=S().getProduct(m[0].toUpperCase());
  if(!p){var sr=searchProducts(msg,1); if(sr.results.length)p=sr.results[0].product;}
  if(!p){var cp0=getCurrentProduct(null); if(cp0&&/cai nay|san pham nay|nay/.test(norm(msg))){p=cp0;} else return {text:'Bạn cho mình tên hoặc mã sản phẩm (ví dụ SP001) để mình kiểm tra tồn kho chính xác nhé.',products:[]};}
  lastProduct=p;
  var st=p.TonKho<=0?'đã hết hàng':(p.TonKho<=5?'sắp hết, chỉ còn '+p.TonKho:'còn '+p.TonKho);
  return {text:'Sản phẩm "'+p.TenSP+'" ('+p.MaSP+') hiện '+st+', giá '+U().money(priceOf(p))+(p.GiaKhuyenMai?' (giảm từ '+U().money(p.GiaGoc)+')':'')+'.',products:[p]};
}
function roomProducts(msg){
  var n=norm(msg); var map=[[/phong khach|khach/,'DM01'],[/phong ngu|ngu/,'DM02'],[/phong an|an uong/,'DM03'],[/lam viec|van phong|work/,'DM04'],[/trang tri|decor/,'DM05']];
  var dm=null; for(var i=0;i<map.length;i++){if(map[i][0].test(n)){dm=map[i][1];break;}}
  if(!dm)return null;
  // Khi khách nêu rõ loại sản phẩm ('sofa', 'bàn ăn'...), phải lọc theo type
  // trước rồi mới theo phòng — nếu không 'sofa' sẽ trả bàn sofa cho phòng khách.
  var qt=detectType(n);
  if(qt){
    var sr=structuredSearch(msg,4);
    if(sr&&sr.length)return {dm:dm,products:sr.map(function(r){return r.product;})};
    return {dm:dm,products:[]};
  }
  var list=activeProds().filter(function(p){return p.MaDM===dm;}).sort(function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);});
  return {dm:dm,products:list.slice(0,4)};
}
function compareAnswer(msg){
  var codes=String(msg).toUpperCase().match(/SP\d{3,4}/g)||[];
  var list=[]; codes.forEach(function(c){var p=S().getProduct(c); if(p&&list.indexOf(p)<0)list.push(p);});
  if(list.length<2)return {text:'Bạn gửi mình mã 2 sản phẩm muốn so (ví dụ "so sánh SP001 và SP009"), mình đối chiếu giá, chất liệu, tồn kho và lượt bán ngay.',products:list};
  var lines=list.map(function(p){return '• '+p.TenSP+' ('+p.MaSP+'): '+U().money(priceOf(p))+' • '+p.TenDM+' • '+(p.ThanhPhan||'').slice(0,60)+' • còn '+p.TonKho+' • đã bán '+(p.LuotBan||0);});
  return {text:'Mình so sánh giúp bạn:\n'+lines.join('\n')+'\nNhắn "chọn '+list[0].MaSP+' cho tôi" nếu bạn muốn mình ưu tiên mẫu này nhé.',products:list};
}
function answerCustomer(rawMsg,ctx){
  // HZ Brain (v6) — hybrid reasoning layer: context, constraints, hybrid rank.
  if(global.HZBrain&&global.HZBrain.answer){
    try{var brainAns=global.HZBrain.answer(rawMsg,ctx); if(brainAns)return brainAns;}catch(e){}
  }
  var currentP=getCurrentProduct(ctx);
  var msg=String(rawMsg||'').trim(); var n=norm(msg);
  if(!msg)return {text:'Bạn cứ nhắn nhu cầu nhé — ví dụ: "sofa dưới 20 triệu", "ghế ăn gỗ cho phòng nhỏ", "sản phẩm tốt nhất cho tôi".',products:[],chips:suggestChips()};
  var scores=intentScores(msg);
  var top=scores.length?scores[0]:null;
  // --- Multi-intent FAQ: "phí ship và bảo hành thế nào?" must answer BOTH ---
  var FAQ_TOPICS=[
    {key:'ship',re:/ship|phi giao|giao hang|van chuyen|freeship|bao lau\b|nhan hang/},
    {key:'bao_hanh',re:/bao hanh|bảo hành|han bao|su chua|lỗi|loi nha san xuat/},
    {key:'thanh_toan',re:/thanh toan|tra gop|cod|chuyen khoan|vietqr|the|vi dien tu/},
    {key:'doi_tra',re:/doi tra|tra hang|hoan tien|hoan hang|khong ung y/},
    {key:'don_hang',re:/don hang|tra cuu don|ma don|HZ-\d|tinh trang don/},
    {key:'voucher',re:/voucher|ma giam|ma khuyen|coupon|uu dai/},
    {key:'lap_dat',re:/lap dat|lap ráp|cong nhan/},
    {key:'tu_van',re:/tu van|hotline|lien he|nhan vien/},
    {key:'gio_mo_cua',re:/gio mo|mo cua|may gi|lam viec\s*luc/},
    {key:'dia_chi',re:/dia chi|o dau|showroom|cuahang/},
    {key:'kich_thuoc',re:/kich thuoc|so do|dai rong|do kich/}
  ];
  var faqHits=[];
  FAQ_TOPICS.forEach(function(t){if(t.re.test(n)){var a=faqAnswer(t.key);if(a&&faqHits.indexOf(a)<0)faqHits.push(a);}});
  // Only when the message is clearly a policy/FAQ question (no product-shopping intent).
  var shoppingIntent=/sofa|ban |ghe |giuong|tu |mua|dat hang|tim|can\s+|gia\s*/i.test(n)&&extractBudget(msg);
  if(faqHits.length>=2&&!shoppingIntent){
    return {text:faqHits.join('\n\n'),products:[],chips:suggestChips()};
  }
  // Explicit high-confidence rules first. KEY DISTINCTION:
  // "tot nhat cho toi / phu hop voi toi" -> personalized. Bare "tot nhat / ban chay" -> best-seller.
  var hasForMe=/cho toi|voi toi|cho minh|voi minh/.test(n);
  var isBestForMe=hasForMe&&/phu hop|tot nhat|goi y|hop|san pham tot/.test(n);
  var isBest=!hasForMe&&/tot nhat|ban chay|duoc mua nhieu|top ban|hot nhat|san pham tot/.test(n);
  var budgetEarly=extractBudget(msg);
  // Budget + a product-ish noun => vector retrieval filtered by budget (beats generic 'cheap')
  var hasProductNoun=/sofa|ban|ghe|giuong|tu |den |ke |tham|nem|rem|bang|can|chau|tranh|guong|thao|noi|chai|bo /.test(' '+n+' ');
  if(budgetEarly&&hasProductNoun&&!isBestForMe&&!isBest&&!wantsCurrentProduct(n)){
    var srB=searchProducts(msg,4);
    if(srB.results.length){var anyOver=srB.results.some(function(r){var v=priceOf(r.product); return budgetEarly.type==='max'?v>budgetEarly.v:(v<budgetEarly.min||v>budgetEarly.max);}); return {text:'Mình lọc đúng loại'+(detectRoomDM(n)?' + không gian bạn nhắc':'')+' trong tầm '+budgetEarly.label+' cho bạn'+(anyOver?' (chưa có mẫu đúng tầm giá này, đây là mẫu gần nhất với nhu cầu):':':'),products:srB.results.map(function(r){return r.product;}),chips:suggestChips()};}
  }
  // --- Early explicit routing (final training): unambiguous customer phrasings first ---
  var spCodes=(String(msg).toUpperCase().match(/SP\d{3,4}/g)||[]);
  if(spCodes.length>=2||/so sanh|compare/.test(n)){
    var ca0=compareAnswer(msg); return {text:ca0.text,products:ca0.products,chips:suggestChips()};
  }
  if(spCodes.length===1){
    var one=S().getProduct(spCodes[0]);
    if(one){
      var detail=currentAnswer(one,msg,n);
      return {text:detail.text,products:[one],chips:detail.chips||suggestChips()};
    }
  }
  if(!currentP&&/con hang|het hang|con bao nhieu|ton kho|cai nay con may|sp\d+.*(con|khong)|con.*sp\d+/.test(n)){
    var sa0=stockAnswer(msg); return {text:sa0.text,products:sa0.products,chips:['Tìm những sản phẩm tốt','Sản phẩm đang giảm giá']};
  }
  if(/ma (giam|khuyen|uu dai)|voucher|coupon|hzma\d+/.test(n)){
    return {text:faqAnswer('voucher'),products:[],chips:suggestChips()};
  }
  if(currentP&&(wantsCurrentProduct(n)||(top&&top.id==='current_product'))){
    var curA=currentAnswer(currentP,msg,n); return {text:curA.text,products:curA.products,chips:curA.chips};
  }
  if(top&&top.answer==='__STRUCTURED_SEARCH__'){
    var ss0=searchProducts(msg,4);
    if(ss0.results.length)return {text:'Mình lọc đúng loại'+(detectRoomDM(n)?' + không gian':'')+(budgetEarly?' trong tầm '+budgetEarly.label:'')+' bạn nhắc:',products:ss0.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  var isRoom=/phong khach|phong ngu|phong an|phong lam viec|lam viec|trang tri/.test(n);
  var isSmall=/\bnho\b|hep|mini|gon|chung cu|dien tich/.test(n);
  if(isRoom&&!isSmall&&/nen mua|mua gi|goi y|chon gi|tim|mua/.test(n)){
    var rp0=roomProducts(msg);
    if(rp0)return {text:'Mình lọc các mẫu '+catName(rp0.dm)+' bán tốt cho bạn:',products:rp0.products,chips:suggestChips()};
  }
  if(/ban la ai|la may tinh|chatbot|co phai nguoi|ai ho tro vay/.test(n)){
    return {text:'Mình là trợ lý AI siêu nhẹ của Nội thất HZ, chạy ngay trên trình duyệt của bạn — phân tích nhu cầu và dữ liệu '+S().getProducts().length+' sản phẩm để gợi ý đúng, không cần chờ tư vấn viên.',products:[],chips:suggestChips()};
  }
  if(/hang loi|san pham hong|loi roi|giao sai|giao nham|doi hang bi loi|nhan hang bi tre|giao hang cham/.test(n)){
    return {text:'Mình rất tiếc về trải nghiệm này. Bạn cho HZ mã đơn HZ-… và mô tả lỗi, HZ xử lý đổi trả theo chính sách 7 ngày lỗi nhà sản xuất. Hotline 1900 1234 hỗ trợ trực tiếp nhanh nhất.',products:[],chips:suggestChips()};
  }
  if(/mau moi|hang moi|moi ra|vua them|san pham moi/.test(n)){
    var fresh0=activeProds().slice().sort(function(a,b){return String(b.NgayThem||'').localeCompare(String(a.NgayThem||''))||String(b.MaSP).localeCompare(String(a.MaSP));});
    return {text:'Đây là các mẫu mới hơn trong danh mục hiện tại:',products:fresh0.slice(0,4),chips:suggestChips()};
  }
  if(/mau sac|co mau|nhieu mau|mau nau|mau trang|mau kem|mau ghi|mau den|mau be|mau xam|tong mau/.test(n)){
    var cs0=searchProducts(msg,4);
    if(cs0.results.length)return {text:'Mình lọc theo màu/chất liệu bạn nhắc:',products:cs0.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  if(/qua tan gia|qua cuoi|tang qua|mua qua|qua sinh nhat/.test(n)){
    var gs0=searchProducts(msg+' qua tang decor trang tri',4);
    var gp=gs0.results.map(function(r){return r.product;});
    if(budgetEarly)gp=gp.filter(function(pr){var v=priceOf(pr);return budgetEarly.type==='max'?v<=budgetEarly.v:(v>=budgetEarly.min&&v<=budgetEarly.max);});
    return {text:'Mua làm quà thì các mẫu này rất hợp'+(budgetEarly?' (trong tầm '+budgetEarly.label+')':'')+':',products:(gp.length?gp:gs0.results.map(function(r){return r.product;})),chips:suggestChips()};
  }
  if(/bao nhieu|bn\b/.test(n)&&/(tien|gia)/.test(n)&&!hasProductNoun&&!budgetEarly){
    return {text:'Giá từng sản phẩm nằm ngay trên thẻ (giá khuyến mãi là giá cuối, giá gốc gạch ngang là trước giảm). Bạn cho mình ngân sách cụ thể — ví dụ "sofa dưới 20 triệu" — mình lọc đúng tầm tiền giúp bạn.',products:[],chips:suggestChips()};
  }
  if(isBestForMe){
    var pp=personalizedProducts(4);
    var intro=pp.ins&&pp.ins.events>=2?('Mình học từ '+pp.ins.events+' lượt bạn đã xem/tìm/thêm giỏ trên thiết bị này'+(pp.ins.topCategoryId?', bạn hay quan tâm '+catName(pp.ins.topCategoryId):'')+'. Đây là gợi ý phù hợp nhất với bạn:')
      :'Bạn chưa xem nhiều trên thiết bị này nên mình gợi ý theo các mẫu bán chạy & nổi bật nhất — bạn xem thêm vài sản phẩm, mình sẽ cá nhân hoá dần:';
    return {text:intro,products:pp.products,chips:['Tìm sản phẩm bán chạy','Sản phẩm đang giảm giá','Tìm theo ngân sách dưới 10 triệu']};
  }
  if(isBest||(!hasForMe&&top&&top.id==='best_seller'&&top.score>0.45)){
    return {text:'Đây là các sản phẩm tốt và bán chạy nhất hiện tại (xếp theo lượt bán + nổi bật):',products:bestProducts(4),chips:['Tìm sản phẩm phù hợp với tôi','Sản phẩm đang giảm giá']};
  }
  if(top&&top.id==='cheap'&&top.score>0.4&&!budgetEarly&&!hasProductNoun){
    var cheap=topBy(S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';}),function(a,b){return priceOf(a)-priceOf(b);},4);
    return {text:'Mình chọn 4 sản phẩm giá tốt nhất đang bán:',products:cheap,chips:['Tìm dưới 5 triệu','Sản phẩm đang giảm giá']};
  }
  if(top&&top.id==='sale'&&top.score>0.4){
    var sale=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&p.GiaKhuyenMai&&p.GiaKhuyenMai<p.GiaGoc;});
    sale.sort(function(a,b){return (1-priceOf(b)/b.GiaGoc)-(1-priceOf(a)/a.GiaGoc);});
    return {text:'Các sản phẩm đang giảm giá mạnh nhất:',products:sale.slice(0,4),chips:['Tìm sản phẩm tốt nhất','Tìm sản phẩm phù hợp với tôi']};
  }
  if(top&&top.answer&&top.answer.indexOf('__FAQ_')===0&&top.score>0.55){
    var key=top.answer.replace('__FAQ_','').replace('__','');
    return {text:faqAnswer(key)||top.answer,products:[],chips:suggestChips()};
  }
  if(top&&top.id==='greeting'&&top.score>0.4&&tokens(msg).length<=3)return {text:top.answer,products:[],chips:suggestChips()};
  if(top&&top.id==='thanks'&&top.score>0.4&&tokens(msg).length<=4)return {text:top.answer,products:[],chips:suggestChips()};
  if(top&&top.id==='small_room'&&top.score>0.35&&/\bnho\b|hep|mini|gon|chung cu|dien tich/.test(n)){
    var sp=searchProducts(msg,4);
    return {text:top.answer,products:sp.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  if(top&&top.id==='material'&&top.score>0.3&&/chat lieu|go tu nhien|go cong nghiep|da that|da pu|vai/.test(n)){
    var mp2=searchProducts(msg,4);
    return {text:'Về chất liệu, mình lọc đúng loại bạn nhắc:',products:mp2.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  if(top&&top.id==='stock'&&top.score>0.3){var sa=stockAnswer(msg); return {text:sa.text,products:sa.products,chips:['Tìm những sản phẩm tốt','Sản phẩm đang giảm giá']};}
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
  // Generic retrieval over the full product corpus
  var sr=searchProducts(msg,4);
  if(sr.results.length){
    var budTxt=sr.budget?(' trong tầm '+sr.budget.label):'';
    return {text:'Mình phân tích nhu cầu "'+msg+'" và tìm thấy các sản phẩm khớp nhất'+budTxt+':',products:sr.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  if(top&&top.answer&&top.answer.indexOf('__')!==0&&top.score>0.3)return {text:top.answer,products:[],chips:suggestChips()};
  return {text:'Mình chưa chắc ý bạn, thử nói rõ không gian + loại sản phẩm + ngân sách nhé. Ví dụ: "bàn ăn gỗ dưới 15 triệu cho 4 người". Hoặc bấm gợi ý bên dưới:',products:bestProducts(3),chips:suggestChips()};
}
function catName(id){var cats=S().getCategories();for(var i=0;i<cats.length;i++)if(cats[i].MaDM===id)return cats[i].TenDM;return id;}
function suggestChips(){return ['Tìm sản phẩm phù hợp với tôi','Tìm những sản phẩm tốt','Sản phẩm đang giảm giá','Tôi cần sofa cho phòng khách dưới 20 triệu','Phí ship và bảo hành thế nào?'];}

function adminMetricBlocks(k,st,money){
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
    out.push({kind:'chart',title:'Doanh thu 7 ngày gần nhất',unit:'₫',series:st.revenueByDay.map(function(d){return {label:String(d.day).slice(5),value:d.value,display:money(d.value)};})});
  }
  if(st.revenueByCategory&&st.revenueByCategory.length){
    out.push({kind:'chart',title:'Doanh thu theo danh mục',unit:'₫',series:st.revenueByCategory.slice().sort(function(a,b){return b.value-a.value;}).map(function(c){return {label:c.label,value:c.value};})});
  }
  return out;
}

function answerAdmin(rawMsg){
  var msg=String(rawMsg||'').trim(); var n=norm(msg);
  if(!msg)return {text:'Chào quản trị viên! Hỏi mình: doanh thu, đơn chờ xử lý, sắp hết hàng, top bán chạy, danh mục tốt nhất, xu hướng tìm kiếm, hay "nên nhập hàng gì?".',products:[],chips:adminChips()};
  if(!global.HZStats)return {text:'Chưa tải được module thống kê (HZStats). Hãy kiểm tra js/admin-stats-core.js.',products:[],chips:adminChips()};
  var st=global.HZStats.compute(); var k=st.kpis;
  var money=function(v){var ui=U();return ui&&ui.money?ui.money(v):Number(v||0).toLocaleString('vi-VN')+'₫';};
  if(/hom nay|today|ngay nay/.test(n)&&/doanh thu|tien|ban duoc/.test(n)){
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
  if(/doanh thu|bao nhieu tien|tien ban|revenue/.test(n)){
    var byCat=st.revenueByCategory.slice().sort(function(a,b){return b.value-a.value;});
    return {text:'Doanh thu (đơn chưa huỷ): '+money(k.revenue)+' từ '+k.orders+' đơn'+(k.pending?', trong đó '+k.pending+' đơn đang chờ xác nhận':'')+'. AOV: '+money(k.aov)+'. Theo danh mục dẫn đầu: '+byCat.filter(function(c){return c.value>0;}).slice(0,3).map(function(c){return c.label+' '+money(c.value);}).join(' · ')+'.',products:[],chips:adminChips(),blocks:adminMetricBlocks(k,st,money)};
  }
  if(/cho xu ly|cho xac nhan|don cho|pending/.test(n))return {text:'Hiện có '+k.pending+' đơn "Chờ xác nhận" cần duyệt. Tổng đơn: '+k.orders+'. Trạng thái: '+st.ordersByStatus.map(function(d){return d.label+' '+d.value;}).join(' · ')+'.',products:[],chips:adminChips(),blocks:[{kind:'metrics',title:'Trạng thái đơn',items:st.ordersByStatus.map(function(d){return {label:d.label,value:String(d.value)};})}]};
  if(/nen nhap|nhap gi|goi y nhap|ke hoach|tiep theo|loi nhuan|tang truong|nhap hang gi/.test(n)){
    var bc2=st.revenueByCategory.slice().sort(function(a,b){return b.value-a.value;});
    var lowTxt=st.lowStock.length?('Ưu tiên nhập gấp: '+st.lowStock.slice(0,3).map(function(p){return p.TenSP+' (còn '+p.TonKho+')';}).join(', ')+'. '):'Không có mặt hàng sắp hết. ';
    return {text:'Đề xuất quản trị: '+lowTxt+'Danh mục dẫn doanh thu là '+(bc2[0]?bc2[0].label+' ('+money(bc2[0].value)+')':'—')+' — giữ đủ tồn các mẫu bán chạy nhóm này. Có '+k.pending+' đơn chờ xác nhận cần xử lý hôm nay. Xem biểu đồ 7 ngày ở pane Thống kê.',products:[],chips:adminChips()};
  }
  if(/het hang|sap het|ton kho|nhap hang|con lai|low stock/.test(n)){
    if(!st.lowStock.length)return {text:'Không có sản phẩm sắp hết (tồn ≤5). Tổng tồn kho toàn hệ thống: '+k.stockUnits+' đơn vị.',products:[],chips:adminChips()};
    return {text:'Cần nhập gấp các sản phẩm sắp hết hàng (tồn ≤5):\n'+st.lowStock.map(function(p){return '• '+p.TenSP+' ('+p.MaSP+') — còn '+p.TonKho+' • '+p.TenDM;}).join('\n'),products:[],chips:adminChips()};
  }
  if(/ban chay|top|nhieu nhat|hot/.test(n))return {text:'Top bán chạy hiện tại:\n'+st.topProducts.map(function(p,i){return (i+1)+'. '+p.TenSP+' — '+p.LuotBan+' lượt bán ('+(p.TenDM||'')+')';}).join('\n'),products:[],chips:adminChips()};
  if(/danh muc|category|phong nao|loai nao tot/.test(n)){
    var bc=st.revenueByCategory.slice().sort(function(a,b){return b.value-a.value;});
    var bs=st.stockByCategory.slice().sort(function(a,b){return b.value-a.value;});
    return {text:'Doanh thu theo danh mục: '+bc.map(function(c){return c.label+' '+money(c.value);}).join(' · ')+'. Tồn kho nhiều nhất: '+bs[0].label+' ('+bs[0].value+').',products:[],chips:adminChips()};
  }
  if(/tim kiem|search|xu huong|khach tim|trending|tu khoa/.test(n)){
    var ins=global.HZReco?global.HZReco.insights(S().getProducts()):null;
    var tr=ins&&ins.trending&&ins.trending.length?ins.trending.map(function(t){return '"'+t.q+'" ×'+t.count;}).join(', '):'chưa có lượt tìm kiếm nào trên thiết bị này';
    var idx=global.HZVector?global.HZVector.getIndex():null;
    return {text:'Xu hướng tìm kiếm trên thiết bị này: '+tr+'. Sự kiện hành vi đã học: '+(ins?ins.events:0)+'. Index vector: '+(idx&&idx.hash?(idx.count+' sản phẩm, '+idx.vocab+' từ vựng, tự nạp khi danh mục đổi'):'chưa dựng')+'.',products:[],chips:adminChips()};
  }
  if(/tong quan|bao cao|hien trang|thong ke|kpi/.test(n))return {text:'Tổng quan: Doanh thu '+money(k.revenue)+' · '+k.orders+' đơn ('+k.pending+' chờ) · '+k.products+' SP đang bán · tồn kho '+k.stockUnits+' · AOV '+money(k.aov)+'.',products:[],chips:adminChips(),blocks:adminMetricBlocks(k,st,money)};
  if(/^(hi|hello|chao.*|xin chao.*)$/.test(n.trim()))return {text:'Chào quản trị viên! Mình phân tích trực tiếp từ dữ liệu cửa hàng (sản phẩm, đơn hàng, hành vi tìm kiếm trên thiết bị này). Hỏi: "doanh thu thế nào?", "sắp hết hàng gì?", "nên nhập hàng gì?"',products:[],chips:adminChips()};
  // fallback: product search in admin context
  var sr=searchProducts(msg,3);
  if(sr.results.length)return {text:'Về "'+msg+'", hệ thống tìm thấy '+sr.results.length+' sản phẩm liên quan:',products:sr.results.map(function(r){return r.product;}),chips:adminChips()};
  return {text:'Mình chưa rõ yêu cầu. Thử: "doanh thu thế nào?", "có đơn chờ xử lý không?", "sắp hết hàng gì?", "top bán chạy", "nên nhập hàng gì?"',products:[],chips:adminChips()};
}
function adminChips(){return ['Doanh thu thế nào?','Có đơn chờ xử lý không?','Sắp hết hàng gì?','Top bán chạy','Nên nhập hàng gì?','Xu hướng tìm kiếm'];}

function proactive(){
  var prods=[]; try{prods=S().getProducts();}catch(e){return null;}
  var ins=null; try{ins=global.HZReco?global.HZReco.insights(prods):null;}catch(e){}
  var ev=ins?ins.events:0;
  if(ev>10){
    return {text:'Xin chào! Bạn đã xem/tìm kiếm hơn 10 sản phẩm — mình có thể gợi ý chuẩn hơn theo sở thích của bạn. Muốn mình phân tích ngay không?',chips:['Tìm những sản phẩm phù hợp với tôi','Tìm những sản phẩm tốt nhất']};
  }
  if(ev>=3){
    return {text:'Bạn đang quan tâm '+(ins.topCategoryId?catName(ins.topCategoryId):'mấy món')+' đấy — để mình gợi ý thêm các mẫu tương tự nhé?',chips:['Tìm những sản phẩm phù hợp với tôi','Tìm những sản phẩm tốt nhất']};
  }
  return null;
}
global.HZAI={answerCustomer:answerCustomer,answerAdmin:answerAdmin,proactive:proactive,suggestChips:suggestChips,adminChips:adminChips,intentScores:intentScores,extractBudget:extractBudget,getCurrentProduct:getCurrentProduct,currentChips:currentChips,wantsCurrentProduct:wantsCurrentProduct,detectType:detectType,productType:productType,version:'hzai-v6-smart-148sp'};
})(window);
