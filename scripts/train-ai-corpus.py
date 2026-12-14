import json, os, collections
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
seed=json.load(open(p('data','seed.json'),encoding='utf-8'))
products=seed['products']; cats=seed['categories']; brands=seed['brands']

FAQ=[
 ("chao","Xin chào! HZ có thể giúp tìm sofa, bàn ghế, giường tủ theo không gian, ngân sách và chất liệu. Bạn đang muốn trang trí phòng nào ạ?"),
 ("gia","Giá bán là giá đã hiển thị trên thẻ sản phẩm. Giá khuyến mãi (nếu có) là giá sau giảm, còn giá gốc gạch ngang. Bạn cho HZ ngân sách, HZ sẽ lọc đúng tầm giá."),
 ("ship","HZ miễn phí vận chuyển cho đơn từ ngưỡng freeship hiển thị ở giỏ hàng. Nội thành giao lắp nhanh 1-3 ngày, tỉnh khác 3-7 ngày tuỳ khu vực. Phí ship chính xác xem ở trang thanh toán trước khi đặt."),
 ("bao_hanh","Khung sản phẩm bảo hành 5 năm, phụ kiện 12 tháng. Lỗi nhà sản xuất trong 7 ngày đầu được đổi trả theo điều kiện trên trang Giới thiệu/Liên hệ."),
 ("thanh_toan","HZ hỗ trợ COD, chuyển khoản QR VietQR và thẻ/ví mô phỏng trên website đồ án. Hàng được tạo đơn trước, thanh toán online xác nhận mới hoàn tất quy trình — giỏ chỉ xoá sau khi xác nhận thành công."),
 ("doi_tra","Sản phẩm đổi trả khi còn nguyên trạng, lỗi nhà sản xuất trong 7 ngày, chưa sử dụng. Bạn giữ mã đơn HZ-… để tra cứu ở mục Tra cứu đơn."),
 ("don_hang","Bạn vào trang Tra cứu đơn hàng, nhập số điện thoại hoặc mã đơn HZ-YYYYMMDD-XXXX để xem tiến độ: Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành."),
 ("tu_van","Đội HZ tư vấn miễn phí qua hotline 1900 1234 và form Liên hệ. Nói rõ diện tích phòng, phong cách và ngân sách — HZ gợi ý đúng sản phẩm, tránh mua thừa."),
]
INTENTS=[
 {"id":"greeting","examples":["xin chao","chao ban","hello","chao shop","hi","xn chao ban","alo","chao hz"],"answer":"Chào bạn! Mình là trợ lý HZ. Bạn muốn tìm sản phẩm cho phòng khách, phòng ngủ, phòng ăn, làm việc hay trang trí? Cứ nhắn theo kiểu tự nhiên, ví dụ: 'sofa dưới 20 triệu cho phòng khách'."},
 {"id":"thanks","examples":["cam on ban","thanks","ok cam on","tuyet voi","tot lam"],"answer":"Không có chi ạ! Cần HZ tìm thêm theo ngân sách hay phong cách khác cứ nhắn mình nhé."},
 {"id":"best_for_me","examples":["tim san pham tot cho toi","goi y san pham phu hop voi toi","san pham nao tot nhat cho toi","phu hop voi toi","goi y cho toi di","tim do tot nhat","san pham dang xem sau cho toi"],"answer":"__PERSONALIZED__"},
 {"id":"best_seller","examples":["tim san pham tot","san pham ban chay nhat","do tot nhat ban chay","san pham duoc mua nhieu nhat","top ban chay","san pham hot nhat"],"answer":"__BEST__"},
 {"id":"cheap","examples":["san pham gia re","do re nhat","ngan sach nho","gia thap nhat","re tien","duoi 2 trieu","danh muc re nhat"],"answer":"Mình lọc các sản phẩm giá tốt nhất cho bạn ngay đây:"},
 {"id":"sale","examples":["san pham dang giam gia","khuyen mai","do dang sale","uu dai nhat","giam gia manh"],"answer":"Đây là các sản phẩm đang giảm giá đáng chú ý:"},
 {"id":"ship","examples":["phi ship bao nhieu","giao hang bao lau","freeship khong","van chuyen the nao","giao luc nao"],"answer":"__FAQ_ship__"},
 {"id":"warranty","examples":["bao hanh bao lau","co bao hanh khong","hanh khung may nam","sua chua the nao"],"answer":"__FAQ_bao_hanh__"},
 {"id":"payment","examples":["thanh toan the nao","co cod khong","chuyen khoan the nao","quyet qr","tra tien khi nhan hang"],"answer":"__FAQ_thanh_toan__"},
 {"id":"tracking","examples":["tra cuu don hang","don cua toi o dau","theo doi don","ma don","don da gui chua"],"answer":"__FAQ_don_hang__"},
 {"id":"return","examples":["doi tra the nao","tra hang duoc khong","doi san pham loi","hoan tra tien"],"answer":"__FAQ_doi_tra__"},
 {"id":"contact","examples":["lien he shop the nao","so dien thoai","hotline","gap tu van vien","dia chi cua hang"],"answer":"__FAQ_tu_van__"},
 {"id":"price_ask","examples":["gia bao nhieu","san pham nay gia sao","sofa do gia bao nhieu","bang gia san pham"],"answer":"Giá từng sản phẩm mình để ngay trên thẻ (giá khuyến mãi + giá gốc gạch ngang nếu có). Nói mình ngân sách cụ thể, mình lọc đúng khoảng giá cho bạn."},
 {"id":"material","examples":["san pham lam bang go gi","chat lieu nao tot","go tu nhien hay cong nghiep","da that hay da pu","vai nao tot"],"answer":"HZ có khung gỗ tự nhiên (sồi, óc chó, tần bì), da thật/PU, vải nhung/linen/boucle và gỗ công nghiệp lõi xanh chống ẩm tuỳ dòng. Nhắn chất liệu bạn thích, mình lọc đúng chất liệu đó."},
 {"id":"small_room","examples":["phong nho nen mua gi","chung cu nho","dien tich nho","phong hep gon gang"],"answer":"Phòng nhỏ nên ưu tiên: sofa đơn/đôn gọn, bàn gấp thu gọn, tủ cánh lùa và kệ treo tường. Mình gợi ý các mẫu gọn diện tích ngay dưới đây:"},
]
# product-derived training examples (learning corpus): name + keywords + category + material words
by_cat={c['MaDM']:c['TenDM'] for c in cats}
corpus_docs=[]
for pr in products:
    text=' '.join([pr['TenSP'],pr.get('TenDM',''),pr.get('TenTH',''),pr.get('ThanhPhan',''),pr.get('CongDung',''),pr.get('TuKhoa','')])
    corpus_docs.append({"MaSP":pr['MaSP'],"text":text})
faq_map={k:v for k,v in FAQ}
out={"version":2,"model":"hz-light-ai-v2-tfidf-intent","products":len(products),"categories":cats,"brands":brands,"faq":faq_map,"intents":INTENTS,"corpus":corpus_docs}
json.dump(out,open(p('data','ai-corpus.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(p('js','ai-corpus.js'),'w',encoding='utf-8').write('window.HZ_AI_CORPUS='+json.dumps(out,ensure_ascii=False)+';\n')
print('corpus',len(corpus_docs),'intents',len(INTENTS),'faq',len(FAQ),'-> data/ai-corpus.json + js/ai-corpus.js')
print(collections.Counter(x['MaDM'] for x in products))
