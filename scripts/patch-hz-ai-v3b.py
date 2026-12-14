import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
p=R/'js/hz-ai.js'; t=p.read_text(encoding='utf-8')

def rep(a,b,label):
    global_t = None
    if a not in t:
        print('MISS',label,a[:80]); return
    return t.replace(a,b,1)

# 1) Insert early explicit routing right before isBestForMe handling
anchor = """  if(isBestForMe){"""
early = """  // --- Early explicit routing (final training): unambiguous customer phrasings first ---
  var spCodes=(String(msg).toUpperCase().match(/SP\\d{3,4}/g)||[]);
  if(spCodes.length>=2||/so sanh|compare/.test(n)){
    var ca0=compareAnswer(msg); return {text:ca0.text,products:ca0.products,chips:suggestChips()};
  }
  if(/con hang|het hang|con bao nhieu|ton kho|cai nay con may|sp\\d+.*(con|khong)|con.*sp\\d+/.test(n)){
    var sa0=stockAnswer(msg); return {text:sa0.text,products:sa0.products,chips:['Tìm những sản phẩm tốt','Sản phẩm đang giảm giá']};
  }
  if(/ma (giam|khuyen|uu dai)|voucher|coupon|hzma\\d+/.test(n)){
    return {text:faqAnswer('voucher'),products:[],chips:suggestChips()};
  }
  var isRoom=/phong khach|phong ngu|phong an|phong lam viec|lam viec|trang tri/.test(n);
  var isSmall=/\\bnho\\b|hep|mini|gon|chung cu|dien tich/.test(n);
  if(isRoom&&!isSmall&&/nen mua|mua gi|goi y|chon gi|tim|mua/.test(n)){
    var rp0=roomProducts(msg);
    if(rp0)return {text:'Mình lọc các mẫu '+catName(rp0.dm)+' bán tốt cho bạn:',products:rp0.products,chips:suggestChips()};
  }
  if(/\\bmau\\b|mau sac|co mau/.test(n)&&/mau/.test(n)&&!/mau gi tot nhat$/.test(n)){
    var cs0=searchProducts(msg,4);
    if(cs0.results.length)return {text:'Mình lọc theo màu/chất liệu bạn nhắc:',products:cs0.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  if(/qua tan gia|qua cuoi|tang qua|mua qua|qua sinh nhat/.test(n)){
    var gs0=searchProducts(msg+' qua tang decor trang tri',4);
    var gp=gs0.results.map(function(r){return r.product;});
    if(budgetEarly)gp=gp.filter(function(pr){var v=priceOf(pr);return budgetEarly.type==='max'?v<=budgetEarly.v:(v>=budgetEarly.min&&v<=budgetEarly.max);});
    return {text:'Mua làm quà thì các mẫu này rất hợp'+(budgetEarly?' (trong tầm '+budgetEarly.label+')':'')+':',products:(gp.length?gp:gs0.results.map(function(r){return r.product;})),chips:suggestChips()};
  }
  if(/bao nhieu|bn\\b/.test(n)&&/(tien|gia)/.test(n)&&!hasProductNoun&&!budgetEarly){
    return {text:'Giá từng sản phẩm nằm ngay trên thẻ (giá khuyến mãi là giá cuối, giá gốc gạch ngang là trước giảm). Bạn cho mình ngân sách cụ thể — ví dụ "sofa dưới 20 triệu" — mình lọc đúng tầm tiền giúp bạn.',products:[],chips:suggestChips()};
  }
"""
if anchor in t and 'Early explicit routing' not in t:
    t=t.replace(anchor, early+anchor, 1); print('early routing inserted')
else:
    print('early anchor miss/already', 'Early explicit routing' in t)

# 2) Guard small_room branch: require small-room words
a2="""  if(top&&(top.id==='small_room'||top.id==='material')&&top.score>0.35&&top.answer.indexOf('__')!==0){"""
b2="""  if(top&&top.id==='small_room'&&top.score>0.35&&/\\bnho\\b|hep|mini|gon|chung cu|dien tich/.test(n)){"""
if a2 in t: t=t.replace(a2,b2,1); print('small_room guarded')
else: print('small_room MISS')

# material branch standalone (was combined) - insert before generic retrieval if not present
a3="""  if(top&&top.id==='stock'&&top.score>0.3)"""
b3="""  if(top&&top.id==='material'&&top.score>0.3&&/chat lieu|go tu nhien|go cong nghiep|da that|da pu|vai/.test(n)){
    var mp2=searchProducts(msg,4);
    return {text:'Về chất liệu, mình lọc đúng loại bạn nhắc:',products:mp2.results.map(function(r){return r.product;}),chips:suggestChips()};
  }
  if(top&&top.id==='stock'&&top.score>0.3)"""
if a3 in t and "top.id==='material'&&top.score>0.3" not in t:
    t=t.replace(a3,b3,1); print('material branch inserted')
else: print('material branch miss/already')

# 3) Raise FAQ threshold 0.45 -> 0.55 for FAQ branch only (first occurrence in that block)
a4="""  if(top&&top.answer&&top.answer.indexOf('__FAQ_')===0&&top.score>0.45){"""
b4="""  if(top&&top.answer&&top.answer.indexOf('__FAQ_')===0&&top.score>0.55){"""
if a4 in t: t=t.replace(a4,b4,1); print('faq threshold raised')
else: print('faq MISS')

p.write_text(t,encoding='utf-8')
print('done v3b')
