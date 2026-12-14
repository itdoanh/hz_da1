import pathlib, re
R = pathlib.Path(__file__).resolve().parent.parent

# --- FAB: actually insert AI_ICON svg into the button (was defined but unused) ---
p = R/'js/hz-chat.js'; t = p.read_text(encoding='utf-8')
old = """var html='<button type="button" id="hz-chat-fab" class="hz-chat-fab" aria-label="Mở chat AI HZ">💬"""
new = """var html='<button type="button" id="hz-chat-fab" class="hz-chat-fab" aria-label="Mở chat AI HZ">'+AI_ICON+"""
if old in t:
    t = t.replace(old, new, 1); print('ok fab icon inserted')
else:
    print('MISS fab anchor')
p.write_text(t, encoding='utf-8')

# --- structuredSearch: first-token guard so "bàn ăn" doesn't return đèn/thảm, "sofa" doesn't return bàn phụ sofa ---
p2 = R/'js/hz-ai.js'; a = p2.read_text(encoding='utf-8')
old2 = """  if(typeToks){
    var byName=pool.filter(function(p){var nt=nameTokensOf(p); return typeToks.every(function(w){return nt.indexOf(w)>=0;});});"""
new2 = """  if(typeToks){
    var byName=pool.filter(function(p){
      var nt=nameTokensOf(p);
      var firstNt=nt[0]||'';
      var isOtherType=TYPE_NOUNS.indexOf(firstNt)>=0&&typeToks.indexOf(firstNt)<0;
      if(isOtherType)return false;
      return typeToks.every(function(w){return nt.indexOf(w)>=0;});
    });"""
if old2 in a:
    a = a.replace(old2, new2, 1); print('ok first-token guard')
else:
    print('MISS structured anchor')
p2.write_text(a, encoding='utf-8')

# --- cache bump v7 ---
for f in R.glob('*.html'):
    c = f.read_text(encoding='utf-8')
    c2 = re.sub(r'js/(ai-corpus|hz-ai|hz-chat)\.js\?v=\d+', r'js/\1.js?v=7', c)
    c2 = re.sub(r'css/(layout|pages)\.css\?v=\d+', r'css/\1.css?v=7', c2)
    if c2 != c: f.write_text(c2, encoding='utf-8')
print('cache v7 done')
