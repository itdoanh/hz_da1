# -*- coding: utf-8 -*-
"""Thay catalog ảo bằng >100 sản phẩm thật (Shopify public feed) cho đồ án HZ.

Nguồn: Pin On Living (pinonliving.vn) và MOHO (moho.com.vn) — ảnh + tên + giá + mô tả thật.
Chỉ lấy dữ liệu công khai phục vụ mục đích giáo dục.
"""
import json, re, html, io, random, time
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image

ROOT = Path(r'C:\code\hz')
RAW = ROOT / 'bao-cao' / 'real-catalog-raw.json'
IMG_DIR = ROOT / 'assets' / 'images' / 'products' / 'real'
IMG_DIR.mkdir(parents=True, exist_ok=True)
SEED = ROOT / 'data' / 'seed.json'

raw = json.loads(RAW.read_text(encoding='utf-8'))['products']
seed = json.loads(SEED.read_text(encoding='utf-8'))

# --- map product type / tags into the 5 existing categories ---
def map_category(p):
    t = (p.get('product_type') or '').lower()
    tags = ' '.join(p.get('tags') or []).lower() if isinstance(p.get('tags'), list) else str(p.get('tags') or '').lower()
    s = t + ' ' + tags
    if any(k in s for k in ['bàn làm việc', 'bàn học', 'văn phòng', 'ghế xoay', 'ghế văn phòng', 'phòng làm việc']): return 'DM04'
    if any(k in s for k in ['đèn', 'thảm', 'tranh', 'gương', 'trang trí', 'nệm', 'gối', 'phụ kiện', 'kệ']): return 'DM05'
    if any(k in s for k in ['giường', 'tủ', 'nội thất phòng ngủ', 'bàn trang điểm', 'phòng ngủ']): return 'DM02'
    if any(k in s for k in ['bàn ăn', 'ghế ăn', 'bàn bar', 'ghế bar', 'phòng ăn', 'bếp']): return 'DM03'
    return 'DM01'

BRANDS = ['TH01', 'TH02', 'TH03', 'TH04']

def strip_html(s):
    s = re.sub(r'<[^>]+>', ' ', html.unescape(s or ''))
    return re.sub(r'\s+', ' ', s).strip()

def price_of(p):
    vs = p.get('variants') or []
    try: sale = int(float(vs[0]['price'])) if vs else 0
    except Exception: sale = 0
    try: orig = int(float(vs[0]['compare_at_price'])) if vs and vs[0].get('compare_at_price') else 0
    except Exception: orig = 0
    if sale <= 0: return None, None
    if orig and orig > sale * 1.02: return orig, sale
    return sale, None

def download_image(url, path, max_side=900, quality=82):
    if not url: return False
    if url.startswith('//'): url = 'https:' + url
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0 (educational project)'})
        with urlopen(req, timeout=25) as resp:
            data = resp.read()
        im = Image.open(io.BytesIO(data)).convert('RGB')
        im.thumbnail((max_side, max_side))
        im.save(path, 'JPEG', quality=quality, optimize=True)
        return path.stat().st_size < 120_000 or im.size[0] <= 800
    except Exception as e:
        return False

# ---------- select products ----------
candidates = []
for p in raw:
    if not p.get('title') or not p.get('images'): continue
    orig, sale = price_of(p)
    if not orig or orig < 300_000: continue
    body = strip_html(p.get('body_html'))
    if len(body) < 40: continue
    cat = map_category(p)
    candidates.append((p, orig, sale, cat, body))

random.seed(14)
# quota per category to keep balance (total 128)
quota = {'DM01': 30, 'DM02': 32, 'DM03': 30, 'DM04': 18, 'DM05': 18}
by_cat = {k: [] for k in quota}
for item in candidates:
    if len(by_cat[item[3]]) < quota[item[3]] + 8:
        by_cat[item[3]].append(item)
for k in by_cat: random.shuffle(by_cat[k])
selected = []
for k in quota: selected.extend(by_cat[k][:quota[k]])
random.shuffle(selected)
print('SELECTED', len(selected), {k: len([x for x in selected if x[3] == k]) for k in quota}, flush=True)

# ---------- build products ----------
products = []
cat_names = {c['MaDM']: c['TenDM'] for c in seed['categories']}
brand_names = {b['MaTH']: b['TenTH'] for b in seed['brands']}
failed_imgs = 0
for idx, (p, orig, sale, cat, body) in enumerate(selected, 1):
    ma = 'SP%03d' % idx
    imgs = []
    for j, im in enumerate(p['images'][:3]):
        url = im.get('src') if isinstance(im, dict) else im
        dest = IMG_DIR / ('%s-%d.jpg' % (ma.lower(), j + 1))
        if download_image(url, dest): imgs.append('assets/images/products/real/%s-%d.jpg' % (ma.lower(), j + 1))
        else: failed_imgs += 1
    if not imgs: continue
    brand = BRANDS[idx % 4]
    short = body[:150]
    detail = body[:600]
    m = re.search(r'(\d{3,4})\s*(mm|cm)', body)
    size = ('Kích thước tham khảo: ' + m.group(0)) if m else 'Kích thước chi tiết theo thông số nhà sản xuất.'
    materials = 'Chất liệu: ' + (', '.join((p.get('tags') or [])[:6]) if isinstance(p.get('tags'), list) else 'gỗ/vải theo mô tả sản phẩm')
    products.append({
        'MaSP': ma,
        'TenSP': p['title'].strip()[:110],
        'MaDM': cat, 'MaTH': brand,
        'TenDM': cat_names[cat], 'TenTH': brand_names[brand],
        'GiaGoc': orig, 'GiaKhuyenMai': sale,
        'DanhSachHinhAnh': imgs,
        'ThanhPhan': materials[:300],
        'CongDung': short,
        'MoTaChiTiet': detail + ' ' + size + ' Bảo hành theo chính sách nhà sản xuất; giao hàng và lắp đặt tận nhà.',
        'TonKho': random.randint(4, 40),
        'LuotBan': random.randint(3, 260),
        'LaNoiBat': idx <= 20,
        'LaBanChay': idx % 5 == 0,
        'TrangThai': 'Hoạt động',
        'MauSac': [x.strip() for x in ((p.get('tags') or [])[:3] if isinstance(p.get('tags'), list) else ['Tự nhiên'])][:3],
        'NgayThem': '2026-12-14',
        'TuKhoa': (p['title'] + ' ' + cat_names[cat] + ' ' + ' '.join((p.get('tags') or [])[:6] if isinstance(p.get('tags'), list) else [])).lower()[:350],
        'MoTaNgan': short[:180],
    })
    if idx % 25 == 0: print('built', idx, flush=True)

seed['products'] = products
seed['version'] = 2
SEED.write_text(json.dumps(seed, ensure_ascii=False, indent=2), encoding='utf-8')
(ROOT / 'data' / 'products.json').write_text(json.dumps(products, ensure_ascii=False, indent=2), encoding='utf-8')
print('DONE products', len(products), 'failed images', failed_imgs)
