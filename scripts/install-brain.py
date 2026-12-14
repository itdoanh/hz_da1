from pathlib import Path
root = Path(r'C:\code\hz')

# 1) integrate brain at top of answerCustomer
p = root / 'js/hz-ai.js'
s = p.read_text(encoding='utf-8')
anchor = """function answerCustomer(rawMsg,ctx){
  var currentP=getCurrentProduct(ctx);
"""
new = """function answerCustomer(rawMsg,ctx){
  // HZ Brain (v6) — hybrid reasoning layer: context, constraints, hybrid rank.
  if(global.HZBrain&&global.HZBrain.answer){
    try{var brainAns=global.HZBrain.answer(rawMsg,ctx); if(brainAns)return brainAns;}catch(e){}
  }
  var currentP=getCurrentProduct(ctx);
"""
assert anchor in s
p.write_text(s.replace(anchor, new, 1), encoding='utf-8')

# 2) load hz-brain.js before hz-ai.js on all pages/templates
files = list(root.glob('*.html')) + list((root / 'Templates').glob('*.dwt'))
n = 0
for f in files:
    t = f.read_text(encoding='utf-8')
    prefix = '../' if f.suffix == '.dwt' else ''
    line = '<script src="%sjs/hz-brain.js?v=14"></script>\n' % prefix
    if 'hz-brain.js' not in t:
        idx = t.find('<script src="%sjs/hz-ai.js' % prefix)
        if idx < 0:
            print('WARN no ai script in', f.name)
            continue
        # insert before the ai-corpus script if available (brain depends on corpus at runtime only)
        pos = t.rfind('<script', 0, idx)
        t = t[:pos] + line + t[pos:]
        f.write_text(t, encoding='utf-8')
        n += 1
print('brain injected into', n, 'files')
