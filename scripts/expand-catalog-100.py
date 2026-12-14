import json, os, html, random
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
seed=json.load(open(p('data','seed.json'),encoding='utf-8'))
cats={c['MaDM']:c for c in seed['categories']}; brands={b['MaTH']:b for b in seed['brands']}
brands_list=list(brands.values())
random.seed(7)
PAL={'DM01':('#8A5A3B','#C87D55','sofa'),'DM02':('#6B7F6E','#A8BFA5','bed'),'DM03':('#9C6B46','#D9A066','table'),'DM04':('#5C6B7A','#8FA3B8','shelf'),'DM05':('#7A5C48','#D2A679','lamp')}
def svg(name,title,sub,c1,c2,shape):
    shapes={'sofa':f'<rect x="180" y="330" width="640" height="180" rx="36" fill="rgba(255,255,255,.82)"/><rect x="150" y="250" width="180" height="240" rx="36" fill="rgba(255,255,255,.65)"/><rect x="670" y="250" width="180" height="240" rx="36" fill="rgba(255,255,255,.65)"/><rect x="250" y="300" width="200" height="120" rx="20" fill="{c1}"/><rect x="550" y="300" width="200" height="120" rx="20" fill="{c2}"/>','bed':f'<rect x="140" y="340" width="720" height="150" rx="28" fill="rgba(255,255,255,.85)"/><rect x="140" y="250" width="720" height="110" rx="24" fill="rgba(255,255,255,.6)"/><rect x="170" y="270" width="240" height="70" rx="18" fill="#fff"/><rect x="450" y="270" width="240" height="70" rx="18" fill="#fff"/><rect x="120" y="220" width="760" height="50" rx="20" fill="{c1}"/>','table':f'<rect x="170" y="300" width="660" height="36" rx="12" fill="{c1}"/><rect x="210" y="336" width="34" height="170" fill="{c2}"/><rect x="756" y="336" width="34" height="170" fill="{c2}"/><circle cx="360" cy="250" r="42" fill="#fff"/><circle cx="560" cy="250" r="42" fill="#fff"/><circle cx="700" cy="250" r="42" fill="#fff"/>','chair':f'<path d="M330 500 L330 250 Q330 170 430 170 L560 170 Q650 170 650 260 L650 500 Z" fill="rgba(255,255,255,.8)"/><rect x="300" y="470" width="400" height="44" rx="16" fill="{c1}"/><rect x="330" y="514" width="30" height="130" fill="{c2}"/><rect x="640" y="514" width="30" height="130" fill="{c2}"/>','lamp':f'<path d="M400 180 L600 180 L660 330 L340 330 Z" fill="rgba(255,255,255,.85)"/><rect x="488" y="330" width="24" height="220" fill="{c1}"/><ellipse cx="500" cy="570" rx="130" ry="26" fill="{c2}"/><circle cx="500" cy="350" r="18" fill="#FFD98A"/>','shelf':f'<rect x="240" y="150" width="520" height="420" rx="14" fill="rgba(255,255,255,.75)"/><rect x="265" y="215" width="470" height="18" fill="{c1}"/><rect x="265" y="340" width="470" height="18" fill="{c1}"/><rect x="280" y="145" width="42" height="70" fill="{c2}"/><rect x="330" y="145" width="42" height="70" fill="#fff"/><rect x="640" y="270" width="42" height="70" fill="{c2}"/><rect x="690" y="270" width="42" height="70" fill="#fff"/>'}
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1000" height="1000" fill="url(#g)"/><circle cx="820" cy="150" r="180" fill="rgba(255,255,255,.18)"/><circle cx="120" cy="850" r="220" fill="rgba(0,0,0,.12)"/>{shapes.get(shape,"")}<text x="80" y="780" font-family="Arial" font-size="44" font-weight="bold" fill="#fff">{html.escape(title)}</text><text x="80" y="835" font-family="Arial" font-size="28" fill="rgba(255,255,255,.9)">{html.escape(sub)}</text><text x="80" y="925" font-family="Arial" font-size="24" fill="rgba(255,255,255,.75)">NỘI THẤT HZ • Ảnh mẫu minh họa</text></svg>'
    open(p('assets','images','products',name+'.svg'),'w',encoding='utf-8').write(s)
    return f'assets/images/products/{name}.svg'

# 20 distinct core types per category (100 total), each tuple:
# (TenSP, shape, giaGoc, ThanhPhan, CongDung, TuKhoa)
T={
"DM01":[
("Sofa góc chữ L vải nhung","sofa",22900000,"Nhung Ý chống bám bẩn, đệm foam HR, khung gỗ tần bì sấy khô","Sofa góc chữ L tiết kiệm diện tích cho phòng khách chung cư, ngồi gia đình ấm cúng","sofa goc chu l vai nhung chong ban chung cu"),
("Sofa đơn thư giãn cánh gà","chair",6900000,"Vải linen cao cấp, khung thép sơn tĩnh điện","Ghế đơn đọc sách, xem phim thư giãn tại góc phòng","sofa don thu gian doc sach linen"),
("Bàn trà gỗ sồi hình bầu dục","table",5900000,"Gỗ sồi tự nhiên nguyên tấm, chân tiện CNC","Bàn trà phòng khách đặt bình hoa và bộ trà","ban tra go soi bau duc phong khach"),
("Kệ tivi treo tường hiện đại","shelf",7900000,"Gỗ MDF phủ melamine vân óc chó, ray treo chịu lực","Kệ tivi treo tường giấu dây điện gọn gàng","ke tivi treo tuong hien dai giau day"),
("Tủ trang trí cánh kính Cairo","shelf",11900000,"Khung nhôm đen, kính cường lực trong suốt","Tủ trưng bày vật phẩm sưu tầm, sách và đồ decor","tu trang tri canh kinh trung bay suu tam"),
("Đèn sàn cung vòm Marble","lamp",8900000,"Thân thép mạ đồng, chụp đá marble tự nhiên","Đèn sàn điểm nhấn sang trọng cạnh sofa","den san vung marble sang trong canh sofa"),
("Thảm trải sàn len dệt phẳng","sofa",4900000,"Len dệt phẳng không lông, đế cao su chống trượt","Trải dưới bàn trà tạo cảm giác ấm chân","tham trai san len thu gian am chan"),
("Ghế đôn gác chân bọc da","chair",2900000,"Da PU cameo, mút đàn hồi cao","Đôn gác chân tiện nghi cạnh ghế thư giãn","ghe don gac chan boc da thu gian"),
("Vách ngăn phòng khách di động","shelf",6900000,"Khung gỗ thông, vách vải cách âm nhẹ","Ngăn chia không gian sinh hoạt linh hoạt","vach ngan phong khach di dong linh hoat"),
("Bàn console gương trang trí","table",5400000,"Mặt kính cường lực, khung thép vàng champagne","Bàn phụ trang trí lối vào phòng khách","ban console guong trang tri loi vao"),
("Tủ giày bench ngồi bệt","shelf",5900000,"Gỗ sồi, đệm ngồi bọc nỉ chống nước","Tủ giày kèm ghế ngồi tiện lợi cửa chính","tu giay bench ngoi cua chinh tien loi"),
("Đèn thả trần pha lê hiện đại","lamp",9900000,"Pha lê K9 phát sáng đồng đều, khung thép đen","Đèn thả trung tâm phòng khách sang trọng","den tha tran pha le sang trong phong khach"),
("Ghế bập bênh gỗ uốn cong","chair",4900000,"Gỗ tần bì uốn hơi nước, đệm vải boucle","Ghế bập bênh thư giãn cho người lớn tuổi","ghe bap benh go uon cong thu gian"),
("Bộ bàn ghế mây ngoài trời","table",8900000,"Mây tổng hợp PE chống UV, khung nhôm","Bộ bàn ghế ban công sân vườn thư giãn","ban ghe may ngoai troi ban cong san vuon"),
("Tủ rượu âm tường LED","shelf",15900000,"Gỗ óc chó, ánh sáng LED trang trí tủ rượu","Tủ rượu trưng bày cho phòng khách hiện đại","tu ruou am tuong led trung bay"),
("Kệ sách đứng 5 tầng hình thang","shelf",3400000,"Gỗ thông tự nhiên phủ dầu thực vật","Kệ sách trang trí tiết kiệm diện tích góc phòng","ke sach dung tang thang goc phong"),
("Sofa daybed gấp đa năng","sofa",11900000,"Khung gấp thép, nệm foam 15cm tháo giặt","Sofa giường gấp cho khách ghé chơi, phòng nhỏ","sofa giuong gap da nang phong nho"),
("Bàn trà kiêm bàn ăn thu gọn","table",6400000,"Mặt gỗ cao su ghép, cơ chế gập mở 2 mức","Bàn đa năng tiết kiệm diện tích căn hộ studio","ban tra an thu gon studio da nang"),
("Rèm cuốn cản sáng phòng khách","sofa",2900000,"Vải polyester cản sáng 95%, cơ chế cuốn êm","Kiểm soát ánh sáng tự nhiên phòng khách","rem cuon can sang phong khach lua sang"),
("Cây olive giả trang trí góc phòng","lamp",2400000,"Thân giả tự nhiên, lá vải silk cao cấp","Cây trang trí góc phòng tạo mảng xanh boho","cay olive gia trang tri goc phong xanh"),
],
"DM02":[
("Giường tầng gỗ cho bé","bed",13900000,"Gỗ thông nhập khẩu, sơn gốc nước an toàn cho trẻ","Giường tầng an toàn tiết kiệm diện tích phòng trẻ em","giuong tang go cho be phong tre an toan"),
("Giường bọc da đầu giường cao","bed",17900000,"Da PU cao cấp, đệm foam, khung gỗ thông","Giường ngủ sang trọng phong cách khách sạn tại nhà","giuong boc da dau giuong cao sang trong"),
("Tủ quần áo cánh lùa thông minh","shelf",21900000,"Lõi xanh chống ẩm, ray lùa giảm chấn","Tủ quần áo tiết kiệm diện tích phòng ngủ hẹp","tu quan ao canh lua phong ngu hep"),
("Bàn phấn gương gập thông minh","table",6900000,"Gỗ sồi, gương gập 3 mặt, ngăn kéo chống kẹt","Bàn trang điểm gọn gàng cho phòng ngủ nhỏ","ban phan guong gap phong ngu nho"),
("Đèn tường đầu giường hắt sáng","lamp",1600000,"Hợp kim nhôm, LED ấm 2700K điều chỉnh độ sáng","Đèn tường đầu giường đọc sách ban đêm","den tuong dau giuong doc sach am"),
("Chăn ga cotton tencel mát lạnh","bed",1900000,"Sợi tencel thoáng mát, kháng khuẩn, mềm mượt","Bộ chăn ga cho mùa hè nóng ẩm, ngủ mát","chan ga tencel mat lanh mua he"),
("Gối ôm chữ U cho bà bầu","bed",890000,"Bông hạt vi sợi silicon, vỏ cotton hữu cơ","Gối ôm hỗ trợ bà bầu và người đau lưng","goi om chu u ba bau dau lung"),
("Kệ sách đầu giường đa năng","shelf",2200000,"Thép sơn tĩnh điện, mặt gỗ óc chó","Kệ kiêm bàn laptop nhỏ tiện lợi tại giường","ke dau giuong laptop da nang"),
("Tủ tab đầu giường ngăn kéo ẩn","shelf",2600000,"Gỗ sồi tự nhiên, tay nắm da thật","Tủ tab đầu giường cất đồ cá nhân gọn gàng","tu tab dau giuong ngan keo an"),
("Nệm lò xo túi độc lập","bed",9900000,"Lò xo túi 7 vùng, foam lạnh, không truyền rung","Nệm lò xo không làm phiền người nằm cạnh","nem lo xo tui doc lap ngu sau khong rung"),
("Thảm đầu giường lông ngắn","bed",1200000,"Sợi microfiber siêu mềm, đế chống trượt","Thảm êm chân khi bước xuống giường buổi sáng","tham dau giuong em chan chong truot"),
("Đèn bàn đá cẩm thạch","lamp",2100000,"Đá cẩm thạch tự nhiên, chụp vải linen","Đèn bàn ngủ sang trọng điểm nhấn tab đầu giường","den ban da cam thach sang trong dau giuong"),
("Ghế thư giãn đọc sách bọc nỉ","chair",5400000,"Khung gỗ, đệm nỉ lông tổng hợp mềm","Ghế góc phòng ngủ thư giãn đọc sách","ghe thu gian doc sach boc ni phong ngu"),
("Bàn làm việc treo tường gấp gọn","table",3900000,"Bản lề thép chịu lực 50kg, mặt gỗ sồi","Bàn làm việc treo tường cho phòng ngủ nhỏ","ban lam viec treo tuong gap gon"),
("Phòng thay đồ mở hiện đại","shelf",18900000,"Khung thép, thanh treo inox, hộp lưu trữ","Khu thay đồ mở không cánh tủ hiện đại","phong thay do mo khong canh hien dai"),
("Tranh canvas phong thủy đầu giường","shelf",1600000,"Canvas in UV chống phai, khung gỗ thông","Tranh treo đầu giường tạo cảm giác bình an","tranh canvas phong thuy dau giuong"),
("Máy khuếch tán tinh dầu gỗ","lamp",750000,"Thân giả vân gỗ, sóng siêu âm êm dịu","Khuếch tán hương phòng ngủ giúp thư giãn ngủ ngon","may khuech tan tinh dau phong ngu thu gian"),
("Khung ảnh cưới gỗ đồng quê","shelf",950000,"Gỗ thông mộc, kính acrylic chống vỡ","Trưng ảnh cưới trang trí đầu giường ấm áp","khung anh cuoi go dong que dau giuong"),
("Bàn trang điểm phong cách Hàn","table",4900000,"Gỗ trắng sứ, ngăn kéo trượt êm, gương tròn","Bàn phấn xinh xắn phong cách Hàn Quốc","ban trang diem han quoc xinh xan"),
("Giường pallet Nhật tối giản","bed",11900000,"Gỗ thông pallet xử lý nhẵn, nan thoáng khí","Giường ngủ phong cách Nhật tối giản, thoáng mát","giuong pallet nhat toi gian thoang khi"),
],
"DM03":[
("Bàn ăn thông minh kéo dài","table",13900000,"Mặt gỗ sồi, ray kéo thép chịu lực 80kg","Bàn ăn mở rộng thêm chỗ khi có khách đến","ban an keo dai mo rong tiep khach"),
("Ghế ăn Wishbone đan tay","chair",3900000,"Nan gỗ đan tay, đệm da bò ngồi","Ghế ăn phong cách Đan Mạch kinh điển","ghe an wishbone dan mach kinh dien"),
("Tủ wine cooler âm tủ","shelf",24900000,"Thép không gỉ, kính đen chống tia UV","Tủ bảo quản rượu vang âm tủ bếp sang trọng","tu wine cooler ruou vang sang trong"),
("Đèn thả bàn ăn thủy tinh màu","lamp",4400000,"Thủy tinh màu thủ công, ánh sáng vàng ấm","Đèn thả trang trí bàn ăn nghệ thuật","den tha ban an thuy tinh mau nghe thuat"),
("Bàn đảo bếp có bồn rửa phụ","table",26900000,"Mặt đá quartz, bồn inox 304 chống gỉ","Đảo bếp tiện ích nấu ăn và chuẩn bị món","ban dao bep bon rua phu tien ich"),
("Kệ bếp treo thanh ray inox","shelf",1400000,"Thanh inox 304, móc treo đa năng","Treo phụ kiện bếp lên tường gọn gàng","ke bep treo ray inox phu kien gon"),
("Ghế quầy bar xoay lưng cao","chair",3400000,"Ghế xoay 360 độ, đệm da, chân đĩa thép","Ghế quầy ăn sáng và đảo bếp hiện đại","ghe quay bar xoay lung cao hien dai"),
("Tủ chén kính cường lực","shelf",8900000,"Khung nhôm phủ sơn, kính cường lực 8mm","Tủ đựng bát đĩa trưng bày phòng ăn","tu chen kinh cuong luc trung bay"),
("Bộ ấm chén trà gốm Nhật","table",1800000,"Gốm Nhật nung nhiệt cao, men trà đạo","Bộ trà đạo tiếp khách phong cách Nhật","bo tra gom nhat tiep khach"),
("Đèn LED âm tủ bếp cảm biến","lamp",1100000,"LED thanh dài, cảm biến chuyển động","Đèn chiếu sáng mặt bếp tự động thông minh","den led am tu bep cam bien thong minh"),
("Bàn ăn ngoài trời 6 chỗ","table",11900000,"Nhôm đúc sơn tĩnh điện, mặt kính cường lực","Bàn ăn sân vườn chống chịu thời tiết","ban an ngoai troi san vuon 6 cho"),
("Ghế ăn xếp gọn cao cấp","chair",1800000,"Nhựa PP chịu lực, đệm ngồi tháo rời","Ghế ăn dự phòng xếp gọn tiết kiệm chỗ","ghe an xep gon du phong tiet kiem"),
("Kệ gia vị gỗ xoay tròn","shelf",850000,"Gỗ tre tự nhiên, đế xoay 360 độ","Kệ gia vị xoay tiện lấy đồ khi nấu ăn","ke gia vi xoay tron nau an tien loi"),
("Bộ nồi inox đáy 5 lớp","table",3900000,"Inox 304 đáy năm lớp truyền nhiệt đều","Bộ nồi nấu ăn dùng mọi loại bếp","bo noi inox day 5 lop moi bep"),
("Tủ bếp góc xoay liên hoàn","shelf",6900000,"Ray thép, gỗ chống ẩm lõi xanh","Tối ưu góc chết tủ bếp bằng kệ xoay","tu bep goc xoay toi uu goc chet"),
("Bàn ăn gỗ nguyên khối 8 chỗ","table",21900000,"Gỗ xoan đào nguyên khối dày 6cm","Bàn ăn gia đình lớn ấm cúng cuối tuần","ban an go nguyen khoi 8 cho gia dinh"),
("Khăn trải bàn vải lanh thô","table",650000,"Vải lanh tự nhiên, may viền thủ công","Khăn bàn phong cách rustic mộc mạc","khan trai ban lanh tho rustic moc mac"),
("Máy xay sinh tố đa năng","table",2400000,"Cối thủy tinh 1.8L, lưỡi thép 6 cánh","Xay sinh tố, đá và thực phẩm cho gia đình","may xay sinh to da nang gia dinh"),
("Thảm bàn ăn chống thấm","table",950000,"Sợi tổng hợp chống thấm, dệt hoa văn","Thảm lót bàn ăn chịu nhiệt, dễ vệ sinh","tham ban an chong tham chiu nhiet"),
("Bộ dao kéo inox cao cấp","table",1500000,"Thép không gỉ 18/10, cán ergonomic","Bộ dụng cụ ăn uống cao cấp hằng ngày","bo dao keo inox cao cap hang ngay"),
],
"DM04":[
("Bàn làm việc đứng ngồi nâng hạ điện","table",15900000,"Khung thép điện 2 động cơ, mặt gỗ sồi","Bàn làm việc nâng hạ điện bảo vệ cột sống","ban lam viec nang ha dien bao ve cot song"),
("Ghế gaming đệm memory foam","chair",7900000,"Đệm foam định hình, tựa đầu tháo lắp","Ghế gaming êm cho game thủ chơi lâu","ghe gaming memory foam choi lau em"),
("Giá sách treo tường đa ô","shelf",2900000,"Gỗ MDF chống ẩm, khung thép ẩn","Giá sách treo tường tiết kiệm sàn làm việc","gia sach treo tuong tiet kiem san"),
("Đèn LED thanh kẹp màn hình","lamp",1200000,"Kẹp màn hình, ánh sáng không chói mắt","Đèn thanh màn hình bảo vệ mắt dân văn phòng","den led kep man hinh bao ve mat"),
("Bàn chữ L tiết kiệm góc phòng","table",8900000,"Mặt gỗ công nghiệp vân sồi, chân thép","Bàn làm việc chữ L tận dụng góc phòng","ban chu l goc phong tiet kiem"),
("Tủ tài liệu 4 ngăn khóa","shelf",5400000,"Thép sơn tĩnh điện, ổ khóa số cá nhân","Tủ hồ sơ khóa bảo mật tài liệu quan trọng","tu tai lieu 4 ngan khoa bao mat"),
("Ghế bành văn phòng da thật","chair",11900000,"Da bò thật, khung gỗ chắc chắn","Ghế giám đốc sang trọng phòng lãnh đạo","ghe banh van phong da that giam doc"),
("Giá đỡ laptop nhôm tản nhiệt","shelf",650000,"Hợp kim nhôm, khe tản nhiệt, gập gọn","Giá đỡ laptop chống nóng, ngồi chuẩn tư thế","gia do laptop nhom tan nhiet chong nong"),
("Đèn bàn robot cảm biến ánh sáng","lamp",950000,"Cánh tay gập, cảm biến ánh sáng tự động","Đèn bàn học tự chỉnh sáng bảo vệ mắt","den ban cam bien anh sang bao ve mat"),
("Bàn họp oval 8 người","table",18900000,"Mặt gỗ óc chó, chân thép sơn đen","Bàn họp văn phòng cho 8 thành viên","ban hop oval 8 nguoi van phong"),
("Kệ máy tính để bàn đa năng","shelf",1600000,"Khung thép, tầng lưới thông gió","Kệ kê máy tính, loa và phụ kiện gọn bàn","ke may tinh de ban thong gio"),
("Ghế đôn văn phòng bánh xe","chair",1700000,"Đệm nỉ, bánh xe êm di chuyển linh hoạt","Ghế đôn trợ giúp lấy đồ trong văn phòng","ghe don van phong banh xe linh hoat"),
("Tủ locker sắt 6 ngăn","shelf",4900000,"Thép sơn tĩnh điện, khóa vân tay tùy chọn","Tủ locker văn phòng, trường học","tu locker sat 6 ngan van phong truong hoc"),
("Bảng whiteboard di động","shelf",2400000,"Mặt bảng từ tính, chân bánh xe khóa","Bảng họp di động ghi ý tưởng nhóm","bang whiteboard di dong ghi y tuong"),
("Máy chiếu mini để bàn làm việc","table",6900000,"Độ phân giải Full HD, loa tích hợp","Máy chiếu trình chiếu và xem phim tại bàn","may chieu mini trinh chieu van phong"),
("Ghế thư giãn văn phòng bọc vải","chair",5900000,"Khung gỗ, vải chống xước, tựa nghiêng","Ghế nghỉ trưa thư giãn tại văn phòng","ghe thu gian van phong nghi trua"),
("Bàn phụ cafe góc làm việc","table",1900000,"Mặt gỗ thông, chân chữ C trượt sàn","Bàn phụ đặt cà phê cạnh ghế làm việc","ban phu cafe goc lam viec"),
("Hộp đựng tài liệu gỗ để bàn","shelf",550000,"Gỗ thông tự nhiên, ngăn phân loại","Hộp đựng hồ sơ để bàn làm việc gọn","hop dung tai lieu go de ban gon"),
("Đèn cây góc phòng làm việc","lamp",3400000,"Thân kim loại, chụp vải linen ấm","Đèn cây góc phòng làm việc tạo ánh sáng thư giãn","den cay goc phong lam viec thu gian"),
("Ghế quỳ công thái học","chair",4400000,"Đệm đầu gối, tựa lưng điều chỉnh","Ghế quỳ giảm áp lực cột sống khi ngồi lâu","ghe quy cong thai hoc giam ap luc"),
],
"DM05":[
("Tranh trừu tượng khổ lớn","shelf",3900000,"Canvas in UV chống phai, khung gỗ thông","Tranh treo phòng khách điểm nhấn màu sắc lớn","tranh truong tuong kho lon phong khach"),
("Gương đứng lệch hình nghệ thuật","shelf",5900000,"Gương cường lực, khung kim loại sơn mờ","Gương đứng nghệ thuật cho góc phòng và studio","guong dung lech hinh nghe thuat studio"),
("Đèn bàn pha lê mini","lamp",1400000,"Pha lê tổng hợp, đế kim loại mạ vàng","Đèn bàn mini trang trí tab đầu giường","den ban pha le mini trang tri"),
("Chậu cây giả Monstera lớn","lamp",2900000,"Lá vải silk cao cấp, chậu xi măng","Cây giả trang trí tạo mảng xanh sống động","cay gia monstera lon mang xanh"),
("Bộ khung gallery tường 12 ô","shelf",2100000,"Gỗ thông tự nhiên, kính acrylic chống vỡ","Trưng ảnh kỷ niệm thành gallery tường","khung gallery tuong 12 o anh ky niem"),
("Lọ hoa gốm men tro Nhật","lamp",950000,"Gốm nung tay men tro, bề mặt thô mộc","Bình cắm hoa decor bàn trà phong cách Nhật","lo hoa gom men tro nhat ban tra"),
("Nến thơm gỗ đàn hương","lamp",450000,"Sáp đậu nành, tinh dầu gỗ đàn hương tự nhiên","Nến thơm thư giãn phòng ngủ và phòng tắm","nen thom dan huong thu gian phong ngu"),
("Đồng hồ treo tường gỗ tròn","lamp",1200000,"Mặt kính chống xước, máy quartz Đức im lặng","Đồng hồ trang trí hành lang phòng khách","dong ho treo tuong go tron im lang"),
("Thảm chùi chân boho dệt tay","sofa",850000,"Sợi cotton dệt tay, họa tiết boho","Thảm chùi chân lối ra vào phong cách boho","tham chui chan boho det tay loi ra vao"),
("Gối tựa trang trí họa tiết","sofa",550000,"Vỏ vải bố in họa tiết, ruột bông hơi","Gối tựa sofa tăng điểm nhấn màu sắc","goi tua trang tri hoa tiet sofa"),
("Khay trang trí marble vàng","table",750000,"Đá marble tự nhiên, tay cầm đồng","Khay decor bàn trà đựng đồ trang trí","khay trang tri marble ban tra"),
("Chuông gió tre phong thủy","lamp",650000,"Tre tự nhiên, chuông đồng kêu trong","Chuông gió ban công tạo âm thanh thư giãn","chuong gio tre phong thuy ban cong"),
("Tượng decor nghệ thuật trừu tượng","lamp",1800000,"Composite phủ sơn mờ cao cấp","Tượng trang trí kệ và bàn làm việc","tuong decor nghe thuat tru tuong ke"),
("Đèn lồng giấy treo ngoài trời","lamp",850000,"Giấy chống nước, khung tre uốn","Đèn lồng sân vườn tạo không gian ấm cúng","den long giay ngoai troi san vuon am cung"),
("Bộ bình gốm mini 3 chiếc","lamp",690000,"Gốm tráng men ngọc, nung nhiệt cao","Bộ bình mini decor kệ sách và bàn làm việc","bo binh gom mini ke sach ban lam viec"),
("Thảm treo tường macrame","sofa",1100000,"Dây cotton đan tay, thanh gỗ thông","Treo tường trang trí phong cách boho ấm áp","tham treo tuong macrame boho am ap"),
("Hộp đựng đồ decor mây tre","shelf",450000,"Mây tre đan tay, nắp gỗ thông","Hộp đựng remote và đồ nhỏ trang trí phòng","hop dung do may tre decor phong"),
("Biển gỗ khắc chữ tùy chỉnh","shelf",650000,"Gỗ thông khắc laser, sơn mờ bảo vệ","Biển tên phòng và trang trí cửa theo yêu cầu","bien go khac chu tuy chinh cua phong"),
("Đèn dây bóng Edison vintage","lamp",950000,"Bóng Edison sợi đốt, dây đồng chịu lực","Đèn dây trang trí quán cafe và ban công","den day edison vintage quan cafe ban cong"),
("Chậu cây treo macrame boho","shelf",890000,"Dây cotton macrame, chậu đất nung","Chậu cây treo góc cửa sổ tạo mảng xanh","chau cay treo macrame boho cua so"),
],
}
existing={p_['MaSP'] for p_ in seed['products']}
n0=len(seed['products'])
maxnum=max(int(x['MaSP'][2:]) for x in seed['products'] if x['MaSP'].startswith('SP') and x['MaSP'][2:].isdigit())
idx=maxnum
for dm,items in T.items():
    c1,c2,shape0=PAL[dm]
    for (name,shape,goc,comp,use,kw) in items:
        idx+=1; code=f"SP{idx:03d}"
        if code in existing: continue
        br=random.choice(brands_list)
        km=int(goc*random.choice([0,0.78,0.82,0.88]))
        stock=random.choice([0,3,5,8,12,15,20,25,30])
        sold=random.randint(20,340)
        feat=random.random()<0.25; best=random.random()<0.3
        main=svg(code.lower(),name,br['TenTH'],c1,c2,shape)
        a2=svg(code.lower()+'-2',name+' — chi tiết','Chất liệu cao cấp',c2,c1,shape)
        a3=svg(code.lower()+'-3',name+' — phối cảnh','Không gian sử dụng',c1,c2,shape)
        seed['products'].append({"MaSP":code,"TenSP":name,"MaDM":dm,"MaTH":br['MaTH'],"TenDM":cats[dm]['TenDM'],"TenTH":br['TenTH'],"GiaGoc":goc,"GiaKhuyenMai":(km if km and km<goc else None),"DanhSachHinhAnh":[main,a2,a3],"ThanhPhan":comp,"CongDung":use,"MoTaChiTiet":f"{name}: {comp}. {use}. Kích thước và màu sắc xác nhận với HZ trước đặt hàng; bảo hành khung 5 năm, phụ kiện 12 tháng; vệ sinh bằng khăn mềm ẩm, tránh chất tẩy mạnh.","TonKho":stock,"LuotBan":sold,"LaNoiBat":feat,"LaBanChay":best,"TrangThai":"Hoạt động","MauSac":["Gỗ óc chó","Gỗ sồi tự nhiên","Trắng kem"],"NgayThem":f"2026-{random.randint(1,12):02d}-{random.randint(1,28):02d}","TuKhoa":kw,"MoTaNgan":use})
json.dump(seed,open(p('data','seed.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(seed['products'],open(p('data','products.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
open(p('js','seed-data.js'),'w',encoding='utf-8').write('window.HZ_SEED='+json.dumps(seed,ensure_ascii=False)+';\n')
from collections import Counter
print('total',len(seed['products']),'added',len(seed['products'])-n0)
print(Counter(x['MaDM'] for x in seed['products']))
