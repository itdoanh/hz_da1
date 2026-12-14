from pathlib import Path
root=Path(r'C:\code\hz')
for f in list(root.glob('*.html'))+list((root/'Templates').glob('*.dwt')):
    t=f.read_text(encoding='utf-8');u=t.replace('hz-brain.js?v=16','hz-brain.js?v=17')
    if u!=t:f.write_text(u,encoding='utf-8')
note="""
### v6.2 — kế thừa ngữ cảnh sản phẩm đang xem
- `HZBrain.answer(msg,{currentId})` (chat tự lấy `?id=` trên `product-detail.html`) giờ đọc sản phẩm hiện tại: nếu câu không nêu rõ sub-type/phòng thì kế thừa từ SP đó. "tìm các bàn trong tầm giá" khi đang xem **Bàn làm việc Arren (SP001)** → trả đúng 4 **bàn làm việc** cùng ngành, thay vì bàn trang điểm.
- "trong tầm giá / cùng tầm" không có số → hiểu là khoảng ±40% quanh giá SP đang xem (SP001 ≈ 4.9 triệu) và nói rõ trong câu trả lời.
- Nếu người dùng nêu sub-type rõ ("bàn trang điểm", "bàn ăn", "sofa góc"), Brain ưu tiên ý người dùng, không kế thừa — kèm map phòng đúng (DM02/DM03).
- Thêm `productSubtype()` (lam-viec/trang-diem/an/goc/bang/...) dùng cho cả xếp hạng lẫn intent "tốt nhất".
"""
for rel in ['.cursor/skills/hz-light-ai/SKILL.md','.github/skills/hz-light-ai/SKILL.md','docs/11-ai-chat-sieu-nhe.md']:
    p=root/rel
    if p.exists() and 'v6.2 — kế thừa ngữ cảnh' not in p.read_text(encoding='utf-8'):
        p.write_text(p.read_text(encoding='utf-8').rstrip()+'\n'+note,encoding='utf-8')
print('bumped v17 + docs')
