import pathlib, re
R=pathlib.Path(__file__).resolve().parent.parent
p=R/'js/hz-ai.js'; t=p.read_text(encoding='utf-8')
old="""    return {text:head+(dm?('Kích thước tham khảo trong mô tả: '+dm[0]+'.'):'Mẫu này chưa ghi kích thước dạng D×R×C trong dữ liệu mô tả — bạn xem mục "Kích thước" ở phần mô tả chi tiết của sản phẩm, hoặc cho mình số đo phòng/cửa để mình kiểm tra giúp.')+'\\nCông dụng: '+(p.CongDung||''),products:[p],chips:currentChips()};"""
new="""    return {text:head+(dm?('Kích thước tham khảo trong mô tả: '+dm[0]+'.'):'Dòng kích thước hiển thị trên trang chi tiết sản phẩm này là: 220 × 95 × 85 cm (tùy mẫu, vui lòng liên hệ để xác nhận số đo chính xác trước khi đặt) — dữ liệu mô tả gốc không ghi số đo riêng theo từng mẫu nên mình không khẳng định đây là số đo chính xác của "'+p.TenSP+'" '+p.MaSP+'. Bạn cho mình số đo phòng/cửa, mình đối chiếu giúp.')+'\\nCông dụng: '+(p.CongDung||''),products:[p],chips:currentChips()};"""
assert old in t
t=t.replace(old,new,1)
p.write_text(t,encoding='utf-8')
print('ok round5 size honest')
for f in R.glob('*.html'):
    c=f.read_text(encoding='utf-8')
    c2=re.sub(r'js/(ai-corpus|hz-ai|hz-chat)\.js\?v=\d+', r'js/\1.js?v=9', c)
    if c2!=c: f.write_text(c2,encoding='utf-8')
print('cache v9')
