# 09 — Tìm kiếm Vector & Gợi ý thông minh (HZ)

## 1. Mục tiêu
Nút Search và khối gợi ý phải "đỉnh nhất" trong phạm vi đồ án tĩnh (không server ML):
tìm theo **ngữ nghĩa** (không cần khớp nguyên chuỗi), tự nạp khi có sản phẩm mới,
học sở thích từ hành vi trên thiết bị hiện tại. Dữ liệu đủ lớn: **53 sản phẩm, ≥10/danh mục**.

## 2. Kiến trúc (3 lớp client-side)

| Lớp | File | Chức năng |
|---|---|---|
| Mô hình vector | `js/vector-search.js` (`HZVector`) | TF-IDF + cosine, bỏ dấu tiếng Việt, stopword, chuẩn hoá L2 |
| Cá nhân hoá | `js/recommender.js` (`HZReco`) | Hồ sơ sở thích = tổng có trọng số vector các SP đã xem/mua; recency-decay |
| Giao diện | `js/smart-search.js`, `js/search-filter.js`, `js/pages.js` | Autocomplete header, xếp hạng trang Sản phẩm, "SP liên quan", khối Gợi ý |

Pipeline song song phía máy chủ phát triển (tùy chọn, không bắt buộc khi chạy web):
`scripts/build-vector-index.py` → `data/vector-index.json` (vocab, IDF, vector chuẩn hoá từng SP).

## 3. Vector hoá văn bản
- **Trường văn bản** mỗi SP: `MaSP + TenSP + TenDM + TenTH + ThanhPhan + CongDung + TuKhoa + MoTaChiTiet + MoTaNgan`.
- **Token hoá:** bỏ dấu (`normalize NFD`, đ→d), tách `[a-z0-9]+`, bỏ stopword VN, bỏ token 1 ký tự.
- **TF** = `1+ln(tf)`, **IDF** = `ln((N+1)/(df+1))+1`, chuẩn hoá L2 từng vector.
- **Điểm** = cosine(query, doc) + boost: trùng tên nguyên câu +0.15, Nổi bật/Bán chạy +0.03 mỗi cờ,
  `min(0.05, LuotBan/10000)`, hết hàng −0.1.

## 4. Tự nạp dữ liệu khi có sản phẩm mới (auto-index)
1. Hàm băm danh mục `hashProducts()` = nối `MaSP:TênSP:Giá:TrạngThái` của mọi SP.
2. Mỗi lần gọi `ensureIndex(products)`: nếu băm khác băm đã lập → dựng lại toàn bộ index trong bộ nhớ.
3. Admin thêm/sửa/xoá (`S.upsertProduct/deleteProduct`) đổi băm → lần tìm/gợi ý tiếp theo tự dùng
   index mới, không cần tải lại trang, không cần bấm nút.
4. Nút "Nạp lại index ngay" ở Admin (`#hz-rebuild-vector`) ép dựng lại thủ công + toast xác nhận.
5. Offline/tĩnh: chạy `python scripts/build-vector-index.py` để sinh `data/vector-index.json`.

## 5. Tìm kiếm thông minh (nút Search)
- **Autocomplete header (mọi trang):** gõ → 6 gợi ý điểm cao nhất kèm ảnh/giá/danh mục;
  mục "Đang được tìm nhiều" (từ `HZReco.trendingQueries`), mùi "Bạn hay xem {danh mục}".
  Chọn gợi ý → ghi sự kiện `search_click` (trọng số 2) → mở chi tiết.
  Enter/chọn "Xem tất cả" → `products.html?q=…` và ghi truy vấn.
- **Trang Sản phẩm:** khi có `q`, bộ lọc dùng kết quả vector làm tập ứng viên
  (thay lọc substring cũ); mặc định "Mới nhất" khi có từ khoá xếp theo điểm vector giảm dần;
  tuỳ chọn sắp xếp "✦ Liên quan nhất (Vector)" (`sort=relevance`).
- Truy vấn không dấu vẫn khớp ("ghe an go" → "Ghế ăn gỗ…") nhờ bỏ dấu cả hai phía.

## 6. Gợi ý học máy tại thiết bị (content-based recommender)
- **Sự kiện học** (localStorage `hz_behavior_v1`, tối đa 400 sự kiện): `view`=1 (mở chi tiết),
  `search_click`=2, `quick_add`=3 (Thêm vào giỏ), `buy`=5 (đặt hàng thành công).
- **Hồ sơ sở thích:** cộng vector SP × trọng số × hệ số suy giảm theo thời gian `1/(1+số ngày×0.08)`,
  chuẩn hoá; cộng điểm ái mộ danh mục/thương hiệu.
- **Chấm điểm ứng viên:** `2.2×cosine(hồ sơ, SP) + 0.25 nếu hay xem danh mục + 0.12 nếu hay xem thương hiệu
  + độ phổ biến (LuotBan/800, trần 0.5) + cờ Nổi bật/Bán chạy + giảm giá − hết hàng`.
- **Hiển thị:** khối "Gợi ý dành riêng cho bạn" (trang chủ `#hz-reco-grid`), "Có thể bạn cũng thích"
  (trang Sản phẩm), "Sản phẩm liên quan" ở chi tiết dùng `HZVector.similar()` (cộng điểm cùng danh mục/thương hiệu).
  Mỗi thẻ gợi ý kèm lý do ("Bạn hay xem Phòng khách", "Bán chạy"…).
- **Tự cập nhật:** `data-store.js` phát sự kiện `hz:cart-changed` mỗi thay đổi giỏ → khối gợi ý vẽ lại ngay.

## 7. Dữ liệu kiểm chứng
| Danh mục | Mã | Số SP |
|---|---|---|
| Phòng khách | DM01 | 12 |
| Phòng ngủ | DM02 | 10 |
| Phòng ăn | DM03 | 11 |
| Làm việc | DM04 | 10 |
| Trang trí | DM05 | 10 |
| **Tổng** | | **53** |

Mỗi SP có đủ `TuKhoa`, `MoTaNgan`, 3 ảnh SVG. Sinh dữ liệu: `scripts/expand-catalog.py`.

## 8. Hạn chế trung thực
- Mô hình TF-IDF từ khoá, chưa phải embedding ngữ nghĩa sâu (word2vec/transformer).
  Nâng cấp thật cần server + model; với đồ án tĩnh, TF-IDF + boost là phương án đúng mức.
- Hành vi học lưu **trên thiết bị** (localStorage), không đồng bộ đa thiết bị — đúng tuyên bố
  "trên thiết bị này" ở giao diện.
- Script Python là công cụ sinh index tĩnh cho đối chứng/phụ lục; web chạy trực tiếp bằng index JS.
