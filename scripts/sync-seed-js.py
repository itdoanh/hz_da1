import json
from pathlib import Path
root = Path(r'C:\code\hz')
seed = json.loads((root / 'data/seed.json').read_text(encoding='utf-8'))
(root / 'js/seed-data.js').write_text('window.HZ_SEED=' + json.dumps(seed, ensure_ascii=False) + ';\n', encoding='utf-8')
# bump seed script cache in all pages/templates
n = 0
for f in list(root.glob('*.html')) + list((root / 'Templates').glob('*.dwt')):
    t = f.read_text(encoding='utf-8')
    u = t.replace('seed-data.js?v=10', 'seed-data.js?v=12').replace('seed-data.js?v=11', 'seed-data.js?v=12').replace('seed-data.js"', 'seed-data.js?v=12"')
    if u != t:
        f.write_text(u, encoding='utf-8')
        n += 1
print('seed-data regenerated with', len(seed['products']), 'products; cache bumped in', n, 'files')
