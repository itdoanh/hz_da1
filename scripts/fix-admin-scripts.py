import pathlib, re
R=pathlib.Path(__file__).resolve().parent.parent
p=R/'admin.html'; t=p.read_text(encoding='utf-8')
if 'assets/js/chart.min.js' not in t:
    t=t.replace('<script src="js/vector-search.js"></script>', '<script src="assets/js/chart.min.js"></script>\n<script src="js/vector-search.js"></script>')
if 'js/admin-stats-core.js' not in t:
    t=t.replace('<script src="js/admin-stats.js"></script>', '<script src="js/admin-stats-core.js"></script>\n<script src="js/admin-stats.js"></script>')
p.write_text(t,encoding='utf-8')
t2=(R/'js/pages.js').read_text(encoding='utf-8')
for m in re.finditer(r'.{0,60}createOrder.{0,160}', t2):
    print(m.group(0)[:220])
print('---checkout snippet---')
idx=t2.find('checkout')
# find order creation success toast
for pat in ['Đơn hàng đã được tạo','Dat hang','MaDH','createOrder','placeOrder','S.createOrder','addOrder']:
    print(pat, t2.count(pat))
# write behavior hook if not present: after successful order, record buy per item. Find context around order success.
pos=t2.find('HZStore.createOrder')
if pos<0: pos=t2.find('.createOrder(')
print(t2[max(0,pos-300):pos+500] if pos>=0 else 'no createOrder')
