from pathlib import Path
p = Path(r'C:\code\hz\js\hz-brain.js')
s = p.read_text(encoding='utf-8')

# 1) productSubtype helper after productType
anchor = "function typeFit(want,got){"
helper = r'''function productSubtype(p){
  var t=norm(p.TenSP||'');
  if(/ban sofa|ban tra/.test(t))return 'sofa';
  if(/ban an|ban ghe an/.test(t))return 'an';
  if(/ban lam viec|ban hoc|ban van phong/.test(t))return 'lam-viec';
  if(/ban trang diem|ban妆|ban trang/.test(t))return 'trang-diem';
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
'''
assert anchor in s
s = s.replace(anchor, helper + anchor, 1)

# 2) rank: subtype fit whenever explicitly requested
old = """    var fit=typeFit(c.type,productType(p));
    if(c.subtype==='goc'&&!/goc|góc/.test(norm(p.TenSP)))fit*=0.5;"""
new = """    var fit=typeFit(c.type,productType(p));
    if(c.subtype&&productSubtype(p)!==c.subtype)fit*=0.25;
    if(c.subtype==='goc'&&!/goc|góc/.test(norm(p.TenSP)))fit*=0.5;"""
assert old in s
s = s.replace(old, new, 1)

# 3) rankBest: subtype/room filter
old2 = """  var ps=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&typeFit(c.type,productType(p))>0&&(!c.room||p.MaDM===c.room);});"""
new2 = """  var ps=S().getProducts().filter(function(p){return p.TrangThai==='Hoạt động'&&typeFit(c.type,productType(p))>0&&(!c.room||p.MaDM===c.room)&&(!c.subtype||productSubtype(p)===c.subtype);});"""
assert old2 in s
s = s.replace(old2, new2, 1)

# 4) answer(): inherit subtype/room/implicit budget from current product
old3 = """  var c=parse(msg), n=norm(msg);
  // FAQ đa chủ đề trước tiên"""
new3 = """  var c=parse(msg), n=norm(msg);
  // Ngữ cảnh trang chi tiết: "tìm các bàn trong tầm giá" khi đang xem Bàn làm việc
  // → hỏi bàn làm việc, cùng phòng, tầm giá quanh SP đang xem.
  var cur=currentFromCtx(ctx);
  if(cur){
    if(!c.subtype)c.subtype=productSubtype(cur);
    if(!c.room)c.room=cur.MaDM;
    if(!c.budget&&/trong tam|trong tầm|tam gia|tầm giá|cung tam|cùng tầm|khoang do|khoảng đó/.test(n)){
      var base=price(cur);
      c.budget={type:'range',min:Math.round(base*0.6),max:Math.round(base*1.4),label:'khoảng '+String(base/1e6).replace(/(\\.\\d)\\d+/,'$1')+' triệu'};
    }
  }
  // FAQ đa chủ đề trước tiên"""
assert old3 in s
s = s.replace(old3, new3, 1)

# 5) show subtype in lead text
old4 = """  if(c.type)bits.push(typeLabel(c.type));"""
new4 = """  if(c.type)bits.push(c.subtype==='lam-viec'?'bàn làm việc':c.subtype==='trang-diem'?'bàn trang điểm':c.subtype==='an'?'bàn ăn':c.subtype==='goc'?'sofa góc':c.subtype==='bang'?'sofa băng':typeLabel(c.type));"""
assert old4 in s
s = s.replace(old4, new4, 1)

p.write_text(s, encoding='utf-8')
print('context inheritance patched')
