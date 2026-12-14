from pathlib import Path
root = Path(r'C:\code\hz')
for f in list(root.glob('*.html')) + list((root / 'Templates').glob('*.dwt')):
    t = f.read_text(encoding='utf-8')
    u = t.replace('hz-brain.js?v=14', 'hz-brain.js?v=16')
    if u != t:
        f.write_text(u, encoding='utf-8')
print('brain bumped to v16')

note = """
### v6.1 — sửa intent "tốt nhất" và "so sánh"
- `tư vấn cho tôi giường tốt nhất` / `giường tốt nhất`: Brain nhận diện `best`. Có "cho tôi/tư vấn/gợi ý" + `HZReco` ≥2 events → cá nhân hoá; ngược lại → best-seller theo LuotBan/LaBanChay/LaNoiBat. Vẫn lọc theo loại/phòng đã hiểu.
- `so sánh giường gỗ mori base và giường gỗ Qulnn`: Brain nhận diện `compare`, resolve tên sản phẩm bằng fuzzy token/edit distance (sửa lỗi chính tả "Qulnn" → "Quinn"), trả bảng đối chiếu giá/chất liệu/công dụng/tồn kho/lượt bán + kết luận nhanh. Không còn rơi về câu "Bạn gửi mã 2 sản phẩm…".
- `remember()` chịu được kết quả không có `constraints` (FAQ/compare) — trước đây lỗi này làmBrain throw và fallback về engine cũ.
"""
for rel in ['.cursor/skills/hz-light-ai/SKILL.md','.github/skills/hz-light-ai/SKILL.md']:
    p=root/rel
    if p.exists() and 'v6.1 — sửa intent' not in p.read_text(encoding='utf-8'):
        p.write_text(p.read_text(encoding='utf-8').rstrip()+'\n'+note, encoding='utf-8')
doc=root/'docs/11-ai-chat-sieu-nhe.md'
t=doc.read_text(encoding='utf-8')
if 'v6.1 — sửa intent' not in t:
    doc.write_text(t.rstrip()+'\n'+note, encoding='utf-8')
print('docs updated')
