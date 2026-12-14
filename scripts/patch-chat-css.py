from pathlib import Path
p=Path(r'C:\code\hz\css\pages.css')
s=p.read_text(encoding='utf-8')
css=r'''
/* ===== Chat AI rich blocks: so sánh / biểu đồ / thông số (design tokens only) ===== */
.hz-chat-blocks{display:flex;flex-direction:column;gap:8px;width:100%;margin-top:8px}
.hz-block{background:#fff;border:1px solid var(--color-border);border-radius:12px;padding:12px;box-shadow:0 2px 8px rgba(92,64,51,.06)}
.hz-block__title{display:flex;align-items:center;gap:6px;font-size:13px;font-weight:800;color:var(--color-primary);margin-bottom:10px;letter-spacing:.01em}
.hz-block__title span{font-size:15px}
/* Compare table — cuộn ngang trên mobile, rõ ràng trên desktop */
.hz-cmp-scroll{overflow-x:auto;-webkit-overflow-scrolling:touch}
.hz-cmp-table{width:100%;border-collapse:separate;border-spacing:0;font-size:12.5px;min-width:340px}
.hz-cmp-table th,.hz-cmp-table td{padding:8px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--color-border)}
.hz-cmp-table thead th{background:#FBF6F0;color:var(--color-primary);font-weight:800;position:sticky;top:0}
.hz-cmp-table tbody th{font-weight:700;color:var(--color-text-muted);white-space:nowrap;width:96px}
.hz-cmp-table tbody tr:last-child th,.hz-cmp-table tbody tr:last-child td{border-bottom:0}
.hz-cmp-head{display:flex;align-items:center;gap:8px;min-width:130px}
.hz-cmp-head img{width:36px;height:36px;object-fit:cover;border-radius:8px;border:1px solid var(--color-border);flex:0 0 auto}
.hz-cmp-head b{display:block;font-size:12.5px;line-height:1.35;color:var(--color-text)}
.hz-cmp-head small{display:block;font-size:11px;color:var(--color-text-muted);margin-top:2px}
.hz-cmp-cell--best{background:rgba(46,125,50,.07);color:var(--color-success,#2E7D32);font-weight:800}
.hz-cmp-badge{display:inline-block;margin-top:4px;padding:2px 6px;border-radius:10px;background:var(--color-success,#2E7D32);color:#fff;font-size:10px;font-weight:700}
/* Bar chart — thuần CSS, có nhãn cho screen reader */
.hz-bar-row{display:grid;grid-template-columns:86px 1fr 58px;gap:8px;align-items:center;margin-bottom:8px}
.hz-bar-row:last-child{margin-bottom:0}
.hz-bar-label{font-size:11.5px;color:var(--color-text-muted);overflow:hidden;text-overflow:ellipsis;white-space:nowrap}
.hz-bar-track{height:10px;background:#F1E9E1;border-radius:8px;overflow:hidden}
.hz-bar-fill{height:100%;border-radius:8px;background:linear-gradient(90deg,var(--color-primary),var(--color-accent));transition:width .35s ease}
.hz-bar-value{font-size:11.5px;font-weight:800;color:var(--color-accent-dark);text-align:right}
/* KPI cards */
.hz-metrics-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(96px,1fr));gap:8px}
.hz-metric{background:#FBF6F0;border:1px solid var(--color-border);border-radius:10px;padding:10px}
.hz-metric small{display:block;font-size:11px;color:var(--color-text-muted);margin-bottom:4px}
.hz-metric b{display:block;font-size:14px;color:var(--color-primary);line-height:1.3}
/* Specs / criteria */
.hz-specs-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin:0}
.hz-spec{background:#FBF6F0;border-radius:8px;padding:8px 10px;border:1px solid var(--color-border)}
.hz-spec dt{font-size:11px;color:var(--color-text-muted)}
.hz-spec dd{margin:3px 0 0;font-size:12.5px;font-weight:700;color:var(--color-text)}
/* Insight callout */
.hz-block--insight{border-left:4px solid var(--color-accent);background:linear-gradient(180deg,#fff,#FBF6F0)}
.hz-block--insight p{margin:0;font-size:12.5px;line-height:1.55;color:var(--color-text)}
@media(max-width:576px){
  .hz-chat-msg{max-width:94%}
  .hz-block{padding:10px}
  .hz-cmp-table{font-size:12px}
  .hz-bar-row{grid-template-columns:70px 1fr 48px;gap:6px}
}
'''
if '.hz-chat-blocks' not in s:
    p.write_text(s.rstrip()+'\n'+css,encoding='utf-8')
    print('chat block CSS appended')
