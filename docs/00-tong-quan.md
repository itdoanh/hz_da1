# 00 — TỔNG QUAN ĐỀ TÀI

**Đề tài:** Xây dựng Website cho Cửa hàng Kinh doanh Nội thất HZ  
**Mục tiêu đánh giá:** Mức Tốt.

## 1. Bối cảnh & 3 bài toán cốt lõi

Cửa hàng HZ số hóa trưng bày, tư vấn và bán hàng trực tuyến. Hệ thống giải quyết:

1. **Trưng bày trực quan, chuẩn hóa thuộc tính nội thất:** tên, thương hiệu, giá, ảnh đa góc, thành phần/chất liệu, công dụng, kích thước, mô tả chi tiết.
2. **Khám phá & tìm kiếm tối ưu:** menu ngang mạch lạc; tìm nhanh; lọc theo tên/danh mục/thương hiệu/khoảng giá; nổi bật sản phẩm bán chạy/nổi bật/khuyến mãi.
3. **Chu trình thương mại điện tử hoàn chỉnh (Mức Tốt):** giỏ hàng động, đặt hàng, thanh toán trực tuyến mô phỏng (QR/chuyển khoản/ví/thẻ), theo dõi & quản lý đơn.

## 2. Đối tượng sử dụng

| Tác nhân | Nhu cầu chính | Trang liên quan |
|---|---|---|
| Khách vãng lai (Guest) | Xem/giới thiệu, xem SP, tìm kiếm/lọc, liên hệ | Tất cả trừ cart/checkout/orders/admin |
| Khách mua hàng (Customer) | = Guest + giỏ hàng, mã KM, đặt hàng, thanh toán online, tra cứu/hủy đơn | cart, checkout, orders |
| Admin HZ | Đăng nhập mô phỏng, CRUD danh mục/thương hiệu/SP, quản lý đơn & thanh toán | admin |

Chi tiết Use Case: `docs/01`.

## 3. Nền tảng công nghệ & công cụ (Hybrid Workflow)

| Công cụ | Vai trò trong dự án | Ghi chú tương thích |
|---|---|---|
| HTML5 / CSS3 / JS ES6+ / jQuery | Mã nguồn website thuần, chạy trực tiếp | Không framework nặng |
| JSON + Web Storage (localStorage) | Dữ liệu mẫu + giỏ/đơn/liên hệ phía trình duyệt | Mô phỏng API, mở đường nối Backend sau này |
| Adobe Photoshop | Mockup UI, banner hero/KM, xử lý ảnh SP (tách nền, WebP/JPG) | File gốc `.psd` ở `assets/psd/` |
| Adobe Dreamweaver | Site management, Template `.dwt`, broken-links, Live View đa thiết bị | Dùng song song VS Code/Cursor trên cùng thư mục gốc |
| VS Code / Cursor + AI Skills | IDE + AI Agent theo chuẩn `SKILL.md` | Skills ở `.cursor/skills/`, `.github/skills/` |

## 4. Phạm vi

- **Trong phạm vi:** 10 trang (khách + thương mại + admin mô phỏng), dữ liệu mẫu nội thất, tìm kiếm đa tiêu chí, giỏ/đơn/thanh toán mô phỏng, Design System, tài liệu phân tích đầy đủ cho báo cáo đồ án.
- **Ngoài phạm vi:** Backend thật, CSDL server, cổng thanh toán thật (chỉ mô phỏng), đăng ký/đăng nhập khách thật, vận chuyển thật. Nêu rõ "mô phỏng" trong báo cáo để tránh hiểu nhầm học thuật.

## 5. Tiêu chí nghiệm thu Mức Tốt (đối chiếu nhanh)

| Tiêu chí bộ môn | Đáp ứng bởi |
|---|---|
| Kiến thức/công cụ (HTML/CSS/JS/jQuery/Dreamweaver/Photoshop) | Chuẩn mã thuần + Dreamweaver Template/Site + ảnh/banner Photoshop + AI Skills |
| Mức Đạt: lý thuyết + giao diện cơ bản + menu ngang + thông tin SP | Đủ trường SP đặc thù + menu ngang 6 mục + combo tìm kiếm |
| Mức Khá: tìm đa tiêu chí, nổi bật/bán chạy/khuyến mãi | Lọc AND tên/Danh mục/Thương hiệu/giá + 3 phân khu trang chủ |
| Mức Tốt: giao diện đẹp/sáng tạo + giỏ/đặt/quản lý đơn/thanh toán online | Design System Japandi ấm + giỏ bền vững + mã KM + thanh toán mô phỏng hoàn chỉnh + tra cứu đơn + admin CRUD |

Checklist nghiệm thu chi tiết: `docs/08`.

> Review toàn hệ thống: skill `hz-system-review` (`.cursor/skills/hz-system-review/SKILL.md`). AI đợt cuối v3: `docs/11` mục 7.
