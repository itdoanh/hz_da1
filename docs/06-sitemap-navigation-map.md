# 06 — SITEMAP & SƠ ĐỒ QUAN HỆ TRANG (Navigation Map)

## 1. Menu ngang dùng chung (Primary Navigation)

```text
Header sticky (mọi trang khách):
[Logo HZ → index]  Trang chủ | Giới thiệu | Sản phẩm ▾ | Khuyến mãi | Tra cứu đơn | Liên hệ   [🔍 Search] [🛒 Giỏ (badge)] [Admin]
Mega-menu "Sản phẩm" ▾: theo DANH_MUC (Phòng khách…) + theo THUONG_HIEU + "Tất cả sản phẩm"
Mobile (≤991px): [☰ Drawer: toàn bộ menu] [🔍] [🛒 badge] [Logo]
```

> Từ bất kỳ trang nào (1–9), người dùng tới được mọi trang còn lại tối đa 2 cú nhấp qua Header/Footer.

## 2. Sitemap dạng cây

```text
index.html ──┬─ about.html
             ├─ products.html ──── product-detail.html?id=MaSP ──┬─ cart.html ──▶ checkout.html ──▶ orders.html?orderCode=
             │        ▲                                          └─ (Mua ngay) ───────▶ checkout.html
             │        │
             ├─ promotions.html ──(SP giảm giá)──▶ product-detail.html · (Dùng mã)──▶ cart.html
             ├─ cart.html ──▶ checkout.html
             ├─ orders.html (tra cứu)
             ├─ contact.html
             └─ admin.html (chỉ Admin; khách không cần nhưng vẫn truy cập được màn hình đăng nhập mô phỏng)
```

## 3. Ma trận chuyển trang cốt lõi (nguồn → hành động → đích → dữ liệu truyền)

| Trang nguồn | Hành động | Trang đích | Dữ liệu truyền theo |
|---|---|---|---|
| Mọi trang (Header) | Nhập từ khóa + Enter | `products.html` | `?q=<từ khóa>` |
| Menu / index (Danh mục) | Chọn 1 danh mục | `products.html` | `?category=<slug>` |
| Menu mega / index (Thương hiệu) | Chọn 1 thương hiệu | `products.html` | `?brand=<MaTH>` |
| index / promotions | Banner/chương trình KM | `promotions.html` | — (hoặc `?campaign=<id>` tuỳ chọn) |
| index / products / promotions | Click thẻ SP | `product-detail.html` | `?id=<MaSP>` |
| product-detail | "Thêm vào giỏ" | (ở lại) + Toast | Ghi localStorage giỏ; badge +SL |
| product-detail | "Mua ngay" | `checkout.html` | Cờ mua-ngay (sessionStorage): đúng SP+SL đã chọn |
| cart | "Tiến hành đặt hàng" | `checkout.html` | Toàn bộ giỏ + mã KM đang áp dụng (localStorage) |
| promotions | "Dùng ngay" (trên thẻ mã) | `cart.html` | Mã gợi ý lưu localStorage để tự điền |
| checkout | Hoàn tất (COD/online thành công) | `orders.html` | `?orderCode=HZ-...` |
| checkout | "Quay lại giỏ" | `cart.html` | Giữ nguyên giỏ (chưa tạo đơn) |
| orders | Tra cứu (mã/SĐT) | (ở lại, lọc danh sách) | — |
| about / contact / footer | CTA | `products.html` / `contact.html` | Theo từng CTA |
| admin | CRUD SP / đổi trạng thái đơn | (cập nhật kho dùng chung) | Tự phản ánh ở products/index/orders khi tải lại/lọc |

## 4. URL Params chuẩn (hợp đồng giữa các trang — không tự đổi tên khi code)

| Trang | Param | Ý nghĩa | Ví dụ |
|---|---|---|---|
| products.html | `q` | Từ khóa tìm kiếm | `?q=ghe%20sofa` |
| products.html | `category` | Slug danh mục | `?category=phong-khach` |
| products.html | `brand` | Mã thương hiệu | `?brand=TH001` |
| products.html | `promotion` | `1` = chỉ SP giảm giá | `?promotion=1` |
| products.html | `minPrice`,`maxPrice` | Khoảng giá (VNĐ) | `?minPrice=1000000&maxPrice=5000000` |
| products.html | `sort` | `new\|sold\|price-asc\|price-desc` | `?sort=price-asc` |
| products.html | `page` | Số trang (mặc định 1) | `?page=2` |
| product-detail.html | `id` | Mã SP | `?id=SP001` |
| orders.html | `orderCode` | Mã đơn vừa tạo (banner thành công) | `?orderCode=HZ-20261210-AB12` |

**Quy tắc đồng bộ:** products ghi state lọc xuống URL bằng `history.replaceState` (F5 giữ kết quả, nút Back không kẹt vòng lặp lọc). checkout đọc giỏ từ localStorage (không tin params giá tiền trên URL).
