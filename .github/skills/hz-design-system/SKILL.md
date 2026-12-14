---
name: hz-design-system
description: Design System chuẩn Nội thất HZ (Modern Warm Minimalist + Japandi) — màu, font, 8px grid, tokens, component 5 trạng thái, responsive. Dùng khi thiết kế/code/rà soát bất kỳ giao diện nào của dự án HZ.
---

# hz-design-system — Chuẩn giao diện HZ

Nguồn sự thật: `docs/02-ui-ux-design-system-photoshop.md`. File này là bản rút gọn bắt buộc; xung đột thì doc 02 thắng.

## Tokens (chỉ dùng biến CSS, cấm hard-code màu ngoài tokens.css)

- `--color-primary:#5C4033` (phụ #6F4E37) nút chính/nhấn; `--color-accent:#C87D55` badge KM/giá ưu đãi.
- Nền `#FAF8F5`, bề mặt `#FFFFFF`; chữ `#1E1E1E/#4A4A4A/#7A7A7A`; success `#2E7D32`, warning `#ED6C02`, danger `#C62828`, border `#E8E0D8`.
- Font: Heading Playfair Display hoặc Be Vietnam Pro SemiBold; Body Be Vietnam Pro/Inter 16px, line-height 1.5–1.6 (đủ tiếng Việt).
- Khoảng cách 8px grid: 8/16/24/32/48/64. Container max 1280px. Radius 8–12px, 1 mức shadow thống nhất.
- Breakpoint Mobile-First: ≤575 mobile · 576–991 tablet · ≥992 desktop. Lưới SP: desktop 4/trang chủ, 3 sau sidebar products; tablet 2–3; mobile 1–2 + Drawer menu.

## Nguyên tắc bắt buộc

1. Phân cấp thẻ SP cố định: Ảnh → Tên & Thương hiệu → Giá & Badge giảm → Nút hành động. Whitespace ≥30%.
2. Mọi nút/thẻ/input đủ 5 trạng thái: Default, Hover, Active/Focus, Loading, Disabled/Error. Focus-visible rõ.
3. Tương phản chữ ≥ WCAG AA 4.5:1. Không truyền tải trạng thái chỉ bằng màu (kèm chữ/icon).
4. Header sticky dùng chung; mobile → Drawer. Chỉ 1 H1/trang.
5. Ảnh: skeleton khi tải, empty/error state cho lưới SP/giỏ/đơn; toast cho phản hồi tức thì.

## Khi rà soát

Chạy mental checklist: hard-code màu? sai khoảng cách lẻ (không thuộc 8px grid)? thiếu trạng thái hover/focus/loading? vỡ responsive ở 375px? Nếu có → sửa trước khi báo xong, kèm tham chiếu token.
