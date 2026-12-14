import pathlib, re
R=pathlib.Path(__file__).resolve().parent.parent
p=R/'js/hz-ai.js'; t=p.read_text(encoding='utf-8')
old="""  if(/con hang|het hang|con bao nhieu|ton kho|cai nay con may|sp\\d+.*(con|khong)|con.*sp\\d+/.test(n)){"""
new="""  if(!currentP&&/con hang|het hang|con bao nhieu|ton kho|cai nay con may|sp\\d+.*(con|khong)|con.*sp\\d+/.test(n)){"""
assert old in t, 'stock anchor miss'
t=t.replace(old,new,1)
old2="""var dm=String(p.MoTaChiTiet||'').match(/\\d+[.,]?\\d*\\s*(cm|mm|m)\\s*(x|×)\\s*\\d+[.,]?\\d*\\s*(cm|mm|m)[^.;]*/i);"""
new2="""var dm=String(p.MoTaChiTiet||'').match(/\\d+[.,]?\\d*\\s*(?:×|x)\\s*\\d+[.,]?\\d*\\s*(?:×|x)\\s*\\d+[.,]?\\d*\\s*(cm|mm|m)?/i);"""
assert old2 in t, 'size anchor miss'
t=t.replace(old2,new2,1)
p.write_text(t,encoding='utf-8')
print('ok round4')
for f in R.glob('*.html'):
    c=f.read_text(encoding='utf-8')
    c2=re.sub(r'js/(ai-corpus|hz-ai|hz-chat)\.js\?v=\d+', r'js/\1.js?v=8', c)
    if c2!=c: f.write_text(c2,encoding='utf-8')
print('cache v8')
