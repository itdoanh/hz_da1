---
name: hz-ecommerce-logic
description: Logic thương mại điện tử HZ — schema JSON sản phẩm/đơn/giỏ, tìm kiếm lọc AND, tính tiền giỏ/mã khuyến mãi/freeship, tạo mã đơn, thanh toán trực tuyến mô phỏng, máy trạng thái đơn. Dùng khi code cart/checkout/orders/admin/products.
---

# hz-ecommerce-logic — Nghiệp vụ HZ

Nguồn chi tiết: `docs/01` (UML/dữ liệu), `docs/03`+`docs/04` (logic trang), `docs/06` (URL params).

## Dữ liệu

- SP bắt buộc: MaSP, TenSP, MaDM, MaTH, GiaGoc, GiaKhuyenMai (≤ GiaGoc), DanhSachHinhAnh, ThanhPhan, CongDung, MoTaChiTiet, TonKho, LuotBan, LaNoiBat, LaBanChay, TrangThai (Hoạt động|Ngừng bán).
- Đơn: MaDH=`HZ-YYYYMMDD-XXXX`; snapshot TenSP/DonGia vào CHI_TIET_DON_HANG; TongThanhToan=TongTienHang−GiamGia+PhiVanChuyen.
- Tiền: số nguyên VNĐ, hiển thị vi-VN ₫.

## Logic khóa cứng

- Lọc products: AND giữa q (bỏ dấu, không hoa-thường)/category/brand/khoảng giá/promotion; chỉ SP Hoạt động phía khách; đồng bộ URL params (q,category,brand,promotion,minPrice,maxPrice,sort,page).
- Giỏ ở localStorage; badge mọi trang; SL kẹp 1..TonKho; freeship theo `FREE_SHIP_THRESHOLD` (mặc định đề xuất 5.000.000đ, phí `SHIP_FEE` 30.000đ — cấu hình hằng số 1 chỗ).
- Mã KM: validate tồn tại/còn hạn/đạt DonToiThieu; % hoặc tiền cố định; sai → giữ nguyên tổng cũ, lỗi inline.
- Thanh toán chỉ mô phỏng (QR/thẻ/ví/COD): không lưu dữ liệu thẻ thật; QR tự sinh nội dung số tiền+mã đơn; đếm ngược phiên; khóa nút chống tạo trùng đơn; hủy giữa chừng → giữ giỏ, không tạo đơn; chỉ xóa giỏ sau thành công.
- State machine đơn: Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành; Đã hủy chỉ từ Chờ xác nhận (hoàn kho, đã trả → Hoàn tiền). Admin chỉ chuyển trạng thái hợp lệ.
- Admin CRUD sửa kho dùng chung → khách thấy ngay; sửa TonKho phải được cart/checkout kiểm tra lại lúc đặt.

## Validate

SĐT VN `^0[3-9]\d{8}$`, email chuẩn, họ tên/chí bắt buộc ở checkout; lỗi → đỏ dưới ô + focus ô đầu. Escape dữ liệu người dùng khi render DOM.
