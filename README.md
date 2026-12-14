# XÂY DỰNG WEBSITE CHO CỬA HÀNG KINH DOANH NỘI THẤT HZ

> **Trạng thái:** ĐÃ code hoàn chỉnh toàn bộ hệ thống (10 trang) và kiểm thử trọn luồng trên trình duyệt thật — docs + skills + code + dữ liệu mẫu.  
> **Mục tiêu đánh giá:** Mức Tốt — giao diện thẩm mỹ, quản lý sản phẩm, tìm kiếm đa tiêu chí, sản phẩm nổi bật/bán chạy/khuyến mãi, giỏ hàng, đặt hàng, quản lý đơn hàng, thanh toán trực tuyến (mô phỏng).
>
> **Chạy thử ngay:** `python -m http.server 8000` trong thư mục dự án → mở http://localhost:8000/ (hoặc Live Server / Dreamweaver Live View). Đăng nhập Admin (mô phỏng): `admin` / `hz123`.

## 1. Cách đọc bộ tài liệu

| Thứ tự | File | Nội dung | Dùng khi nào |
|---|---|---|---|
| 1 | [`docs/00-tong-quan.md`](docs/00-tong-quan.md) | Tổng quan đề tài, mục tiêu, phạm vi, công cụ | Đọc đầu tiên |
| 2 | [`docs/01-phan-tich-he-thong-UML-du-lieu.md`](docs/01-phan-tich-he-thong-UML-du-lieu.md) | Actors, Use Case, đặc tả kịch bản, Sequence, ERD, Data Dictionary | Phần 1 — phân tích hệ thống |
| 3 | [`docs/02-ui-ux-design-system-photoshop.md`](docs/02-ui-ux-design-system-photoshop.md) | Design System, component spec, responsive, chuẩn Photoshop | Phần 2 — UI/UX |
| 4 | [`docs/03-wireframe-logic-trang-kham-pha.md`](docs/03-wireframe-logic-trang-kham-pha.md) | Wireframe + logic 5 trang khám phá | Phần 3 |
| 5 | [`docs/04-wireframe-logic-thuong-mai-va-admin.md`](docs/04-wireframe-logic-thuong-mai-va-admin.md) | Wireframe + logic cart/checkout/orders/contact/admin | Phần 4 |
| 6 | [`docs/05-ai-skills-cursor-vscode-dreamweaver.md`](docs/05-ai-skills-cursor-vscode-dreamweaver.md) | Cài skills, cấu hình Cursor/VS Code/Dreamweaver/Photoshop | Phần 5 |
| 7 | [`docs/06-sitemap-navigation-map.md`](docs/06-sitemap-navigation-map.md) | Sơ đồ quan hệ trang, ma trận chuyển trang, URL params | Mọi lúc khi code |
| 8 | [`docs/07-coding-standards.md`](docs/07-coding-standards.md) | Chuẩn HTML/CSS/JS/jQuery, đặt tên, Git | Khi code |
| 9 | [`docs/08-lo-trinh-code-va-nghiem-thu.md`](docs/08-lo-trinh-code-va-nghiem-thu.md) | Lộ trình code theo phase, checklist nghiệm thu Mức Tốt | Khi code + nộp bài |
| — | [`AGENTS.md`](AGENTS.md) | Luật làm việc cho AI Agent (Cursor/VS Code) | AI đọc tự động |
| — | `.cursor/skills/`, `.github/skills/` | AI Skills chuyên cho dự án HZ | AI đọc tự động |

## 2. Công nghệ (khóa cứng — không tự ý thêm framework nặng)

- **Frontend thuần:** HTML5 ngữ nghĩa, CSS3 (Flexbox/Grid/CSS Variables), JavaScript ES6+, jQuery (DOM/hiệu ứng/Ajax mô phỏng).
- **Dữ liệu:** JSON (`data/*.json`) + Web Storage (`localStorage`): giỏ hàng, đơn hàng, liên hệ, tùy chỉnh của admin.
- **Thiết kế:** Photoshop (Banner/mockup/ảnh sản phẩm → WebP/JPG < chuẩn dung lượng ở doc 02).
- **Quản lý site:** Dreamweaver (Site, `.dwt` Template, kiểm tra broken links, Live View) — tương thích VS Code/Cursor cùng thư mục gốc.
- **IDE + AI:** VS Code / Cursor + Agent Skills (Chuẩn mở `SKILL.md`).

## 3. Cấu trúc thư mục

```
/ (trang HTML gốc: index.html, about.html, products.html, product-detail.html,
    promotions.html, cart.html, checkout.html, orders.html, contact.html, admin.html)
/assets/images/{banners,products,brands,icons,about}/   /assets/psd/ (gốc Photoshop)
/css/  (reset, tokens, layout, components, pages, responsive)
/js/   (data-store, cart-service, order-service, search-filter, ui-effects, ...)
/data/ (products.json, categories.json, brands.json, promotions.json)
/Templates/ (*.dwt Dreamweaver)
/docs/  /.cursor/{skills,rules}/  /.github/{skills,copilot-instructions.md}
```

Chi tiết: xem `docs/05-ai-skills-cursor-vscode-dreamweaver.md` §5.2 và `docs/02` §2.

## 4. 10 trang của hệ thống

| # | Trang | Vai trò 1 dòng |
|---|---|---|
| 1 | `index.html` | Trang chủ: hero, danh mục, nổi bật/bán chạy/khuyến mãi |
| 2 | `about.html` | Giới thiệu HZ, quy trình, showroom |
| 3 | `products.html` | Danh sách + tìm kiếm/lọc/sắp xếp đa tiêu chí |
| 4 | `product-detail.html` | Chi tiết SP: gallery, tab mô tả/thành phần/công dụng/bảo hành |
| 5 | `promotions.html` | Khuyến mãi + voucher sao chép mã |
| 6 | `cart.html` | Giỏ hàng, mã giảm giá, tính tổng |
| 7 | `checkout.html` | Đặt hàng + thanh toán trực tuyến mô phỏng (QR/thẻ/ví/COD) |
| 8 | `orders.html` | Tra cứu + lịch sử + hủy đơn |
| 9 | `contact.html` | Liên hệ tư vấn + bản đồ + FAQ |
| 10 | `admin.html` | Quản trị: đăng nhập mô phỏng, CRUD sản phẩm, quản lý đơn |

## 5. Quy trình làm việc

1. Đã code toàn bộ theo `docs/08` và kiểm thử trên trình duyệt thật (thêm giỏ, mã HZMA10 giảm đúng 10%, đặt COD + QR thành công, admin CRUD + đổi trạng thái đơn, lọc sản phẩm, liên hệ lưu vào admin). Chi tiết kết quả kiểm thử: xem mục 6.
2. Muốn chỉnh sửa: sửa doc tương ứng trước (`docs/01–08`), rồi sửa code theo skill phù hợp trong `.cursor/skills/hz-*`.
3. Muốn code lại từ đầu: chạy `python scripts/generate-sample-data.py`, `python scripts/build-pages.py`, `python scripts/fix-final.py`, `python scripts/fix-h1.py` (theo thứ tự) để tái tạo dữ liệu mẫu, ảnh và trang.

## 6. Cài đặt nhanh (khi bắt đầu code)

```powershell
# Mở dự án
code c:\code\hz        # hoặc mở trong Cursor

# (Tuỳ chọn) Tải thêm AI Skills từ GitHub — xem docs/05 Phần B
powershell -ExecutionPolicy Bypass -File scripts\install-external-skills.ps1

# Chạy xem trước (chọn 1 trong 2)
# - Dreamweaver: Define Site trỏ vào thư mục gốc dự án
# - VS Code/Cursor: tiện ích Live Server → chuột phải index.html → Open with Live Server
```

## 7. Nguồn tham khảo skills (đã ghi rõ ở doc 05)

- `anthropics/skills` — `frontend-design`
- `jakubkrehel/skills` — better-interface / typography / colors / layout / accessibility
- `hueyexe/frontend-agent-skills`
- `github/awesome-copilot` — `premium-frontend-ui`
- `spencerpauly/awesome-cursor-skills` — using-ui-stack, fixing-broken-links

> Các skill tải về là **tài liệu hướng dẫn cho AI Agent** (thư mục chứa `SKILL.md`), không phải thư viện runtime của website. Website HZ không phụ thuộc chúng khi chạy.
