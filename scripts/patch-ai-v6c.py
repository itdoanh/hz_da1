from pathlib import Path
p = Path(r'C:\code\hz\js\hz-ai.js')
s = p.read_text(encoding='utf-8')
anchor = """  var scores=intentScores(msg);
  var top=scores.length?scores[0]:null;
"""
addition = """  var scores=intentScores(msg);
  var top=scores.length?scores[0]:null;
  // --- Multi-intent FAQ: "phí ship và bảo hành thế nào?" must answer BOTH ---
  var FAQ_TOPICS=[
    {key:'ship',re:/ship|phi giao|giao hang|van chuyen|freeship|bao lau\\b|nhan hang/},
    {key:'bao_hanh',re:/bao hanh|bảo hành|han bao|su chua|lỗi|loi nha san xuat/},
    {key:'thanh_toan',re:/thanh toan|tra gop|cod|chuyen khoan|vietqr|the|vi dien tu/},
    {key:'doi_tra',re:/doi tra|tra hang|hoan tien|hoan hang|khong ung y/},
    {key:'don_hang',re:/don hang|tra cuu don|ma don|HZ-\\d|tinh trang don/},
    {key:'voucher',re:/voucher|ma giam|ma khuyen|coupon|uu dai/},
    {key:'lap_dat',re:/lap dat|lap ráp|cong nhan/},
    {key:'tu_van',re:/tu van|hotline|lien he|nhan vien/},
    {key:'gio_mo_cua',re:/gio mo|mo cua|may gi|lam viec\\s*luc/},
    {key:'dia_chi',re:/dia chi|o dau|showroom|cuahang/},
    {key:'kich_thuoc',re:/kich thuoc|so do|dai rong|do kich/}
  ];
  var faqHits=[];
  FAQ_TOPICS.forEach(function(t){if(t.re.test(n)){var a=faqAnswer(t.key);if(a&&faqHits.indexOf(a)<0)faqHits.push(a);}});
  // Only when the message is clearly a policy/FAQ question (no product-shopping intent).
  var shoppingIntent=/sofa|ban |ghe |giuong|tu |mua|dat hang|tim|can\\s+|gia\\s*/i.test(n)&&extractBudget(msg);
  if(faqHits.length>=2&&!shoppingIntent){
    return {text:faqHits.join('\\n\\n'),products:[],chips:suggestChips()};
  }
"""
assert anchor in s
s = s.replace(anchor, addition, 1)
p.write_text(s, encoding='utf-8')
print('patched multi FAQ')
