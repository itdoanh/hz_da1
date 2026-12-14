from pathlib import Path
root = Path(r'C:\code\hz')
addition = """
## Cập nhật v6 — HZ Brain (lớp suy luận lai, on-device)
- Module mới `js/hz-brain.js` (`window.HZBrain`) được nạp **trước** `js/hz-ai.js` trên 10 trang + 2 `.dwt`. `HZAI.answerCustomer` gọi Brain trước; nếu Brain trả `null` mới rơi về engine rule/TF-IDF cũ. `answerAdmin` giữ nguyên.
- Năng lực: parser ràng buộc (loại/phòng/ngân sách/chất liệu/màu/số chỗ), **sofa ngồi ≠ bàn sofa** (hard type fit), xử lý phủ định ("không lấy bàn"), nhớ ngữ cảnh nhiều lượt ("cái đó rẻ hơn"), xếp hạng lai = cosine TF-IDF + độ khớp ràng buộc + tín hiệu thật (LuotBan/LaBanChay/LaNoiBat/TonKho) + cá nhân hoá HZReco, giải thích ngắn các điều kiện đã hiểu.
- FAQ đa chủ đề: "phí ship và bảo hành thế nào?" trả **cả hai** (`HZ_AI_CORPUS.faq`), không bị intent đơn chặn.
- Catalog 148 SP thật (thêm 20 sofa ngồi SP129–SP148), `STORE_KEY=hz_store_v5`; seed/corpus/vector index phải đồng bộ (`data/seed.json` → `js/seed-data.js`, `scripts/train-max.py`, `scripts/build-vector-index.py`).
- Test tối thiểu mới: sofa dưới 20tr chỉ trả sofa ngồi; bàn sofa vẫn trả bàn; "sofa không phải bàn sofa"; "cái đó rẻ hơn" kế thừa ngữ cảnh; ship+bảo hành; chào/cảm ơn/sản phẩm này không bị hiểu nhầm là "bàn".
- Khi đổi `hz-brain.js` / `hz-ai.js` / corpus: bump `?v=` trên 10 HTML + 2 `.dwt` (hiện v13 cho AI, v14 cho brain).
"""
for rel in ['.cursor/skills/hz-light-ai/SKILL.md', '.github/skills/hz-light-ai/SKILL.md']:
    p = root / rel
    if p.exists():
        t = p.read_text(encoding='utf-8')
        if 'Cập nhật v6 — HZ Brain' not in t:
            p.write_text(t.rstrip() + '\n' + addition, encoding='utf-8')
            print('updated', rel)

doc = root / 'docs/11-ai-chat-sieu-nhe.md'
t = doc.read_text(encoding='utf-8')
sec = """
## 10. Nâng cấp v6 — HZ Brain: suy luận lai trên trình duyệt
`js/hz-brain.js` là lớp "bộ não" mới, chạy trước `js/hz-ai.js` trong `HZAI.answerCustomer` (Admin AI giữ nguyên). Mục tiêu: cùng dữ liệu sản phẩm thật nhưng hiểu sâu hơn, bớt đoán từ khoá đơn lẻ.

**Kiến trúc**
1. `HZBrain.parse`: bóc tách ràng buộc từ câu tự nhiên — loại sản phẩm, không gian, ngân sách, chất liệu, màu sắc, phủ định ("không lấy bàn trà"); bỏ dấu/đồng nghĩa/teencode.
2. Bộ nhớ phiên: lưu intent, loại/phòng/ngân sách và danh sách sản phẩm vừa gợi ý. Câu tiếp theo như "cái đó rẻ hơn" kế thừa ngữ cảnh, thu ngân sách còn 80%.
3. `HZBrain.rank`: điểm = 2.4 × độ khớp loại (sofa ≠ bàn sofa là 0/1 cứng) + 0.9 × khớp phòng + 1.6 × khớp ngân sách + 0.5 × chất liệu + 0.3 × màu + 1.4 × cosine TF-IDF + tín hiệu bán chạy/nổi bật/tồn kho + cá nhân hoá theo danh mục hay xem (`HZReco`).
4. `HZBrain.answer`: FAQ nhiều chủ đề gộp đủ câu trả lời; mua hàng trả kèm giải thích "Mình hiểu bạn cần …" và chips tiếp theo (so sánh, rẻ hơn, sofa góc).

**Khóa cứng vẫn giữ**: JavaScript ES6+ thuần, localStorage, không API/framework; chỉ đọc dữ liệu thật từ `HZStore`/`HZ_AI_CORPUS`, không bịa giá/tồn. `HZAI` vẫn là API công khai cho chat/Admin/video nên không phá tương thích.

**Kiểm chứng**: 13 câu khách trên Chromium — sofa phòng khách dưới 20 triệu trả 4 sofa ngồi có ảnh thật; bàn sofa vẫn trả bàn; "sofa không phải bàn sofa" trả sofa; "phí ship và bảo hành thế nào?" trả cả 2 nội dung; follow-up "cái đó rẻ hơn" giữ ngữ cảnh giường; chào/cảm ơn/sản phẩm này không bị nhầm thành "bàn". Không có lỗi console.
"""
if 'HZ Brain: suy luận lai' not in t:
    doc.write_text(t.rstrip() + '\n' + sec, encoding='utf-8')
    print('docs updated')
