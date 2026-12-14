# 05 — PHẦN 5: AI SKILLS, CURSOR/VS CODE + DREAMWEAVER/PHOTOSHOP

## A. Chuẩn mở Agent Skills (nền tảng)

Chuẩn mở `SKILL.md`: mỗi skill là 1 thư mục chứa `SKILL.md` (YAML frontmatter `name` + `description`, thân là hướng dẫn cho AI Agent). Đặt ở:
- Cursor: `.cursor/skills/<tên-skill>/SKILL.md`
- VS Code Agent Mode / Copilot: `.github/skills/<tên-skill>/SKILL.md` (+ `.github/copilot-instructions.md` cho luật chung toàn dự án — trùng `AGENTS.md`)

> Skills là **tài liệu agent đọc**, không phải thư viện runtime: website chạy độc lập, không tải skill lên trình duyệt của khách.

## B. Skills tải từ GitHub (khuyến nghị) + cách cài

| # | Nhóm | Repo GitHub | Skill lấy | Vai trò cho HZ |
|---|---|---|---|---|
| 1 | Thẩm mỹ Frontend | `anthropics/skills` | `frontend-design` | Thẩm mỹ cao cấp, tránh mẫu rập khuôn, phân cấp thị giác nội thất |
| 2 | UI/UX & Design System | `jakubkrehel/skills` | `better-interface`, `better-typography`, `better-colors`, `better-layout`, `better-accessibility` | Tương phản, chữ, lưới responsive, WCAG 2.2 |
| 3 | UX chuẩn mực | `hueyexe/frontend-agent-skills` (thư mục skill nằm gốc repo) | (bộ frontend) | Điều hướng, lỗi form checkout/liên hệ, breadcrumb, nhóm trường |
| 4 | Kiểm chuẩn | `github/awesome-copilot` | `premium-frontend-ui` | Lưới 8px, 5 trạng thái nút/thẻ |
| 4 | Kiểm chuẩn | `spencerpauly/awesome-cursor-skills` | `using-ui-stack`, `fixing-broken-links` | UI stack + rà soát link gãy toàn site |

### Cách cài — chọn 1 trong 2 cách (chạy khi có mạng)

**Cách 1 — Script tự động (đã tạo sẵn `scripts/install-external-skills.ps1`):**
```powershell
powershell -ExecutionPolicy Bypass -File scripts\install-external-skills.ps1
```
Script clone nông (shallow) từng repo vào thư mục tạm, chỉ chép các thư mục skill đã liệt kê vào `.cursor/skills/` **và** `.github/skills/` (nếu repo có), in danh sách kết quả, **không ghi đè** skill nội bộ `hz-*` nếu đã tồn tại (gửi cảnh báo thay thế). Chạy lại an toàn.

**Cách 2 — Thủ công từng skill:**
1. Vào repo GitHub ở bảng trên → tìm thư mục skill (vd `frontend-design/`).
2. Tải thư mục đó (Download ZIP của repo rồi giải nén, hoặc "Code → Download ZIP").
3. Chép cả thư mục vào `.cursor/skills/<tên-skill>/` (bắt buộc chứa `SKILL.md`) và — nếu dùng VS Code Copilot — vào `.github/skills/<tên-skill>/`.
4. Mở Cursor/VS Code tại thư mục dự án → mở chat Agent, gõ `/` để xem skill đã nhận diện; thử câu lệnh kiểm chứng ở §E.

> Lưu ý pháp lý/kỹ thuật: chỉ dùng skill có giấy phép cho phép trong repo nguồn; giữ nguyên file `LICENSE`/ghi nguồn nếu repo có. Không chắc về quyền → chỉ tham khảo nội dung, không chép nguyên văn hàng loạt.

## C. Skills & Rules tự xây cho HZ (đã tạo trong dự án)

| Skill/Rule | Vị trí | Khóa cứng điều gì |
|---|---|---|
| `hz-design-system` | `.cursor/skills/`, `.github/skills/` | Bảng màu/font/8px grid/tokens của HZ, 5 trạng thái tương tác |
| `hz-ecommerce-logic` | như trên | Schema JSON SP/đơn/giỏ, tính tiền, mã KM, freeship, mã đơn, máy trạng thái |
| `hz-dreamweaver-compat` | như trên | Editable Regions, đường dẫn tương đối, cấm framework nặng trái đề tài |
| `hz-html-css-js-standards` | như trên | Chuẩn HTML/CSS(BEM)/JS/jQuery theo doc 07 |
| `hz-ui-review` | như trên | Checklist rà soát UI trước khi báo xong (gồm fixing-broken-links) |
| Luật dự án | `AGENTS.md`, `.cursor/rules/hz-project.mdc`, `.github/copilot-instructions.md` | Gate "chưa code khi chưa duyệt", phân tầng dữ liệu/logic/UI |

## D. Quy trình phối hợp 3 công cụ không xung đột

```
Photoshop (.psd ở assets/psd/) ──xuất ảnh──▶ assets/images/<nhóm>/ ──▶ HTML tham chiếu (đường dẫn tương đối)
Dreamweaver: Define Site = thư mục gốc ──▶ Templates/*.dwt (Header/Footer) ──▶ 10 trang áp Template
Cursor/VS Code: cùng thư mục gốc ──▶ sửa code trong 🔒 vùng không phải Editable của .dwt,
                                     quản lý .cursor/skills + Git
Nguyên tắc vàng:
1. Một nguồn sự thật cho Header/Footer: file .dwt; sửa header chỉ sửa .dwt (hoặc file include khi code),
   không sửa lẻ từng trang rồi quên đồng bộ.
2. Không để Dreamweaver tự format lại làm hỏng BEM/tokens; tắt auto-format lạ nếu có khi code bằng Cursor.
3. CSS/JS chia file theo tầng (doc 07) để cả 3 công cụ mở song song không khóa file.
4. assets/psd/ nặng → *.psd vào .gitignore khi đẩy Git, nhưng đóng gói nộp bài riêng theo yêu cầu bộ môn.
```

### Thiết lập Dreamweaver lần đầu (khi bắt đầu code)
1. Site → New Site → đặt tại `c:\code\hz` (thư mục gốc của dự án).
2. Mở `Templates/hz-client.dwt` & `hz-admin.dwt` (tạo ở giai đoạn code từ Header/Footer đã duyệt) → đánh dấu Editable Regions: `Title`, `MainContent` (và `AdminContent` cho admin).
3. Kiểm tra liên kết: Site → Check Links → sửa Broken Links trước khi báo xong mỗi đợt.

### Thiết lập Cursor/VS Code
1. Mở thư mục dự án. Cursor tự đọc `.cursor/skills/` + `.cursor/rules/` + `AGENTS.md`; VS Code Copilot đọc `.github/skills/` + `.github/copilot-instructions.md`.
2. (Tuỳ chọn) Cài tiện ích **Live Server** để xem trước `index.html`; hoặc dùng Live View của Dreamweaver.
3. Kiểm chứng skills (§E) trước khi giao việc lớn.

## E. Kiểm chứng skills đã hoạt động

Trong chat Cursor/VS Code Agent, thử lần lượt:
1. *"Áp dụng skill hz-design-system: kiểm tra trang này có hard-code màu nào ngoài tokens không?"* → Agent phải liệt kê theo bảng màu doc 02.
2. *"Dùng hz-ecommerce-logic: tính tổng cho giỏ này (có mã X, đạt freeship chưa?)"* → đúng quy tắc doc 04.
3. *"Chạy hz-ui-review cho file vừa sửa"* → báo cáo link gãy/alt/thiếu trạng thái.
Nếu Agent không nhắc đúng tên skill/token → kiểm tra lại vị trí thư mục + frontmatter `name`/`description` trong `SKILL.md`, rồi khởi động lại cửa sổ IDE.

## F. Cài đặt "tool phụ" (chỉ khi cần, không bắt buộc)

| Nhu cầu | Công cụ gợi ý | Ghi chú |
|---|---|---|
| Xem trước nhanh | Live Server (VS Code/Cursor) | Chỉ phục vụ dev, không thuộc sản phẩm nộp |
| Kiểm tra HTML validity | W3C Markup Validator (web) | Dán URL/file khi nộp |
| Đo tương phản | WebAIM Contrast Checker | Đối chiếu WCAG AA doc 02 |
| Nén ảnh hàng loạt | Squoosh / Photoshop Save for Web | Đạt ngưỡng KB doc 02 |
| Sinh QR mô phỏng (khi code) | Thư viện QR phía client (vd `qrcodejs` CDN/file local) | Không gọi API thanh toán thật; cân nhắc tải file local để trình chiếu offline vẫn chạy |

