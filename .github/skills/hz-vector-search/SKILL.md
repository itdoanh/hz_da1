---
name: hz-vector-search
description: Tìm kiếm vector TF-IDF + cosine và gợi ý học từ hành vi cho Nội thất HZ. Dùng khi sửa Search, autocomplete, gợi ý, index sản phẩm.
---
# HZ Vector Search & Recommendation
## Nguồn sự thật
- Engine: `js/vector-search.js` (HZVector), `js/recommender.js` (HZReco), UI: `js/smart-search.js`.
- Tài liệu: `docs/09-vector-search-ai-recommendation.md`. Index tĩnh đối chứng: `data/vector-index.json`.
## Quy tắc bắt buộc
1. Văn bản SP = MaSP+TenSP+TenDM+TenTH+ThanhPhan+CongDung+TuKhoa+MoTaChiTiet+MoTaNgan; bỏ dấu, stopword, token >1 ký tự.
2. TF-IDF: `(1+ln tf)*(ln((N+1)/(df+1))+1)`, chuẩn hoá L2. Điểm = cosine + boost (trùng tên +0.15, cờ +0.03, LuotBan, hết hàng -0.1).
3. Tự nạp: `ensureIndex()` so hàm băm danh mục; băm đổi (Admin thêm/sửa/xoá) thì dựng lại — KHÔNG yêu cầu tải lại trang, KHÔNG thêm nút thủ công là thay thế.
4. Trang Sản phẩm có q: tập ứng viên = kết quả vector (search-filter.js), không lọc substring đè lên vector. Mặc định sort theo điểm khi có q; có sort=relevance.
5. Hành vi học vào `hz_behavior_v1`: view=1, search_click=2, quick_add=3, buy=5; recency decay `1/(1+ngày*0.08)`; tối đa 400 sự kiện.
6. Giữ sự kiện `hz:cart-changed` từ data-store để khối gợi ý tự vẽ lại. Mọi chuỗi người dùng phải qua `HZUI.esc`.
7. Trung thực: ghi "trên thiết bị này"; không bịa embedding/server ML. Muốn index tĩnh: `python scripts/build-vector-index.py`.
## Kiểm thử tối thiểu
`node --check js/vector-search.js js/recommender.js js/smart-search.js`; gõ "ghe an" (không dấu) phải ra gợi ý; thêm SP ở Admin phải tìm thấy ngay không reload.
