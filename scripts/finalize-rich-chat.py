from pathlib import Path
root=Path(r'C:\code\hz')
for f in list(root.glob('*.html'))+list((root/'Templates').glob('*.dwt')):
    t=f.read_text(encoding='utf-8')
    u=(t.replace('pages.css?v=8','pages.css?v=9')
        .replace('hz-brain.js?v=17','hz-brain.js?v=18')
        .replace('hz-chat.js?v=10','hz-chat.js?v=11')
        .replace('hz-chat.js?v=11','hz-chat.js?v=12') if 'hz-chat.js?v=10' in t else t.replace('pages.css?v=8','pages.css?v=9').replace('hz-brain.js?v=17','hz-brain.js?v=18'))
    # careful: chained replacement above may double-bump; normalize explicitly
    u=f.read_text(encoding='utf-8')
    u=u.replace('pages.css?v=8','pages.css?v=9').replace('hz-brain.js?v=17','hz-brain.js?v=18').replace('hz-chat.js?v=10','hz-chat.js?v=12').replace('hz-ai.js?v=15','hz-ai.js?v=16')
    if u!=t:f.write_text(u,encoding='utf-8')
print('cache bumped: pages v9, brain v18, chat v12, ai v16')
