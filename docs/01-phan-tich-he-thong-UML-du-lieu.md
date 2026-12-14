# 01 — PHẦN 1: PHÂN TÍCH HỆ THỐNG (UML & DỮ LIỆU)

> Mục đích: đặc tả mức thực thi để code đúng & viết báo cáo. Ký hiệu: `<<include>>` = luôn kèm, `<<extend>>` = điều kiện.

## 1. Actors & Use Case tổng thể

```text
                    ┌──────────────── HZ WEBSITE ────────────────┐
Khách vãng lai ────▶│ UC01 Xem Trang chủ (nổi bật/bán chạy/KM)   │
(Guest)             │ UC02 Xem Giới thiệu                        │
                    │ UC03 Xem DS & Chi tiết SP                  │
                    │ UC04 Tìm kiếm & Lọc/Sắp xếp SP             │
                    │ UC05 Gửi Liên hệ                           │
                    │                                            │
Khách mua hàng ────▶│ UC04 + UC06 Quản lý Giỏ hàng (thêm/sửa/xóa) │  (Customer kế thừa Guest)
(Customer)          │ UC07 Áp mã khuyến mãi                      │
                    │ UC08 Đặt hàng                              │
                    │ UC09 Thanh toán trực tuyến (mô phỏng)      │
                    │ UC10 Tra cứu / Xem lịch sử đơn             │
                    │ UC11 Hủy đơn (khi Chờ xác nhận)            │
                    │                                            │
Admin HZ ──────────▶│ UC12 Đăng nhập quản trị (mô phỏng)         │
                    │ UC13 Quản lý Danh mục & Thương hiệu        │
                    │ UC14 CRUD Sản phẩm (đủ 7+ thuộc tính)      │
                    │ UC15 Quản lý Đơn hàng & Thanh toán         │
                    │ UC16 Xem tin Liên hệ                       │
                    └────────────────────────────────────────────┘
Quan hệ: UC08 <<include>> UC06(đọc giỏ) + UC07(tuỳ chọn) ; UC09 <<extend>> UC08 (khi chọn online)
         UC11 <<extend>> UC10 (chỉ khi trạng thái = Chờ xác nhận)
```

### 1.1 Bảng Use Case × Actor × Trang × Mức đánh giá

| UC | Tên | Actor | Trang chính | Mức |
|---|---|---|---|---|
| UC01 | Xem trang chủ | Guest+ | index | Đạt/Khá |
| UC02 | Xem giới thiệu | Guest+ | about | Đạt |
| UC03 | Xem DS & chi tiết SP | Guest+ | products, product-detail | Đạt |
| UC04 | Tìm kiếm/lọc/sắp xếp | Guest+ | products (+Header search) | Khá |
| UC05 | Gửi liên hệ | Guest+ | contact | Đạt |
| UC06 | Quản lý giỏ hàng | Customer | cart (+Header badge) | Tốt |
| UC07 | Áp mã khuyến mãi | Customer | cart/promotions→cart | Tốt |
| UC08 | Đặt hàng | Customer | checkout | Tốt |
| UC09 | Thanh toán trực tuyến mô phỏng | Customer | checkout (modal gateway) | Tốt |
| UC10 | Tra cứu/lịch sử đơn | Customer | orders | Tốt |
| UC11 | Hủy đơn | Customer | orders | Tốt |
| UC12–16 | Quản trị | Admin | admin | Tốt |

## 2. Đặc tả kịch bản chi tiết (Use Case Specifications)

### UC04 — Tìm kiếm & Lọc sản phẩm (Khá → nền của Tốt)

| Mục | Nội dung |
|---|---|
| Tiền điều kiện | Có dữ liệu SP (mặc định từ `data/products.json` hoặc kho admin). |
| Luồng chính | 1) Vào từ Header (`?q=`), Menu/Danh mục (`?category=`), Thương hiệu (`?brand=`), KM (`?promotion=1`) hoặc trực tiếp. 2) Hệ thống đọc URL params → khởi tạo bộ lọc. 3) Người dùng chỉnh Sidebar/ô tìm kiếm/sắp xếp → lọc **AND** tức thì (không tải lại trang) → render lưới SP + số kết quả + Active Filter Chips. |
| Luồng rẽ | Không có kết quả → Empty State + gợi ý xóa bộ lọc (xem doc 03). |
| Hậu điều kiện | URL đồng bộ với bộ lọc hiện tại (chia sẻ/làm tươi trang giữ đúng kết quả). |
| Quy tắc | Từ khóa so khớp không phân biệt hoa/thường, bỏ dấu tiếng Việt; khoảng giá gồm min/max; chỉ SP `TrangThai=Hoạt động` hiển thị phía khách. |

### UC06+UC07 — Giỏ hàng & Mã khuyến mãi (Tốt)

| Mục | Nội dung |
|---|---|
| Tiền điều kiện | Đã chọn ít nhất 1 SP (Quick Add ở card, hoặc Thêm/Mua ngay ở chi tiết). |
| Luồng chính | Thêm SP → lưu localStorage (MaSP, SL, màu, đơn giá tại thời điểm) → badge Header +1, Toast xác nhận. Ở cart: sửa SL (kẹp 1..TonKho) → tính lại: Tạm tính, Giảm (nếu có mã), Phí ship, Tổng. Nhập mã → validate (tồn tại, còn hạn, đạt ĐơnToiThieu) → áp dụng. |
| Luồng rẽ | SL vượt tồn kho → báo lỗi + kẹp về TonKho. Mã sai/hết hạn/chưa đạt ngưỡng → lỗi inline, giữ nguyên tổng cũ. Giỏ trống → Empty State. |
| Hậu điều kiện | Giỏ sẵn sàng cho checkout (kèm mã đang áp dụng). |

### UC08+UC09 — Đặt hàng & Thanh toán trực tuyến mô phỏng (Tốt) — luồng chuẩn Mức Tốt

| Mục | Nội dung |
|---|---|
| Tiền điều kiện | Giỏ ≠ rỗng. |
| Luồng chính — Đặt hàng | 1) Nhập thông tin nhận hàng (Họ tên, SĐT, Email, Tỉnh/Quận/Địa chỉ, Ghi chú) → validate toàn form. 2) Chọn phương thức: QR VietQR / Thẻ / Ví / COD. 3) Bấm "Hoàn tất đặt hàng". |
| Luồng chính — Online | 4a) Mở modal cổng thanh toán mô phỏng: QR động (nội dung = số tiền + mã đơn tạm) **hoặc** form thẻ (validate định dạng). Đếm ngược phiên (vd 5 phút). 4b) Xác nhận giao dịch → tạo MaTT (Trạng thái: Đã thanh toán), MaDH. |
| Luồng chính — COD | 4c) Bỏ qua gateway → MaTT trạng thái Chưa thanh toán (thu khi nhận), MaDH trạng thái Chờ xác nhận. |
| Hậu điều kiện | Lưu đơn CHITIET_DON_HANG + THANH_TOAN; trừ TonKho, cộng LuotBan; **xóa giỏ**; chuyển `orders.html?orderCode=HZ-...` kèm màn hình xác nhận. |
| Luồng rẽ | Form lỗi → không tạo đơn, focus ô lỗi đầu tiên. Hết phiên thanh toán → thông báo, cho thử lại/xác nhận thủ công. Hủy giữa gateway → giữ nguyên giỏ, không tạo đơn. |
| Ngoại lệ | Hai lần bấm "Hoàn tất" liên tiếp → khóa nút (Loading/Disabled) chống tạo trùng đơn. |

**Sequence (rút gọn):**
```text
Customer → checkout.html: submit form hợp lệ
checkout → OrderService: createOrder(cart, customer, paymentMethod)
OrderService → PaymentGateway(mô phỏng): [online] initSession(order) → QR/card form + countdown
PaymentGateway → Customer: confirm success
checkout → OrderService: finalize(order, payment) → lưu DON_HANG+CHI_TIET+THANH_TOAN, trừ kho
checkout → CartService: clear()
checkout → orders.html?orderCode=...: redirect + success banner
```

### UC10+UC11 — Tra cứu & Hủy đơn

- Tra cứu bằng Mã đơn **hoặc** SĐT → danh sách đơn của khách (từ đơn đã lưu trên trình duyệt; nếu nhập mã của đơn chưa có trên máy này → thông báo không tìm thấy + hướng dẫn kiểm tra mã).
- Timeline 4 bước theo TrangThaiDonHang. Nút Hủy chỉ bật khi `Chờ xác nhận`; hủy có modal xác nhận → trạng thái `Đã hủy`, hoàn TonKho, (nếu đã thanh toán online → TrangThaiThanhToan = Hoàn tiền — mô phỏng).

### UC14 — Admin CRUD sản phẩm (đồng bộ tức thì phía khách)

Thêm/Sửa/Xóa với đủ trường: TenSP, MaDM, MaTH, GiaGoc, GiaKhuyenMai, gallery ảnh, ThanhPhan, CongDung, MoTaChiTiet, TonKho, cờ LaNoiBat/LaBanChay, TrangThai. Validate: giá KM ≤ giá gốc (nếu có), TonKho ≥ 0, bắt buộc tên/thương hiệu/danh mục/giá. Lưu vào kho dữ liệu dùng chung → `products.html`/`index.html` phản ánh ngay lần tải/lọc tiếp theo (không cần reload DB).

### UC15 — Admin quản lý đơn

Lọc theo trạng thái, xem chi tiết (SP đã mua, tiền, thanh toán), đổi TrangThaiDonHang theo đúng chuỗi chuyển trạng thái (§4), xác nhận TrangThaiThanhToan. Mọi đổi trạng thái phản ánh sang `orders.html` của khách.

## 3. Mô hình dữ liệu (ERD — 8 thực thể + Liên hệ)

```text
DANH_MUC 1───∞ SAN_PHAM ∞───1 THUONG_HIEU
SAN_PHAM 1───∞ CHI_TIET_DON_HANG ∞───1 DON_HANG 1───1 THANH_TOAN
GIO_HANG (session) ∞─── SAN_PHAM      KHUYEN_MAI (mã giảm áp vào GIO_HANG/DON_HANG)
LIEN_HE (độc lập, Admin xem)
```

| Thực thể | Khóa | FK | Ý nghĩa nghiệp vụ |
|---|---|---|---|
| DANH_MUC | MaDM | — | Phòng khách/ngủ/ăn/làm việc/trang trí |
| THUONG_HIEU | MaTH | — | HZ Signature, Nordic Craft, WoodLine... |
| SAN_PHAM | MaSP | MaDM, MaTH | SP với ThanhPhan/CongDung/GiaGoc/GiaKM/TonKho/LuotBan/cờ nổi bật-bán chạy |
| KHUYEN_MAI | MaKM | — | CodeGiamGia, LoaiGiam (%/tiền), DonToiThieu, hạn |
| GIO_HANG | MaGioHang (session) | MaSP (trong items) | localStorage phía trình duyệt |
| DON_HANG | MaDH | — | Thông tin nhận hàng + tổng tiền + trạng thái |
| CHI_TIET_DON_HANG | (MaDH, MaSP) | MaDH, MaSP | Snapshot tên/giá tại thời điểm mua |
| THANH_TOAN | MaTT | MaDH | Phương thức + MaGiaoDich + trạng thái |
| LIEN_HE | MaLH | — | Tin nhắn từ form liên hệ |

## 4. State Machine — Trạng thái đơn & thanh toán

```text
Đơn hàng:        [*] → Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành
                   │            │
                   └─→ Đã hủy ←─┘        (chỉ hủy khi Chờ xác nhận; Đã hủy là cuối)
Thanh toán:      [*] → Chưa thanh toán → Đã thanh toán → Hoàn tiền (khi hủy đơn đã trả)
COD: khởi tạo ở Chưa thanh toán; online: chỉ sang Đã thanh toán sau gateway xác nhận.
```

Quy tắc chuyển trạng thái hợp lệ (Admin dùng): không nhảy cóc ngược (vd Hoàn thành → Đang giao); giao diện admin chỉ hiển thị nút chuyển hợp lệ theo máy trạng thái này.

## 5. Data Dictionary (chi tiết ở `data/*.schema.json` khi code — bản đặc tả ở đây)

### SAN_PHAM (trung tâm của hệ thống)

| Trường | Kiểu | Bắt buộc | Ràng buộc / ghi chú |
|---|---|---|---|
| MaSP | string (PK) | ✓ | vd `SP001`, duy nhất |
| TenSP | string | ✓ | 5–120 ký tự |
| MaDM / MaTH | string (FK) | ✓ | Phải tồn tại trong DANH_MUC/THUONG_HIEU |
| GiaGoc | number | ✓ | > 0 (VNĐ) |
| GiaKhuyenMai | number\|null | — | 0 < KM ≤ GiaGoc; badge % tự tính |
| DanhSachHinhAnh | string[] | ✓ | ≥1 ảnh, ảnh[0] là ảnh chính |
| ThanhPhan | string | ✓ | Chất liệu (gỗ/vải/đệm/khung...) — hiển thị Tab 2 chi tiết SP |
| CongDung | string | ✓ | Công dụng/không gian phù hợp — Tab 3 |
| MoTaChiTiet | string | ✓ | Kích thước/bảo hành/bảo quản — Tab 1 & 4 |
| TonKho / LuotBan | int | ✓ | ≥ 0 |
| LaNoiBat / LaBanChay | bool | ✓ | Quyết định phân khu trang chủ |
| TrangThai | enum | ✓ | `Hoạt động` \| `Ngừng bán` |

### DON_HANG / THANH_TOAN / KHUYEN_MAI / GIO_HANG / LIEN_HE (tóm tắt)

| Thực thể | Trường cốt lõi | Ràng buộc chính |
|---|---|---|
| DON_HANG | MaDH (`HZ-YYYYMMDD-XXXX`), NgayDat, HoTenNguoiNhan, SoDienThoai (regex VN), Email, DiaChiGiaoHang, GhiChu, TongTienHang, GiamGia, PhiVanChuyen, TongThanhToan, TrangThaiDonHang | TongThanhToan = TongTienHang − GiamGia + PhiVanChuyen |
| CHI_TIET_DON_HANG | MaDH, MaSP, TenSPLuuTru, SoLuong, DonGia, ThanhTien | ThanhTien = SL × DonGia |
| THANH_TOAN | MaTT, MaDH, PhuongThuc (QR/Thẻ/Ví/COD), MaGiaoDich, SoTien, TrangThaiThanhToan, ThoiGianThanhToan | SoTien = TongThanhToan |
| KHUYEN_MAI | CodeGiamGia, LoaiGiam, GiaTriGiam, DonToiThieu, NgayBatDau/KetThuc | Mã hết hạn hoặc chưa đạt ngưỡng → không áp được |
| GIO_HANG item | MaSP, SoLuong, BienTheMauSac, DonGiaTaiThoiDiem | SL ≤ TonKho hiện tại |
| LIEN_HE | HoTen, Email, SoDienThoai, ChuDe, NoiDung, NgayGui, TrangThaiXuLy | Validate như form liên hệ |

File dữ liệu mẫu tương ứng: `data/products.json`, `data/categories.json`, `data/brands.json`, `data/promotions.json` (tạo ở giai đoạn code; schema theo bảng trên).
