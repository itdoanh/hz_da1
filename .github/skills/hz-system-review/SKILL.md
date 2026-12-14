---
name: hz-system-review
description: Review toàn bộ hệ thống Nội thất HZ từ khách hàng, admin, 10 trang HTML, mọi chức năng và luồng tương tác. Dùng khi nghiệm thu, kiểm thử cuối, rà soát trước báo cáo đồ án, hoặc khi chủ dự án nói "review toàn bộ hệ thống".
---

# HZ System Review — Review toàn hệ thống từ A-Z

## 0. Nguyên tắc
- Chỉ báo cáo đúng phạm vi đã kiểm thực tế (trình duyệt thật + lệnh kiểm tra). Không phóng đại 100% khi chưa test.
- Đọc trước: `AGENTS.md`, `docs/00-tong-quan.md` → `01` → `02` → `03/04` → `06` → `07` → `09` → `10` → `11`. Áp kèm skill con: `hz-design-system`, `hz-ecommerce-logic`, `hz-html-css-js-standards`, `hz-dreamweaver-compat`, `hz-vector-search`, `hz-admin-analytics`, `hz-light-ai`, `hz-ui-review`.
- Khóa cứng: HTML5/CSS3/JS ES6+/jQuery thuần, JSON + localStorage (`hz_store_v3`), không framework nặng, Dreamweaver (.dwt Editable Regions, đường dẫn tương đối), 153 sản phẩm.

## 1. Review phía KHÁCH HÀNG (10 trang)
Trang: `index.html`, `products.html`, `product-detail.html`, `promotions.html`, `cart.html`, `checkout.html`, `orders.html`, `about.html`, `contact.html`, `admin.html` (admin tách mục 2).

### 1.1 Điều hướng & cấu trúc dùng chung (mọi trang khách)
- Header: logo, nav 6 mục, dropdown Sản phẩm theo 5 danh mục có `?category=`, tìm kiếm header (`?q=` → products), icon giỏ có badge số lượng cập nhật mọi trang, link Quản trị.
- Footer: cột Khám phá / Danh mục / Hỗ trợ, hotline 1900 1234, email, địa chỉ 123 Nguyễn Trãi.
- Kiểm: 1 `<h1>`/trang, mọi `<img>` có `alt`, link tương đối không gãy (`python scripts/check-links.py` → BROKEN: none), không tràn ngang mobile 360px, focus-visible rõ, tương phản WCAG AA.
- Chat AI nổi: nút FAB mở panel, chips chỉ dưới tin nhắn bot (không hàng chips trên ô nhập gây vướng), proactive sau >10 sự kiện hành vi, ≥3 sự kiện gợi ý nhẹ theo danh mục hay xem.

### 1.2 Trang chủ `index.html`
- Hero/banner slider (điều hướng trước/sau, chấm), khối Theo không gian (5 DM), Theo thương hiệu, Sản phẩm nổi bật, Ưu đãi cuối năm + đếm ngược, Đang giảm giá mạnh, Bán chạy, Thương hiệu đối tác, Đánh giá khách, Gợi ý dành riêng cho bạn (HZReco, chỉ hiện khi có hành vi).
- Thêm giỏ nhanh từ thẻ; sản phẩm hết hàng disable đúng.

### 1.3 Danh sách `products.html` — tìm kiếm & lọc (trọng tâm)
- URL params hợp nhất: `?q=`, `?category=`, `?brand=`, `?promotion=1`. Lọc AND đa điều kiện, cập nhật tức thì không reload.
- Ô tìm có autocomplete vector TF-IDF không dấu ("ghe an" = "ghế ăn"), debounce, hiển thị giá/tồn.
- Bộ lọc: danh mục, thương hiệu, khoảng giá, tình trạng còn hàng, sắp xếp (mới nhất/giá tăng/giá giảm/bán chạy). Đếm kết quả + rỗng thì gợi ý nới bộ lọc.
- Kiểm các ca: chỉ q mới, chỉ category, q+category+giá, thương hiệu không có kết quả.

### 1.4 Chi tiết `product-detail.html?id=SPxxx`
- Gallery ảnh, tên, thương hiệu, giá gốc/giá KM + % giảm, badge tồn kho, thành phần/chất liệu, công dụng, mô tả chi tiết/kích thước/bảo hành, số lượng, Thêm giỏ / Mua ngay.
- Cùng danh mục liên quan, Gợi ý cho bạn (content-based), ghi hành vi xem vào HZReco.
- Mã không tồn tại → thông báo thân thiện + link về danh sách.

### 1.5 Khuyến mãi `promotions.html`
- Chỉ SP có GiaKhuyenMai < GiaGoc, sắp xếp % giảm giảm dần, nút lấy mã HZMA10 (10% đơn ≥10tr), đếm ngược kết thúc.

### 1.6 Giỏ hàng `cart.html`
- Tăng/giảm/số lượng (không vượt tồn kho, ≤0 thì xóa), xóa mục, xóa toàn bộ, tạm tính, freeship theo ngưỡng hiển thị, mã giảm giá (HZMA10 + điều kiện), tổng thanh toán. Badge giỏ trên mọi trang đồng bộ qua sự kiện `hz:cart-changed`.

### 1.7 Thanh toán `checkout.html`
- Form: họ tên, SĐT VN 10 số, địa chỉ, ghi chú — validate trước đặt, lỗi hiển thị inline.
- Phương thức mô phỏng: COD, QR VietQR tự sinh nội dung chuyển khoản, thẻ (validate định dạng/Luhn nhẹ), ví. Đếm ngược phiên thanh toán.
- Chỉ xóa giỏ sau xác nhận thành công; tạo mã đơn `HZ-YYYYMMDD-XXXX` duy nhất; trừ tồn kho; đơn xuất hiện ngay ở Tra cứu + Admin.

### 1.8 Tra cứu đơn `orders.html`
- Nhập SĐT hoặc mã đơn → hiện trạng thái máy trạng thái: Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành; nhánh Đã hủy chỉ khi còn Chờ xác nhận, hủy hoàn tồn kho.

### 1.9 Giới thiệu / Liên hệ
- About: câu chuyện, giá trị, quy trình. Contact: form validate (tên/SĐT/email/nội dung), lưu `hz_contacts`, FAQ tóm tắt, thông tin cửa hàng.

### 1.10 AI khách hàng `js/hz-ai.js` + corpus v3 (29 intent, 223 câu mẫu, 16 FAQ)
Bộ câu bắt buộc test lại khi review AI:
- Cá nhân hóa: "Tìm sản phẩm phù hợp với tôi" → học từ HZReco (hoặc bán chạy khi chưa có hành vi).
- Bán chạy: "Tìm những sản phẩm tốt" / "đồ tốt nhất" (không có "cho tôi") → best-seller.
- Ngân sách: "sofa dưới 20 triệu", "quà tân gia dưới 2 triệu" → vector + lọc giá.
- Phòng: "phòng khách nên mua gì" → DM01 bán tốt; "phòng ngủ nhỏ" → DM02 gọn (không nhầm phòng nhỏ).
- Tồn kho theo mã: "còn SP001 không", "sofa này còn hàng không SP055" → trả đúng tồn + giá.
- So sánh: "so sánh SP001 và SP009" → bảng 2 SP giá/chất liệu/tồn/lượt bán.
- Màu/chất liệu: "màu nâu gỗ óc chó", "gỗ tự nhiên hay công nghiệp" → lọc theo MauSac/ThanhPhan trong vector text.
- Mã giảm: "có mã giảm giá không" → FAQ voucher (không lẫn intent sale chung).
- Giá mơ hồ: "cái này bn tiền" → hướng dẫn đọc giá thẻ + mời cho ngân sách (không trả danh sách rẻ nhất).
- Mới: "mẫu mới nào đẹp" → theo NgayThem. Khiếu nại: "hàng lỗi rồi đổi được không" → xin mã đơn + chính sách 7 ngày.
- FAQ: phí ship, bảo hành 5 năm, lắp đặt, thanh toán COD/QR, đổi trả, giờ mở cửa, vệ sinh, kích thước, "bạn là ai".
- Đồng nghĩa/teencode: bn→bao nhiêu, dc→được, token mở rộng SYN trong `tokens()` — vẫn kiểm câu không dấu lẫn có dấu.
Ngưỡng: FAQ >0.55; greeting/thanks chỉ câu ngắn; small_room bắt buộc có từ nhỏ/hẹp/mini/gọn.

## 2. Review phía ADMIN `admin.html`
- Đăng nhập mô phỏng (chưa đăng nhập chỉ thấy form), sau đăng nhập: Tổng quan KPI, Đơn hàng, Sản phẩm CRUD, Thống kê, Tìm kiếm & AI, Liên hệ.
- CRUD sản phẩm: thêm/sửa/xóa, validate đủ trường bắt buộc (tên, thương hiệu, giá gốc/KM, ảnh, thành phần, công dụng), đổi danh mục/gia/tồn phản ánh tức thì sang khách (cùng `HZStore`), vector index tự nạp lại theo hash.
- Đơn hàng: đổi trạng thái đúng máy trạng thái; hủy ở Chờ xác nhận hoàn tồn kho; xem chi tiết khách đặt.
- Thống kê `HZStats.compute()` + Chart.js: doanh thu/tổng đơn/chờ xử lý/AOV/SP đang bán/tồn kho; biểu đồ doanh thu 7 ngày, theo danh mục, theo trạng thái đơn, tồn kho theo danh mục; top bán chạy; sắp hết (≤5) và hết (=0).
- Tìm kiếm admin: xu hướng từ khóa (HZReco), trạng thái index (số SP/vocab/hash).
- Admin AI trong pane Thống kê + FAB "AI Quản trị": doanh thu hôm nay, tổng doanh thu+AOV, đơn chờ, chưa giao, sắp hết/hết hàng, top bán chạy, danh mục dẫn đầu, nên nhập hàng gì, xu hướng tìm kiếm. Chỉ trả số thật từ HZStats, không bịa.

## 3. Dữ liệu & engine nền
- `data/seed.json` 153 SP (32/30/31/30/30 theo 5 DM), `data/products.json`, `data/vector-index.json`, `data/ai-corpus.json`; store `hz_store_v3`.
- `js/vector-search.js`: TF-IDF cosine, `ensureIndex` theo hash băm, text gồm tên/DM/thương hiệu/thành phần/công dụng/từ khóa/mô tả/màu.
- `js/recommender.js`: content-based + recency decay, `insights()` events/topCategory/trending.
- `js/data-store.js`: CRUD + cart/orders/contacts + dispatch `hz:cart-changed`.
- Huấn luyện lại: `python scripts/train-final.py` (corpus v3) rồi `python scripts/build-vector-index.py`; script cũ `train-ai-corpus.py` giữ tham chiếu lịch sử.

## 4. Chuẩn kỹ thuật trong mỗi lần review
- `node --check` mọi js đã sửa; `python scripts/check-links.py` → BROKEN: none, h1=1, img_no_alt=0 mọi trang.
- Console không lỗi đỏ khi mở 10 trang; responsive 360/768/1280; bàn phím tab tới nút giỏ/chat được, aria-label cho icon-button.
- Dreamweaver: không phá Editable Regions, đường dẫn tương đối, không thêm framework nặng.
- Cache script AI: `?v=` bump khi đổi js/ai-corpus/hz-ai/hz-chat để trình duyệt không dùng bản cũ.

## 5. Mẫu báo cáo review
Phạm vi đã kiểm / Đã đạt / Lỗi phát hiện (mức độ + trang + bước tái hiện) / Chưa kiểm / Kết luận theo tiêu chí docs/08. Không viết "hoàn thành 100%" nếu còn mục Chưa kiểm.
## Cập nhật review — video giới thiệu dọc (9:16)
- Video: `video/hz-gioi-thieu-doc.mp4` (720x1280, ~199s, dung lượng ~8,2MB), dựng bằng `scripts/make-video.py` (Playwright quay trình duyệt thật ở viewport mobile + FFmpeg ghép đoạn, caption PIL, giọng đọc edge-tts vi-VN-NamMinhNeural).
- Kịch bản 11 cảnh: intro -> trang chủ -> tìm kiếm vectơ -> chi tiết SP001 -> AI ngữ cảnh sản phẩm đang xem -> hỏi "sofa phòng khách dưới 20 triệu" -> giỏ/thanh toán mô phỏng -> Admin (admin/hz123) -> Admin AI + Chart.js -> công nghệ nền -> outro.
- Khi review lại video: kiểm 720x1280, chạy đủ 11 cảnh, caption không che nút thao tác chính, FAB AI là SVG chat+sparkle, proactive chỉ badge không tự bật, menu Sản phẩm canh đều + dropdown không hụt, desktop chỉ 1 nút search (toggle kính lúp chỉ mobile), câu sofa phòng khách <20tr trả toàn sofa DM01 đúng ngân sách, chi tiết SP001 hiện chips ngữ cảnh (giá/mô tả/chất liệu/còn hàng/tương tự).
- Hạn chế đã biết: kích thước "220 x 95 x 85 cm" trên trang chi tiết là dòng chung do js/pages.js sinh (dữ liệu gốc không có số đo riêng từng mẫu) - AI phải nêu rõ caveat này, không khẳng định là số đo chính xác từng mẫu. Âm thanh lệch nhẹ ở cuối file do khoảng lặng giữa các đoạn giọng đọc (video dài hơn audio ~16s tổng) - chấp nhận cho bản demo, muốn khớp tuyệt đối cần căn lại từng đoạn bằng silencedetect.

