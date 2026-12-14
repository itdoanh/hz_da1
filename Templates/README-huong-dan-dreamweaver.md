# Mở toàn bộ dự án Nội thất HZ trong Adobe Dreamweaver

Bộ tài liệu dưới đây chứng minh mã nguồn được xây dựng/chỉnh sửa được bằng Adobe Dreamweaver. **Không cần cài đặt thêm tool điều khiển Dreamweaver** — Dreamweaver tự mở file `.ste`, `.dwt` và toàn bộ site.

## 1. Có gì trong dự án

| Tệp | Vai trò |
| --- | --- |
| `hz-noithat.site.ste` (thư mục gốc) | Định nghĩa Site Dreamweaver trỏ thẳng vào `c:\code\hz` |
| `Templates/hz-client.dwt` | Template dùng chung cho toàn bộ trang khách — Header/Footer khóa, 4 vùng Editable |
| `Templates/hz-admin.dwt` | Template trang quản trị — cùng Header/Footer, vùng `AdminContent` |
| `index.html`, `about.html`, `products.html`, … | 10 trang HTML thật của hệ thống |
| `css/`, `js/`, `data/`, `assets/` | Toàn bộ CSS/JS/JSON/ảnh dùng chung, đường dẫn tương đối |

## 2. Mở toàn bộ dự án chỉ với 2 bước

1. Mở Adobe Dreamweaver → **Site → Import Site…** → chọn file `c:\code\hz\hz-noithat.site.ste` → **Done**. Site “Nội thất HZ” trỏ Local Root tới `c:\code\hz` — toàn bộ 10 trang, CSS/JS, ảnh và template hiện trong panel Files, không cần copy file đi đâu.
2. Trong panel Files, mở đôi `index.html` để xem trang chủ. Chọn **Live View** để xem giao diện trực tiếp trong Dreamweaver; hoặc chạy `python -m http.server 8000` rồi mở `http://localhost:8000/` để thao tác đầy đủ JavaScript (giỏ hàng/thanh toán/Admin).

Nếu Dreamweaver bỏ qua bước 1 và tự tạo site khác: vào **Site → Manage Sites → New → Site**, đặt Site name `Nội thất HZ`, Local root folder trỏ `c:\code\hz`, rồi OK — kết quả tương đương.

## 3. Template và các vùng có thể sửa được (Editable Regions)

Mở `Templates/hz-client.dwt` hoặc `Templates/hz-admin.dwt` trong Dreamweaver để thấy các vùng sửa được:

| Template | Editable Region | Dùng để |
| --- | --- | --- |
| `hz-client.dwt` | `doctitle` | Tiêu đề từng trang (`<title>`) |
| `hz-client.dwt` | `PageDescription` | Thẻ meta mô tả riêng từng trang |
| `hz-client.dwt` | `MainContent` | Toàn bộ nội dung trang (hero, danh sách SP, form…) |
| `hz-client.dwt` | `PageScripts` | Script riêng nếu có (mặc định để trống) |
| `hz-admin.dwt` | `doctitle` / `AdminContent` / `PageScripts` | Tương đương cho trang quản trị |

Header (logo, menu ngang, mega menu, tìm kiếm, badge giỏ) và Footer (liên hệ, danh mục, hỗ trợ) nằm **ngoài** Editable Region — đó là vùng khóa dùng chung. Sửa Header/Footer một lần trong file `.dwt` → **File → Save → Update Templates** → Dreamweaver áp đồng loạt cho mọi trang đã áp template. Không sửa lẻ từng trang để tránh lệch giữa 10 trang.

Cú pháp đánh dấu chuẩn Dreamweaver trong file `.dwt`:

```html
<!-- #BeginTemplate "hz-client.dwt" --> ... <!-- #EndTemplate -->
<!-- #BeginEditable "MainContent" --> ... <!-- #EndEditable -->
```

Các file `.dwt` trong dự án đã dùng đúng cặp thẻ `BeginTemplate/EndTemplate` và `BeginEditable/EndEditable`, Dreamweaver nhận diện trực tiếp.

## 4. Tạo trang mới từ Template (minh họa quy trình)

1. **File → New → New from Template** → chọn `hz-client` → Create.
2. Sửa nội dung trong vùng `MainContent` (phần nội dung chính giữa header/footer). Tiêu đề trang sửa trong `doctitle`.
3. **File → Save As** → đặt tên vào thư mục gốc site, ví dụ `tin-tuc.html`. Header/Footer tự động theo template; nếu sau này sửa `.dwt`, chọn **Update Templates** để lan sang tin-tuc.html.

## 5. Kiểm tra liên kết bằng Dreamweaver

Với site đã import: **Site → Check Links Sitewide** (Ctrl+F8) → Dreamweaver quét toàn bộ `href`/`src` tương đối và liệt kê Broken Links nếu có. Kết quả rà soát dự án hiện tại: `python scripts/check-links.py` → `BROKEN: none`, cả 10 trang `h1_static=1`, `img_no_alt=0`.

## 6. Phối hợp Dreamweaver với Cursor/VS Code và Photoshop

- Một nguồn sự thật cho Header/Footer là file `.dwt`; dùng Dreamweaver để sửa khung, dùng Cursor/VS Code để sửa logic JS/CSS trong `js/` và `css/` — cùng thư mục gốc, không tạo bản sao.
- Không để hai công cụ cùng ghi một file: đóng file trong Dreamweaver trước khi sửa ở Cursor và ngược lại.
- Tắt auto-format lạ của Dreamweaver khi làm việc với CSS BEM/token để không làm hỏng định dạng.
- Ảnh/banner gốc Photoshop (.psd) ở `assets/psd/`; ảnh web xuất sang `assets/images/` — HTML chỉ tham chiếu bằng đường dẫn tương đối, Dreamweaver kiểm link thấy hết.

## 7. Tài khoản demo và lệnh chạy thử

```powershell
python -m http.server 8000
# http://localhost:8000/ — Admin demo: admin / hz123
```

Tương thích Dreamweaver được giữ nguyên: không framework nặng, không build-step, không đường dẫn tuyệt đối máy cá nhân trong HTML/CSS/JS (`C:\...` chỉ xuất hiện trong file `.ste` để khai báo Local Root cho chính Dreamweaver).
