from pathlib import Path
p = Path(r'C:\code\hz\js\hz-ai.js')
s = p.read_text(encoding='utf-8')
old = """function roomProducts(msg){
  var n=norm(msg); var map=[[/phong khach|khach/,'DM01'],[/phong ngu|ngu/,'DM02'],[/phong an|an uong/,'DM03'],[/lam viec|van phong|work/,'DM04'],[/trang tri|decor/,'DM05']];
  var dm=null; for(var i=0;i<map.length;i++){if(map[i][0].test(n)){dm=map[i][1];break;}}
  if(!dm)return null;
  var list=activeProds().filter(function(p){return p.MaDM===dm;}).sort(function(a,b){return (b.LuotBan||0)-(a.LuotBan||0);});
  return {dm:dm,products:list.slice(0,4)};
}"""
new = """function roomProducts(msg){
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
}"""
assert old in s
p.write_text(s.replace(old, new), encoding='utf-8')
print('patched roomProducts')
