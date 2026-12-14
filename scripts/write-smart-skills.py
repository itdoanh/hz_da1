import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
vec="""---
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
"""
adm="""---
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
"""
for root in ['.cursor/skills','.github/skills']:
    for name,body in [('hz-vector-search',vec),('hz-admin-analytics',adm)]:
        d=R/root/name; d.mkdir(parents=True,exist_ok=True)
        (d/'SKILL.md').write_text(body,encoding='utf-8')
        print(d/'SKILL.md')
p=R/'AGENTS.md'
if p.exists():
    t=p.read_text(encoding='utf-8')
    note="- Tìm kiếm/AI gợi ý: skill `hz-vector-search` + `docs/09-vector-search-ai-recommendation.md`\n- Admin thống kê: skill `hz-admin-analytics` + `docs/10-admin-dashboard-analytics-spec.md`\n"
    if 'hz-vector-search' not in t:
        p.write_text(t.rstrip()+"\n\n## Smart Search & Admin Analytics\n"+note,encoding='utf-8'); print('AGENTS updated')
print('done')
