from pathlib import Path
root = Path(r'C:\code\hz')
for f in list(root.glob('*.html')) + list((root / 'Templates').glob('*.dwt')):
    t = f.read_text(encoding='utf-8')
    u = t.replace('hz-ai.js?v=12', 'hz-ai.js?v=13').replace('seed-data.js?v=12', 'seed-data.js?v=13').replace('ai-corpus.js?v=12', 'ai-corpus.js?v=13')
    if u != t:
        f.write_text(u, encoding='utf-8')
print('bumped to v13')
