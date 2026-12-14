---
name: hz-admin-analytics
description: Trang quản trị admin.html của Nội thất HZ với thống kê biểu đồ Chart.js. Dùng khi sửa Admin, dashboard, báo cáo, KPI.
---
# HZ Admin Analytics
## Nguồn sự thật
- Trang: `admin.html` (sidebar 5 pane, pane-analytics), tính toán: `js/admin-stats-core.js` (HZStats.compute), vẽ: `js/admin-stats.js`.
- Tài liệu: `docs/10-admin-dashboard-analytics-spec.md`. Chart offline: `assets/js/chart.min.js` (Chart.js 4.4.1).
## Quy tắc bắt buộc
1. Số liệu tính từ HZStore thật (getProducts/getOrders/getCategories) — cấm số bịa/hardcode.
2. Doanh thu = đơn chưa "Đã hủy"; AOV = doanh thu / đơn chưa hủy; doanh thu 7 ngày theo NgayDat; doanh thu danh mục map ChiTiet.MaSP->MaDM.
3. Trước khi vẽ lại chart phải destroy chart cũ (tránh chồng/lỗi Chart.js khi mở pane lặp lại).
4. Vẽ lại khi click sidebar analytics qua handler delegated — cấm polling setInterval dài hạn.
5. Sắp hết hàng = TonKho<=5 và đang bán; top bán chạy theo LuotBan.
6. CSV xuất có BOM UTF-8 để Excel đọc đúng tiếng Việt. Mọi dữ liệu hiển thị qua HZUI.esc.
7. Giữ đúng 1 H1/trang; Admin đăng nhập mô phỏng admin/hz123 (sessionStorage hz_admin).
## Kiểm thử tối thiểu
`node --check js/admin-stats-core.js js/admin-stats.js`; xong phải chạy scripts/check-links.py; mở Admin>Thống kê: 4 KPI + 4 chart, không lỗi console.
