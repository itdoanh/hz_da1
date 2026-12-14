import json, os, html
ROOT=os.path.join(os.path.dirname(__file__),'..')
def p(*a): return os.path.join(ROOT,*a)
os.makedirs(p('data'),exist_ok=True)
for d in ['banners','products','brands','icons','about']:
    os.makedirs(p('assets','images',d),exist_ok=True)
cats=[
 {"MaDM":"DM01","TenDM":"Phòng khách","Slug":"phong-khach","MoTa":"Sofa, bàn trà, kệ tivi cho không gian tiếp khách ấm cúng.","HinhAnh":"assets/images/products/phong-khach.svg"},
 {"MaDM":"DM02","TenDM":"Phòng ngủ","Slug":"phong-ngu","MoTa":"Giường, tủ đầu giường, tủ quần áo thư giãn và riêng tư.","HinhAnh":"assets/images/products/phong-ngu.svg"},
 {"MaDM":"DM03","TenDM":"Phòng ăn","Slug":"phong-an","MoTa":"Bàn ăn, ghế ăn và tủ bếp cho bữa cơm gia đình.","HinhAnh":"assets/images/products/phong-an.svg"},
 {"MaDM":"DM04","TenDM":"Làm việc","Slug":"lam-viec","MoTa":"Bàn làm việc, ghế công thái học và kệ sách gọn gàng.","HinhAnh":"assets/images/products/lam-viec.svg"},
 {"MaDM":"DM05","TenDM":"Trang trí","Slug":"trang-tri","MoTa":"Đèn, tranh, thảm và phụ kiện tạo điểm nhấn không gian.","HinhAnh":"assets/images/products/trang-tri.svg"},
]
brands=[
 {"MaTH":"TH01","TenTH":"HZ Signature","Logo":"assets/images/brands/hz-signature.svg","QuocGia":"Việt Nam","MoTa":"Dòng nội thất chủ đạo của HZ, gỗ tự nhiên và hoàn thiện thủ công."},
 {"MaTH":"TH02","TenTH":"Nordic Craft","Logo":"assets/images/brands/nordic-craft.svg","QuocGia":"Đan Mạch","MoTa":"Phong cách Bắc Âu tối giản, đường nét mềm và vật liệu sáng màu."},
 {"MaTH":"TH03","TenTH":"WoodLine","Logo":"assets/images/brands/woodline.svg","QuocGia":"Việt Nam","MoTa":"Chuyên gỗ óc chó và gỗ sồi, bền bỉ với thời gian."},
 {"MaTH":"TH04","TenTH":"Atelier Home","Logo":"assets/images/brands/atelier-home.svg","QuocGia":"Ý","MoTa":"Thiết kế Ý đương đại, chú trọng tỉ lệ và chất liệu cao cấp."},
]
def svg(name,title,sub,c1,c2,shape='sofa'):
    shapes={
 'sofa':f'<rect x="180" y="330" width="640" height="180" rx="36" fill="rgba(255,255,255,.82)"/><rect x="150" y="250" width="180" height="240" rx="36" fill="rgba(255,255,255,.65)"/><rect x="670" y="250" width="180" height="240" rx="36" fill="rgba(255,255,255,.65)"/><rect x="250" y="300" width="200" height="120" rx="20" fill="{c1}"/><rect x="550" y="300" width="200" height="120" rx="20" fill="{c2}"/>',
 'bed':f'<rect x="140" y="340" width="720" height="150" rx="28" fill="rgba(255,255,255,.85)"/><rect x="140" y="250" width="720" height="110" rx="24" fill="rgba(255,255,255,.6)"/><rect x="170" y="270" width="240" height="70" rx="18" fill="#fff"/><rect x="450" y="270" width="240" height="70" rx="18" fill="#fff"/><rect x="120" y="220" width="760" height="50" rx="20" fill="{c1}"/>',
 'table':f'<rect x="170" y="300" width="660" height="36" rx="12" fill="{c1}"/><rect x="210" y="336" width="34" height="170" fill="{c2}"/><rect x="756" y="336" width="34" height="170" fill="{c2}"/><circle cx="360" cy="250" r="42" fill="#fff"/><circle cx="560" cy="250" r="42" fill="#fff"/><circle cx="700" cy="250" r="42" fill="#fff"/>',
 'chair':f'<path d="M330 500 L330 250 Q330 170 430 170 L560 170 Q650 170 650 260 L650 500 Z" fill="rgba(255,255,255,.8)"/><rect x="300" y="470" width="400" height="44" rx="16" fill="{c1}"/><rect x="330" y="514" width="30" height="130" fill="{c2}"/><rect x="640" y="514" width="30" height="130" fill="{c2}"/>',
 'lamp':f'<path d="M400 180 L600 180 L660 330 L340 330 Z" fill="rgba(255,255,255,.85)"/><rect x="488" y="330" width="24" height="220" fill="{c1}"/><ellipse cx="500" cy="570" rx="130" ry="26" fill="{c2}"/><circle cx="500" cy="350" r="18" fill="#FFD98A"/>',
 'shelf':f'<rect x="240" y="150" width="520" height="420" rx="14" fill="rgba(255,255,255,.75)"/><rect x="265" y="215" width="470" height="18" fill="{c1}"/><rect x="265" y="340" width="470" height="18" fill="{c1}"/><rect x="280" y="145" width="42" height="70" fill="{c2}"/><rect x="330" y="145" width="42" height="70" fill="#fff"/><rect x="640" y="270" width="42" height="70" fill="{c2}"/><rect x="690" y="270" width="42" height="70" fill="#fff"/>',
    }
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="1000" viewBox="0 0 1000 1000"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1000" height="1000" fill="url(#g)"/><circle cx="820" cy="150" r="180" fill="rgba(255,255,255,.18)"/><circle cx="120" cy="850" r="220" fill="rgba(0,0,0,.12)"/>{shapes.get(shape,'')}<text x="80" y="780" font-family="Arial" font-size="52" font-weight="bold" fill="#fff">{html.escape(title)}</text><text x="80" y="835" font-family="Arial" font-size="30" fill="rgba(255,255,255,.9)">{html.escape(sub)}</text><text x="80" y="925" font-family="Arial" font-size="24" fill="rgba(255,255,255,.75)">NỘI THẤT HZ • Ảnh mẫu minh họa</text></svg>'''
    open(p('assets','images','products',name+'.svg'),'w',encoding='utf-8').write(s)
    return f'assets/images/products/{name}.svg'
def banner(name,title,sub,c1,c2):
    s=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="720" viewBox="0 0 1920 720"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><rect width="1920" height="720" fill="url(#g)"/><rect x="1080" y="180" width="620" height="140" rx="24" fill="rgba(255,255,255,.75)"/><rect x="1120" y="340" width="540" height="120" rx="24" fill="rgba(255,255,255,.55)"/><rect x="100" y="230" width="760" height="300" rx="28" fill="rgba(0,0,0,.18)"/><text x="150" y="360" font-family="Arial" font-size="72" font-weight="bold" fill="#fff">{html.escape(title)}</text><text x="150" y="440" font-family="Arial" font-size="36" fill="#fff">{html.escape(sub)}</text></svg>'''
    open(p('assets','images','banners',name+'.svg'),'w',encoding='utf-8').write(s)
    return f'assets/images/banners/{name}.svg'
# category images
for slug,shape,c1,c2,t in [('phong-khach','sofa','#8A5A3B','#C87D55','Phòng khách'),('phong-ngu','bed','#6B7F6E','#A8BFA5','Phòng ngủ'),('phong-an','table','#9C6B46','#D9A066','Phòng ăn'),('lam-viec','shelf','#5C6B7A','#8FA3B8','Làm việc'),('trang-tri','lamp','#7A5C48','#D2A679','Trang trí')]:
    svg(slug,t,'Không gian HZ',c1,c2,shape)
for b in brands:
    name=b['Logo'].split('/')[-1][:-4]
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="640" height="200" viewBox="0 0 640 200"><rect width="640" height="200" rx="20" fill="#5C4033"/><text x="320" y="112" text-anchor="middle" font-family="Georgia" font-size="44" fill="#fff">{html.escape(b["TenTH"])}</text></svg>'
    open(p('assets','images','brands',name+'.svg'),'w',encoding='utf-8').write(s)
banner('hero-1','Không gian sống ấm áp','Sofa, gỗ tự nhiên và ưu đãi tới 30%','#5C4033','#C87D55')
banner('hero-2','Gỗ óc chó cao cấp','Bảo hành 5 năm • Giao lắp tận nhà','#3E2C22','#8A5A3B')
banner('promo-banner','SIÊU ƯU ĐÃI CUỐI NĂM','Giảm tới 30% + mã HZMA10 giảm thêm 10%','#7A3B2E','#C87D55')
banner('about-banner','Câu chuyện thương hiệu HZ','15 năm chế tác nội thất cho gia đình Việt','#4A3A30','#9C7B5C')
raw=[
 ("SP001","Sofa vải Heron 3 chỗ","DM01","TH01",28900000,19900000,"sofa","#8A5A3B","#C87D55",14,326,True,True),
 ("SP002","Bàn trà gỗ óc chó Oval","DM01","TH03",8900000,None,"table","#6F4E37","#A67B5B",22,214,True,False),
 ("SP003","Kệ tivi thấp WoodLine","DM01","TH03",12500000,9900000,"shelf","#5C4033","#9C7B5C",9,158,False,True),
 ("SP004","Giường gỗ sồi bọc nệm","DM02","TH01",32900000,25900000,"bed","#6B7F6E","#B5C9B0",11,289,True,True),
 ("SP005","Tủ đầu giường 2 ngăn","DM02","TH02",4900000,None,"bed","#7A8B6F","#C4B299",31,97,False,False),
 ("SP006","Bàn ăn 6 ghế Nordic","DM03","TH02",21900000,17900000,"table","#9C6B46","#D9A066",8,241,True,True),
 ("SP007","Ghế ăn bọc da Bellini","DM03","TH04",6500000,5200000,"chair","#7A4A35","#C87D55",26,176,False,True),
 ("SP008","Bàn làm việc gỗ tự nhiên","DM04","TH03",7900000,None,"table","#5C6B7A","#9C7B5B",18,203,True,False),
 ("SP009","Ghế công thái học Ergo","DM04","TH01",5900000,4700000,"chair","#4A4A4A","#8A8A8A",4,312,True,True),
 ("SP010","Kệ sách 5 tầng Montara","DM04","TH02",6800000,None,"shelf","#6F5B4A","#B08D6A",15,88,False,False),
 ("SP011","Đèn sàn vòm ánh vàng","DM05","TH04",3900000,2900000,"lamp","#8A6D3B","#D9A066",20,267,True,True),
 ("SP012","Đèn bàn gốm Japandi","DM05","TH02",1900000,None,"lamp","#A67B5B","#E3C9A8",35,74,False,False),
 ("SP013","Sofa góc chữ L Milano","DM01","TH04",45900000,36900000,"sofa","#4A5A6A","#8A9BA8",6,191,True,False),
 ("SP014","Tủ quần áo 3 cánh Walnut","DM02","TH03",18900000,15900000,"shelf","#6F4E37","#A67B5B",7,132,False,True),
]
products=[]
for code,name,dm,th,goc,km,shape,c1,c2,stock,sold,feat,best in raw:
    main=svg(code.lower(),name,'HZ Signature' if th=='TH01' else th,c1,c2,shape)
    alt=svg(code.lower()+'-2',name+' — góc nghiêng','Chi tiết chất liệu',c2,c1,shape)
    alt2=svg(code.lower()+'-3',name+' — phối cảnh phòng','Không gian sử dụng',c1,c2,shape)
    brand=next(b['TenTH'] for b in brands if b['MaTH']==th); cat=next(c['TenDM'] for c in cats if c['MaDM']==dm)
    products.append({"MaSP":code,"TenSP":name,"MaDM":dm,"MaTH":th,"TenDM":cat,"TenTH":brand,"GiaGoc":goc,"GiaKhuyenMai":km,
      "DanhSachHinhAnh":[main,alt,alt2],
      "ThanhPhan":"Khung gỗ tự nhiên hoàn thiện mờ cao cấp; bề mặt phủ lớp bảo vệ chống trầy, đệm/vải cao cấp theo đặc tả từng mẫu.",
      "CongDung":f"Dùng cho {cat.lower()}, phù hợp gia đình Việt; tiện nghi, dễ vệ sinh và phối với nhiều phong cách nội thất.",
      "MoTaChiTiet":f"Kích thước tham khảo theo mẫu {code}; bảo hành khung 5 năm, phụ kiện 12 tháng. Lau bằng khăn ẩm, tránh nắng gắt trực tiếp. Giao hàng và lắp đặt tận nhà khi mua tại HZ.",
      "TonKho":stock,"LuotBan":sold,"LaNoiBat":feat,"LaBanChay":best,"TrangThai":"Hoạt động","MauSac":["Gỗ óc chó","Gỗ sồi tự nhiên"],"NgayThem":f"2026-{(int(code[2:])%12)+1:02d}-15"})
promos=[
 {"MaKM":"KM01","TenChuongTrinh":"Giảm thêm 10% đơn từ 10 triệu","CodeGiamGia":"HZMA10","LoaiGiam":"percent","GiaTriGiam":10,"DonToiThieu":10000000,"DonToiDaGiam":3000000,"NgayBatDau":"2026-12-01","NgayKetThuc":"2026-12-31","MoTa":"Áp dụng toàn shop cho đơn từ 10.000.000đ."},
 {"MaKM":"KM02","TenChuongTrinh":"Giảm 500K đơn từ 5 triệu","CodeGiamGia":"WELCOME500","LoaiGiam":"fixed","GiaTriGiam":500000,"DonToiThieu":5000000,"DonToiDaGiam":500000,"NgayBatDau":"2026-12-01","NgayKetThuc":"2027-01-15","MoTa":"Quà tặng khách mua lần đầu."},
 {"MaKM":"KM03","TenChuongTrinh":"Freeship đơn từ 5 triệu","CodeGiamGia":"FREESHIP","LoaiGiam":"freeship","GiaTriGiam":0,"DonToiThieu":5000000,"DonToiDaGiam":0,"NgayBatDau":"2026-12-01","NgayKetThuc":"2026-12-31","MoTa":"Miễn phí vận chuyển cho đơn đạt ngưỡng."},
]
seed={"version":1,"categories":cats,"brands":brands,"products":products,"promotions":promos}
json.dump(seed,open(p('data','seed.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(cats,open(p('data','categories.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(brands,open(p('data','brands.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(products,open(p('data','products.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
json.dump(promos,open(p('data','promotions.json'),'w',encoding='utf-8'),ensure_ascii=False,indent=2)
print('seeded',len(products),'products, images ok')
