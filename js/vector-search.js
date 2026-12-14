(function(global){
'use strict';
/* TF-IDF + cosine client-side. Auto-index: rebuild whenever product set hash changes (new product from Admin -> auto). */
var STOP={}; ('va o cua la co cho trong voi cac nhung mot nhieu duoc theo tren duoi nay do tu'.split(/\s+/)).forEach(function(w){STOP[w]=1;});
function stripAccents(s){return String(s||'').replace(/đ/g,'d').replace(/Đ/g,'D').normalize('NFD').replace(/[\u0300-\u036f]/g,'').toLowerCase();}
function tokens(text){return (stripAccents(text).match(/[a-z0-9]+/g)||[]).filter(function(t){return t.length>1&&!STOP[t];});}
var cache={hash:null,idf:null,vectors:{},norms:{}};
function hashProducts(products){return products.map(function(p){return p.MaSP+':'+p.TenSP+':'+(p.GiaKhuyenMai||p.GiaGoc)+':'+(p.TrangThai||'');}).join('|');}
function productText(p){return [p.MaSP,p.TenSP,p.TenDM,p.TenTH,p.ThanhPhan,p.CongDung,p.TuKhoa,p.MoTaChiTiet,p.MoTaNgan,(p.MauSac||[]).join(' ')].join(' ');}
function buildIndex(products){
  var docs=products.map(function(p){return tokens(productText(p));});
  var df={}; docs.forEach(function(d){var seen={}; d.forEach(function(t){if(!seen[t]){seen[t]=1;df[t]=(df[t]||0)+1;}});});
  var N=docs.length, idf={};
  Object.keys(df).forEach(function(t){idf[t]=Math.log((N+1)/(df[t]+1))+1;});
  var vectors={},norms={};
  docs.forEach(function(d,i){
    var tf={}; d.forEach(function(t){tf[t]=(tf[t]||0)+1;});
    var vec={}; var norm=0;
    Object.keys(tf).forEach(function(t){var w=(1+Math.log(tf[t]))*idf[t]; vec[t]=w; norm+=w*w;});
    norm=Math.sqrt(norm)||1; Object.keys(vec).forEach(function(t){vec[t]/=norm;});
    vectors[products[i].MaSP]=vec; norms[products[i].MaSP]=norm;
  });
  cache={hash:hashProducts(products),idf:idf,vectors:vectors,norms:norms,builtAt:Date.now(),count:products.length,vocab:Object.keys(idf).length};
  return cache;
}
function ensureIndex(products){
  var h=hashProducts(products);
  if(cache.hash!==h) buildIndex(products);
  return cache;
}
function queryVector(query){
  var toks=tokens(query); var tf={}; toks.forEach(function(t){tf[t]=(tf[t]||0)+1;});
  var vec={},norm=0;
  Object.keys(tf).forEach(function(t){var idf=cache.idf[t]||Math.log((cache.count+1)/1)+1; var w=(1+Math.log(tf[t]))*idf; vec[t]=w; norm+=w*w;});
  norm=Math.sqrt(norm)||1; Object.keys(vec).forEach(function(t){vec[t]/=norm;});
  return {vec:vec,tokens:toks};
}
function scoreProduct(qv,p){
  var vec=cache.vectors[p.MaSP]; if(!vec)return {score:0,matched:[]};
  var s=0,matched=[];
  Object.keys(qv.vec).forEach(function(t){ if(vec[t]){s+=qv.vec[t]*vec[t]; matched.push(t);} });
  // boosts: exact name hit, featured/best flags, sales signal, in-stock
  var nameHit=0; if(stripAccents(p.TenSP).indexOf(stripAccents(arguments[2]||''))>=0&&arguments[2]) nameHit=0.15;
  var boost=nameHit+(p.LaNoiBat?0.03:0)+(p.LaBanChay?0.03:0)+Math.min(0.05,(p.LuotBan||0)/10000);
  if(p.TonKho<=0)boost-=0.1;
  return {score:s+boost,cosine:s,matched:matched};
}
function search(query,products,opts){
  opts=opts||{}; ensureIndex(products);
  if(!String(query||'').trim()) return products.map(function(p){return {product:p,score:0,cosine:0,matched:[]};});
  var qv=queryVector(query);
  var out=products.map(function(p){var r=scoreProduct(qv,p,query); return {product:p,score:r.score,cosine:r.cosine,matched:r.matched};});
  out=out.filter(function(r){return opts.includeZero?true:(r.cosine>0.01||r.matched.length>0);});
  out.sort(function(a,b){return b.score-a.score||((b.product.LuotBan||0)-(a.product.LuotBan||0));});
  return out.slice(0,opts.limit||24);
}
function similar(productId,products,limit){
  ensureIndex(products);
  var mine=cache.vectors[productId]; var self=null;
  products.forEach(function(p){if(p.MaSP===productId)self=p;});
  if(!mine||!self)return [];
  var out=products.filter(function(p){return p.MaSP!==productId&&p.TrangThai==='Hoạt động';}).map(function(p){
    var vec=cache.vectors[p.MaSP]||{}; var s=0; Object.keys(mine).forEach(function(t){if(vec[t])s+=mine[t]*vec[t];});
    if(p.MaDM===self.MaDM)s+=0.08; if(p.MaTH===self.MaTH)s+=0.03;
    return {product:p,score:s};
  }).sort(function(a,b){return b.score-a.score;});
  return out.slice(0,limit||4);
}
function suggest(query,products,limit){
  var res=search(query,products,{limit:(limit||6)*2});
  // diversify by category a little
  return res.filter(function(r){return r.product.TrangThai==='Hoạt động';}).slice(0,limit||6);
}
global.HZVector={tokens:tokens,stripAccents:stripAccents,buildIndex:buildIndex,ensureIndex:ensureIndex,search:search,similar:similar,suggest:suggest,getIndex:function(){return cache;},productText:productText};
})(window);
