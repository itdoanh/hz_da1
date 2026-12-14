# 11 — AI Chat siêu nhẹ trên trình duyệt (HZ Light AI)

## 1. Mô hình "siêu nhẹ" — chạy 100% trên máy khách
Không server ML, không gọi API ngoài. Toàn bộ suy luận chạy trong trình duyệt bằng JavaScript thuần:
- **Phân loại ý định (intent):** TF-IDF/overlap token trên kho câu mẫu tiếng Việt đã "huấn luyện" (sinh bằng `scripts/train-ai-corpus.py` → `data/ai-corpus.json` + `js/ai-corpus.js`): 15 intent, 8 FAQ. Bỏ dấu tiếng Việt nên "ghe an", "ghế ăn" đều hiểu.
- **Truy vấn sản phẩm (retrieval):** cosine TF-IDF trên `HZVector` (153 sản phẩm), lọc thêm ngân sách trích từ câu ("dưới 20 triệu", "khoảng 10 triệu", "từ X đến Y triệu/tr/k").
- **Cá nhân hoá:** `HZReco` (hồ sơ hành vi xem/tìm/thêm giỏ/mua, suy giảm theo thời gian). Phân biệt rõ: "tốt nhất **cho tôi**" → cá nhân hoá; "tốt nhất / bán chạy" (không có "cho tôi") → best-seller toàn cục.
- **Trả lời Admin:** suy luận trực tiếp từ `HZStats.compute()` (doanh thu, tồn kho, đơn chờ, top bán, xu hướng tìm kiếm, index vector). Không bịa số.

## 2. Dữ liệu học (tiếng Việt, tự nạp)
| Nguồn | Nội dung |
|---|---|
| `data/seed.json` (153 SP) | 100 sản phẩm mới thuộc đủ loại (20 SP/danh mục mới): sofa góc, giường tầng, bàn kéo dài, ghế gaming, tranh, đèn... mỗi SP có chất liệu/công dụng/từ khoá tiếng Việt không dấu + có dấu |
| `data/ai-corpus.json` | FAQ ship/bảo hành/thanh toán/đơn/đổi trả/giá/tư vấn + ví dụ intent + văn bản corpus của 153 SP |
| `data/vector-index.json` | Index TF-IDF tĩnh đối chứng (153 docs, vocab 564) |

Chạy lại khi đổi catalog: `python scripts/train-ai-corpus.py` rồi `python scripts/build-vector-index.py`. Trên web, index tự nạp khi danh mục đổi (hàm băm) — không cần reload.

## 3. Chat khách hàng (`js/hz-chat.js` + `js/hz-ai.js`)
- Nút 💬 nổi ở **mọi trang** (10/10 trang đã gắn script), panel chat có thẻ sản phẩm bấm được, chips gợi ý, hiệu ứng "đang phân tích".
- Chip mặc định: "Tìm những sản phẩm phù hợp với tôi", "Tìm những sản phẩm tốt", "Sản phẩm đang giảm giá", "Tôi cần sofa dưới 20 triệu", "Phí ship/bảo hành?".
- **Chủ động (proactive):** khi khách đã xem/thêm giỏ **>10 sự kiện** (`HZReco.insights().events`), hệ thống bật badge "!" và tự mở panel với tin nhắn: *"Bạn đã xem/tìm kiếm hơn 10 sản phẩm — mình có thể gợi ý chuẩn hơn…"* kèm 2 chips trên. Từ ≥3 sự kiện thì gợi ý nhẹ theo danh mục hay xem.
- Mọi câu hỏi được ghi vào hành vi (`recordSearch`) → AI càng hiểu khách ở các lần sau.

## 4. Admin AI
- Ô chat 💬 ở pane **Thống kê & Tìm kiếm** (`#hz-admin-ai-box`, chỉ hiện khi đã đăng nhập) + nút FAB đổi nhãn "AI Quản trị".
- Hỏi được: doanh thu/AOV theo danh mục, đơn chờ xử lý, sắp hết hàng (tồn ≤5), top bán chạy, xu hướng tìm kiếm + trạng thái index, "nên nhập hàng gì?" (ưu tiên nhập gấp + danh mục dẫn doanh thu + đơn chờ).
- Số liệu tính live từ dữ liệu thật mỗi lần hỏi — thêm đơn ở khách là Admin AI thấy ngay.

## 5. Hạn chế trung thực
- Đây là **mô hình luật + học thống kê nhẹ**, không phải LLM sinh văn tự do: câu ngoài mẫu sẽ được truy vấn vector gần nhất hoặc gợi ý nói rõ nhu cầu. Đúng mức đồ án tĩnh, chạy offline, không tốn chi phí API.
- Hành vi học lưu trên thiết bị (localStorage), không đồng bộ đa thiết bị.
- Muốn nâng cấp thật: thay `HZAI.answerCustomer` bằng lời gọi API LLM nhưng vẫn giữ tầng retrieval hiện tại làm grounding sản phẩm (giảm ảo giác giá/tồn kho).

## 6. Kiểm thử đã làm trên trình duyệt thật
7 câu khách (phù hợp với tôi / tốt nhất / sofa dưới 20tr / bàn ăn phòng nhỏ / phí ship / xin chào / cảm ơn) đều đúng intent + đúng sản phẩm; proactive bật sau 12 lượt xem; Admin AI trả đúng doanh thu 26.810.000₫, đơn chờ, sắp hết hàng, top bán, đề xuất nhập hàng. `node --check` sạch, link checker không hỏng, đúng 1 H1/trang.

## 7. Huấn luyện đợt cuối v3 (đồng bộ toàn hệ thống)
- Corpus v3: **29 intent, 223 câu mẫu, 16 FAQ** (sinh bởi `scripts/train-final.py` → `data/ai-corpus.json` + `js/ai-corpus.js`): thêm voucher, lắp đặt, tồn kho theo mã SP, kích thước, quà tặng, mẫu mới, vệ sinh, màu sắc, so sánh 2 SP, khiếu nại, giới thiệu AI, giờ mở cửa, phòng theo không gian.
- Engine `js/hz-ai.js` v3 (`hzai-v3-final-153sp`): token mở rộng đồng nghĩa/teencode (bn, dc, SYN map) dùng cho cả intent lẫn truy vấn vector; định tuyến sớm không mơ hồ (so sánh SP, tồn kho theo mã, mã giảm giá, phòng khách/ngủ/ăn/làm việc, quà tặng có ngân sách, giá "bn tiền"); `small_room` bắt buộc có từ nhỏ/hẹp/mini; ngưỡng FAQ nâng lên 0.55.
- Vector text bổ sung `MauSac` để câu hỏi màu sắc truy hồi đúng.
- Đã kiểm chứng trên trình duyệt thật 20 câu khách: tồn kho SP001/SP055, so sánh SP001/SP009, phòng khách, quà tân gia dưới 2 triệu, mã giảm giá, hàng lỗi, mẫu mới đều đúng intent. Admin AI kiểm qua `admin.html` sau đăng nhập (cần `HZStats`).
- Review toàn hệ thống: xem skill `hz-system-review`.

## 8. Cập nhật v4 — ngữ cảnh sản phẩm đang xem + truy hồi cấu trúc
- `HZAI.answerCustomer(msg, {currentId})`: `js/hz-chat.js` tự lấy `?id=SPxxx` ở `product-detail.html`, hiện lời chào nhận diện sản phẩm + chips riêng (giá/mô tả/chất liệu/tồn kho/tương tự). Engine trả lời theo khía cạnh: giá, tồn kho, mô tả chi tiết, chất liệu/thành phần, màu sắc, kích thước, công dụng, bảo hành, đánh giá (theo lượt bán/tín hiệu thật, nói rõ chưa có review văn bản), tương tự (HZVector.similar). Hỏi "sản phẩm này/cái này" ở bất kỳ trang nào dùng sản phẩm nhắc gần nhất trong phiên (`lastProduct`).
- Truy hồi cấu trúc `structuredSearch`: bóc loại sản phẩm (cụm 2 từ trước, vd "bàn ăn", "đèn bàn") + phòng (DM) + chất liệu + ngân sách rồi lọc cứng theo thứ tự đó, chỉ xếp hạng trong tập đã lọc — khắc phục lỗi lẫn loại như sofa trả đèn bàn học. Ngân sách không có mẫu đúng tầm thì báo rõ "mẫu gần nhất".
- Menu Sản phẩm: nav canh giữa theo chiều cao, mega menu `top:100%` + cầu nối `::before` 10px nên di chuột từ nút xuống menu không bị mất. Nút search: toggle kính lúp chỉ hiện ở mobile (≤991px), desktop chỉ còn ô search trong form — hết trùng 2 nút.
- FAB AI: icon SVG bong bóng chat + tia lửa AI trên nền gradient, vòng pulse nhẹ; proactive chỉ hiện badge "!", không tự bật panel.

## 9. Video giới thiệu dọc (9:16) — `video/hz-gioi-thieu-doc.mp4`
- Dựng bằng `scripts/make-video.py`: Playwright (Chromium, viewport 720x1280, is_mobile) tự thao tác trang thật -> FFmpeg (chuẩn hoá 720x1280, fade, overlay caption PIL, zoompan cho thẻ intro/tech/outro, nối đoạn re-encode) -> giọng đọc edge-tts `vi-VN-NamMinhNeural` (chia nhỏ theo câu + retry nhiều giọng do HoaiMyNeural bị service ngắt kết nối).
- 11 cảnh: intro HZ -> trang chủ -> tìm kiếm vectơ TF-IDF -> chi tiết SP001 -> AI nhận diện sản phẩm đang xem (chips giá/mô tả/chất liệu/còn hàng/tương tự) -> hỏi AI sofa phòng khách dưới 20 triệu (structuredSearch lọc loại+phòng+ngân sách) -> giỏ/mã HZMA10/thanh toán mô phỏng -> Admin admin/hz123 -> Admin AI + biểu đồ Chart.js -> công nghệ nền (localStorage `hz_store_v3`, TF-IDF cosine tự nạp theo hash, HZReco recency decay, Light AI intent+retrieval) -> outro.
- Đã kiểm frame trích xuất thật: intro zoom, trang chủ mobile, chi tiết SP001, giỏ hàng có SP001 + nút Cập nhật giỏ, Admin dashboard + Admin AI trả đúng doanh thu hôm nay từ HZStats, thẻ công nghệ/outro có zoom. Cảnh tìm kiếm: mở được `.hz-search.is-open` trên mobile và gõ "sofa" nhưng dropdown autocomplete không hiện rõ trong frame quay (trang products dùng bộ lọc riêng) - caption vẫn mô tả đúng cơ chế khi ở trang chủ/search header.
- Hạn chế trung thực: tổng video ~199s trong khi luồng audio ~183s do khoảng lặng đầu/cuối mỗi đoạn giọng (mỗi seg +0,6s) nên cuối video có vài giây gần lặng; muốn khớp tuyệt đối cần căn silencedetect từng đoạn. Kích thước "220 x 95 x 85 cm" là dòng chung của `js/pages.js`, không phải số đo riêng từng mẫu.

## 10. Nâng cấp v6 — HZ Brain: suy luận lai trên trình duyệt
`js/hz-brain.js` là lớp "bộ não" mới, chạy trước `js/hz-ai.js` trong `HZAI.answerCustomer` (Admin AI giữ nguyên). Mục tiêu: cùng dữ liệu sản phẩm thật nhưng hiểu sâu hơn, bớt đoán từ khoá đơn lẻ.

**Kiến trúc**
1. `HZBrain.parse`: bóc tách ràng buộc từ câu tự nhiên — loại sản phẩm, không gian, ngân sách, chất liệu, màu sắc, phủ định ("không lấy bàn trà"); bỏ dấu/đồng nghĩa/teencode.
2. Bộ nhớ phiên: lưu intent, loại/phòng/ngân sách và danh sách sản phẩm vừa gợi ý. Câu tiếp theo như "cái đó rẻ hơn" kế thừa ngữ cảnh, thu ngân sách còn 80%.
3. `HZBrain.rank`: điểm = 2.4 × độ khớp loại (sofa ≠ bàn sofa là 0/1 cứng) + 0.9 × khớp phòng + 1.6 × khớp ngân sách + 0.5 × chất liệu + 0.3 × màu + 1.4 × cosine TF-IDF + tín hiệu bán chạy/nổi bật/tồn kho + cá nhân hoá theo danh mục hay xem (`HZReco`).
4. `HZBrain.answer`: FAQ nhiều chủ đề gộp đủ câu trả lời; mua hàng trả kèm giải thích "Mình hiểu bạn cần …" và chips tiếp theo (so sánh, rẻ hơn, sofa góc).

**Khóa cứng vẫn giữ**: JavaScript ES6+ thuần, localStorage, không API/framework; chỉ đọc dữ liệu thật từ `HZStore`/`HZ_AI_CORPUS`, không bịa giá/tồn. `HZAI` vẫn là API công khai cho chat/Admin/video nên không phá tương thích.

**Kiểm chứng**: 13 câu khách trên Chromium — sofa phòng khách dưới 20 triệu trả 4 sofa ngồi có ảnh thật; bàn sofa vẫn trả bàn; "sofa không phải bàn sofa" trả sofa; "phí ship và bảo hành thế nào?" trả cả 2 nội dung; follow-up "cái đó rẻ hơn" giữ ngữ cảnh giường; chào/cảm ơn/sản phẩm này không bị nhầm thành "bàn". Không có lỗi console.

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
