# 10 — Đặc tả trang Quản trị Admin + Thống kê (HZ)

## 1. Định vị
`admin.html` là khu vực **riêng** (không lẫn với trang khách): đăng nhập mô phỏng
(`admin/hz123`, phiên `sessionStorage hz_admin`), bố cục sidebar + nội dung,
5 pane: Tổng quan · Sản phẩm · Đơn hàng · Liên hệ · **Thống kê & Tìm kiếm** (mới).

Mọi thay đổi ở Admin (thêm/sửa/xoá SP, đổi trạng thái đơn) phản ánh tức thì sang
giao diện khách qua `HZStore` (localStorage) và tự nạp lại index vector.

## 2. Thống kê tính từ dữ liệu thật (không bịa số)
Nguồn: `HZStore.getProducts()/getOrders()/getCategories()` tại `js/admin-stats-core.js` (`HZStats.compute()`).

| Chỉ số | Định nghĩa |
|---|---|
| Doanh thu | Σ `TongThanhToan` các đơn **chưa huỷ** |
| Đơn chờ xử lý | Đơn `Chờ xác nhận` |
| Giá trị đơn TB (AOV) | Doanh thu ÷ số đơn chưa huỷ |
| Doanh thu 7 ngày | Gom theo `NgayDat` (YYYY-MM-DD), 7 ngày gần nhất kể cả ngày 0₫ |
| Doanh thu theo danh mục | Map `ChiTiet.MaSP → MaDM`, cộng `ThanhTien` |
| Tồn kho theo danh mục | Σ `TonKho` (không âm) theo `MaDM` |
| Top bán chạy | Sắp xếp `LuotBan` giảm dần, lấy 6 |
| Sắp hết hàng | SP đang bán có `TonKho ≤ 5`, sắp xếp tăng dần tồn |

## 3. Hiển thị (`js/admin-stats.js` + Chart.js 4.4.1 bán offline `assets/js/chart.min.js`)
- 4 thẻ KPI: Doanh thu · Đơn hàng (+chờ xử lý) · SP đang bán (+tổng tồn) · AOV.
- 4 biểu đồ: cột doanh thu 7 ngày · doughnut trạng thái đơn · cột ngang doanh thu danh mục · cột tồn kho danh mục.
  Màu theo palette HZ. Huỷ chart cũ trước khi vẽ lại (`destroy`) tránh chồng biểu đồ khi mở pane nhiều lần.
- Danh sách: Top 6 bán chạy (hạng huy hiệu + ảnh), Sắp hết hàng (cảnh báo ⚠), Xu hướng tìm kiếm thiết bị này.
- Khối Chỉ mục vector: trạng thái index + nút **Nạp lại index ngay** + lệnh Python đối chứng.
- Nút **Xuất báo cáo CSV** (BOM UTF-8, tải `hz-bao-cao.csv`).
- Vẽ lại khi bấm mục Thống kê ở sidebar (`data-pane="analytics"`) — không dùng vòng lặp polling.

## 4. Nghiệm thu
1. Đăng nhập sai → báo lỗi; đúng → vào Tổng quan.
2. Mở Thống kê: KPI khớp tính tay với dữ liệu mẫu (đổi 1 đơn → KPI đổi).
3. 4 biểu đồ hiện, không lỗi console; chuyển pane qua lại không chồng chart.
4. Thêm SP mới ở pane Sản phẩm → quay lại Thống kê: số SP/tồn kho tăng; tìm kiếm ở trang khách thấy SP mới (auto-index).
5. Xuất CSV mở được bằng Excel (đúng dấu tiếng Việt nhờ BOM).
