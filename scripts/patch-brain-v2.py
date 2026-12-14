from pathlib import Path
p = Path(r'C:\code\hz\js\hz-brain.js')
s = p.read_text(encoding='utf-8')

helpers = r'''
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
  var lines=list.map(function(p){
    return '• '+p.TenSP+' ('+p.MaSP+')\n   Giá: '+money(price(p))+(p.GiaGoc>price(p)?' (giảm từ '+money(p.GiaGoc)+')':'')+
      '\n   Chất liệu: '+String(p.ThanhPhan||'chưa ghi rõ').slice(0,90)+
      '\n   Công dụng: '+String(p.CongDung||'').slice(0,90)+
      '\n   Tồn kho: '+p.TonKho+' • Đã bán: '+(p.LuotBan||0)+' • '+p.TenDM+' • '+p.TenTH;
  });
  var cheaper=price(list[0])<=price(list[1])?list[0]:list[1];
  var hotter=(list[0].LuotBan||0)>=(list[1].LuotBan||0)?list[0]:list[1];
  var txt='Mình đối chiếu 2 mẫu bạn hỏi:\n'+lines.join('\n')+
    '\n\nKết luận nhanh: "'+cheaper.TenSP+'" rẻ hơn; "'+hotter.TenSP+'" được mua nhiều hơn. '+
    (cheaper.MaSP===hotter.MaSP?'Mẫu này vừa rẻ vừa bán chạy hơn — đáng ưu tiên.':'Bạn ưu tiên ngân sách hay độ phổ biến? Mình chốt giúp.');
  return {text:txt,products:list,chips:['Tìm mẫu tương tự '+list[0].MaSP,'Tìm mẫu tương tự '+list[1].MaSP,'Sản phẩm đang giảm giá'],intent:'compare'};
}
function money(v){try{var u=U(); return u&&u.money?u.money(v):String(v)+'₫';}catch(e){return String(v)+'₫';}}
function rankBest(raw,c,personalize){
  var ps=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&typeFit(c.type,productType(p))>0&&(!c.room||p.MaDM===c.room);});
  if(personalize&&global.HZReco){
    try{var rec=global.HZReco.recommend(ps,{limit:4}); var list=rec.map(function(r){return r.product;});
      if(list.length)return list;}catch(e){}
  }
  return ps.slice().sort(function(a,b){return ((b.LuotBan||0)+(b.LaBanChay?500:0)+(b.LaNoiBat?200:0))-((a.LuotBan||0)+(a.LaBanChay?500:0)+(a.LaNoiBat?200:0));}).slice(0,4);
}
'''
anchor = 'function answer(raw,ctx){'
assert anchor in s
s = s.replace(anchor, helpers + '\n' + anchor, 1)

old = """  if(!shopping(msg,c))return null; // để HZAI xử lý chào/cảm ơn/so sánh/detail...
  var results=rank(msg,c,4);"""
new = """  // So sánh theo TÊN sản phẩm (kể cả lỗi chính tả nhẹ) — không nhầm thành gợi ý.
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
        ? 'Mình học từ '+insight().events+' lượt bạn xem/tìm/thêm giỏ trên thiết bị này — đây là mẫu '+c.type+' phù hợp nhất với bạn:'
        : 'Đây là các mẫu '+c.type+' bán chạy/nổi bật nhất hiện tại:';
      var br={text:head,products:picked,chips:['So sánh '+picked[0].MaSP+' và '+picked[1].MaSP,'Tìm according ngân sách','Sản phẩm đang giảm giá'],intent:'best',constraints:c};
      remember(msg,br); return br;
    }
  }
  if(!shopping(msg,c))return null; // để HZAI xử lý chào/cảm ơn/detail...
  var results=rank(msg,c,4);"""
assert old in s
s = s.replace(old, new, 1)
s = s.replace("global.HZBrain={answer:answer,parse:parse,rank:rank,productType:productType,typeFit:typeFit,memory:memory,version:'hzbrain-v1'};",
              "global.HZBrain={answer:answer,parse:parse,rank:rank,productType:productType,typeFit:typeFit,resolveProducts:resolveProducts,compareAnswer:compareAnswer,memory:memory,version:'hzbrain-v2'};")
p.write_text(s, encoding='utf-8')
print('brain v2 patched')
