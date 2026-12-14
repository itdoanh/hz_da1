from pathlib import Path
root=Path(r'C:\code\hz')
note="""
### v7 — Chat blocks: so sánh/biểu đồ/thông số trình bày giàu định dạng
- `HZBrain` trả thêm `blocks` (cấu trúc, không phải HTML): `compare` (bảng 7 tiêu chí, tự đánh dấu ô tốt hơn), `chart` (bar chart thuần CSS, có `aria-label`), `metrics` (thẻ KPI), `specs` (lưới thông số), `insight` (callout kết luận).
- `js/hz-chat.js` có `renderBlocks()` render an toàn (mọi text qua `U.esc`), bỏ thẻ sản phẩm trùng khi đã có bảng so sánh. Admin AI inline log cũng render blocks (KPI + biểu đồ 7 ngày/danh mục từ `HZStats.compute()`, không bịa số).
- CSS trong `css/pages.css` chỉ dùng design tokens (màu/thụng/khoảng cách 8px), responsive 375px: bảng cuộn ngang trong panel, không tràn trang; focus/hover rõ.
- Cache: `pages.css?v=9`, `hz-brain.js?v=18`, `hz-chat.js?v=12`, `hz-ai.js?v=16` trên 10 HTML + 2 `.dwt`.
"""
for rel in ['.cursor/skills/hz-light-ai/SKILL.md','.github/skills/hz-light-ai/SKILL.md','docs/11-ai-chat-sieu-nhe.md']:
    p=root/rel
    if p.exists() and 'v7 — Chat blocks' not in p.read_text(encoding='utf-8'):
        p.write_text(p.read_text(encoding='utf-8').rstrip()+'\n'+note,encoding='utf-8')
print('docs updated')
