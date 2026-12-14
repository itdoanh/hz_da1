(function(global){
'use strict';
/* HZ Brain v1 — on-device reasoning layer.
   Chạy TRƯỚC HZAI: hiểu ngôn ngữ tự nhiên, trích ràng buộc, nhớ ngữ cảnh,
   xếp hạng lai (TF-IDF + rule fit + tín hiệu thật + cá nhân hoá), giải thích.
   Không gọi API/framework — đúng khóa cứng HTML/CSS/JS thuần của dự án. */
function S(){return global.HZStore;}
function V(){return global.HZVector;}
function U(){return global.HZUI;}
function norm(s){return V()?V().stripAccents(s):String(s||'').toLowerCase();}
function tokens(s){return V()?V().tokens(s):norm(s).split(/\W+/).filter(Boolean);}

var SYN={
  sofa:'sofa', 'sofa bon': 'sofa', 'ghe sofa':'sofa', 'sofa banh':'sofa',
  'ban tra':'ban-sofa', 'ban sofa':'ban-sofa', 'banh sofa':'ban-sofa',
  'ban an':'ban-an', 'ban ghe':'ban-an', 'ghe an':'ghe-an',
  'giuong':'giuong', 'giuong ngu':'giuong', 'tu ao':'tu', 'tu quan ao':'tu',
  'ke tivi':'ke', 'den ban':'den', 'den tran':'den',
  'phong khach':'dm01', 'khach':'dm01', 'phong ngu':'dm02', 'ngu':'dm02',
  'phong an':'dm03', 'an uong':'dm03', 'lam viec':'dm04', 'van phong':'dm04',
  'trang tri':'dm05', 'decor':'dm05',
  're':'cheap', 'khoang':'mid', 'xinh':'dep', 'tot':'good', 'cao cap':'premium',
  'vua':'fit', 'vua tui':'fit', 'hop':'fit', 'phu hop':'fit',
  'dat':'mua', 'can':'mua', 'muon':'mua', 'tim':'mua', 'xem':'mua',
  'duoi':'max', 'tren':'min', 'nhieu hon':'min', 'it hon':'max'
};
var TYPE_PATTERNS=[
  {re:/\bban sofa\b|\bban tra\b|\bban che\b/, type:'ban-sofa'},
  {re:/\bsofa goc\b|\bsofa bo goc\b|\bghe sofa goc\b/, type:'sofa', subtype:'goc'},
  {re:/\bsofa (?:3|4|2|1) cho\b|\bsofa banh\b|\bsofa don\b/, type:'sofa', subtype:'bang'},
  {re:/\bsofa\b|\bghe sofa\b/, type:'sofa'},
  {re:/\bban an\b|\bban ghe an\b/, type:'ban-an'},
  {re:/\bghe an\b/, type:'ghe-an'},
  {re:/\bban lam viec\b|\bban hoc\b/, type:'ban'},
  {re:/\bban\b/, type:'ban'},
  {re:/\bghe thu gian\b|\bghe van phong\b|\bghe bar\b/, type:'ghe'},
  {re:/\bghe\b|\bdao\b/, type:'ghe'},
  {re:/\bgiuong\b/, type:'giuong'},
  {re:/\btu\b/, type:'tu'},
  {re:/\bke\b/, type:'ke'},
  {re:/\bden\b/, type:'den'},
  {re:/\btham\b|\brem\b|\btranh\b|\bguong\b|\bchau\b/, type:'decor'},
  {re:/\bnem\b|\bgoi\b/, type:'nem'}
];
var MATERIALS=['go oc cho','go soi','go tu nhien','da that','da pu','vai linen','boucle','vai nhung','nhung','linen','mat da'];
var COLORS=['nau','trang','kem','ghi','den','be','xam','vang','do','xanh','tu nhien'];
var FAQ_RULES=[
  {key:'ship',re:/ship|giao hang|van chuyen|phi giao|freeship|nhan hang|bao lau/},
  {key:'bao_hanh',re:/bao hanh|han bao|sua chua|loi nha san xuat/},
  {key:'thanh_toan',re:/thanh toan|cod|chuyen khoan|vietqr|the|vi dien tu|tra gop/},
  {key:'doi_tra',re:/doi tra|tra hang|hoan tien|hoan hang/},
  {key:'don_hang',re:/don hang|tra cuu|ma don|tinh trang don/},
  {key:'voucher',re:/voucher|ma giam|ma khuyen|coupon|uu dai/},
  {key:'lap_dat',re:/lap dat|lap rap|cong nhan/},
  {key:'tu_van',re:/tu van|hotline|lien he|nhan vien/},
  {key:'gio_mo_cua',re:/gio mo|mo cua|may gi/},
  {key:'dia_chi',re:/dia chi|o dau|showroom|cuahang/},
  {key:'kich_thuoc',re:/kich thuoc|so do|dai rong|do kich/}
];

// --- session memory: giữ ngữ cảnh nhiều lượt ---
var memory={lastIntent:null,lastType:null,lastRoom:null,lastBudget:null,lastProducts:[],lastMessage:'',turn:0};
function remember(q,r){memory.turn++; memory.lastIntent=r.intent||null;
  var cc=r.constraints||{}; memory.lastType=cc.type||null; memory.lastRoom=cc.room||null;
  if(cc.budget)memory.lastBudget=cc.budget; if(r.products&&r.products.length)memory.lastProducts=r.products.map(function(p){return p.MaSP;}); memory.lastMessage=q;}
function faq(key){try{var f=(global.HZ_AI_CORPUS||{}).faq||{};return f[key]||'';}catch(e){return '';}}

function budgetFrom(n){
  var m=n.match(/(\d+(?:[.,]\d+)?)\s*(trieu|tr|k)\b/);
  if(!m)return null;
  var v=parseFloat(m[1].replace(',','.')); var unit=m[2]==='k'?1e3:1e6; var vv=v*unit;
  var prefix=n.slice(Math.max(0,m.index-24),m.index);
  if(/duoi|it hon|nho hon|khong qua|trong tam|tầm|tan/.test(prefix))return {type:'max',value:vv,label:m[0]};
  if(/tren|nhieu hon|lon hon|it nhat/.test(prefix))return {type:'min',value:vv,label:m[0]};
  if(/tu.*den|khoang/.test(n)){var span=n.match(/(\d+(?:[.,]\d+)?)\s*(trieu|tr|k)\s*(?:den|->|-)\s*(\d+(?:[.,]\d+)?)\s*(trieu|tr|k)/);
    if(span){var f=span[2]==='k'?1e3:1e6,f2=span[4]==='k'?1e3:1e6;return {type:'range',min:parseFloat(span[1])*f,max:parseFloat(span[3])*f2,label:span[0]};}}
  return {type:'max',value:vv,label:m[0]};
}
function parse(raw){
  var n=norm(raw);
  var clean=n.replace(/khong\s*(phai|muon|lay|can|co)[^,.!?]*/g,' ').replace(/loai\s*(bo|trung)[^,.!?]*/g,' ');
  var c={type:null,subtype:null,room:null,budget:null,material:null,color:null,negativeType:null,core:clean};
  // loại bị phủ định: "không lấy bàn trà", "đừng lấy ghế"
  var neg=raw.match(/khong\s*(?:lay|muon|can)\s+([a-z ]+)/i);
  if(neg){var nt=TYPE_PATTERNS.filter(function(x){return x.re.test(norm(neg[1]));})[0]; if(nt){c.negativeType=nt.type; c.core=c.core.replace(neg[0],' ');}}
  for(var i=0;i<TYPE_PATTERNS.length;i++){if(TYPE_PATTERNS[i].re.test(c.core)){c.type=TYPE_PATTERNS[i].type;c.subtype=TYPE_PATTERNS[i].subtype||null;break;}}
  // Sub-type rõ ràng do người dùng nêu → không kế thừa từ sản phẩm đang xem.
  var SUB_PATTERNS=[
    {re:/ban lam viec|ban hoc|ban van phong|ban làm việc/,sub:'lam-viec'},
    {re:/ban trang diem|bàn trang điểm/,sub:'trang-diem'},
    {re:/ban an|ban ghe an|bàn ăn/,sub:'an'},
    {re:/ban bar|bàn bar/,sub:'bar'},
    {re:/sofa goc|sofa góc/,sub:'goc'},
    {re:/sofa bang|sofa băng|sofa don|sofa đơn/,sub:'bang'}
  ];
  for(var sidx=0;sidx<SUB_PATTERNS.length;sidx++){if(SUB_PATTERNS[sidx].re.test(c.core)){c.subtype=SUB_PATTERNS[sidx].sub;break;}}
  var rooms=[[/phong khach|khach/,'DM01'],[/phong ngu|ngu/,'DM02'],[/phong an|an uong/,'DM03'],[/lam viec|van phong/,'DM04'],[/trang tri|decor/,'DM05']];
  for(var r=0;r<rooms.length;r++){if(rooms[r][0].test(c.core)){c.room=rooms[r][1];break;}}
  if(/ban trang diem|bàn trang điểm|giuong|giường|tu quan ao/.test(c.core))c.room='DM02';
  else if(/ban an|bàn ăn|ghe an|ghế ăn/.test(c.core))c.room='DM03';
  c.budget=budgetFrom(n);
  if(/re hon|nho hon|thap hon|it tien hon/.test(c.core)&&memory.lastBudget){
    c.budget={type:'max',value:Math.round(memory.lastBudget.value*0.8),label:'dưới '+String(memory.lastBudget.value*0.8/1e6).replace(/(\.\d)\d+/,'$1')+' triệu'};
  }
  for(var m=0;m<MATERIALS.length;m++){if(c.core.indexOf(MATERIALS[m])>=0){c.material=MATERIALS[m];break;}}
  var colorHints=['mau','tone','sac','phoi mau','nhieu mau'];
  for(var k=0;k<COLORS.length;k++){
    if(colorHints.some(function(h){return c.core.indexOf(h)>=0;})&&new RegExp('\\b'+COLORS[k]+'\\b').test(c.core)){c.color=COLORS[k];break;}
  }
  // kế thừa ngữ cảnh cho câu ngắn: "cái đó/mẫu này/rẻ hơn"
  var followup=/cai do|cai nay|sp nay|san pham nay|no|nay|them|khac|re hon|nho hon|lon hon|van|con ma/.test(c.core);
  if(followup&&memory.turn>0){
    if(!c.type)c.type=memory.lastType; if(!c.room)c.room=memory.lastRoom;
    if(!c.budget&&/re hon|nho hon/.test(c.core)&&memory.lastBudget)c.budget={type:'max',value:memory.lastBudget.value*0.8,label:'thấp hơn '+memory.lastBudget.label};
  }
  return c;
}
function productType(p){
  var t=norm(p.TenSP||'');
  if(/^ban sofa\b|^ban tra\b/.test(t))return 'ban-sofa';
  if(/^sofa\b|^ghe sofa\b/.test(t))return 'sofa';
  if(/^ban an\b|^ban ghe an\b/.test(t))return 'ban-an';
  if(/^ghe an\b/.test(t))return 'ghe-an';
  if(/^ban\b/.test(t))return 'ban';
  if(/^ghe\b|^dao\b/.test(t))return 'ghe';
  if(/^giuong\b|^combo giuong\b/.test(t))return 'giuong';
  if(/^tu\b|^tủ\b/.test(t))return 'tu';
  if(/^ke\b/.test(t))return 'ke';
  if(/^den\b|^đèn\b/.test(t))return 'den';
  if(/^nem\b|^goi\b/.test(t))return 'nem';
  if(/^tham\b|^rem\b|^tranh\b|^guong\b|^chau\b/.test(t))return 'decor';
  return 'other';
}
function productSubtype(p){
  var t=norm(p.TenSP||'');
  if(/ban sofa|ban tra/.test(t))return 'sofa';
  if(/ban an|ban ghe an/.test(t))return 'an';
  if(/ban lam viec|ban hoc|ban van phong/.test(t))return 'lam-viec';
  if(/ban trang diem|ban trang/.test(t))return 'trang-diem';
  if(/ban bar|ban quay/.test(t))return 'bar';
  if(/ban console|ban goc|ban thu gian/.test(t))return 'decor';
  if(/ghe an/.test(t))return 'an';
  if(/ghe thu gian|ghe van phong|ghe bar/.test(t))return 'chuyen-dung';
  if(/sofa goc/.test(t))return 'goc';
  if(/sofa bang|sofa don/.test(t))return 'bang';
  return null;
}
function currentFromCtx(ctx){
  try{
    if(!ctx)return null;
    var id=ctx.currentId||ctx.currentProductId||(ctx.product&&ctx.product.MaSP);
    if(id&&S().getProduct)return S().getProduct(String(id).toUpperCase());
    if(ctx.product&&ctx.product.MaSP)return ctx.product;
  }catch(e){}
  return null;
}
function typeFit(want,got){
  if(!want)return 1;
  if(want==='sofa')return got==='sofa'?1:0;      // ranh giới cứng: sofa ≠ bàn sofa
  if(want==='ban-sofa')return got==='ban-sofa'?1:(got==='ban'?0.4:0);
  if(want==='ban')return got==='ban'?1:(got==='ban-an'||got==='ban-sofa'?0.45:0);
  if(want==='ban-an')return got==='ban-an'?1:(got==='ban'?0.3:0);
  if(want==='ghe-an')return got==='ghe-an'?1:(got==='ghe'?0.3:0);
  if(want==='ghe')return got==='ghe'?1:(got==='ghe-an'?0.5:0);
  return want===got?1:0;
}
function typeLabel(t){return ({sofa:'sofa ngồi','ban-sofa':'bàn sofa/bàn trà',ban:'bàn',
  'ban-an':'bàn ăn','ghe-an':'ghế ăn',ghe:'ghế',giuong:'giường',tu:'tủ',ke:'kệ',den:'đèn',decor:'đồ trang trí',nem:'nệm'})[t]||t||'sản phẩm';}
function price(p){return p.GiaKhuyenMai||p.GiaGoc||0;}
function insight(){try{return global.HZReco&&global.HZReco.insights(S().getProducts());}catch(e){return null;}}
function rank(raw,c,limit){
  var ps=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});
  V().ensureIndex(ps);
  var qv=V().search(raw,ps,{limit:ps.length,includeZero:true});
  var cos={}; qv.forEach(function(r){cos[r.product.MaSP]=r.cosine||0;});
  var ins=insight(); var fav=ins&&ins.topCategoryId;
  var scored=ps.map(function(p){
    var fit=typeFit(c.type,productType(p));
    if(c.subtype&&productSubtype(p)!==c.subtype)fit*=0.25;
    if(c.subtype==='goc'&&!/goc|góc/.test(norm(p.TenSP)))fit*=0.5;
    if(c.negativeType&&productType(p)===c.negativeType)fit=0;
    var room=!c.room||p.MaDM===c.room?1:0.12;
    var pr=price(p),budget=1;
    if(c.budget){if(c.budget.type==='max')budget=pr<=c.budget.value?1:Math.max(0.05,1-(pr-c.budget.value)/c.budget.value);
      else if(c.budget.type==='min')budget=pr>=c.budget.value?1:Math.max(0.05,pr/c.budget.value);
      else budget=(pr>=c.budget.min&&pr<=c.budget.max)?1:0.15;}
    var text=V().productText(p); var mat=c.material&&norm(text).indexOf(c.material)>=0?1:(c.material?0.2:1);
    var col=c.color&&norm(text).indexOf(c.color)>=0?1:(c.color?0.4:1);
    var pop=Math.min(0.12,(p.LuotBan||0)/1200)+(p.LaBanChay?0.06:0)+(p.LaNoiBat?0.04:0);
    var personal=fav&&p.MaDM===fav?0.06:0;
    var score=fit*2.4+room*0.9+budget*1.6+mat*0.5+col*0.3+(cos[p.MaSP]||0)*1.4+pop+personal;
    return {product:p,score:score,fit:fit,cos:cos[p.MaSP]||0};
  });
  scored.sort(function(a,b){return b.score-a.score||((b.product.LuotBan||0)-(a.product.LuotBan||0));});
  return scored.filter(function(r){return r.fit>0&&r.score>1.2;}).slice(0,limit||4);
}
function shopping(raw,c){return !!(c.type||c.room||c.budget||c.material||c.color||/mua|can|tim|dat|gioi y|goi y|cho toi|de/.test(norm(raw)));}


// --- Fuzzy resolution: "giường gỗ Qulnn" -> "Giường gỗ Quinn" ---
function editDistance(a,b){
  a=String(a||''); b=String(b||'');
  var prev=[],cur=[]; var i,j;
  for(j=0;j<=b.length;j++)prev[j]=j;
  for(i=1;i<=a.length;i++){cur[0]=i;
    for(j=1;j<=b.length;j++)cur[j]=Math.min(cur[j-1]+1,prev[j]+1,prev[j-1]+(a.charAt(i-1)===b.charAt(j-1)?0:1));
    for(j=0;j<=b.length;j++)prev[j]=cur[j];
  }
  return prev[b.length];
}
function fuzzyScore(query,name){
  var q=norm(query), t=norm(name);
  if(!q||!t)return 0;
  if(t.indexOf(q)>=0||q.indexOf(t)>=0)return 1;
  // so sánh theo từng từ: tha thứ 1-2 ký tự sai (Qulnn -> Quinn)
  var qt=V().tokens(q), tt=V().tokens(t); var hit=0;
  qt.forEach(function(w){var best=99;
    tt.forEach(function(x){var d=editDistance(w,x); if(d<best)best=d;});
    if(best<=Math.max(1,Math.floor(w.length/4)))hit++;
  });
  return qt.length?hit/qt.length:0;
}
function resolveProducts(text,max){
  var ps=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động';});
  var segs=String(text||'').split(/\s+(?:va|và|vs|versus|voi|với|,|;)\s+/i).filter(function(x){return x.trim().length>2;});
  var out=[];
  segs.forEach(function(seg){
    var scored=ps.map(function(p){return {p:p,s:fuzzyScore(seg,p.TenSP)+fuzzyScore(seg,p.MaSP)*0.5};})
                 .sort(function(a,b){return b.s-a.s;});
    if(scored[0]&&scored[0].s>=0.45&&out.indexOf(scored[0].p)<0)out.push(scored[0].p);
  });
  return out.slice(0,max||2);
}
function compareAnswer(raw){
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
function money(v){try{var u=U(); return u&&u.money?u.money(v):String(v)+'₫';}catch(e){return String(v)+'₫';}}
function rankBest(raw,c,personalize){
  var ps=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&typeFit(c.type,productType(p))>0&&(!c.room||p.MaDM===c.room)&&(!c.subtype||productSubtype(p)===c.subtype);});
  if(personalize&&global.HZReco){
    try{var rec=global.HZReco.recommend(ps,{limit:4}); var list=rec.map(function(r){return r.product;});
      if(list.length)return list;}catch(e){}
  }
  return ps.slice().sort(function(a,b){return ((b.LuotBan||0)+(b.LaBanChay?500:0)+(b.LaNoiBat?200:0))-((a.LuotBan||0)+(a.LaBanChay?500:0)+(a.LaNoiBat?200:0));}).slice(0,4);
}

function answer(raw,ctx){
  var msg=String(raw||'').trim(); if(!msg)return null;
  var n0=norm(msg);
  // Cổng chặn: chào/cảm ơn/định danh sản phẩm hiện tại → để HZAI trả lời đúng.
  if(/^(xin chao|chao ban|chao|hi|hello|cam on|danh on|thanks|what are you|ban la ai)/.test(n0.trim())&&n0.length<=45)return null;
  if(/san pham nay|cai nay|sp nay|mon nay|san pham do|tuong tu|cung loai/.test(n0))return null;
  var c=parse(msg), n=norm(msg);
  // Ngữ cảnh trang chi tiết: "tìm các bàn trong tầm giá" khi đang xem Bàn làm việc
  // → hỏi bàn làm việc, cùng phòng, tầm giá quanh SP đang xem.
  var cur=currentFromCtx(ctx);
  if(cur){
    var explicitSub=/ban lam viec|ban trang diem|bàn trang điểm|bàn làm việc|ban an|bàn ăn|sofa goc|sofa góc|sofa bang|sofa băng/.test(n);
    if(!c.subtype&&!explicitSub)c.subtype=productSubtype(cur);
    if(!c.room&&!explicitSub)c.room=cur.MaDM;
    if(!c.budget&&/trong tam|trong tầm|tam gia|tầm giá|cung tam|cùng tầm|khoang do|khoảng đó/.test(n)){
      var base=price(cur);
      c.budget={type:'range',min:Math.round(base*0.6),max:Math.round(base*1.4),label:'khoảng '+String(base/1e6).replace(/(\.\d)\d+/,'$1')+' triệu'};
    }
  }
  // FAQ đa chủ đề trước tiên: "ship và bảo hành?" phải trả cả hai
  var hits=FAQ_RULES.filter(function(f){return f.re.test(n);}).map(function(f){return faq(f.key);}).filter(Boolean);
  var uniq=hits.filter(function(x,i){return hits.indexOf(x)===i;});
  if(uniq.length>=2&&!shopping(msg,c)){
    var rr={text:uniq.join('\n\n'),products:[],chips:suggest(),intent:'faq',constraints:c};
    remember(msg,rr); return rr;
  }
  // So sánh theo TÊN sản phẩm (kể cả lỗi chính tả nhẹ) — không nhầm thành gợi ý.
  if(/so sanh|so sánh|compare|doi chieu|đối chiếu|khac nhau|khác nhau/.test(n)){
    var cmp=compareAnswer(msg); remember(msg,cmp); return cmp;
  }
  // "tốt nhất / tư vấn cho tôi" → best-seller hoặc cá nhân hoá (theo skill hz-light-ai).
  var bestIntent=/tot nhat|tốt nhất|ban chay|bán chạy|hot nhat|tot nhat cho|nen mua|nen chọn/.test(n);
  var forMe=/cho toi|cho tôi|voi toi|với tôi|tu van|tư vấn|goi y|gợi ý|phu hop|phù hợp/.test(n);
  if(bestIntent){
    var picked=rankBest(msg,c,forMe&&!!global.HZReco);
    if(picked.length){
      var head=forMe&&insight()&&insight().events>=2
        ? 'Mình học từ '+insight().events+' lượt bạn xem/tìm/thêm giỏ trên thiết bị này — đây là mẫu '+typeLabel(c.type)+' phù hợp nhất với bạn:'
        : 'Đây là các mẫu '+typeLabel(c.type)+' bán chạy/nổi bật nhất hiện tại:';
      var br={text:head,products:picked,chips:['So sánh '+picked[0].MaSP+' và '+picked[1].MaSP,'Tìm theo ngân sách','Sản phẩm đang giảm giá'],intent:'best',constraints:c,
        blocks:[
          {kind:'metrics',title:'Tín hiệu nổi bật',items:[
            {label:'Mẫu đề xuất',value:String(picked.length)},
            {label:'Bán chạy nhất',value:String((picked[0].LuotBan||0))+' lượt'},
            {label:'Tầm giá',value:money(Math.min.apply(null,picked.map(price)))+' – '+money(Math.max.apply(null,picked.map(price)))}
          ]},
          {kind:'chart',title:'Lượt bán các mẫu gợi ý',unit:'lượt',series:picked.map(function(p){return {label:p.TenSP.split(' ').slice(-2).join(' '),value:p.LuotBan||0};})}
        ]};
      remember(msg,br); return br;
    }
  }
  if(!shopping(msg,c))return null; // để HZAI xử lý chào/cảm ơn/detail...
  var results=rank(msg,c,4);
  if(!results.length)return null;
  // Giải thích ngắn: nói rõ các ràng buộc đã hiểu, tránh nói cứng khi không có.
  var bits=[];
  if(c.type)bits.push(c.subtype==='lam-viec'?'bàn làm việc':c.subtype==='trang-diem'?'bàn trang điểm':c.subtype==='an'?'bàn ăn':c.subtype==='goc'?'sofa góc':c.subtype==='bang'?'sofa băng':typeLabel(c.type));
  if(c.room)bits.push((S().getCategories().filter(function(x){return x.MaDM===c.room;})[0]||{}).TenDM||c.room);
  if(c.budget)bits.push('tầm '+c.budget.label);
  if(c.material)bits.push(c.material);
  if(c.color)bits.push('màu '+c.color);
  var exact=c.budget&&results.every(function(r){var p=price(r.product);return c.budget.type==='max'?p<=c.budget.value:(c.budget.type==='range'?(p>=c.budget.min&&p<=c.budget.max):p>=c.budget.value);});
  var lead=bits.length?('Mình hiểu bạn cần '+bits.join(' • ')+' — '+(exact?'dưới đây là các mẫu khớp toàn bộ điều kiện.':'đây là các mẫu gần nhất với yêu cầu của bạn.')):'Mình tìm được các mẫu phù hợp nhất với câu của bạn:';
  var r3={text:lead,products:results.map(function(x){return x.product;}),chips:nextChips(c,results),intent:'shop',constraints:c,reasons:results.map(function(x){return x.score;}),
    blocks:[{kind:'specs',title:'Điểm khớp yêu cầu',items:[
      {label:'Loại sản phẩm',value:c.type?typeLabel(c.type):'Mọi loại'},
      {label:'Không gian',value:c.room?((S().getCategories().filter(function(x){return x.MaDM===c.room;})[0]||{}).TenDM||c.room):'Mọi phòng'},
      {label:'Ngân sách',value:c.budget?c.budget.label:'Không giới hạn'},
      {label:'Mẫu phù hợp',value:String(results.length)+' / '+S().getProducts().length}
    ]}]};
  remember(msg,r3); return r3;
}
function nextChips(c,results){
  var out=[];
  if(c.type==='sofa')out.push('Chỉ sofa góc','Sofa dưới 10 triệu');
  if(c.budget)out.push('Mẫu đẹp hơn','Mẫu rẻ hơn');
  if(results.length)out.push('So sánh '+results[0].product.MaSP+' và '+results[1].product.MaSP);
  return out.slice(0,4);
}
function suggest(){return ['Tìm sản phẩm phù hợp với tôi','Tìm những sản phẩm tốt','Sản phẩm đang giảm giá','Tôi cần sofa cho phòng khách dưới 20 triệu','Phí ship và bảo hành thế nào?'];}
global.HZBrain={answer:answer,parse:parse,rank:rank,productType:productType,typeFit:typeFit,resolveProducts:resolveProducts,compareAnswer:compareAnswer,memory:memory,version:'hzbrain-v2'};
})(window);
