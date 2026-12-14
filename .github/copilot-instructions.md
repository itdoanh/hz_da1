# Copilot Instructions — Dự án Website Nội thất HZ

Đọc trước mọi việc: `AGENTS.md` và `docs/00-tong-quan.md` → `docs/01` → `docs/02` → `docs/03`+`docs/04` → `docs/06` → `docs/07`. Dùng các skill trong `.github/skills/` (`hz-design-system`, `hz-ecommerce-logic`, `hz-dreamweaver-compat`, `hz-html-css-js-standards`, `hz-ui-review`) theo từng việc.

## Luật cốt lõi

1. **Gate:** Chưa code trang nào khi chủ dự án chưa nói "oke"/"bắt đầu code".
2. **Công nghệ khóa cứng:** HTML5/CSS3/JS ES6+/jQuery thuần; JSON + localStorage; không framework nặng (tương thích Dreamweaver Template `.dwt`, Editable Regions, đường dẫn tương đối).
3. **Thiết kế:** Chỉ dùng design tokens (màu #5C4033/#C87D55..., 8px grid, container 1280px, Mobile-First 576/992), BEM, đủ 5 trạng thái tương tác, WCAG AA, 1 H1/trang, alt đầy đủ.
4. **Nghiệp vụ:** Lọc AND về products.html qua URL params; giỏ localStorage + badge toàn site; mã đơn `HZ-YYYYMMDD-XXXX`; thanh toán trực tuyến là mô phỏng (QR/thẻ/ví/COD); state machine đơn Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành/Đã hủy.
5. **Bàn giao:** Kiểm chứng thật (link gãy, console, responsive) trước khi báo xong; báo đúng phạm vi đã kiểm chứng.
