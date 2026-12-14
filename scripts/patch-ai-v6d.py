from pathlib import Path
p = Path(r'C:\code\hz\js\hz-ai.js')
s = p.read_text(encoding='utf-8')

old = """function detectType(n){
  for(var i=0;i<QUERY_TYPE_RULES.length;i++){if(QUERY_TYPE_RULES[i].re.test(n))return QUERY_TYPE_RULES[i].type;}
  return null;
}"""
new = """function detectType(n){
  // Bỏ các vế phủ định: "sofa không phải bàn sofa" → chỉ còn "sofa".
  var clean=String(n||'').replace(/khong\\s*(phai|muon|lay|can|ung y)[^,.!?]*/g,' ')
                         .replace(/loai\\s*(bo|trung)[^,.!?]*/g,' ')
                         .replace(/chi\\s*(lay|can|muon)\\s*(ban|ghe|sofa|giuong|tu|ke|den)[^,.!?]*/g,' ');
  for(var i=0;i<QUERY_TYPE_RULES.length;i++){if(QUERY_TYPE_RULES[i].re.test(clean))return QUERY_TYPE_RULES[i].type;}
  return null;
}"""
assert old in s
s = s.replace(old, new, 1)

s = s.replace("if(qt==='ban-an')return pt==='ban-an'||pt==='ban';", "if(qt==='ban-an')return pt==='ban-an';", 1)
s = s.replace("if(qt==='ghe-an')return pt==='ghe-an'||pt==='ghe';", "if(qt==='ghe-an')return pt==='ghe-an';", 1)
p.write_text(s, encoding='utf-8')
print('patched negatives + strict table/chair types')
