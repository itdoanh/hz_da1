---
name: hz-light-ai
description: AI siêu nhẹ chạy trên trình duyệt cho Nội thất HZ — chat khách hàng hỏi đáp/gợi ý sản phẩm và Admin AI phân tích quản trị. Dùng khi sửa js/hz-ai.js, js/hz-chat.js, corpus AI, proactive gợi ý, intent tiếng Việt.
---
# HZ Light AI (on-device)
## Nguồn sự thật
- Engine: `js/hz-ai.js` (`HZAI.answerCustomer/answerAdmin/proactive`), UI: `js/hz-chat.js`, corpus: `js/ai-corpus.js` ← `data/ai-corpus.json` (sinh bởi `scripts/train-ai-corpus.py`).
- Tài liệu: `docs/11-ai-chat-sieu-nhe.md`. Catalog 153 SP: `data/seed.json` (store key `hz_store_v3`).
## Quy tắc bắt buộc
1. "tốt nhất/phù hợp + cho tôi/với tôi" → personalized (HZReco). "tốt nhất/bán chạy" không có "cho tôi" → best-seller. Ngân sách + danh từ sản phẩm → vector + lọc giá, thắng intent 'cheap'.
2. Greeting/thanks chỉ khi câu ngắn (≤3/≤4 token) — tránh "bàn" (bạn) bị hiểu là chào. Phrase-boost chỉ áp dụng example ≥6 ký tự.
3. Trích ngân sách: "dưới X triệu/tr/k", "khoảng X", "từ X đến Y" → lọc theo giá khuyến mãi/gốc. Mọi tiền qua HZUI.money (ui.money), KHÔNG gọi U.money sai đối tượng.
4. Admin AI chỉ trả số từ HZStats.compute() thật; nhánh "nên nhập hàng" đặt TRƯỚC nhánh tồn kho chung. Không bịa doanh thu/đơn.
5. Proactive: events>10 (HZReco.insights) → badge + tự mở panel 1 lần/phiên; ≥3 → gợi ý nhẹ theo topCategory. Không spam lặp lại.
6. Mọi text người dùng/AI hiển thị phải qua HZUI.esc. Ghi recordSearch mỗi câu chat để học.
7. Đổi catalog/corpus phải chạy lại: `python scripts/train-ai-corpus.py` + `python scripts/build-vector-index.py` + bump STORE_KEY nếu seed đổi cấu trúc.
## Kiểm thử tối thiểu
`node --check js/hz-ai.js js/hz-chat.js js/ai-corpus.js`; test 7 câu khách (phù hợp với tôi/tốt nhất/sofa dưới 20tr/bàn ăn phòng nhỏ/phí ship/xin chào/cảm ơn) và 4 câu Admin (doanh thu/chờ xử lý/sắp hết hàng/nên nhập gì) trên browser thật; `python scripts/check-links.py`.
## Cập nhật v3 — huấn luyện đợt cuối
- Corpus 29 intent/223 mẫu/16 FAQ từ `scripts/train-final.py`. Engine có SYN/teencode, early routing (SP compare, stock-by-code, voucher, room, gift+budget), ngưỡng FAQ 0.55, guard small_room.
- Khi sửa AI phải test bộ câu ở skill `hz-system-review` mục 1.10; bump `?v=` trên 10 trang khi đổi hz-ai/ai-corpus/hz-chat.
## Cập nhật v4 — ngữ cảnh + truy hồi cấu trúc
- `answerCustomer(msg,{currentId})`: detail page truyền `?id=`; `wantsCurrentProduct/currentAnswer` trả giá/tồn/mô tả/chất liệu/màu/kích thước/công dụng/bảo hành/đánh giá/tương tự cho "sản phẩm này", nhớ `lastProduct` trong phiên.
- `structuredSearch`: lọc cứng loại (cụm 2 từ) → phòng DM → chất liệu → ngân sách, rồi mới xếp vector — câu sofa không còn trả đèn bàn/giường. Corpus thêm intent `current_product` + `structured_room_budget` (`scripts/train-final.py`).
- FAB SVG chat+sparkle, proactive chỉ badge không auto-open. Menu mega: top:100% + ::before bridge; search toggle chỉ mobile.

## Cập nhật v6 — HZ Brain (lớp suy luận lai, on-device)
- Module mới `js/hz-brain.js` (`window.HZBrain`) được nạp **trước** `js/hz-ai.js` trên 10 trang + 2 `.dwt`. `HZAI.answerCustomer` gọi Brain trước; nếu Brain trả `null` mới rơi về engine rule/TF-IDF cũ. `answerAdmin` giữ nguyên.
- Năng lực: parser ràng buộc (loại/phòng/ngân sách/chất liệu/màu/số chỗ), **sofa ngồi ≠ bàn sofa** (hard type fit), xử lý phủ định ("không lấy bàn"), nhớ ngữ cảnh nhiều lượt ("cái đó rẻ hơn"), xếp hạng lai = cosine TF-IDF + độ khớp ràng buộc + tín hiệu thật (LuotBan/LaBanChay/LaNoiBat/TonKho) + cá nhân hoá HZReco, giải thích ngắn các điều kiện đã hiểu.
- FAQ đa chủ đề: "phí ship và bảo hành thế nào?" trả **cả hai** (`HZ_AI_CORPUS.faq`), không bị intent đơn chặn.
- Catalog 148 SP thật (thêm 20 sofa ngồi SP129–SP148), `STORE_KEY=hz_store_v5`; seed/corpus/vector index phải đồng bộ (`data/seed.json` → `js/seed-data.js`, `scripts/train-max.py`, `scripts/build-vector-index.py`).
- Test tối thiểu mới: sofa dưới 20tr chỉ trả sofa ngồi; bàn sofa vẫn trả bàn; "sofa không phải bàn sofa"; "cái đó rẻ hơn" kế thừa ngữ cảnh; ship+bảo hành; chào/cảm ơn/sản phẩm này không bị hiểu nhầm là "bàn".
- Khi đổi `hz-brain.js` / `hz-ai.js` / corpus: bump `?v=` trên 10 HTML + 2 `.dwt` (hiện v13 cho AI, v14 cho brain).

### v6.1 — sửa intent "tốt nhất" và "so sánh"
- `tư vấn cho tôi giường tốt nhất` / `giường tốt nhất`: Brain nhận diện `best`. Có "cho tôi/tư vấn/gợi ý" + `HZReco` ≥2 events → cá nhân hoá; ngược lại → best-seller theo LuotBan/LaBanChay/LaNoiBat. Vẫn lọc theo loại/phòng đã hiểu.
- `so sánh giường gỗ mori base và giường gỗ Qulnn`: Brain nhận diện `compare`, resolve tên sản phẩm bằng fuzzy token/edit distance (sửa lỗi chính tả "Qulnn" → "Quinn"), trả bảng đối chiếu giá/chất liệu/công dụng/tồn kho/lượt bán + kết luận nhanh. Không còn rơi về câu "Bạn gửi mã 2 sản phẩm…".
- `remember()` chịu được kết quả không có `constraints` (FAQ/compare) — trước đây lỗi này làmBrain throw và fallback về engine cũ.

### v6.2 — kế thừa ngữ cảnh sản phẩm đang xem
- `HZBrain.answer(msg,{currentId})` (chat tự lấy `?id=` trên `product-detail.html`) giờ đọc sản phẩm hiện tại: nếu câu không nêu rõ sub-type/phòng thì kế thừa từ SP đó. "tìm các bàn trong tầm giá" khi đang xem **Bàn làm việc Arren (SP001)** → trả đúng 4 **bàn làm việc** cùng ngành, thay vì bàn trang điểm.
- "trong tầm giá / cùng tầm" không có số → hiểu là khoảng ±40% quanh giá SP đang xem (SP001 ≈ 4.9 triệu) và nói rõ trong câu trả lời.
- Nếu người dùng nêu sub-type rõ ("bàn trang điểm", "bàn ăn", "sofa góc"), Brain ưu tiên ý người dùng, không kế thừa — kèm map phòng đúng (DM02/DM03).
- Thêm `productSubtype()` (lam-viec/trang-diem/an/goc/bang/...) dùng cho cả xếp hạng lẫn intent "tốt nhất".

### v7 — Chat blocks: so sánh/biểu đồ/thông số trình bày giàu định dạng
- `HZBrain` trả thêm `blocks` (cấu trúc, không phải HTML): `compare` (bảng 7 tiêu chí, tự đánh dấu ô tốt hơn), `chart` (bar chart thuần CSS, có `aria-label`), `metrics` (thẻ KPI), `specs` (lưới thông số), `insight` (callout kết luận).
- `js/hz-chat.js` có `renderBlocks()` render an toàn (mọi text qua `U.esc`), bỏ thẻ sản phẩm trùng khi đã có bảng so sánh. Admin AI inline log cũng render blocks (KPI + biểu đồ 7 ngày/danh mục từ `HZStats.compute()`, không bịa số).
- CSS trong `css/pages.css` chỉ dùng design tokens (màu/thụng/khoảng cách 8px), responsive 375px: bảng cuộn ngang trong panel, không tràn trang; focus/hover rõ.
- Cache: `pages.css?v=9`, `hz-brain.js?v=18`, `hz-chat.js?v=12`, `hz-ai.js?v=16` trên 10 HTML + 2 `.dwt`.
