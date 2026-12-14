import json, os, html, random
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
seed=json.load(open(p('data','seed.json'),encoding='utf-8'))
cats={c['MaDM']:c for c in seed['categories']}; brands={b['MaTH']:b for b in seed['brands']}
# shape/color palettes per category for generated SVG thumbs (reuse style of generate-sample-data)
PAL={'DM01':('#8A5A3B','#C87D55','sofa'),'DM02':('#6B7F6E','#A8BFA5','bed'),'DM03':('#9C6B46','#D9A066','table'),'DM04':('#5C6B7A','#8FA3B8','shelf'),'DM05':('#7A5C48','#D2A679','lamp')}
def svg(name,title,sub,c1,c2,shape):
    shapes={
 'sofa':f'<rect x="180" y="330" width="640" height="180" rx="36" fill="rgba(255,255,255,.82)"/><rect x="150" y="250" width="180" height="240" rx="36" fill="rgba(255,255,255,.65)"/><rect x="670" y="250" width="180" height="240" rx="36" fill="rgba(255,255,255,.65)"/><rect x="250" y="300" width="200" height="120" rx="20" fill="{c1}"/><rect x="550" y="300" width="200" height="120" rx="20" fill="{c2}"/>',
 'bed':f'<rect x="140" y="340" width="720" height="150" rx="28" fill="rgba(255,255,255,.85)"/><rect x="140" y="250" width="720" height="110" rx="24" fill="rgba(255,255,255,.6)"/><rect x="170" y="270" width="240" height="70" rx="18" fill="#fff"/><rect x="450" y="270" width="240" height="70" rx="18" fill="#fff"/><rect x="120" y="220" width="760" height="50" rx="20" fill="{c1}"/>',
 'table':f'<rect x="170" y="300" width="660" height="36" rx="12" fill="{c1}"/><rect x="210" y="336" width="34" height="170" fill="{c2}"/><rect x="756" y="336" width="34" height="170" fill="{c2}"/><circle cx="360" cy="250" r="42" fill="#fff"/><circle cx="560" cy="250" r="42" fill="#fff"/><circle cx="700" cy="250" r="42" fill="#fff"/>',
 'chair':f'<path d="M330 500 L330 250 Q330 170 430 170 L560 170 Q650 170 650 260 L650 500 Z" fill="rgba(255,255,255,.8)"/><rect x="300" y="470" width="400" height="44" rx="16" fill="{c1}"/><rect x="330" y="514" width="30" height="130" fill="{c2}"/><rect x="640" y="514" width="30" height="130" fill="{c2}"/>',
 'lamp':f'<path d="M400 180 L600 180 L660 330 L340 330 Z" fill="rgba(255,255,255,.85)"/><rect x="488" y="330" width="24" height="220" fill="{c1}"/><ellipse cx="500" cy="570" rx="130" ry="26" fill="{c2}"/><circle cx="500" cy="350" r="18" fill="#FFD98A"/>',
 'shelf':f'<rect x="240" y="150" width="520" height="420" rx="14" fill="rgba(255,255,255,.75)"/><rect x="265" y="215" width="470" height="18" fill="{c1}"/><rect x="265" y="340" width="470" height="18" fill="{c1}"/><rect x="280" y="145" width="42" height="70" fill="{c2}"/><rect x="330" y="145" width="42" height="70" fill="#fff"/><rect x="640" y="270" width="42" height="70" fill="{c2}"/><rect x="690" y="270" width="42" height="70" fill="#fff"/>',
    }
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1000" height="1000" fill="url(#g)"/><circle cx="820" cy="150" r="180" fill="rgba(255,255,255,.18)"/><circle cx="120" cy="850" r="220" fill="rgba(0,0,0,.12)"/>{shapes.get(shape,"")}<text x="80" y="780" font-family="Arial" font-size="46" font-weight="bold" fill="#fff">{html.escape(title)}</text><text x="80" y="835" font-family="Arial" font-size="28" fill="rgba(255,255,255,.9)">{html.escape(sub)}</text><text x="80" y="925" font-family="Arial" font-size="24" fill="rgba(255,255,255,.75)">NỘI THẤT HZ • Ảnh mẫu minh họa</text></svg>'
    open(p('assets','images','products',name+'.svg'),'w',encoding='utf-8').write(s)
    return f'assets/images/products/{name}.svg'

# (TenSP, DM, TH, GiaGoc, GiaKM or 0, shape, TonKho, LuotBan, Noibat, Banchay, ThanhPhan, CongDung, TuKhoa)
NEW=[
 ("Ghế thư giãn bọc vải Boucle","DM01","TH02",11900000,9500000,"chair",12,188,True,True,"Khung gỗ tần bì, đệm mút HR bọc vải boucle trắng kem chống bám bẩn","Ghế đọc sách thư giãn góc phòng khách, tựa lưng ôm cong","ghe thu gian boucle doc sach phong khach"),
 ("Sofa băng da thật 2.5 chỗ Torino","DM01","TH04",38900000,0,"sofa",5,143,False,True,"Da bò thật 100% thuộc thảo mộc, khung gỗ thông sấy khô","Sofa tiếp khách sang trọng, dễ lau chùi, càng dùng càng mềm","sofa da torino 2 cho phong khach sang trong"),
 ("Bàn console gỗ óc chó Slim","DM01","TH03",6900000,5500000,"table",16,92,False,False,"Gỗ óc chó nguyên tấm, chân thép đen sơn tĩnh điện","Bàn trang trí sau sofa, kê đèn và vật phẩm decor","ban console oc cho sau sofa decor"),
 ("Thảm len dệt tay Morocco","DM01","TH04",12900000,9900000,"sofa",9,118,True,False,"Len cừu tự nhiên dệt tay, đế cao su chống trượt","Trải sàn phòng khách, tăng ấm cúng và cách âm","tham len morocco phong khach am cung"),
 ("Kệ góc trang trí đa tầng","DM01","TH02",3400000,0,"shelf",24,67,False,False,"Gỗ MDF phủ melamine vân sồi, khung kim loại","Kệ góc trưng cây, sách và đồ lưu niệm","ke goc trang tri cay sach"),
 ("Đôn tròn bọc nỉ đối xứng","DM01","TH01",2100000,1700000,"chair",28,154,False,True,"Mút mật độ cao bọc vải nỉ polyester","Ghế phụ tiếp khách, gác chân thư giãn","don tron ghe phu phong khach"),
 ("Ốp vách lam gỗ phòng khách","DM01","TH03",18900000,0,"shelf",7,58,True,True,"Lam gỗ óc chó tự nhiên xử lý chống mối mọt","Ốp tường tạo điểm nhấn sau tivi, cách âm nhẹ","op vach lam go phong khach wow"),
 ("Tủ giày thông minh 3 cánh gương","DM01","TH01",9900000,7900000,"shelf",10,166,True,True,"Gỗ công nghiệp lõi xanh chống ẩm, cánh gương an toàn","Tủ giày kèm gương soi tiện lợi cửa ra vào","tu giay guong loi ra vao thong minh"),
 ("Giường pallet gỗ thông tối giản","DM02","TH02",14900000,11900000,"bed",8,129,False,True,"Gỗ thông pallet xử lý nhẵn, nan giường chịu tải 400kg","Giường ngủ phong cách Nhật tối giản, thoáng khí","giuong pallet go thong nhat toi gian"),
 ("Đệm foam hoạt tính Memory","DM02","TH01",8900000,6900000,"bed",19,278,True,True,"Foam hoạt tính 25cm ôm đường cong cơ thể, vỏ tháo giặt","Nệm ngủ sâu, giảm đau lưng cổ vai gáy","nem foam memory ngu sau chong dau lung"),
 ("Tủ quần áo cánh trượt 4 cánh","DM02","TH03",27900000,22900000,"shelf",6,141,True,False,"Khung gỗ sồi, ray trượt nhôm Đức êm ái, gương mờ","Lưu trữ quần áo gọn, phù hợp phòng ngủ hẹp","tu quan ao canh truot phong ngu rong"),
 ("Bàn trang điểm bọc đệm kèm gương LED","DM02","TH04",10900000,8900000,"table",11,203,True,True,"Gỗ óc chó, mặt đệm da PU, đèn LED đổi 3 màu cảm ứng","Bàn phấn cá nhân có đèn trang điểm chuyên nghiệp","ban trang diem guong led lam dep"),
 ("Kệ đầu giường treo tường","DM02","TH02",2600000,0,"shelf",22,84,False,False,"Gỗ sồi tự nhiên, bản lề âm giấu vít","Đầu giường gọn gàng, tiết kiệm diện tích","ke dau giuong treo tuong toi gian"),
 ("Đèn ngủ đá muối Himalaya","DM02","TH04",1600000,1200000,"lamp",30,196,False,True,"Đá muối tự nhiên, đế gỗ, bóng LED ấm 2700K","Đèn ngủ thư giãn, không gian phòng ngủ ấm áp","den ngu da muoi thu gian phong ngu"),
 ("Rèm cửa vải linen 2 lớp","DM02","TH01",4900000,3900000,"bed",14,77,True,False,"Vải linen pha cotton cản sáng 85%, may pleat sóng","Rèm cách nhiệt, giảm nắng cho phòng ngủ","rem linen can sang phong ngu"),
 ("Bàn ăn tròn gỗ tự nhiên 4 chỗ","DM03","TH03",12900000,0,"table",9,112,False,True,"Mặt bàn gỗ xoan đào nguyên khối, chân tiện tròn","Bàn ăn gia đình nhỏ, bữa cơm ấm cúng","ban an tron go tu nhien 4 cho gia dinh"),
 ("Ghế quầy bar chân gỗ lưng thấp","DM03","TH02",3200000,2600000,"chair",21,149,False,True,"Mặt ghế gỗ sồi bọc đệm nỉ, chân thép đen","Ghế đảo bếp/quầy bar hiện đại","ghe quay bar dao bep hien dai"),
 ("Tủ bếp dưới gỗ acrylic bóng","DM03","TH01",32900000,27900000,"shelf",4,86,True,True,"Cánh acrylic bóng gương, khung nhôm định hình, bản lề giảm chấn","Tủ bếp hiện đại chống ẩm, dễ vệ sinh","tu bep acrylic bong chong am hien dai"),
 ("Đèn thả bàn ăn 3 bóng đồng","DM03","TH04",5900000,4700000,"lamp",13,134,True,True,"Chụp đồng thau đánh bóng, dây treo điều chỉnh độ cao","Đèn thả chiếu điểm bàn ăn sang trọng","den tha ban an dong sang trong"),
 ("Bộ đồ ăn gốm sứ Bát Tràng 24 món","DM03","TH01",3900000,0,"table",18,221,True,True,"Gốm sứ Bát Tràng tráng men ngọc, an toàn thực phẩm","Bộ bát đĩa dùng hằng ngày và tiếp khách","bo do an gom su bat trang tiep khach"),
 ("Bàn đảo bếp chữ L tiện ích","DM03","TH03",21900000,18900000,"table",5,73,False,False,"Mặt đá nhân tạo chống xước, khung thép hộp sơn tĩnh điện","Đảo bếp kết hợp bàn ăn nhanh cho gia đình trẻ","ban dao bep chu l tien ich"),
 ("Ghế ăn không tay Scandinavian","DM03","TH02",2800000,2200000,"chair",27,167,False,True,"Chân gỗ sồi, mặt ngồi uốn cong bọc nỉ","Ghế ăn nhẹ nhàng xếp gọn tiết kiệm diện tích","ghe an scandinavian xep gon nhe nhang"),
 ("Kệ gia vị treo tường inox 304","DM03","TH03",1500000,0,"shelf",33,64,False,False,"Inox 304 không gỉ, giá treo 2 tầng","Sắp xếp gia vị bếp gọn, dễ lau chùi","ke gia vi treo tuong bep gon gang"),
 ("Máy hút mùi âm tủ hiện đại","DM03","TH04",7900000,6500000,"table",10,58,False,False,"Thân thép kính cường lực, hút 700m3/h êm <45dB","Khử mùi nấu ăn cho bếp mở hiện đại","may hut mui bep mo hien dai em"),
 ("Bàn làm việc chữ U cho 2 người","DM04","TH03",11900000,9900000,"table",8,98,False,True,"Mặt gỗ sồi dày 3cm, khung thép chữ U chịu tải lớn","Bàn làm việc đôi cho vợ chồng/văn phòng nhỏ","ban lam viec chu u 2 nguoi van phong"),
 ("Giá đỡ màn hình đôi bằng nhôm","DM04","TH01",2400000,1900000,"shelf",25,186,True,True,"Hợp kim nhôm hàng không, khớp xoay linh hoạt 360 độ","Gắn 2 màn hình tăng năng suất làm việc","gia do man hinh doi nhom nang suat"),
 ("Tủ hồ sơ di động 3 ngăn kéo","DM04","TH02",4500000,0,"shelf",17,71,False,False,"Thép sơn tĩnh điện, bánh xe khóa 360 độ","Tủ tài liệu bên cạnh bàn làm việc","tu ho so di dong ke ban lam viec"),
 ("Đèn bàn học chống cận LED","DM04","TH01",1800000,1400000,"lamp",29,254,True,True,"Cánh tay gập kim loại, LED 5 mức sáng bảo vệ mắt","Đèn học cho học sinh, sinh viên","den ban hoc chong can led bao ve mat"),
 ("Ghế xoay da PU lưng lưới","DM04","TH04",6900000,5500000,"chair",12,207,True,True,"Lưng lưới thoáng khí, piston nâng hạ class 4","Ghế văn phòng êm cho 8 giờ làm việc","ghe xoay van phong luoi thoang khi"),
 ("Bàn phụ laptop đầu giường sofa","DM04","TH02",2900000,2300000,"table",20,115,False,False,"Mặt gỗ MDF vân óc chó, chân chữ C trượt gầm sofa","Bàn laptop di động tiện lợi tại giường/sofa","ban phu laptop dau giuong sofa di dong"),
 ("Bảng ghi chú treo tường nam châm","DM04","TH03",1200000,0,"shelf",36,49,False,False,"Mặt bảng từ tính viết được, khung nhôm mỏng","Lên kế hoạch và ghi chú hằng ngày","bang ghi chu treo tuong len ke hoach"),
 ("Cây cảnh giả Monstera kèm chậu","DM05","TH02",3200000,2600000,"lamp",15,238,True,True,"Lá vải silk cao cấp, thân uốn tự nhiên, chậu xi măng","Cây trang trí góc phòng tạo mảng xanh sống động","cay canh gia monstera trang tri goc phong"),
 ("Tranh canvas trừu tượng bắc Âu","DM05","TH04",3600000,2900000,"shelf",18,146,False,True,"Vải canvas in UV chống phai, khung gỗ thông","Tranh treo phòng khách/tủ điểm nhấn màu sắc","tranh canvas truong phai bac au treo tuong"),
 ("Gương toàn thân viền gỗ tròn","DM05","TH01",5200000,4100000,"shelf",11,229,True,True,"Gương cường lực an toàn, khung gỗ sồi tự nhiên","Gương soi toàn thân cho phòng ngủ/phòng thay đồ","guong toan than tron go phong ngu"),
 ("Đồng hồ treo tường tối giản","DM05","TH02",1700000,0,"lamp",26,88,False,False,"Mặt kính chống xước, máy quartz Đức im lặng","Đồng hồ trang trí hành lang phòng khách","dong ho treo tuong toi gian im lang"),
 ("Lọ hoa gốm thủ công Wabi Sabi","DM05","TH04",1400000,1100000,"lamp",31,172,False,True,"Gốm nung tay men mát, bề mặt thô mộc","Bình cắm hoa decor bàn trà/bàn ăn","lo hoa gom wabi sabi ban tra decor"),
 ("Bộ khung ảnh gia đình 9 ô","DM05","TH03",1900000,1500000,"shelf",23,95,False,False,"Gỗ thông tự nhiên, kính acrylic chống vỡ","Trưng ảnh kỷ niệm thành gallery tường","khung anh gia dinh gallery tuong"),
 ("Nến thơm sáp đậu nành handmade","DM05","TH01",650000,520000,"lamp",40,312,True,True,"Sáp đậu nành 100%, tinh dầu quế gỗ đàn hương","Nến thơm thư giãn phòng ngủ/phòng tắm","nen thom sap dau nanh thu gian"),
]
existing={p['MaSP'] for p in seed['products']}
n0=len(seed['products'])
for i,row in enumerate(NEW, start=15):
    name,dm,th,goc,km,shape,stock,sold,feat,best,comp,use,kw=row
    c1,c2,_=PAL[dm]
    code=f"SP{i:03d}"
    if code in existing: continue
    main=svg(code.lower(),name,brands[th]['TenTH'],c1,c2,shape)
    a2=svg(code.lower()+'-2',name+' — góc nghiêng','Chi tiết chất liệu',c2,c1,shape)
    a3=svg(code.lower()+'-3',name+' — phối cảnh','Không gian sử dụng',c1,c2,shape)
    seed['products'].append({
      "MaSP":code,"TenSP":name,"MaDM":dm,"MaTH":th,"TenDM":cats[dm]['TenDM'],"TenTH":brands[th]['TenTH'],
      "GiaGoc":goc,"GiaKhuyenMai":(km or None),"DanhSachHinhAnh":[main,a2,a3],
      "ThanhPhan":comp,"CongDung":use,"MoTaChiTiet":f"{name}: kích thước tham khảo liên hệ HZ để xác nhận trước đặt; bảo hành khung 5 năm, phụ kiện 12 tháng; vệ sinh bằng khăn mềm ẩm.",
      "TonKho":stock,"LuotBan":sold,"LaNoiBat":feat,"LaBanChay":best,"TrangThai":"Hoạt động",
      "MauSac":["Gỗ óc chó","Gỗ sồi tự nhiên"],"NgayThem":f"2026-{(i%12)+1:02d}-{(i%27)+1:02d}",
      "TuKhoa":kw,
      "MoTaNgan":use,
    })
# backfill tags/desc for old products
for pr in seed['products']:
    if 'TuKhoa' not in pr:
        pr['TuKhoa']=f"{pr['TenSP'].lower()} {pr.get('TenDM','')} {pr.get('TenTH','')} {pr.get('ThanhPhan','')[:60]}"
    if 'MoTaNgan' not in pr:
        pr['MoTaNgan']=pr.get('CongDung','')[:110]

json.dump(seed, open(p('data','seed.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=2)
json.dump(seed['products'], open(p('data','products.json'),'w',encoding='utf-8'), ensure_ascii=False, indent=2)
open(p('js','seed-data.js'),'w',encoding='utf-8').write('window.HZ_SEED='+json.dumps(seed,ensure_ascii=False)+';\n')
from collections import Counter
print('total', len(seed['products']), 'added', len(seed['products'])-n0)
print(Counter(x['MaDM'] for x in seed['products']))
