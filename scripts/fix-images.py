"""Fix baked-in text in banner/product SVGs causing double-text overlap.

Banners are redesigned text-free (HTML overlay supplies the copy, per docs/07).
Product SVGs keep their illustration but lose the baked <text> labels that
overflowed/cluttered cards; the product name already renders in HTML.
"""
import pathlib, re

IMG = pathlib.Path("assets/images")

BANNERS = {
    "hero-1.svg": ("#4A3226", "#C87D55"),
    "hero-2.svg": ("#33241A", "#8A5A3B"),
    "promo-banner.svg": ("#6E3527", "#C87D55"),
    "about-banner.svg": ("#40332A", "#9C7B5C"),
}

def banner_svg(c1, c2):
    # Text-free decorative banner 1920x720: warm gradient, soft circles,
    # simple sofa / shelf silhouettes on the right, dark left for HTML text.
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="720" viewBox="0 0 1920 720" role="img" aria-label="Ảnh minh họa nội thất HZ">
<defs>
<linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>
<linearGradient id="fade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset=".62" stop-color="{c1}" stop-opacity=".55"/><stop offset="1" stop-color="{c1}" stop-opacity="0"/></linearGradient>
</defs>
<rect width="1920" height="720" fill="url(#g)"/>
<circle cx="1560" cy="120" r="260" fill="rgba(255,255,255,.14)"/>
<circle cx="1180" cy="640" r="190" fill="rgba(0,0,0,.10)"/>
<circle cx="1820" cy="560" r="120" fill="rgba(255,255,255,.08)"/>
<!-- sofa silhouette (right side, decorative) -->
<g fill="rgba(255,248,240,.92)">
<rect x="1140" y="350" width="560" height="170" rx="36"/>
<rect x="1080" y="270" width="150" height="250" rx="40"/>
<rect x="1610" y="270" width="150" height="250" rx="40"/>
<rect x="1260" y="380" width="180" height="110" rx="20" fill="rgba(120,80,55,.55)"/>
<rect x="1460" y="380" width="180" height="110" rx="20" fill="rgba(255,255,255,.75)"/>
<rect x="1330" y="300" width="90" height="90" rx="16" fill="rgba(200,125,85,.8)"/>
</g>
<rect x="1160" y="575" width="44" height="70" fill="rgba(255,248,240,.85)"/>
<rect x="1640" y="575" width="44" height="70" fill="rgba(255,248,240,.85)"/>
<!-- floor lamp -->
<rect x="1800" y="250" width="10" height="330" fill="rgba(255,248,240,.8)"/>
<circle cx="1805" cy="225" r="52" fill="rgba(255,230,190,.95)"/>
<!-- plant -->
<g fill="rgba(255,248,240,.55)"><ellipse cx="980" cy="380" rx="26" ry="90" transform="rotate(-24 980 380)"/><ellipse cx="1030" cy="360" rx="26" ry="100" transform="rotate(18 1030 360)"/></g>
<rect x="985" y="460" width="66" height="90" rx="8" fill="rgba(255,248,240,.8)"/>
<rect width="1920" height="720" fill="url(#fade)"/>
</svg>
'''

fixed_banners = []
for name, (c1, c2) in BANNERS.items():
    p = IMG / "banners" / name
    p.write_text(banner_svg(c1, c2), encoding="utf-8")
    fixed_banners.append(name)

# Product/category SVGs: strip baked <text>...</text>
stripped = 0
for p in IMG.rglob("*.svg"):
    if "banners" in p.parts:
        continue
    t = p.read_text(encoding="utf-8", errors="ignore")
    nt = re.sub(r"<text\b[^>]*>.*?</text>", "", t, flags=re.S)
    if nt != t:
        p.write_text(nt, encoding="utf-8")
        stripped += 1

print("banners rewritten:", fixed_banners)
print("product svgs stripped of baked text:", stripped)
remaining = [str(p) for p in IMG.rglob("*.svg") if "<text" in p.read_text(encoding="utf-8", errors="ignore")]
print("svgs still containing <text>:", remaining)
