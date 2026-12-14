(function(global){
'use strict';
/* Content-based recommender learning from on-device behaviour.
   Events (weighted): view=1, search_click=2, cart_add=3, buy=5, quick_view=1.5
   Profile = weighted token vector + category/brand affinity + price band.
   Scores candidates by cosine(profile, product) blended with popularity & flags & recency decay. */
var KEY='hz_behavior_v1', W={view:1,search_click:2,quick_add:3,cart_add:3,buy:5,detail_dwell:1.5};
function load(){try{return JSON.parse(global.localStorage.getItem(KEY)||'{"events":[],"queries":[]}');}catch(e){return {events:[],queries:[]};}}
function save(b){try{global.localStorage.setItem(KEY,JSON.stringify(b));}catch(e){}}
function productById(products,id){for(var i=0;i<products.length;i++)if(products[i].MaSP===id)return products[i];return null;}
function record(type,productId,meta){
  var b=load(); b.events.push({type:type,productId:productId,at:Date.now(),meta:meta||{}});
  if(b.events.length>400)b.events=b.events.slice(-400);
  if(type==='search'&&meta&&meta.query){b.queries.unshift({q:String(meta.query),at:Date.now()}); b.queries=b.queries.slice(0,50);}
  save(b);
}
function recordSearch(q){var b=load(); if(String(q||'').trim()){b.queries.unshift({q:String(q).trim(),at:Date.now()}); b.queries=b.queries.slice(0,50); save(b);}}
function trendingQueries(limit){
  var b=load(),c={};
  b.queries.forEach(function(x){var k=String(x.q||'').toLowerCase(); if(k)c[k]=(c[k]||0)+1;});
  return Object.keys(c).sort(function(a,b2){return c[b2]-c[a];}).slice(0,limit||5).map(function(q){return {q:q,count:c[q]};});
}
function buildProfile(products){
  if(!global.HZVector)return null;
  global.HZVector.ensureIndex(products);
  var b=load(); if(!b.events.length)return null;
  var profile={},cat={},brand={},eventsUsed=0;
  var now=Date.now();
  b.events.forEach(function(ev){
    var p=productById(products,ev.productId); if(!p)return;
    var ageDays=(now-ev.at)/864e5; var decay=1/(1+ageDays*0.08); // recency decay
    var w=(W[ev.type]||1)*decay;
    var vec=global.HZVector.getIndex().vectors[p.MaSP]||{};
    Object.keys(vec).forEach(function(t){profile[t]=(profile[t]||0)+w*vec[t];});
    cat[p.MaDM]=(cat[p.MaDM]||0)+w; brand[p.MaTH]=(brand[p.MaTH]||0)+w;
    eventsUsed++;
  });
  var norm=0; Object.keys(profile).forEach(function(t){norm+=profile[t]*profile[t];}); norm=Math.sqrt(norm)||1;
  Object.keys(profile).forEach(function(t){profile[t]/=norm;});
  return {profile:profile,cat:cat,brand:brand,events:eventsUsed};
}
function recommend(products,opts){
  opts=opts||{}; var limit=opts.limit||8;
  var prof=buildProfile(products);
  var scored=products.filter(function(p){return p.TrangThai==='Hoạt động'&&(!opts.exclude||opts.exclude.indexOf(p.MaSP)<0);}).map(function(p){
    var score=0,reasons=[];
    if(prof){
      var vec=global.HZVector.getIndex().vectors[p.MaSP]||{}; var cos=0;
      Object.keys(prof.profile).forEach(function(t){if(vec[t])cos+=prof.profile[t]*vec[t];});
      score+=cos*2.2;
      if(prof.cat[p.MaDM]){score+=0.25; reasons.push('Bạn hay xem '+p.TenDM);}
      if(prof.brand[p.MaTH]){score+=0.12; reasons.push('Thương hiệu '+p.TenTH);}
    }
    score+=Math.min(0.5,(p.LuotBan||0)/800)+ (p.LaNoiBat?0.18:0)+(p.LaBanChay?0.18:0);
    if(p.GiaKhuyenMai&&p.GiaKhuyenMai<p.GiaGoc)score+=0.15;
    if(p.TonKho<=0)score-=1;
    if(!reasons.length)reasons.push(p.LaBanChay?'Bán chạy':(p.LaNoiBat?'Nổi bật':'Đáng chú ý'));
    return {product:p,score:score,reasons:reasons.slice(0,2)};
  }).sort(function(a,b){return b.score-a.score;});
  return scored.slice(0,limit);
}
function insights(products){
  var b=load(); var prof=buildProfile(products);
  var topCat=null,topBrand=null;
  if(prof&&prof.events){
    Object.keys(prof.cat).forEach(function(k){if(!topCat||prof.cat[k]>prof.cat[topCat])topCat=k;});
    Object.keys(prof.brand).forEach(function(k){if(!topBrand||prof.brand[k]>prof.brand[topBrand])topBrand=k;});
  }
  return {events:b.events.length,queries:b.queries.length,topCategoryId:topCat,topBrandId:topBrand,profileSize:prof?Object.keys(prof.profile).length:0,trending:trendingQueries(8)};
}
global.HZReco={record:record,recordSearch:recordSearch,recommend:recommend,insights:insights,trendingQueries:trendingQueries,W:W};
})(window);
