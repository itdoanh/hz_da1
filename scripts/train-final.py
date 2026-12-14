import json, os
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
seed=json.load(open(p('data','seed.json'),encoding='utf-8'))
products=seed['products']; cats=seed['categories']; brands=seed['brands']

FAQ={
 "chao":"Xin chào! HZ có thể giúp tìm sofa, bàn ghế, giường tủ theo không gian, ngân sách và chất liệu. Bạn đang muốn trang trí phòng nào ạ?",
 "gia":"Giá bán là giá hiển thị trên thẻ sản phẩm: giá khuyến mãi (nếu có) là giá cuối, giá gốc gạch ngang là giá trước giảm. Muốn HZ lọc đúng tầm tiền, cứ nhắn kiểu 'sofa dưới 20 triệu' nhé.",
 "ship":"HZ giao hàng toàn quốc. Nội thành giao lắp nhanh 1-3 ngày, tỉnh khác 3-7 ngày tuỳ khu vực; đơn từ ngưỡng freeship ở giỏ hàng được miễn phí vận chuyển. Phí chính xác hiện ở trang thanh toán trước khi đặt.",
 "bao_hanh":"Khung sản phẩm bảo hành 5 năm, phụ kiện 12 tháng. Lỗi nhà sản xuất trong 7 ngày đầu được đổi trả — giữ mã đơn HZ-… để tra cứu.",
 "thanh_toan":"HZ hỗ trợ COD (tiền mặt khi nhận), chuyển khoản QR VietQR và thẻ/ví mô phỏng trên website đồ án. Đơn được tạo trước, xác nhận thanh toán xong hệ thống mới xoá giỏ.",
 "doi_tra":"Đổi trả khi sản phẩm còn nguyên trạng, chưa sử dụng, lỗi nhà sản xuất trong 7 ngày. Bạn nhắn mã đơn cho HZ qua Liên hệ để được xử lý nhanh.",
 "don_hang":"Vào Tra cứu đơn hàng, nhập số điện thoại hoặc mã HZ-YYYYMMDD-XXXX để xem: Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành.",
 "tu_van":"HZ tư vấn miễn phí qua hotline 1900 1234 (8h-21h) và form Liên hệ. Cho HZ biết diện tích phòng + ngân sách + phong cách, HZ chọn đúng mẫu tránh mua thừa.",
 "lap_dat":"Nội thành HZ miễn phí lắp đặt tận nhà. Hàng gỗ lớn nên đo sẵn lối đi/cửa thang máy; đội giao sẽ lắp và kiểm tra cùng bạn trước khi ký nhận.",
 "voucher":"Nhập mã khuyến mãi ở giỏ hàng/thanh toán (ví dụ HZMA10 giảm 10% cho đơn từ 10 triệu nếu đang áp dụng). Mã hết hạn hoặc không đủ điều kiện hệ thống sẽ báo ngay, không trừ tiền oan.",
 "gio_mo_cua":"HZ phục vụ online 24/7, hotline tư vấn 8h-21h hằng ngày. Đơn đặt ngoài giờ vẫn ghi nhận và xử lý vào sáng hôm sau.",
 "dia_chi":"Cửa hàng HZ: 123 Nguyễn Trãi, Thanh Xuân, Hà Nội. Hotline 1900 1234, email hello@hznoithat.vn.",
 "kich_thuoc":"Kích thước từng sản phẩm có trong phần mô tả chi tiết. Trước khi đặt hàng lớn (sofa/giường/tủ), hãy đo chiều rộng cửa và lối đi — nhắn số đo cho AIchat, AI sẽ lọc mẫu vừa phòng.",
 "ve_sinh":"Vệ sinh bằng khăn mềm ẩm là đủ. Tránh nước đọng và chất tẩy mạnh trên gỗ tự nhiên; nệm/vải có thể tháo vỏ giặt nếu ghi trong mô tả.",
 "qua_tang":"Tặng tân gia/quà cưới nên chọn: bộ ấm chén, nến thơm, tranh treo, đèn bàn, chậu cây decor — gọn, dễ gói và hợp nhiều nhà. Nhắn ngân sách, HZ lọc mẫu hợp làm quà.",
 "giao_nhanh":"Đơn nội thành thường giao lắp 1-3 ngày sau khi xác nhận. Cần gấp cứ nhắn 'giao gấp', HZ ưu tiên xử lý đơn chờ trước.",
}

def I(i, ex, ans): return {"id":i,"examples":ex,"answer":ans}

INTENTS=[
 I("greeting",["xin chao","chao ban","chao shop","hello","hi ban","alo","xin chao ban","chao hz","hello shop","hey","chao anh chi","minh can tu van","co ai tu van khong","shop oi co do khong"], "Chào bạn! Mình là trợ lý HZ. Bạn muốn tìm sản phẩm cho phòng nào, tầm ngân sách bao nhiêu? Nhắn tự nhiên kiểu 'sofa dưới 20 triệu' là mình lọc ngay."),
 I("thanks",["cam on ban","cam on shop","thanks","ok cam on","tuyet voi","tot lam","hay qua","cam on nhieu","dak","oke cam on","rat tot"], "Không có chi ạ! Cần HZ tìm thêm theo ngân sách/phong cách khác cứ nhắn mình nhé."),
 I("bye",["tam biet","bye ban","thoi de minh xem lai","de minh nghi da","hen gap lai"], "Dạ vâng, bạn cứ xem thoải mái. Quay lại lúc nào cũng được — giỏ hàng và sở thích của bạn vẫn được lưu trên thiết bị này."),
 I("best_for_me",["tim san pham tot cho toi","goi y san pham phu hop voi toi","san pham nao tot nhat cho toi","phu hop voi toi","goi y cho toi di","du do tot nhat cho minh","tim do hop voi minh nhat","goi y theo so thich cua toi","san pham nao hop voi toi nhat","tu van chon san pham cho toi","minh nen mua gi hop nhat","chua biet mua gi goi y di","phu hop nhat cho minh"], "__PERSONALIZED__"),
 I("best_seller",["tim san pham tot","san pham ban chay nhat","do tot nhat ban chay","san pham duoc mua nhieu nhat","top ban chay","san pham hot nhat","san pham tot nhat hien nay","hang nao ban nhieu nhat","mau nao dang hot","san pham dang duoc ua chuong nhat","best seller nhat"], "__BEST__"),
 I("cheap",["san pham gia re","do re nhat","ngan sach nho","gia thap nhat","re tien","duoi 2 trieu","danh muc re nhat","co do re khong shop","hang binh dan gia re","re re mot chut","tui tien it ngan sach hep","gia mem mem thoi"], "Mình chọn các sản phẩm giá tốt nhất đang bán cho bạn:"),
 I("sale",["san pham dang giam gia","khuyen mai","do dang sale","uu dai nhat","giam gia manh","co khuyen mai gi khong","sale lon nhat","do nao dang giam sau nhat","co chuong trinh gi khong"], "Đây là các sản phẩm đang giảm giá đáng chú ý:"),
 {"id":"voucher","examples":["co ma giam gia khong","ma khuyen mai","voucher","nhap ma o dau","ma hzma10 dung the nao","giam them khi dat hang","co uu dai cho don lon khong"],"answer":"__FAQ_voucher__"},
 I("ship",["phi ship bao nhieu","giao hang bao lau","freeship khong","van chuyen the nao","giao luc nao","ship bao nhieu tien","co giao ve que khong","giao tinh khac duoc khong","bao lau thi giao","phi van chuyen tinh sao","co mien phi ship khong"], "__FAQ_ship__"),
 I("install",["co lap dat tai nha khong","mien phi lap dat","giao co lap khong","thao lap the nao","ai lap giuong cho toi"], "__FAQ_lap_dat__"),
 I("warranty",["bao hanh bao lau","co bao hanh khong","bao hanh khung may nam","sua chua the nao","hong co sua khong","bao hanh doi tra sao"], "__FAQ_bao_hanh__"),
 I("payment",["thanh toan the nao","co cod khong","chuyen khoan the nao","quet qr","tra tien khi nhan hang","thanh toan online gi","cod duoc khong shop","tra bang the duoc khong","thanh toan khi nhan hang"], "__FAQ_thanh_toan__"),
 I("tracking",["tra cuu don hang","don cua toi o dau","theo doi don","ma don","don da gui chua","don toi dang o trang thai nao","kiem tra don hang bang sdt","khi nao nhan duoc hang","don giao chua"], "__FAQ_don_hang__"),
 I("return",["doi tra the nao","tra hang duoc khong","doi san pham loi","hoan tra tien","mua sai doi duoc khong","khong ung y tra lai duoc khong","doi mau duoc khong"], "__FAQ_doi_tra__"),
 I("contact",["lien he shop the nao","so dien thoai","hotline","gap tu van vien","dia chi cua hang","shop o dau vay","so dt cua shop","lien he voi ai"], "__FAQ_tu_van__"),
 I("hours",["may gio mo cua","gio lam viec","shop lam viec den may gio","co lam viec chu nhat khong"], "__FAQ_gio_mo_cua__"),
 I("price_ask",["gia bao nhieu","san pham nay gia sao","sofa do gia bao nhieu","bang gia san pham","bao nhieu tien vay","gia cua cai nay","cai nay bn tien","gia lenh bao nhieu"], "Giá từng sản phẩm nằm ngay trên thẻ (giá khuyến mãi + giá gốc gạch ngang nếu có). Bạn cho ngân sách cụ thể, mình lọc đúng khoảng giá giúp bạn."),
 I("stock",["con hang khong","con bao nhieu cai","san pham nay con khong","het hang chua","co san khong shop","hang ve chua","cai nay con may cai","stock con nhieu khong"], "__STOCK__"),
 I("size",["kich thuoc bao nhieu","dai rong cao bao nhieu","phong toi chua khong","do bao nhieu vay","so do cua no","rong may met vay"], "__FAQ_kich_thuoc__"),
 I("material",["san pham lam bang go gi","chat lieu nao tot","go tu nhien hay cong nghiep","da that hay da pu","vai nao tot","lam bang gi vay","go soi co tot khong","chat lieu co ben khong"], "HZ có khung gỗ tự nhiên (sồi, óc chó, xoan đào, tần bì), gỗ công nghiệp lõi xanh chống ẩm, da thật/PU, vải nhung/linen/boucle tuỳ dòng. Nhắn chất liệu bạn thích, mình lọc đúng loại đó."),
 I("small_room",["phong nho nen mua gi","chung cu nho","dien tich nho","phong hep gon gang","phong nho qua mua gi gon","can phong nho 20m2","nha nho nen chon gi"], "Phòng nhỏ ưu tiên: sofa đơn/đôn gọn, bàn gấp thu gọn, tủ cánh lùa, kệ treo tường. Mình gợi ý các mẫu gọn diện tích ngay dưới đây:"),
 I("gift",["mua qua tan gia","qua cuoi nen tang gi","mua do trang tri lam qua","tang sinh nhat mua gi","qua tang dep re"], "__FAQ_qua_tang__"),
 I("new_arrival",["san pham moi nhat","hang moi ve","co mau moi nao khong","do moi ra thang nay","san pham vua them"], "Đây là các mẫu mới hơn trong danh mục hiện tại — bạn xem thử, ưng mẫu nào mình báo tồn kho chi tiết nhé:"),
 I("clean",["ve sinh the nao","giat duoc khong","bao quan go the nao","lau chui bang gi","gomoi mua ve co can gi khong"], "__FAQ_ve_sinh__"),
 I("color",["co mau gi khong","mau sac nao dep","co mau nau khong","mau trang co khong","doi mau duoc khong","san pham co nhieu mau khong"], "Nhiều mẫu có sẵn các tông gỗ óc chó, gỗ sồi tự nhiên và trắng kem (ghi trong thẻ sản phẩm). Nhắn tông màu phòng bạn, mình lọc đúng màu đó."),
 I("compare_words",["cai nao tot hon","so sanh hai cai nay","khac nhau gi","nen chon cai nao","cai nao ben hon","to chon giu hai cai nay"], "Bạn gửi tên/mã 2 sản phẩm (ví dụ SP001 và SP009), mình so sánh giá, chất liệu, tồn kho và lượt bán giúp bạn chọn."),
 I("complaint",["hang loi roi","giao sai hang","san pham hong","doi hang bi loi","giao hang cham qua","nhan hang bi tre"], "Mình rất tiếc về trải nghiệm này. Bạn cho HZ mã đơn HZ-… và mô tả lỗi, HZ xử lý đổi trả theo chính sách 7 ngày lỗi nhà sản xuất. Hotline 1900 1234 hỗ trợ trực tiếp nhanh nhất."),
 I("who_are_you",["ban la ai","ban la may tinh hay nguoi","ai ho tro vay","chatbot a","ban co phai nguoi khong"], "Mình là trợ lý AI siêu nhẹ của Nội thất HZ, chạy ngay trên trình duyệt của bạn — phân tích nhu cầu và dữ liệu 153 sản phẩm để gợi ý đúng, không cần chờ tư vấn viên."),
 I("location_rooms",["phong khach","phong ngu","phong an","phong lam viec","trang tri","cho phong khach","do cho phong ngu"], "Mình lọc theo đúng không gian bạn nhắc ngay dưới đây:"),
 I("current_product",["san pham nay gia bao nhieu","mo ta san pham nay","danh gia san pham nay","chat lieu cua cai nay","cai nay co tot khong","kich thuoc cai nay","mau sac cua san pham nay","san pham nay con hang khong","cai nay bao nhieu tien","review cai nay di","noi ve san pham nay","thong tin san pham nay"], "__CURRENT_PRODUCT__"),
 I("structured_room_budget",["toi can sofa cho phong khach duoi 20 trieu","sofa phong khach tam 15 trieu","can mua sofa phong khach gia re","sofa cho phong khach duoi 10 trieu","tim sofa phong khach dep gia tot","ban an phong an duoi 15 trieu","giuong phong ngu duoi 20 trieu"], "__STRUCTURED_SEARCH__"),
]
corpus_docs=[]
for pr in products:
    text=' '.join([pr['TenSP'],pr.get('TenDM',''),pr.get('TenTH',''),pr.get('ThanhPhan',''),pr.get('CongDung',''),pr.get('TuKhoa',''),pr.get('MoTaNgan','')])
    corpus_docs.append({"MaSP":pr['MaSP'],"text":text})
n_ex=sum(len(i['examples']) for i in INTENTS)
out={"version":3,"model":"hz-light-ai-v3-final-training","products":len(products),"categories":cats,"brands":brands,"faq":FAQ,"intents":INTENTS,"corpus":corpus_docs}
json.dump(out,open(p('data','ai-corpus.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=1)
open(p('js','ai-corpus.js'),'w',encoding='utf-8').write('window.HZ_AI_CORPUS='+json.dumps(out,ensure_ascii=False)+';\n')
print('v3 corpus',len(corpus_docs),'intents',len(INTENTS),'examples',n_ex,'faq',len(FAQ))
