import json, re, pathlib
root = pathlib.Path(__file__).resolve().parent.parent

# 1) Fix ThanhPhan containing raw hex color (#8A5A3B...) in seed/products
for rel in ['data/seed.json', 'data/products.json']:
    p = root / rel
    d = json.loads(p.read_text(encoding='utf-8'))
    prods = d['products'] if isinstance(d, dict) else d
    for pr in prods:
        tp = pr.get('ThanhPhan', '')
        tp2 = re.sub(r'kết hợp #[0-9A-Fa-f]{6} hoàn thiện mờ', 'hoàn thiện mờ cao cấp', tp)
        tp2 = re.sub(r'#[0-9A-Fa-f]{6}', 'tự nhiên', tp2)
        pr['ThanhPhan'] = tp2
    p.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding='utf-8')

seed = json.loads((root/'data/seed.json').read_text(encoding='utf-8'))
(root/'js/seed-data.js').write_text('window.HZ_SEED=' + json.dumps(seed, ensure_ascii=False) + ';\n', encoding='utf-8')

# 2) Fix generator script so regeneration stays clean
gen = root/'scripts/generate-sample-data.py'
t = gen.read_text(encoding='utf-8')
t = t.replace('"ThanhPhan":f"Khung gỗ tự nhiên kết hợp {c1} hoàn thiện mờ;', '"ThanhPhan":"Khung gỗ tự nhiên hoàn thiện mờ cao cấp;')
gen.write_text(t, encoding='utf-8')

# 3) Fix typo ' eclipse' in search-filter
sf = root/'js/search-filter.js'
t = sf.read_text(encoding='utf-8').replace("(p.TenDM||' eclipse')", "(p.TenDM||'')")
sf.write_text(t, encoding='utf-8')

# 4) Fix 'Fusing' typo in about.html + build script
for rel in ['about.html', 'scripts/build-pages.py']:
    p = root/rel
    if p.exists():
        t = p.read_text(encoding='utf-8').replace('Fusing truyền thống và hiện đại', 'Kết hợp truyền thống và hiện đại')
        p.write_text(t, encoding='utf-8')

# 5) Dreamweaver templates (.dwt) with Editable Regions
client = r'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<!-- TemplateBeginEditable name="doctitle" -->
<title>Trang | Nội thất HZ</title>
<!-- TemplateEndEditable -->
<meta name="description" content="Nội thất HZ">
<link rel="stylesheet" href="../css/tokens.css">
<link rel="stylesheet" href="../css/reset.css">
<link rel="stylesheet" href="../css/layout.css">
<link rel="stylesheet" href="../css/components.css">
<link rel="stylesheet" href="../css/pages.css">
</head>
<body>
<!-- TemplateBeginEditable name="Header" -->
<header class="hz-header"><div class="hz-container hz-header__inner"><a class="hz-logo" href="../index.html">HZ<span>.</span></a></div></header>
<!-- TemplateEndEditable -->
<main class="hz-main">
<!-- TemplateBeginEditable name="MainContent" -->
<div class="hz-container"><h1>Nội dung trang</h1></div>
<!-- TemplateEndEditable -->
</main>
<!-- TemplateBeginEditable name="Footer" -->
<footer class="hz-footer"><div class="hz-container"><div class="hz-footer__bottom">© 2026 Nội thất HZ</div></div></footer>
<!-- TemplateEndEditable -->
<script src="../assets/js/jquery.min.js"></script>
</body>
</html>
'''
admin = client.replace('name="MainContent"', 'name="AdminContent"').replace('Trang | Nội thất HZ', 'Quản trị | Nội thất HZ')
(root/'Templates/hz-client.dwt').write_text(client, encoding='utf-8')
(root/'Templates/hz-admin.dwt').write_text(admin, encoding='utf-8')
print('fix-final done')
