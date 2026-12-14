from pathlib import Path
root = Path(r'C:\code\hz')
# 1) store cache v5 so 148-product catalog reaches the browser
p = root / 'js/data-store.js'
s = p.read_text(encoding='utf-8')
s = s.replace("STORE_KEY='hz_store_v4', LEGACY_STORE_KEYS=['hz_store_v3','hz_store_v2','hz_store']",
              "STORE_KEY='hz_store_v5', LEGACY_STORE_KEYS=['hz_store_v4','hz_store_v3','hz_store_v2','hz_store']")
p.write_text(s, encoding='utf-8')

# 2) cache-bust AI scripts on every page + templates (both slash styles)
files = list(root.glob('*.html')) + list((root / 'Templates').glob('*.dwt'))
n = 0
for f in files:
    t = f.read_text(encoding='utf-8')
    u = t.replace('ai-corpus.js?v=10', 'ai-corpus.js?v=12').replace('hz-ai.js?v=11', 'hz-ai.js?v=12')
    if u != t:
        f.write_text(u, encoding='utf-8')
        n += 1
print('bumped cache in', n, 'files')
