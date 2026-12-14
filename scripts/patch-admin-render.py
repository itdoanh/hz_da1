from pathlib import Path
# 1) chart display support
p=Path(r'C:\code\hz\js\hz-chat.js');s=p.read_text(encoding='utf-8')
s=s.replace("+'<span class=\"hz-bar-value\">'+U.esc(x.value)+'</span></div>';",
            "+'<span class=\"hz-bar-value\">'+U.esc(x.display!=null?x.display:x.value)+'</span></div>';",1)
# 2) admin inline renderer passes blocks
old="""  function aMsg(role,text,chips){
    var $log=$('#hz-admin-ai-log'); var $w=$('<div class="hz-chat-msg hz-chat-msg--'+role+'"><div class="hz-chat-msg__bubble">'+String(text||'').replace(/\\n/g,'<br>')+'</div></div>');"""
new="""  function aMsg(role,text,chips,blocks){
    var $log=$('#hz-admin-ai-log'); var $w=$('<div class="hz-chat-msg hz-chat-msg--'+role+'"><div class="hz-chat-msg__bubble">'+String(text||'').replace(/\\n/g,'<br>')+'</div></div>');
    renderBlocks($w,blocks);"""
assert old in s
s=s.replace(old,new,1)
s=s.replace("aMsg('bot',U.esc(a.text),a.chips);","aMsg('bot',U.esc(a.text),a.chips,a.blocks);",1)
p.write_text(s,encoding='utf-8')
print('admin renderer wired')
