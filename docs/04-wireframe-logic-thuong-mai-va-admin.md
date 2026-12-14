# 04 — PHẦN 4: WIREFRAME & LOGIC THƯƠNG MẠI ĐIỆN TỬ + QUẢN TRỊ (Mức Tốt)

> Đọc kèm: `docs/01` §2–4 (Use Case, State Machine), `docs/02` (component), `docs/06` (điều hướng).

---

## Trang 6 — `cart.html` (Giỏ hàng) ★ Mức Tốt

### Bố cục khối
```text
[Breadcrumb + Bước tiến trình ❶ Giỏ hàng — ❷ Đặt hàng — ❸ Hoàn tất]
[2 cột: Trái = bảng giỏ | Phải (sticky) = Tóm tắt đơn hàng]
Bảng giỏ: [Ảnh+Tên+Thuộc tính | Đơn giá | Số lượng (− SL +) | Thành tiền | Xóa]
Tóm tắt:  [Ô nhập mã giảm giá + nút Áp dụng | Mã đang áp dụng (chip × xóa)]
          Tạm tính / Giảm giá / Phí vận chuyển (ước tính) / TỔNG CỘNG
          [Tiếp tục mua sắm] [Tiến hành đặt hàng → checkout.html]
[Dưới: gợi ý "có thể bạn quan tâm" (tuỳ chọn, 4 card)]
```

### Logic & tương tác
| Hành động | Xử lý |
|---|---|
| Vào trang | Đọc giỏ localStorage; rỗng → Empty State (icon giỏ + nút "Tiếp tục mua sắm" → products) |
| Đổi SL | Kẹp 1..TonKho hiện tại (SP có thể đã bị admin sửa kho) → tính lại thành tiền/tạm tính/tổng ngay; SL=0 qua nút − → hỏi xóa hoặc về 0 thì xóa dòng (quy ước: − tới 0 = xóa dòng, có Toast hoàn tác tuỳ chọn) |
| Xóa dòng | Xóa khỏi giỏ, tính lại, badge Header cập nhật |
| Áp mã KM | Validate: tồn tại + còn hạn + Tạm tính ≥ DonToiThieu → GiamGia = %×Tạm tính (tối đa theo cấu hình) hoặc số tiền cố định; mã sai → lỗi đỏ dưới ô nhập, **không đổi tổng cũ**; đổi mã khác thay thế mã cũ |
| Phí vận chuyển ước tính | Theo ngưỡng freeship (quy ước cấu hình `SHIP_FEE`, `FREE_SHIP_THRESHOLD` ở doc 01/07 —vd freeship đơn ≥ 5.000.000đ, ngược lại 30.000đ; số tiền cuối chốt ở checkout theo địa chỉ). Đạt ngưỡng → "Miễn phí" xanh |
| Sang checkout | Giữ nguyên toàn bộ giỏ + mã đang áp dụng (localStorage) |

### Edge case
- SP trong giỏ bị admin đặt `Ngừng bán`/xóa: dòng đó báo "không còn bán" + nút xóa; checkout chặn nếu còn dòng lỗi.
- Người dùng mở 2 tab: giỏ đồng bộ qua `storage` event (tuỳ chọn nâng cao) — tối thiểu đọc lại localStorage khi vào trang.

---

## Trang 7 — `checkout.html` (Đặt hàng & Thanh toán trực tuyến) ★ đỉnh Mức Tốt

### Bố cục khối
```text
[Breadcrumb + Bước tiến trình ❶ — ❷(đang ở) — ❸]
[2 cột: Trái = Form + Phương thức thanh toán | Phải (sticky) = Tóm tắt đơn (đọc giỏ) ]
Form nhận hàng: Họ tên* | SĐT* | Email* | Tỉnh/TP* | Quận/Huyện* | Địa chỉ chi tiết* | Ghi chú
Phương thức (radio cards):
  (•) Thanh toán trực tuyến qua QR chuyển khoản (VietQR mô phỏng)
  ( ) Thanh toán thẻ ATM/Visa/Mastercard (mô phỏng)
  ( ) Ví điện tử MoMo/VNPay (mô phỏng)
  ( ) Thanh toán khi nhận hàng (COD)
[checkbox Đồng ý điều khoản*]  [← Về giỏ hàng]  [Hoàn tất đặt hàng]
[Modal cổng thanh toán — chỉ khi chọn online:
   QR: mã QR động + số tiền + nội dung CK (mã đơn tạm) + bộ đếm ngược phiên + nút "Tôi đã chuyển/thanh toán"
   Thẻ: form số thẻ/MM/YY/CVC validate định dạng + nút Thanh toán
   Ví: chọn ví (mô phỏng) + nút Xác nhận qua ứng dụng → giả lập chờ 2–3s → thành công]
```

### Logic & tương tác (theo doc 01 UC08/UC09)

**1. Vào trang:** giỏ rỗng → chuyển `cart.html` + Toast; dòng giỏ lỗi (hết hàng/ngừng bán) → chặn đặt, liệt kê + link về giỏ.
Tóm tắt bên phải **chỉ đọc** (sửa giỏ phải quay lại cart) — hiển thị SP, SL, giá, giảm giá, phí ship (theo địa chỉ đã chọn nếu có cấu hình theo tỉnh; mặc định áp ngưỡng freeship như cart), tổng thanh toán.

**2. Validate (trước khi bấm Hoàn tất):**
| Trường | Quy tắc |
|---|---|
| Họ tên | ≥ 2 ký tự, chỉ chữ/khoảng trắng |
| SĐT | Regex VN: `^0[3-9]\d{8}$` (10 số, đầu 03–09) |
| Email | Regex email chuẩn |
| Tỉnh/Quận/Địa chỉ | Bắt buộc chọn/nhập |
| Điều khoản | Phải tick |

Lỗi → thông báo đỏ dưới từng ô + focus ô lỗi đầu tiên + không tạo đơn.

**3. Đặt hàng:**
- **COD:** tạo đơn (MaDH `HZ-YYYYMMDD-XXXX` ngẫu nhiên 4 ký tự duy nhất), THANH_TOAN = Chưa thanh toán/PhuongThuc=COD → trừ kho, cộng LuotBan → xóa giỏ → `orders.html?orderCode=...` (banner thành công).
- **Online (mô phỏng):** mở modal gateway **trước khi** chốt đơn cuối:
  - QR: sinh QR từ nội dung `HZSHOP|{MaDH_tam}|{TongThanhToan}` (thư viện QR phía client khi code; không gọi API thật), đếm ngược 5 phút; quá hạn → thông báo phiên hết hạn, nút "Tạo mã mới"/"Đổi COD".
  - Thẻ: validate 16 số (Luhn tuỳ chọn), MM/YY tương lai, CVC 3 số; **không lưu số thẻ thật** — chỉ ghi MaGiaoDich mô phỏng (`TXN...`).
  - Ví: giả lập chờ xử lý thành công.
  - Bấm xác nhận thành công → nút khóa chống double-submit từ lúc Hoàn tất → tạo đơn + THANH_TOAN=Đã thanh toán → như COD.
  - Đóng/hủy modal giữa chừng: **không tạo đơn, giữ nguyên giỏ** (nút Hoàn tất mở khóa).

**4. Sau thành công:** xóa giỏ + mã KM đã dùng (nếu là mã 1 lần dùng theo cấu hình), badge về 0.

### Edge case
- Mã KM hết hạn giữa cart→checkout (đổi thời gian): checkout kiểm tra lại, bỏ giảm giá + cảnh báo, tính lại tổng.
- Tồn kho bị trừ bởi "đơn khác" (2 tab): kiểm tra lại TonKho lúc finalize; không đủ → báo lỗi, không tạo đơn.
- Không có mạng: trang vẫn chạy vì dữ liệu cục bộ (điểm mạnh mô phỏng) — QR tự sinh phía client.

---

## Trang 8 — `orders.html` (Xác nhận & Tra cứu đơn khách hàng)

### Bố cục khối
```text
[Banner thành công (chỉ khi vừa đặt xong, có ?orderCode=): ✓ Đặt hàng thành công!
   Mã đơn HZ-... | Phương thức thanh toán + trạng thái | nút Xem chi tiết / Tiếp tục mua sắm]
[Khối tra cứu: Ô nhập Mã đơn HOẶC SĐT + nút Tra cứu]
[Danh sách đơn của khách: thẻ đơn — Mã đơn, Ngày đặt, SP đã mua (thu gọn),
   Tổng tiền, Nhãn trạng thái, Timeline 4 bước]
[Chi tiết hóa đơn (mở rộng/modal): bảng SP + SL + đơn giá + thành tiền,
   địa chỉ nhận, thanh toán, ghi chú + nút [Hủy đơn hàng] khi đủ điều kiện]
```

### Logic & tương tác
- Vừa đặt xong: banner dựa `orderCode` **và** đơn phải tồn tại trong kho đơn của trình duyệt; code lạ/không tồn tại → bỏ banner, hiện danh sách bình thường.
- Danh sách mặc định: đơn đã lưu trên trình duyệt này, mới nhất trên. Tra cứu: lọc theo mã (chính xác, không hoa-thường) hoặc SĐT (lọc theo người nhận) trên cùng kho.
- **Hủy đơn:** chỉ khi `TrangThaiDonHang = Chờ xác nhận` → Modal xác nhận (lưu ý hoàn tiền nếu đã trả online) → trạng thái `Đã hủy`, hoàn TonKho/LuotBan, nếu Đã thanh toán → Hoàn tiền; timeline chuyển đỏ.
- Admin đổi trạng thái (trang admin) → khách tải lại trang thấy trạng thái mới (cùng kho localStorage).

### Edge case
- Chưa có đơn nào: Empty State + nút "Mua sắm ngay".
- Tra cứu không thấy: thông báo rõ ("Không tìm thấy đơn — kiểm tra lại mã/SĐT") không hiện trang trắng.

---

## Trang 9 — `contact.html` (Liên hệ)

### Bố cục khối
```text
[Breadcrumb]
[2 cột: Trái = Thông tin HZ (địa chỉ, hotline, email, giờ mở cửa, mạng XH) |
         Phải = Form: Họ tên* | Email* | SĐT | Chủ đề (select: Tư vấn/Khiếu nại/Hợp tác/Khác) | Nội dung* | Gửi]
[Bản đồ showroom (lazy iframe) + nút Chỉ đường]
[FAQ: Accordion 4–6 câu (giao hàng, bảo hành, đổi trả, thanh toán, lắp đặt)]
```

### Logic & tương tác
- Validate giống checkout (Họ tên/Email/Nội dung bắt buộc; SĐT nếu nhập phải đúng regex VN) → lưu LIEN_HE (TrangThaiXuLy=Chưa xử lý) vào kho dùng chung để **Admin xem được ở admin.html** → Toast/banner "Đã tiếp nhận, HZ sẽ phản hồi sớm" + reset form.
- FAQ accordion mở/đóng 1 mục tại 1 thời điểm (jQuery slide).

### Edge case
- Gửi trùng liên tiếp: khóa nút khi đang lưu (loading ngắn).

---

## Trang 10 — `admin.html` (Quản trị) ★ đồng bộ tức thì phía khách

### Bố cục khối
```text
[Màn 1 — Đăng nhập mô phỏng: ô tài khoản/mật khẩu (mặc định cấu hình, vd admin/hz123)
         + thông báo "mô phỏng — chỉ dùng trong đồ án"]
[Màn 2 — Sau đăng nhập:
  Sidebar trái: [Tổng quan] [Sản phẩm] [Đơn hàng] [Liên hệ] [Đăng xuất]
  --- Tổng quan: 3 thẻ thống kê (Tổng SP đang bán | Tổng đơn | Doanh thu từ đơn Hoàn thành/Đã thanh toán)
  --- Sản phẩm: nút [+ Thêm sản phẩm] | ô tìm theo tên/MaSP |
      Bảng: Ảnh | Tên (MaSP) | Danh mục | Thương hiệu | Giá gốc/KM | Tồn kho | Cờ Nổi bật/Bán chạy | Trạng thái | [Sửa] [Xóa]
      Form thêm/sửa (modal/trang con): đủ trường doc 01 + upload/nhập đường dẫn ảnh (mô phỏng: nhập URL chọn từ ảnh sẵn có)
  --- Đơn hàng: bộ lọc trạng thái | Bảng: Mã đơn | Ngày | Khách | Tổng tiền | Thanh toán | Trạng thái |
      [Xem chi tiết] → modal hóa đơn + đổi TrạngThaiDonHang (chỉ chuyển hợp lệ theo State Machine doc 01) + xác nhận thanh toán
  --- Liên hệ: bảng tin nhắn | đánh dấu Đã xử lý / xem chi tiết]
```

### Logic & tương tác
- Đăng nhập sai → lỗi rõ ràng, không vào; đúng → session cờ trong sessionStorage (đóng tab phải đăng nhập lại — mô phỏng).
- CRUD sản phẩm validate theo doc 01 (bắt buộc tên/Danh mục/Thương hiệu/GiáGoc/Thành phần/Công dụng; KM ≤ Gốc; TonKho ≥ 0) → lưu kho dùng chung → **phía khách thấy ngay** (SP mới xuất hiện ở products/trang chủ nếu bật cờ tương ứng; SP ngừng bán biến mất phía khách nhưng lịch sử đơn cũ vẫn hiển thị nhờ snapshot TenSPLuuTru trong CHI_TIET_DON_HANG).
- Xóa SP đã có trong đơn cũ: vẫn cho xóa khỏi danh mục bán (đơn cũ giữ snapshot) — không phá dữ liệu lịch sử.
- Thống kê doanh thu: chỉ tính đơn không bị Hủy (theo cấu hình khi code); số liệu cập nhật sau mỗi thao tác đơn/SP.
- Đổi trạng thái đơn: chỉ hiển thị nút hợp lệ (vd Chờ xác nhận → Đã xác nhận/Hủy; Đang giao → Hoàn thành). Hủy ở admin cũng hoàn kho như khách hủy.

### Edge case
- Admin sửa TonKho nhỏ hơn SL trong giỏ của khách → cart/checkout xử lý như edge case trang 6/7.
- Chưa đăng nhập vào thẳng admin → màn hình đăng nhập (ẩn toàn bộ dữ liệu quản trị).

---

## Luồng xuyên suốt (happy path Mức Tốt — dùng để demo & kiểm thử)

```text
index (thấy SP bán chạy) → product-detail (chọn SL) → Thêm giỏ → cart (nhập mã HZMA10)
→ checkout (điền form, chọn QR) → modal QR quét/xác nhận → orders (thấy mã HZ-... + timeline Chờ xác nhận)
→ admin đăng nhập (tổng quan +1 đơn) → Đã xác nhận → Đang giao → Hoàn thành
→ orders.html của khách cập nhật timeline theo từng bước.
```
