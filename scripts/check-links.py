import pathlib, re
root = pathlib.Path(__file__).resolve().parent.parent
broken = []
for f in sorted(root.glob('*.html')):
    text = f.read_text(encoding='utf-8')
    for m in re.findall(r'(?:src|href)="([^"]+)"', text):
        if m.startswith(('http://','https://','#','mailto:','tel:','data:','javascript:')):
            continue
        target = m.split('?')[0].split('#')[0]
        if target and not (root/target).exists():
            broken.append(f"{f.name}: {m}")
print("BROKEN:", broken if broken else "none")
# H1 count + missing alt
for f in sorted(root.glob('*.html')):
    text = f.read_text(encoding='utf-8')
    h1 = len(re.findall(r'<h1[\s>]', text))
    imgs_no_alt = len([x for x in re.findall(r'<img\b[^>]*>', text) if 'alt=' not in x])
    print(f"{f.name}: h1_static={h1} img_no_alt={imgs_no_alt}")
