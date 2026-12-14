# AGENTS.md — Luật làm việc bắt buộc cho AI Agent (Cursor / VS Code)

Dự án: **Website Cửa hàng Nội thất HZ**. Đọc các file này trước mọi việc:
`docs/00-tong-quan.md` → `docs/01` (UML/dữ liệu) → `docs/02` (Design System) →
`docs/03` + `docs/04` (logic từng trang) → `docs/06` (sitemap) → `docs/07` (chuẩn code).
Skills chuyên biệt nằm ở `.cursor/skills/` và `.github/skills/` — áp dụng skill đúng việc:
`hz-design-system`, `hz-ecommerce-logic`, `hz-dreamweaver-compat`,
`hz-html-css-js-standards`, `hz-ui-review`.

## 0. Cổng chặn (gate) — quan trọng nhất

- Mặc định **CHƯA code trang nào** khi tài liệu chưa được chủ dự án duyệt.
- Chỉ bắt đầu code khi chủ dự án nói rõ "oke" / "bắt đầu code".
- Nếu chủ dự án chỉ yêu cầu sửa tài liệu/skills/config thì chỉ sửa đúng phạm vi đó, không tiện tay code thêm trang.

## 1. Khóa cứng công nghệ

- Thuần **HTML5 / CSS3 / JS ES6+ / jQuery**. Không thêm React/Vue/Bootstrap/Tailwind hay framework nặng nếu chủ dự án không yêu cầu tường minh (yêu cầu đề tài + tương thích Dreamweaver).
- Dữ liệu mô phỏng bằng **JSON + localStorage/IndexedDB**, tách lớp: Data/Storage ↔ Business Logic ↔ UI (DOM/jQuery).
- Mọi thay đổi của Admin (sản phẩm/đơn) phải phản ánh tức thì sang phía khách qua cùng kho dữ liệu.

## 2. Chuẩn bắt buộc (tóm tắt — chi tiết ở docs/02, 07)

- HTML ngữ nghĩa (`header/nav/main/section/article/aside/footer`), **1 `<h1>`/trang**, mọi `<img>` có `alt`, đạt W3C Validator.
- CSS: **BEM** + **CSS Variables (design tokens)**, Mobile-First, lưới 8px, container 1280px, breakpoint theo doc 02.
- Màu/font/khoảng cách **chỉ lấy từ tokens** — cấm hard-code màu rải rác.
- JS: `camelCase` biến/hàm, `UPPER_SNAKE_CASE` hằng số; validate mọi input trước khi đặt hàng/thanh toán/lưu liên hệ; không thao tác DOM nặng trong vòng lặp.
- Ảnh: lazy-load, banner < 250KB, ảnh SP < 120KB (tỷ lệ 1:1 hoặc 4:3 thống nhất).
- Tương thích Dreamweaver: giữ Editable Regions trong `.dwt`, dùng **đường dẫn tương đối**, không phá cấu trúc Template.
- Accessibility: tương phản WCAG AA ≥ 4.5:1, focus rõ ràng, đủ 5 trạng thái tương tác (Default/Hover/Active-Focus/Loading/Disabled-Error).

## 3. Logic nghiệp vụ không được tự ý đổi (chi tiết docs/01, 03, 04, 06)

- Tìm kiếm/lọc hợp nhất về `products.html` bằng URL params (`?q=`, `?category=`, `?brand=`, `?promotion=1`); lọc AND đa điều kiện, cập nhật tức thì không tải lại trang.
- Giỏ hàng ở localStorage; badge giỏ cập nhật trên **mọi trang**; kiểm tra tồn kho; freeship theo ngưỡng (doc 04).
- Mã đơn duy nhất dạng `HZ-YYYYMMDD-XXXX`; thanh toán trực tuyến là **mô phỏng** (QR VietQR tự sinh nội dung chuyển khoản / form thẻ validate định dạng / ví) + đếm ngược phiên; chỉ xóa giỏ sau khi xác nhận thành công.
- Trạng thái đơn: `Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành`, nhánh `Đã hủy` (chỉ khi còn ở Chờ xác nhận; hủy thì hoàn tồn kho).
- Sản phẩm bắt buộc đủ trường: tên, thương hiệu, giá gốc/giá KM, ảnh gallery, **thành phần/chất liệu, công dụng**, mô tả chi tiết/kích thước/bảo hành.

## 4. Quy trình khi làm việc

1. Đọc đúng doc/skill của phần việc; nêu ngắn gọn sẽ làm gì trước khi sửa nhiều file.
2. Sửa đúng phạm vi được giao; chạy kiểm tra sẵn có (mở trang, console, link checker) trước khi báo xong.
3. Báo cáo: đã đổi gì (kèm đường dẫn), đã kiểm chứng gì, còn gì chờ chủ dự án duyệt. Không tự nhận "hoàn thành 100%" khi chưa kiểm chứng.
4. Không xóa/thay tài liệu thiết kế đã duyệt nếu không được yêu cầu; thay đổi thiết kế phải sửa doc trước, code sau.

## Smart Search & Admin Analytics
- Tìm kiếm/AI gợi ý: skill `hz-vector-search` + `docs/09-vector-search-ai-recommendation.md`
- Admin thống kê: skill `hz-admin-analytics` + `docs/10-admin-dashboard-analytics-spec.md`
- Review toàn hệ thống (khách + admin + 10 trang + mọi chức năng): skill `hz-system-review`
- AI chat siêu nhẹ: skill \hz-light-ai\ + \docs/11-ai-chat-sieu-nhe.md\n