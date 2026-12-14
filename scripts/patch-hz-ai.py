import pathlib
R=pathlib.Path(__file__).resolve().parent.parent

css_add = """
/* HZ LIGHT AI CHAT */
.hz-chat-fab{position:fixed;right:20px;bottom:20px;width:60px;height:60px;border-radius:50%;background:var(--color-primary);color:#fff;border:0;font-size:26px;box-shadow:0 10px 28px rgba(92,64,51,.35);z-index:300;cursor:pointer}
.hz-chat-fab:hover{background:var(--color-accent-dark)}
.hz-chat-badge{position:absolute;top:6px;right:6px;background:#C0392B;color:#fff;font-size:12px;font-weight:800;min-width:20px;height:20px;border-radius:10px;display:inline-grid;place-items:center;padding:0 5px}
.hz-chat-panel{position:fixed;right:20px;bottom:92px;width:min(380px,calc(100vw - 32px));height:min(560px,calc(100dvh - 120px));background:#fff;border:1px solid var(--color-border);border-radius:16px;box-shadow:0 18px 48px rgba(0,0,0,.22);z-index:300;display:none;flex-direction:column;overflow:hidden}
.hz-chat-panel.is-open{display:flex}
.hz-chat-head{display:flex;justify-content:space-between;align-items:flex-start;gap:10px;padding:14px 16px;background:var(--color-primary);color:#fff}
.hz-chat-head b{display:block;font-size:15px}
.hz-chat-head small{opacity:.85;font-size:12px}
.hz-chat-head .hz-icon-btn{color:#fff;background:rgba(255,255,255,.15)}
.hz-chat-log{flex:1;overflow-y:auto;padding:14px;background:#FBF6F0;display:flex;flex-direction:column;gap:10px}
.hz-chat-log--inline{max-height:320px;border:1px solid var(--color-border);border-radius:10px;margin:10px 0}
.hz-chat-msg{display:flex;flex-direction:column;max-width:88%}
.hz-chat-msg--bot{align-self:flex-start}
.hz-chat-msg--user{align-self:flex-end;align-items:flex-end}
.hz-chat-msg__bubble{padding:10px 12px;border-radius:14px;font-size:14px;line-height:1.5;white-space:pre-wrap}
.hz-chat-msg--bot .hz-chat-msg__bubble{background:#fff;border:1px solid var(--color-border);color:var(--color-text);border-bottom-left-radius:4px}
.hz-chat-msg--user .hz-chat-msg__bubble{background:var(--color-primary);color:#fff;border-bottom-right-radius:4px}
.hz-chat-thinking span{display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--color-accent);margin-right:3px;animation:hzblink 1s infinite}
.hz-chat-thinking span:nth-child(2){animation-delay:.15s}.hz-chat-thinking span:nth-child(3){animation-delay:.3s}
@keyframes hzblink{0%,80%,100%{opacity:.25}40%{opacity:1}}
.hz-chat-prods{display:flex;flex-direction:column;gap:8px;margin-top:8px;width:100%}
.hz-chat-prod{display:flex;align-items:center;gap:10px;background:#fff;border:1px solid var(--color-border);border-radius:10px;padding:8px;text-decoration:none;color:var(--color-text)}
.hz-chat-prod:hover{border-color:var(--color-accent)}
.hz-chat-prod img{width:48px;height:48px;object-fit:cover;border-radius:8px}
.hz-chat-prod b{display:block;font-size:13.5px}
.hz-chat-prod small{color:var(--color-text-muted);font-size:12px}
.hz-chat-prod__price{margin-left:auto;color:var(--color-accent-dark);font-weight:800;font-size:13px;white-space:nowrap}
.hz-chat-chips,.hz-chat-quick{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}
.hz-chat-quick{padding:8px 12px;border-top:1px solid var(--color-border);background:#fff}
.hz-chat-chip{cursor:pointer}
.hz-chat-chip:hover{border-color:var(--color-accent);color:var(--color-accent-dark)}
.hz-chat-form{display:flex;gap:8px;padding:10px 12px;border-top:1px solid var(--color-border);background:#fff}
.hz-chat-form input{flex:1;min-height:42px;border:1px solid var(--color-border);border-radius:10px;padding:8px 12px;font:inherit}
.hz-chip{display:inline-flex;padding:5px 11px;border-radius:16px;border:1px solid var(--color-border);background:#fff;font-size:13px;font-weight:600}
@media(max-width:576px){.hz-chat-panel{right:12px;bottom:88px}.hz-chat-fab{right:14px;bottom:14px}}
"""
p=R/'css/pages.css'; t=p.read_text(encoding='utf-8')
if 'HZ LIGHT AI CHAT' not in t:
    p.write_text(t+"\n"+css_add,encoding='utf-8'); print('css ok')

# Inject scripts before pages.js in correct order (vector/reco must precede smart-search & hz-ai)
for f in sorted(R.glob('*.html')):
    t=f.read_text(encoding='utf-8')
    if 'js/hz-chat.js' in t:
        continue
    block = ('<script src="js/ai-corpus.js"></script>\n'
             '<script src="js/hz-ai.js"></script>\n'
             '<script src="js/hz-chat.js"></script>\n')
    if '<script src="js/pages.js"></script>' in t:
        t=t.replace('<script src="js/pages.js"></script>', block+'<script src="js/pages.js"></script>')
    else:
        t=t.replace('</body>', block+'</body>')
    f.write_text(t,encoding='utf-8')
    print('patched',f.name)
print('done')
