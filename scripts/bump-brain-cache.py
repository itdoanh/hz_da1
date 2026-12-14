from pathlib import Path
root = Path(r'C:\code\hz')
for f in list(root.glob('*.html')) + list((root / 'Templates').glob('*.dwt')):
    t = f.read_text(encoding='utf-8')
    u = t.replace('hz-ai.js?v=13', 'hz-ai.js?v=15')
    if u != t:
        f.write_text(u, encoding='utf-8')
print('hz-ai bumped to v15')
