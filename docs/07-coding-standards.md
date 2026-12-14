# 07 — CHUẨN CODE (Coding Standards)

## 1. HTML5 — Semantic & Accessibility

- Thẻ ngữ nghĩa bắt buộc: `header, nav, main, section, article, aside, footer`; mỗi trang **đúng 1 `<h1>`** (tiêu đề trang hoặc tên SP); thứ tự heading không nhảy cấp.
- Mọi `<img>` có `alt` mô tả đúng nội dung (không để `alt=""` cho ảnh nội dung; ảnh trang trí thuần mới để rỗng có chủ đích + `aria-hidden`).
- Form: `<label for>` gắn với `id` của input; thông báo lỗi gắn `aria-describedby`; nút icon-only có `aria-label`.
- Mục tiêu: qua **W3C Validator** (không lỗi) trước khi nộp.

## 2. CSS3 — BEM + Design Tokens + Mobile-First

- **BEM:** `Block__Element--Modifier` — vd khối thẻ SP: `.product-card`, `.product-card__title`, `.product-card__price--sale`, trạng thái `.product-card--out-of-stock`.
- **Tokens:** mọi màu/font/cỡ chữ/radius/shadow/khoảng cách khai báo 1 lần ở `css/tokens.css` dưới `:root` (theo doc 02); file khác chỉ dùng `var(--token)`. Cấm hard-code hex rải rác (ngoại lệ: file tokens).
- **Chia file theo tầng:** `css/reset.css` · `tokens.css` · `layout.css` (header/footer/container/grid) · `components.css` (card/button/form/modal/toast...) · `pages/<trang>.css` nếu tách · `responsive.css` (hoặc media query ngay trong file liên quan — chọn 1 cách và giữ nhất quán; **đề xuất: media query trong từng file theo Mobile-First**).
- Mobile-First: mặc định mobile → `@media (min-width:576px)` tablet → `@media (min-width:992px)` desktop. Ưu tiên Flexbox (1 chiều) & Grid (2 chiều lưới SP/form).
- 8px grid cho mọi margin/padding/gap; container chuẩn doc 02.

## 3. JavaScript & jQuery — tách 3 lớp

```text
Data/Storage (js/data-store.js)     Business Logic (js/*-service.js)      UI (js/ui-*.js + jQuery)
- nạp data/*.json, localStorage     - cart-service: tính tiền/mã/freeship   - render DOM, bắt sự kiện,
- khóa lưu trữ: hz_products_v1...   - order-service: tạo đơn/trạng thái    - hiệu ứng, validate hiển thị
- CRUD kho dùng chung (admin)       - search-filter: lọc AND/sắp xếp       - Toast/Modal/Drawer/Tabs
```

- Quy ước tách file khi code: `js/data-store.js`, `js/cart-service.js`, `js/order-service.js`, `js/search-filter.js`, `js/ui-effects.js`, `js/products-page.js`, `js/product-detail-page.js`, `js/checkout-page.js`, `js/orders-page.js`, `js/contact-page.js`, `js/admin-page.js` (trang nào dùng file trang đó + file dùng chung qua `<script>` cuối `<body>` theo thứ tự phụ thuộc).
- Đặt tên: biến/hàm `camelCase`; hằng số cấu hình `UPPER_SNAKE_CASE` (vd `FREE_SHIP_THRESHOLD`, `SHIP_FEE`, `MAX_QTY_PER_ITEM`); class hàm khởi tạo `PascalCase` nếu dùng.
- Validate **mọi** input trước khi lưu/đặt hàng (regex SĐT VN, email, giá KM ≤ giá gốc...). Escape dữ liệu người dùng khi chèn vào DOM (chống vỡ layout/XSS mô phỏng).
- Hiệu năng/DOM: render danh sách bằng template/chuỗi dựng 1 lần rồi gắn vào DOM (không `append` từng phần tử trong vòng lặp lớn); debounce ô tìm giá/từ khóa ~200ms.
- jQuery dùng cho DOM/hiệu ứng/Ajax mô phỏng như yêu cầu đề tài; logic nghiệp vụ thuần (tính tiền, lọc) viết JS thuần dễ kiểm thử, không phụ thuộc jQuery.

## 4. Dữ liệu & lưu trữ

- `data/*.json` là dữ liệu mẫu khởi tạo (sản phẩm/danh mục/thương hiệu/khuyến mãi). Lần đầu chạy, `data-store` nạp JSON vào localStorage (có phiên bản khóa `hz_store_v1`) để Admin sửa được ngay trong buổi demo mà không cần backend; có nút "Khôi phục dữ liệu mẫu" trong admin (tuỳ chọn).
- Khóa localStorage đề xuất: `hz_cart`, `hz_orders`, `hz_contacts`, `hz_promo_suggestion`, `hz_admin_session`(sessionStorage), `hz_recently_viewed`.
- Tiền tệ: lưu **số nguyên VNĐ**, hiển thị `toLocaleString('vi-VN') + '₫'`.

## 5. Ảnh & tài nguyên (Photoshop → Web)

- Banner < 250KB · ảnh SP < 120KB · lazy-load ảnh dưới gấp màn hình (`loading="lazy"`, trừ hero/LCP).
- Tên file: không dấu, gạch nối, mô tả (`ghe-sofa-_source.webp` → thực tế: `ghe-sofa-phong-khach.webp`).
- Đường dẫn **tương đối** từ thư mục gốc/`assets/` (tương thích Dreamweaver + Live Server + mở file trực tiếp khi cần).

## 6. Git & đặt tên file

- Trang HTML ở gốc dự án đúng tên doc 06 (`index.html`... không viết hoa, không dấu).
- Commit theo phase (`feat: khung header/footer + tokens`, `feat: products lọc đa tiêu chí`...); `assets/psd/` + dung lượng lớn vào `.gitignore` (nhưng nộp kèm khi đóng gói đồ án).
- Trước khi báo xong 1 đợt: chạy checklist `hz-ui-review` (link gãy, alt, 1×H1, console không lỗi) + mở thử bằng Live Server **và** (nếu có) Dreamweaver Live View.
