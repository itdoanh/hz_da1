# 08 — LỘ TRÌNH CODE (SAU KHI DUYỆT) & CHECKLIST NGHIỆM THU MỨC TỐT

> **Gate:** Chỉ thực hiện lộ trình này khi chủ dự án nói "oke" / "bắt đầu code". Giữa các phase báo cáo + ảnh kiểm chứng; không tự ý đổi spec đã duyệt (muốn đổi → sửa doc trước).

## Lộ trình theo Phase

| Phase | Việc làm | Đầu ra kiểm chứng |
|---|---|---|
| **0. Nền** | `data/*.json` mẫu (≥12 SP đủ 5 danh mục, ≥3 thương hiệu, ≥3 mã KM), `data-store` nạp localStorage; `css/tokens.css` + reset/layout/components; Header/Footer + Dreamweaver `.dwt` | Mở 1 trang mẫu: header đồng bộ, tokens đúng doc 02, không lỗi console |
| **1. Khám phá** | index, about, products (lọc/sắp xếp/phân trang/URL sync), product-detail (gallery/tabs/mua ngay), promotions (sao chép mã) | Demo luồng Khá: tìm+lọc đa tiêu chí, nổi bật/bán chạy/KM hiện đúng cờ dữ liệu |
| **2. Thương mại** | cart (SL/mã/freeship), checkout (validate + COD + modal QR/thẻ/ví mô phỏng + đếm ngược), orders (banner/tra cứu/hủy/timeline), contact (lưu LIEN_HE) | Happy path doc 04 chạy trọn; test edge case giỏ trống/mã sai/form lỗi/hết phiên QR |
| **3. Admin** | Đăng nhập mô phỏng, tổng quan, CRUD SP đủ trường, quản lý đơn theo State Machine, xem liên hệ | Sửa 1 SP giá → products thấy ngay; duyệt 1 đơn → orders khách cập nhật |
| **4. Hoàn thiện** | Responsive toàn site, ảnh Photoshop đúng spec KB, lazy-load, W3C validate, rà link gãy, accessibility (focus/tương phản), chuẩn bị hồ sơ nộp | Checklist dưới đạt hết; ảnh chụp từng trang desktop/tablet/mobile |

**Thứ tự ưu tiên khi thiếu thời gian:** Phase 0 → 1 (products + detail) → 2 (cart/checkout/orders) → 3 → polish Phase 4. Không cắt component dùng chung để chạy nhanh rồi sửa lại.

## Checklist nghiệm thu Mức Tốt (đánh dấu khi kiểm chứng thật)

### Kiến thức & công cụ
- [ ] HTML5 ngữ nghĩa, 1×H1/trang, qua W3C Validator; ảnh đủ `alt`
- [ ] CSS BEM + tokens, Flexbox/Grid, Mobile-First responsive 3 mức
- [ ] JS ES6+ tách lớp Data/Logic/UI; jQuery dùng cho DOM/hiệu ứng
- [ ] Dreamweaver: Site + Template `.dwt` áp dụng, Check Links không broken link
- [ ] Photoshop: banner/ảnh SP đúng kích thước & dung lượng doc 02, có `.psd` gốc

### Mức Đạt
- [ ] Menu ngang đầy đủ ở mọi trang; đủ 10 trang truy cập được ≤2 nhấp từ Header
- [ ] SP đủ trường: tên, thương hiệu, giá, ảnh, thành phần, công dụng, mô tả chi tiết

### Mức Khá
- [ ] Tìm theo tên + lọc Danh mục/Thương hiệu/Khoảng giá **đồng thời** (AND), sắp xếp, phân trang
- [ ] Phân khu rõ: Nổi bật / Bán chạy / Khuyến mãi ở trang chủ + trang promotions

### Mức Tốt
- [ ] Giao diện: Design System nhất quán, 5 trạng thái tương tác, Empty/Loading/Error states
- [ ] Giỏ hàng: thêm/sửa/xóa, badge toàn site, kiểm tra tồn kho, tính lại tức thì
- [ ] Mã giảm giá: validate hạn/ngưỡng, áp vào cart & checkout nhất quán
- [ ] Đặt hàng + thanh toán trực tuyến mô phỏng: QR/thẻ/ví/COD, đếm ngược, tạo mã đơn, xóa giỏ sau thành công
- [ ] Quản lý đơn (khách): tra cứu mã/SĐT, timeline, hủy đúng điều kiện + hoàn kho
- [ ] Quản trị: CRUD SP, quản lý đơn/thanh toán, dữ liệu đồng bộ tức thì phía khách

## Hồ sơ bàn giao nộp bài

1. Báo cáo Word/PDF theo mẫu bộ môn (chuyển từ `docs/00–08` + ảnh chụp giao diện + sơ đồ UML/ERD/Sitemap/Wireframe).
2. Thư mục dự án chạy được bằng Dreamweaver hoặc Live Server (kèm `data/` mẫu + bộ Skills).
3. Thư mục `assets/psd/` (gốc Photoshop) đóng gói riêng nếu nặng.
