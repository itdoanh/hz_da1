import pathlib
R=pathlib.Path(__file__).resolve().parent.parent

note = """
## Cập nhật review — video giới thiệu dọc (9:16)
- Video: `video/hz-gioi-thieu-doc.mp4` (720x1280, ~199s, dung lượng ~8,2MB), dựng bằng `scripts/make-video.py` (Playwright quay trình duyệt thật ở viewport mobile + FFmpeg ghép đoạn, caption PIL, giọng đọc edge-tts vi-VN-NamMinhNeural).
- Kịch bản 11 cảnh: intro -> trang chủ -> tìm kiếm vectơ -> chi tiết SP001 -> AI ngữ cảnh sản phẩm đang xem -> hỏi "sofa phòng khách dưới 20 triệu" -> giỏ/thanh toán mô phỏng -> Admin (admin/hz123) -> Admin AI + Chart.js -> công nghệ nền -> outro.
- Khi review lại video: kiểm 720x1280, chạy đủ 11 cảnh, caption không che nút thao tác chính, FAB AI là SVG chat+sparkle, proactive chỉ badge không tự bật, menu Sản phẩm canh đều + dropdown không hụt, desktop chỉ 1 nút search (toggle kính lúp chỉ mobile), câu sofa phòng khách <20tr trả toàn sofa DM01 đúng ngân sách, chi tiết SP001 hiện chips ngữ cảnh (giá/mô tả/chất liệu/còn hàng/tương tự).
- Hạn chế đã biết: kích thước "220 x 95 x 85 cm" trên trang chi tiết là dòng chung do js/pages.js sinh (dữ liệu gốc không có số đo riêng từng mẫu) - AI phải nêu rõ caveat này, không khẳng định là số đo chính xác từng mẫu. Âm thanh lệch nhẹ ở cuối file do khoảng lặng giữa các đoạn giọng đọc (video dài hơn audio ~16s tổng) - chấp nhận cho bản demo, muốn khớp tuyệt đối cần căn lại từng đoạn bằng silencedetect.
"""
for loc in ['.cursor/skills/hz-system-review/SKILL.md','.github/skills/hz-system-review/SKILL.md']:
    p=R/loc; t=p.read_text(encoding='utf-8')
    if 'video giới thiệu dọc' not in t:
        p.write_text(t.rstrip()+note+'\n',encoding='utf-8'); print('updated',loc)

p11=R/'docs/11-ai-chat-sieu-nhe.md'; t11=p11.read_text(encoding='utf-8')
if '## 9. Video giới thiệu' not in t11:
    t11=t11.rstrip()+"""

## 9. Video giới thiệu dọc (9:16) — `video/hz-gioi-thieu-doc.mp4`
- Dựng bằng `scripts/make-video.py`: Playwright (Chromium, viewport 720x1280, is_mobile) tự thao tác trang thật -> FFmpeg (chuẩn hoá 720x1280, fade, overlay caption PIL, zoompan cho thẻ intro/tech/outro, nối đoạn re-encode) -> giọng đọc edge-tts `vi-VN-NamMinhNeural` (chia nhỏ theo câu + retry nhiều giọng do HoaiMyNeural bị service ngắt kết nối).
- 11 cảnh: intro HZ -> trang chủ -> tìm kiếm vectơ TF-IDF -> chi tiết SP001 -> AI nhận diện sản phẩm đang xem (chips giá/mô tả/chất liệu/còn hàng/tương tự) -> hỏi AI sofa phòng khách dưới 20 triệu (structuredSearch lọc loại+phòng+ngân sách) -> giỏ/mã HZMA10/thanh toán mô phỏng -> Admin admin/hz123 -> Admin AI + biểu đồ Chart.js -> công nghệ nền (localStorage `hz_store_v3`, TF-IDF cosine tự nạp theo hash, HZReco recency decay, Light AI intent+retrieval) -> outro.
- Đã kiểm frame trích xuất thật: intro zoom, trang chủ mobile, chi tiết SP001, giỏ hàng có SP001 + nút Cập nhật giỏ, Admin dashboard + Admin AI trả đúng doanh thu hôm nay từ HZStats, thẻ công nghệ/outro có zoom. Cảnh tìm kiếm: mở được `.hz-search.is-open` trên mobile và gõ "sofa" nhưng dropdown autocomplete không hiện rõ trong frame quay (trang products dùng bộ lọc riêng) - caption vẫn mô tả đúng cơ chế khi ở trang chủ/search header.
- Hạn chế trung thực: tổng video ~199s trong khi luồng audio ~183s do khoảng lặng đầu/cuối mỗi đoạn giọng (mỗi seg +0,6s) nên cuối video có vài giây gần lặng; muốn khớp tuyệt đối cần căn silencedetect từng đoạn. Kích thước "220 x 95 x 85 cm" là dòng chung của `js/pages.js`, không phải số đo riêng từng mẫu.
"""
    p11.write_text(t11,encoding='utf-8'); print('docs11 updated')
print('DONE')
