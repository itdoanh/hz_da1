from pathlib import Path
p = Path(r'C:\code\hz\js\hz-brain.js')
s = p.read_text(encoding='utf-8')
# nicer Vietnamese type labels reused in both lead and best head
anchor = 'function price(p){return p.GiaKhuyenMai||p.GiaGoc||0;}'
helper = """function typeLabel(t){return ({sofa:'sofa ngồi','ban-sofa':'bàn sofa/bàn trà',ban:'bàn',
  'ban-an':'bàn ăn','ghe-an':'ghế ăn',ghe:'ghế',giuong:'giường',tu:'tủ',ke:'kệ',den:'đèn',decor:'đồ trang trí',nem:'nệm'})[t]||t||'sản phẩm';}
"""
assert anchor in s
s = s.replace(anchor, helper + anchor, 1)
s = s.replace("if(c.type)bits.push(c.type==='sofa'?'sofa ngồi':(c.type==='ban-sofa'?'bàn sofa/bàn trà':c.type==='ban-an'?'bàn ăn':c.type==='ghe-an'?'ghế ăn':c.type));",
              "if(c.type)bits.push(typeLabel(c.type));", 1)
s = s.replace("'Mình học từ '+insight().events+' lượt bạn xem/tìm/thêm giỏ trên thiết bị này — đây là mẫu '+c.type+' phù hợp nhất với bạn:'",
              "'Mình học từ '+insight().events+' lượt bạn xem/tìm/thêm giỏ trên thiết bị này — đây là mẫu '+typeLabel(c.type)+' phù hợp nhất với bạn:'", 1)
s = s.replace("'Đây là các mẫu '+c.type+' bán chạy/nổi bật nhất hiện tại:'",
              "'Đây là các mẫu '+typeLabel(c.type)+' bán chạy/nổi bật nhất hiện tại:'", 1)
p.write_text(s, encoding='utf-8')
print('labels polished')
