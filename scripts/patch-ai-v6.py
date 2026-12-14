# -*- coding: utf-8 -*-
"""Thay thế block detectTypeTokens + structuredSearch trong js/hz-ai.js bằng
bộ phân loại type ngữ nghĩa: sofa đứng riêng KHÔNG bao giờ khớp "bàn sofa".
"""
from pathlib import Path

p = Path(r'C:\code\hz\js\hz-ai.js')
s = p.read_text(encoding='utf-8')
start = s.index("var TYPE_PHRASES=")
end = s.index("function detectRoomDM(")
new_block = '''// --- Semantic furniture type classifier -----------------------------------
// "sofa" (bare / ghế sofa / sofa băng / sofa góc) = chỗ ngồi.
// "bàn sofa" / "bàn trà" = BÀN, không phải sofa. Phân loại theo HEAD NOUN.
var QUERY_TYPE_RULES=[
  {re:/\\bban sofa\\b|\\bban tra\\b|\\bban ghe\\b/, type:'ban-sofa'},
  {re:/\\bsofa goc\\b|\\bsofa bo goc\\b|\\bghe sofa goc\\b|\\bsofa góc\\b/, type:'sofa'},
  {re:/\\bsofa\\b|\\bghe sofa\\b|\\bsofa băng\\b|\\bsofa bang\\b|\\bsofa don\\b|\\bsofa đơn\\b|\\bghe thu gian\\b/, type:'sofa'},
  {re:/\\bban an\\b|\\bban ghe an\\b|\\bban ăn\\b/, type:'ban-an'},
  {re:/\\bban lam viec\\b|\\bban học\\b|\\bvăn phòng\\b/, type:'ban'},
  {re:/\\bban\\b/, type:'ban'},
  {re:/\\bghe an\\b|\\bghe ăn\\b/, type:'ghe-an'},
  {re:/\\bghe\\b|\\bdao\\b/, type:'ghe'},
  {re:/\\bgiuong\\b|\\bgiường\\b/, type:'giuong'},
  {re:/\\btu\\b|\\btủ\\b/, type:'tu'},
  {re:/\\bke\\b|\\bkệ\\b/, type:'ke'},
  {re:/\\bden\\b|\\bđèn\\b/, type:'den'},
  {re:/\\btham\\b|\\bthảm\\b|\\brem\\b|\\brèm\\b|\\btranh\\b|\\bguong\\b|\\bgương\\b|\\bchau\\b|\\bchậu\\b/, type:'decor'},
  {re:/\\bnem\\b|\\bnệm\\b|\\bgối\\b|\\bgoi\\b/, type:'nem'}
];
function detectType(n){
  for(var i=0;i<QUERY_TYPE_RULES.length;i++){if(QUERY_TYPE_RULES[i].re.test(n))return QUERY_TYPE_RULES[i].type;}
  return null;
}
// Backward-compatible wrapper (used by older call sites).
function detectTypeTokens(n){var t=detectType(n); if(!t)return null; return t==='ban-sofa'?['ban']:t.split('-');}
// Classify a product by its NAME (title), not by keywords — keywords of a
// "Bàn sofa Chandler" contain "sofa" but it is still a table.
function productType(p){
  var t=norm(p.TenSP||'');
  if(/^ban sofa\\b|^ban tra\\b/.test(t))return 'ban-sofa';
  if(/^sofa\\b|^ghe sofa\\b|^ghế sofa\\b/.test(t))return 'sofa';
  if(/^ban an\\b|^ban ghe an\\b/.test(t))return 'ban-an';
  if(/^ghe an\\b/.test(t))return 'ghe-an';
  if(/^ban\\b/.test(t))return 'ban';
  if(/^ghe\\b|^dao\\b/.test(t))return 'ghe';
  if(/^giuong\\b|^combo giuong\\b/.test(t))return 'giuong';
  if(/^tu\\b|^tủ\\b/.test(t))return 'tu';
  if(/^ke\\b|^kệ\\b/.test(t))return 'ke';
  if(/^den\\b|^đèn\\b/.test(t))return 'den';
  if(/^nem\\b|^gối\\b|^goi\\b/.test(t))return 'nem';
  if(/^tham\\b|^rem\\b|^tranh\\b|^guong\\b|^gương\\b|^chau\\b/.test(t))return 'decor';
  return 'other';
}
function typeMatches(qt,pt){
  if(!qt||!pt)return true;
  if(qt==='sofa')return pt==='sofa';                      // TUYỆT ĐỐI không lấy bàn sofa
  if(qt==='ban-sofa')return pt==='ban-sofa'||pt==='ban';
  if(qt==='ban')return pt==='ban'||pt==='ban-sofa'||pt==='ban-an';
  if(qt==='ban-an')return pt==='ban-an'||pt==='ban';
  if(qt==='ghe-an')return pt==='ghe-an'||pt==='ghe';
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
'''
s = s[:start] + new_block + s[end:]
p.write_text(s, encoding='utf-8')
print('replaced', len(new_block), 'chars')
