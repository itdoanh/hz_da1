---
name: hz-dreamweaver-compat
description: Tương thích Adobe Dreamweaver cho dự án HZ — Templates .dwt, Editable Regions, đường dẫn tương đối, Site management, phối hợp Photoshop/Cursor/VS Code không xung đột. Dùng khi sửa Header/Footer/Template/cấu trúc thư mục/link.
---

# hz-dreamweaver-compat — Dreamweaver × Cursor/VS Code × Photoshop

Chi tiết: `docs/05` Phần D, `docs/07` §5–6.

## Khóa cứng

1. Thư mục gốc dự án = Dreamweaver Local Site + thư mục mở trong Cursor/VS Code. Không tạo bản sao HTML ở nơi khác.
2. Header/Footer dùng chung đặt trong `Templates/hz-client.dwt` (khách) và `hz-admin.dwt` (admin); Editable Regions tối thiểu: `doctitle`, `MainContent`/`AdminContent`. Không xóa/đổi tên region khi code bằng Cursor trừ khi chủ dự án yêu cầu.
3. Mọi đường dẫn tài nguyên **tương đối** (`assets/images/...`, `css/...`, `js/...`, `data/...`). Cấm đường dẫn tuyệt đối máy cá nhân (`C:\...`) trong HTML/CSS/JS.
4. Giữ thuần HTML5/CSS3/JS/jQuery — không chèn framework/build-step (npm bundler, JSX...) vào luồng Dreamweaver nếu không được duyệt tường minh.
5. Photoshop: `.psd` gốc ở `assets/psd/`, ảnh web xuất theo spec doc 02 (banner <250KB, SP <120KB) vào `assets/images/<nhóm>/`.
6. Khi sửa bằng Cursor mà Dreamweaver đang mở cùng file: lưu ý xung đột — đóng file trong Dreamweaver trước khi sửa ở Cursor và ngược lại; không để 2 tool cùng ghi 1 file.
7. Trước khi báo xong đợt việc: chạy Site → Check Links (hoặc rà thủ công href/src) — không broken link.

## Khởi tạo Dreamweaver lần đầu

Site → New Site → trỏ `c:\code\hz`; mở `.dwt`, kiểm tra Editable Regions; trang mới tạo từ Template rồi mới sửa vùng MainContent.
