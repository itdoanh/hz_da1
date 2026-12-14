# 03 — PHẦN 3: WIREFRAME & LOGIC TRANG KHÁM PHÁ (5 trang)

> Đọc kèm: Design System `docs/02`, Sitemap `docs/06`, ERD/Data `docs/01`.  
> Quy ước chung mọi trang: Header sticky + Footer dùng chung (Dreamweaver Template `.dwt`), badge giỏ đồng bộ, breadcrumb nơi cần.

---

## Trang 1 — `index.html` (Trang chủ)

### Bố cục khối (trên → xuống)
```text
[Header sticky: Logo | Menu | Search | Cart(badge) | Admin]
[Hero Slider 1920×720: ảnh không gian sống + tiêu đề + CTA "Xem sản phẩm"/"Khuyến mãi"]
[Thanh cam kết: Giao lắp tận nhà | Bảo hành dài hạn | Đổi trả 7 ngày | Tư vấn miễn phí]
[Danh mục không gian nổi bật: 5 thẻ ảnh phòng → products.html?category=]
[Sản phẩm NỔI BẬT: tiêu đề + tab/carousel + lưới 4 card/hàng + nút Xem tất cả]
[Khuyến mãi nổi bật: banner KM + đếm ngược + mã giảm tiêu biểu + SP đang giảm giá]
[Sản phẩm BÁN CHẠY: lưới 4 card/hàng theo LuotBan + nút Xem tất cả]
[Thương hiệu đối tác: hàng logo]
[Đánh giá khách hàng: 3 thẻ review]
[CTA tư vấn / Về showroom]
[Footer]
```

### Logic & tương tác
| Khối | Dữ liệu vào | Xử lý | Ra |
|---|---|---|---|
| Hero slider | Danh sách banner (mặc định cấu hình/Photoshop) | Tự chuyển 5s, nút prev/next + dấu chấm, pause khi hover | CTA → products/promotions |
| Nổi bật | `LaNoiBat=true, TrangThai=Hoạt động` | Lấy tối đa 8, hiển thị 4/hàng (+carousel/tab nếu chọn) | Card → chi tiết; Thêm nhanh → Toast + badge +1 |
| Khuyến mãi | `GiaKhuyenMai < GiaGoc` + KM còn hạn | Đếm ngược tới NgàyKetThuc của chiến dịch gần nhất; hiện mã tiêu biểu có nút Sao chép | Sao chép → clipboard + Toast "Đã sao chép" |
| Bán chạy | `LaBanChay=true` (ưu tiên LuotBan cao) | Sắp xếp LuotBan giảm dần, tối đa 8 | Như trên |
| Danh mục/Thương hiệu | DANH_MUC / THUONG_HIEU | Click → `products.html?category=<slug>` / `?brand=<MaTH>` | Xem doc 06 |

### Edge case
- Kho nổi bật/bán chạy rỗng (fix data hoặc admin tắt hết) → ẩn nguyên khối (không hiện khối trống).
- Ảnh lỗi → thay ảnh placeholder đồng nhất + `alt` mô tả sản phẩm.

---

## Trang 2 — `about.html` (Giới thiệu)

### Bố cục khối
```text
[Breadcrumb: Trang chủ / Giới thiệu]
[Banner câu chuyện HZ 1920×600 + tiêu đề]
[Tầm nhìn – Sứ mệnh – Giá trị cốt lõi: 3 thẻ]
[Câu chuyện thương hiệu: ảnh + văn bản xen kẽ]
[Quy trình chế tác & kiểm định chất liệu: 4 bước ngang]
[Số liệu ấn tượng: năm kinh nghiệm / mẫu SP / khách hàng / showroom — đếm số khi cuộn tới]
[Hệ thống Showroom: địa chỉ từng cơ sở + bản đồ]
[CTA: Xem sản phẩm | Liên hệ tư vấn]
```

### Logic & tương tác
- **Scroll Reveal** (jQuery): khối hiện mờ dần khi vào khung nhìn; tắt hiệu ứng nếu người dùng bật `prefers-reduced-motion`.
- Đếm số liệu chạy 1 lần khi lần đầu hiện trong viewport.
- Bản đồ: Google Maps Embed (hoặc ảnh bản đồ tĩnh nếu không có key) — không chặn tải trang (lazy iframe).

### Edge case
- Embed bản đồ lỗi → vẫn hiển thị địa chỉ chữ + nút "Chỉ đường" mở Google Maps theo địa chỉ.

---

## Trang 3 — `products.html` (Danh sách & Tìm kiếm/Lọc) ★ trang lõi Mức Khá

### Bố cục khối
```text
[Breadcrumb + Tiêu đề danh mục (đổi theo ?category= nếu có)]
[Layout 2 cột: Sidebar lọc (trái, ~260px) | Nội dung (phải)]
  Sidebar: Ô tìm từ khóa | Danh mục (radio/checkbox) | Thương hiệu (checkbox)
           | Khoảng giá (min–max / slider) | Chỉ "Đang khuyến mãi" (switch)
           | Nút: Xóa tất cả bộ lọc
  Nội dung: Thanh công cụ [Số kết quả | Sắp xếp: Mới nhất/Bán chạy/Giá tăng/Giá giảm]
            [Active Filter Chips: các lọc đang bật, bấm × xóa từng cái]
            [Lưới thẻ SP 3–4 cột]
            [Phân trang]
```

### Logic & tương tác (chi tiết)
| Bước | Xử lý |
|---|---|
| 1. Đọc params | `q, category, brand, minPrice, maxPrice, promotion, sort, page` từ URL → khởi tạo state bộ lọc |
| 2. Lọc AND | Theo thứ tự: từ khóa (tên/thương hiệu/danh mục, bỏ dấu, không hoa-thường) ∩ danh mục ∩ thương hiệu ∩ khoảng giá ∩ (promotion → GiaKM<GiaGoc) ∩ TrangThai=Hoạt động |
| 3. Sắp xếp | Mới nhất (MaSP/theo ngày thêm gần nhất — quy ước dùng thứ tự thêm vào kho), Bán chạy (LuotBan ↓), Giá tăng/giảm (theo GiaKhuyenMai nếu có, ngược lại GiaGoc) |
| 4. Đồng bộ URL | Mọi thay đổi lọc/sắp xếp/phân trang cập nhật query string (history không tải lại trang) → F5/chia sẻ link giữ đúng kết quả |
| 5. Render | Lưới card + "Hiển thị X sản phẩm" + chips; mỗi chip × → bỏ đúng điều kiện đó + cập nhật URL |

### Edge case
- **Không có kết quả:** Empty State "Không tìm thấy sản phẩm phù hợp" + nút **Xóa bộ lọc** + gợi ý danh mục nổi bật.
- Giá min > max: báo lỗi inline dưới ô giá, không lọc.
- Từ khóa chứa ký tự đặc biệt: escape trước khi so khớp, không lỗi JS.
- Link param không hợp lệ (category lạ): coi như không lọc + Toast nhẹ "Danh mục không tồn tại" (tuỳ chọn).

**Mobile/Tablet:** Sidebar thu thành nút **"Bộ lọc (n)"** mở Drawer chứa toàn bộ lọc + nút Áp dụng/Xóa; thanh công cụ giữ nguyên.

---

## Trang 4 — `product-detail.html` (Chi tiết sản phẩm) ★ bắt buộc đủ thuộc tính Mức Đạt

### Bố cục khối
```text
[Breadcrumb: Trang chủ / Sản phẩm / <Danh mục> / <Tên SP>]
[Cột trái: Gallery — ảnh lớn (zoom khi hover/click) + dãy ảnh thu nhỏ]
[Cột phải: Thương hiệu | Tên SP (H1) | Mã SP | Đánh giá sao (nếu có) |
           Giá KM (lớn, accent) + Giá gốc gạch ngang + badge % |
           Tình trạng kho (Còn hàng/Sắp hết/Hết hàng) |
           Chọn màu/biến thể (nếu có) | Bộ chọn số lượng (− SL +) |
           [Thêm vào giỏ] [Mua ngay] | Cam kết ngắn: bảo hành/đổi trả/giao lắp]
[Tab thông tin:
  Tab 1 Mô tả chi tiết & Kích thước   ← MoTaChiTiet
  Tab 2 Thành phần & Chất liệu        ← ThanhPhan
  Tab 3 Công dụng & Hướng dẫn sử dụng  ← CongDung
  Tab 4 Chính sách bảo hành & Đánh giá]
[Sản phẩm liên quan: cùng danh mục hoặc thương hiệu, tối đa 4 card]
[SP vừa xem (nếu bật): hàng nhỏ cuối trang]
```

### Logic & tương tác
| Hành động | Xử lý |
|---|---|
| Nạp trang | Đọc `?id=<MaSP>`; không có/sai id → thông báo không tìm thấy + nút về danh sách SP (không hiện trang trắng) |
| Gallery | Click thumbnail/ảnh lớn đổi ảnh mượt (fade jQuery); ảnh lỗi → placeholder |
| Số lượng | Kẹp 1..TonKho; vượt → Toast "Chỉ còn X sản phẩm"; hết hàng (TonKho=0) → khóa nút Mua/Thêm, hiện "Hết hàng" |
| Thêm vào giỏ | Cộng dồn nếu SP đã có trong giỏ (kiểm tra tổng ≤ TonKho, vượt thì báo) → Toast + badge; ở lại trang |
| Mua ngay | Thêm vào giỏ (hoặc đặt cờ mua-ngay) → thẳng `checkout.html` (chỉ SP này nếu là mua ngay — quy ước: mua ngay qua giỏ tạm, vẫn giữ nguyên các món khác nếu đã có? **Mặc định: Mua ngay chỉ tạo đơn gồm đúng SP này + SL đã chọn**, không ảnh hưởng giỏ cũ — ghi rõ khi code) |
| Liên quan | Cùng MaDM (loại chính nó), ưu tiên cùng MaTH; <4 thì bổ sung nổi bật |

### Edge case
- SP `Ngừng bán`: khách không vào được chi tiết (chuyển về danh sách + thông báo).
- Giá KM trống: chỉ hiện giá gốc, ẩn badge %.

---

## Trang 5 — `promotions.html` (Khuyến mãi)

### Bố cục khối
```text
[Breadcrumb]
[Banner chiến dịch lớn (Photoshop) + đếm ngược kết thúc]
[Danh sách Voucher: thẻ mã — Tên CT | Code | Điều kiện (đơn tối thiểu) | Hạn dùng |
                    nút [Sao chép mã] [Dùng ngay → cart.html]]
[Danh sách SP đang giảm giá: lưới card (lọc GiaKM<GiaGoc) + sắp xếp theo % giảm]
[Điều kiện/điều khoản chương trình (nội dung tĩnh)]
```

### Logic & tương tác
- **Sao chép mã:** `navigator.clipboard` (fallback `execCommand`) → Toast "Đã sao chép mã HZ..." + **lưu mã gợi ý vào localStorage** để trang cart tự điền sẵn (người dùng vẫn sửa được).
- Chỉ hiện mã còn hạn (`Now ∈ [NgayBatDau, NgayKetThuc]`); mã hết hạn ẩn hoặc làm mờ + nhãn "Đã kết thúc" (quy ước: ẩn).
- Đếm ngược về 0 → thông báo chiến dịch kết thúc, danh sách SP giảm giá tải lại theo dữ liệu hiện tại.

### Edge case
- Clipboard bị chặn (trình duyệt quyền): hiện mã trong ô text để người dùng tự copy + hướng dẫn.
