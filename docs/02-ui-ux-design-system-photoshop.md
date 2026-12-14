# 02 — PHẦN 2: UI/UX DESIGN SYSTEM & SPEC PHOTOSHOP

## 1. Định hướng thẩm mỹ

**Modern Warm Minimalist + Japandi:** tối giản ấm áp, sang trọng, tin cậy; ảnh sản phẩm là trung tâm.
Nguyên tắc: whitespace ≥ 30–35% màn hình; phân cấp thị giác cố định trên mọi thẻ SP:
**Ảnh → Tên & Thương hiệu → Giá & Badge giảm → Nút hành động.**

## 2. Design Tokens (khóa cứng — triển khai thành CSS Variables ở `css/tokens.css`)

### 2.1 Màu sắc (WCAG AA ≥ 4.5:1 cho chữ nội dung)

| Token | Mã | Dùng cho |
|---|---|---|
| `--color-primary` | `#5C4033` (gỗ óc chó) / phụ `#6F4E37` | Nút chính, nhấn thương hiệu, link hover |
| `--color-accent` | `#C87D55` (đồng/đất nung) | Badge KM, giá ưu đãi, hover phụ |
| `--color-bg` | `#FAF8F5` (kem) | Nền trang |
| `--color-surface` | `#FFFFFF` | Thẻ SP, modal, bảng |
| `--color-text` | `#1E1E1E` | Tiêu đề |
| `--color-text-2` | `#4A4A4A` | Nội dung |
| `--color-text-muted` | `#7A7A7A` | Chú thích, thương hiệu |
| `--color-success` | `#2E7D32` | Còn hàng, thanh toán thành công |
| `--color-warning` | `#ED6C02` | Chờ xử lý, sắp hết |
| `--color-danger` | `#C62828` | Lỗi, hủy, giảm mạnh |
| `--color-border` | `#E8E0D8` (đề xuất) | Đường chia, viền input |

### 2.2 Typography (hỗ trợ đầy đủ tiếng Việt)

| Vai trò | Font đề xuất | Cỡ/đậm |
|---|---|---|
| Heading | Playfair Display **hoặc** Be Vietnam Pro SemiBold | H1 32–40 · H2 26–32 · H3 20–24 |
| Body/UI | Be Vietnam Pro **hoặc** Inter | 16px, line-height 1.5–1.6 |
| Caption/nhãn | Cùng font UI, Medium | 13–14px, letter-spacing nhẹ |

### 2.3 Lưới, khoảng cách, bo góc, bóng

- **8px grid:** 8 · 16 · 24 · 32 · 48 · 64 (token `--space-*`).
- **Container:** max-width **1280px**, padding ngang 16 (mobile) → 24 (desktop).
- **Lưới cột:** Desktop 12 cột (4 thẻ SP/hàng) · Tablet 8 cột (2–3 thẻ) · Mobile 4 cột (1–2 thẻ, menu → Drawer).
- **Breakpoint đề xuất:** `≤575px` mobile · `576–991px` tablet · `≥992px` desktop. (Giữ thống nhất toàn site.)
- Bo góc: thẻ/input/nút 8–12px (`--radius-*`); bóng đổ mềm 1 mức thống nhất cho card/modal (`--shadow-*`).

## 3. Component Spec (đặc tả để vẽ Photoshop & code thống nhất)

> Mọi component phải đủ **5 trạng thái**: Default · Hover · Active/Focus · Loading · Disabled/Error.

| Component | Kích thước/đặc tả | Trạng thái & tương tác |
|---|---|---|
| **Header sticky** | Cao ~72px desktop; logo trái, menu giữa, search+cart+admin phải. Thu nhỏ khi cuộn (giữ sticky). Mobile: logo + icon search/cart + hamburger → Drawer | Mega-menu Sản phẩm (danh mục + thương hiệu); badge sl trên icon giỏ; focus-visible rõ |
| **Search box (Header)** | Input + nút kính lúp; gọn mobile (icon mở rộng) | Live gợi ý (nếu làm) không chặn Enter → `products.html?q=`; Esc đóng gợi ý |
| **Product Card** | Ảnh 1:1, badge KM góc trái-trên (`-20%`, `Bán chạy`, `Nổi bật`), tên 2 dòng ellipsis, thương hiệu muted, giá KM accent + giá gốc gạch ngang, nút Thêm vào giỏ + icon chi tiết | Hover: ảnh zoom nhẹ + bóng nâng; Quick Add → Toast; click thẻ (trừ nút) → chi tiết |
| **Button** | Primary (nền `--color-primary`, chữ trắng): cao 44–48px, padding 16–24. Secondary (viền primary). Danger cho Hủy/Xóa | Hover đậm/nhẹ nền; Active nhấn; Loading spinner + khóa click; Disabled xám + không tương tác |
| **Input/Form** | Label trên, input cao 44px, viền `--color-border`, lỗi đỏ + thông báo dưới ô | Focus viền accent; Error: viền+icon+text đỏ; Success (đạt): viền xanh khi hợp lệ ở checkout |
| **Badge/Chip** | Chip lọc đang chọn (Active Filter Chip) có dấu ×; nhãn trạng thái đơn màu theo semantic | × xóa từng bộ lọc; nhãn đơn không bấm được (chỉ hiển thị) |
| **Modal** | Xác nhận hủy, cổng thanh toán, đăng nhập admin: overlay mờ 40%, card trắng bo 12px, nút đóng ×, Esc đóng | Không đóng khi đang xử lý thanh toán (chống mất giao dịch) |
| **Toast** | Góc dưới-phải (desktop), tự ẩn 3s, icon ✓/⚠/✕ theo loại | Thêm giỏ, sao chép mã, lưu thành công |
| **Pagination** | Số trang + Trước/Sau, trang hiện tại nền primary | Giữ nguyên bộ lọc khi đổi trang (params trên URL) |
| **Tabs (chi tiết SP)** | 4 tab theo doc 03; mobile cuộn ngang/accordion | Tab đầu mặc định; chuyển tab mượt jQuery |
| **Empty/Error State** | Icon minh họa nhẹ + tiêu đề + nút hành động (Xóa bộ lọc / Tiếp tục mua sắm / Về trang chủ) | Dùng cho: không tìm thấy SP, giỏ trống, không có đơn, lỗi tải dữ liệu |
| **Skeleton/Loading** | Khối xám nhấp nháy đúng kích thước card (trang chủ/products khi nạp dữ liệu) | Tránh nhảy layout; spinner cục bộ cho nút submit |
| **Timeline đơn hàng** | 4 bước ngang (mobile dọc): Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành; Đã hủy → đỏ toàn timeline | Bước hiện tại nổi bật, bước đã qua có ✓ |
| **Steps checkout** | Tiến trình 3 bước: 1 Giỏ hàng → 2 Đặt hàng/Thanh toán → 3 Hoàn tất | Nổi bật bước hiện tại; không cho quay lui bằng bước khi đang ở gateway |

## 4. Responsive theo trang (tóm tắt — chi tiết từng trang ở doc 03/04)

| Khối | Desktop ≥992 | Tablet 576–991 | Mobile ≤575 |
|---|---|---|---|
| Header | Menu ngang + mega-menu | Menu rút gọn | Hamburger → Drawer trái |
| Lưới SP | 4/hàng (trang chủ) · 3/hàng sau sidebar (products) | 3/hàng · 2/hàng | 2/hàng (card gọn) hoặc 1/hàng nếu ảnh lớn |
| Sidebar lọc | Cột trái cố định | Thu thành nút "Bộ lọc" mở drawer | Drawer dưới, nút Áp dụng |
| Chi tiết SP | Gallery trái / thông tin phải 55:45 | Xếp dọc, gallery trên | Xếp dọc; nút Mua ngay dính đáy (sticky bottom bar) |
| Cart/Checkout | Bảng trái + tóm tắt phải (sticky) | Tóm tắt xuống dưới | Tóm tắt xuống dưới; nút chính dính đáy |
| Admin | Sidebar trái + nội dung | Sidebar thu icon | Sidebar → tab dưới/top bar |

## 5. Spec Photoshop (cắt ảnh chuẩn từng vị trí)

| Tài nguyên | Kích thước thiết kế | Xuất web | Dung lượng | Ghi chú |
|---|---|---|---|---|
| Hero banner trang chủ | 1920 × 720 (16:6) desktop; bản mobile 1200 × 900 (4:3) | WebP/JPG | < 250KB | Gradient overlay tối nhẹ bên trái cho chữ + CTA |
| Banner KM phụ (trang chủ/promotions) | 1200 × 400 (ngang) hoặc vuông 800 × 800 | WebP/JPG | < 200KB | Để trống vùng chữ nếu code sẽ chèn chữ lên |
| Banner trang giới thiệu | 1920 × 600 | WebP/JPG | < 250KB | Ảnh showroom/không gian sống |
| Ảnh sản phẩm | Vuông **1000 × 1000** (1:1) — thống nhất; phương án phụ 4:3 (1200 × 900) chỉ khi gallery cần | WebP/JPG, nền trung tính sáng | < 120KB/ảnh | 3–5 ảnh/SP (chính + góc); ánh sáng/zoom nhất quán |
| Ảnh danh mục | 800 × 600 (4:3) không gian theo phòng | WebP/JPG | < 150KB | Phòng khách/ngủ/ăn/làm việc/trang trí |
| Logo thương hiệu | Trong suốt PNG/SVG, cao ~40–64px | PNG/SVG | < 50KB | Hàng thương hiệu trang chủ |
| Icon (giỏ, tìm, điện thoại...) | SVG ưu tiên; PNG 2x nếu dùng ảnh | SVG/PNG | Nhẹ | Không dùng icon chụp màn hình |
| Ảnh About (quy trình/showroom) | 1200 × 800 | WebP/JPG | < 200KB | — |

**Quy trình Photoshop → Web:** thiết kế lớp riêng (text/banner/badge) → xuất đúng kích thước trên → nén tối ưu → đặt vào `assets/images/<nhóm>/` với tên không dấu, rõ nghĩa (`ban-sofa-phong-khach.webp`) → ghi file `.psd` gốc vào `assets/psd/`.

## 6. Wireframe tham chiếu

Wireframe từng trang (khối, thứ tự, tương tác, edge case) nằm ở **doc 03** (khám phá) và **doc 04** (thương mại + admin). Doc này là hệ thống component/tokens dùng chung cho cả hai. Khi code, không tự chế màu/font/khoảng cách ngoài bảng token — cần thêm token thì sửa doc này trước.
