from pathlib import Path
p = Path(r'C:\code\hz\js\hz-brain.js')
s = p.read_text(encoding='utf-8')
old = """  for(var i=0;i<TYPE_PATTERNS.length;i++){if(TYPE_PATTERNS[i].re.test(c.core)){c.type=TYPE_PATTERNS[i].type;c.subtype=TYPE_PATTERNS[i].subtype||null;break;}}"""
new = """  for(var i=0;i<TYPE_PATTERNS.length;i++){if(TYPE_PATTERNS[i].re.test(c.core)){c.type=TYPE_PATTERNS[i].type;c.subtype=TYPE_PATTERNS[i].subtype||null;break;}}
  // Sub-type rõ ràng do người dùng nêu → không kế thừa từ sản phẩm đang xem.
  var SUB_PATTERNS=[
    {re:/ban lam viec|ban hoc|ban van phong|ban làm việc/,sub:'lam-viec'},
    {re:/ban trang diem|bàn trang điểm/,sub:'trang-diem'},
    {re:/ban an|ban ghe an|bàn ăn/,sub:'an'},
    {re:/ban bar|bàn bar/,sub:'bar'},
    {re:/sofa goc|sofa góc/,sub:'goc'},
    {re:/sofa bang|sofa băng|sofa don|sofa đơn/,sub:'bang'}
  ];
  for(var sidx=0;sidx<SUB_PATTERNS.length;sidx++){if(SUB_PATTERNS[sidx].re.test(c.core)){c.subtype=SUB_PATTERNS[sidx].sub;break;}}"""
assert old in s
s = s.replace(old, new, 1)

old2 = """  var cur=currentFromCtx(ctx);
  if(cur){
    if(!c.subtype)c.subtype=productSubtype(cur);
    if(!c.room)c.room=cur.MaDM;"""
new2 = """  var cur=currentFromCtx(ctx);
  if(cur){
    var explicitSub=/ban lam viec|ban trang diem|bàn trang điểm|bàn làm việc|ban an|bàn ăn|sofa goc|sofa góc|sofa bang|sofa băng/.test(n);
    if(!c.subtype&&!explicitSub)c.subtype=productSubtype(cur);
    if(!c.room&&!explicitSub)c.room=cur.MaDM;"""
assert old2 in s
s = s.replace(old2, new2, 1)
p.write_text(s, encoding='utf-8')
print('explicit subtype respected')
