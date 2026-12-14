import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
p=R/'js/hz-ai.js'; t=p.read_text(encoding='utf-8')

old_color = """  if(/\\bmau\\b|mau sac|co mau/.test(n)&&/mau/.test(n)&&!/mau gi tot nhat$/.test(n)){
    var cs0=searchProducts(msg,4);
    if(cs0.results.length)return {text:'Mình lọc theo màu/chất liệu bạn nhắc:',products:cs0.results.map(function(r){return r.product;}),chips:suggestChips()};
  }"""
new_color = """  if(/ban la ai|la may tinh|chatbot|co phai nguoi|ai ho tro vay/.test(n)){
    return {text:'Mình là trợ lý AI siêu nhẹ của Nội thất HZ, chạy ngay trên trình duyệt của bạn — phân tích nhu cầu và dữ liệu 153 sản phẩm để gợi ý đúng, không cần chờ tư vấn viên.',products:[],chips:suggestChips()};
  }
  if(/hang loi|san pham hong|loi roi|giao sai|giao nham|doi hang bi loi|nhan hang bi tre|giao hang cham/.test(n)){
    return {text:'Mình rất tiếc về trải nghiệm này. Bạn cho HZ mã đơn HZ-… và mô tả lỗi, HZ xử lý đổi trả theo chính sách 7 ngày lỗi nhà sản xuất. Hotline 1900 1234 hỗ trợ trực tiếp nhanh nhất.',products:[],chips:suggestChips()};
  }
  if(/mau moi|hang moi|moi ra|vua them|san pham moi/.test(n)){
    var fresh0=activeProds().slice().sort(function(a,b){return String(b.NgayThem||'').localeCompare(String(a.NgayThem||''))||String(b.MaSP).localeCompare(String(a.MaSP));});
    return {text:'Đây là các mẫu mới hơn trong danh mục hiện tại:',products:fresh0.slice(0,4),chips:suggestChips()};
  }
  if(/mau sac|co mau|nhieu mau|mau nau|mau trang|mau kem|mau ghi|mau den|mau be|mau xam|tong mau/.test(n)){
    var cs0=searchProducts(msg,4);
    if(cs0.results.length)return {text:'Mình lọc theo màu/chất liệu bạn nhắc:',products:cs0.results.map(function(r){return r.product;}),chips:suggestChips()};
  }"""
assert old_color in t, 'color block miss'
t=t.replace(old_color,new_color,1)
p.write_text(t,encoding='utf-8')
print('v3c ok')
