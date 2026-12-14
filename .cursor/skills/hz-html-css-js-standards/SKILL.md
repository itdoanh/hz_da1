---
name: hz-html-css-js-standards
description: Chuẩn code HTML5/CSS3/JS/jQuery cho dự án HZ — semantic/accessibility, BEM+tokens, tách lớp Data/Logic/UI, đặt tên, hiệu năng DOM. Dùng khi viết/sửa bất kỳ file html/css/js nào.
---

# hz-html-css-js-standards — Chuẩn mã nguồn HZ

Chi tiết: `docs/07`.

## HTML
Semantic `header/nav/main/section/article/aside/footer`; đúng 1 H1/trang; heading không nhảy cấp; mọi img nội dung có alt; label for gắn input; lỗi form aria-describedby; icon-button có aria-label. Mục tiêu qua W3C Validator.

## CSS
BEM `Block__Element--Modifier` (vd .product-card__price--sale). Mọi giá trị qua tokens ở css/tokens.css; cấm hard-code màu ngoài tokens. Mobile-First (576/992). Flex cho 1 chiều, Grid cho lưới; 8px spacing.

## JS/jQuery — 3 lớp tách bạch
Data/Storage (`data-store.js`: JSON + localStorage khóa hz_*) ↔ Business (`*-service.js`: cart/order/search-filter thuần) ↔ UI (`ui-*.js` + trang: DOM bằng jQuery). camelCase biến/hàm; UPPER_SNAKE_CASE hằng số (FREE_SHIP_THRESHOLD...). Render list = dựng chuỗi 1 lần; debounce tìm kiếm ~200ms; escape dữ liệu người dùng; validate trước khi lưu/đặt. Tiền số nguyên VNĐ, hiển thị vi-VN.

## Tài nguyên
Ảnh lazy-load (trừ hero), banner <250KB, SP <120KB, tên file không dấu, đường dẫn tương đối.
