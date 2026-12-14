# -*- coding: utf-8 -*-
"""Bổ sung sofa ngồi thật (có ảnh thật) vào catalog HZ.

Lý do: catalog 128 sản phẩm trước đó lọc nhầm cả dòng "Sofa băng..." nên
khi khách hỏi "sofa" AI chỉ thấy "Bàn sofa" (bàn trà). Nguồn: Pin On Living
public Shopify feed trong bao-cao/real-catalog-raw.json (đã tải trước đó).
Chỉ thêm các mẫu có TenSP bắt đầu bằng "Sofa"/"Ghế sofa", giá thật, ảnh thật.
"""
import io, json, re, time
from pathlib import Path
from urllib.request import Request, urlopen
from PIL import Image

ROOT = Path(r'C:\code\hz')
RAW = ROOT / 'bao-cao' / 'real-catalog-raw.json'
IMG_DIR = ROOT / 'assets' / 'images' / 'products' / 'real'
SEED = ROOT / 'data' / 'seed.json'
TARGET = 20

raw = json.loads(RAW.read_text(encoding='utf-8'))['products']
seed = json.loads(SEED.read_text(encoding='utf-8'))
existing = seed['products']
existing_titles = {p['TenSP'].strip().lower() for p in existing}


def strip_html(s):
    s = re.sub(r'<[^>]+>', ' ', s or '')
    s = s.replace('&amp;', '&').replace('&#39;', "'").replace('&quot;', '"')
    return re.sub(r'\s+', ' ', s).strip()


def price_of(p):
    vs = p.get('variants') or []
    try:
        sale = int(float(vs[0]['price'])) if vs else 0
        orig = int(float(vs[0].get('compare_at_price') or sale))
    except Exception:
        return 0, 0
    if sale <= 0:
        return 0, 0
    return (orig if orig > sale else sale), sale


def download(url, dest, max_side=900, quality=82):
    if url.startswith('//'):
        url = 'https:' + url
    try:
        req = Request(url, headers={'User-Agent': 'Mozilla/5.0 (educational project)'})
        with urlopen(req, timeout=25) as r:
            data = r.read()
        im = Image.open(io.BytesIO(data)).convert('RGB')
        im.thumbnail((max_side, max_side))
        im.save(dest, 'JPEG', quality=quality, optimize=True)
        return True
    except Exception:
        return False


# Sofa ngồi thật (không phải bàn trà "bàn sofa")
cands = []
for p in raw:
    title = (p.get('title') or '').strip()
    low = title.lower()
    if low in existing_titles:
        continue
    if not re.match(r'^(sofa|ghế sofa|ghe sofa)', low):
        continue
    if 'bàn' in low or 'ban sofa' in low:
        continue
    if not p.get('images'):
        continue
    orig, sale = price_of(p)
    if not sale or sale > 25_000_000:
        continue
    body = strip_html(p.get('body_html'))
    if len(body) < 40:
        continue
    cands.append((p, orig, sale, body))

# Ưu tiên mẫu có nhiều ảnh + mô tả đầy đủ; lấy đúng TARGET
cands.sort(key=lambda x: (-len(x[0].get('images') or []), -len(x[3])))
cands = cands[:TARGET]
print('sofa candidates', len(cands), flush=True)

brands = {b['MaTH']: b['TenTH'] for b in seed['brands']}
brand_ids = list(brands)
added = []
next_id = max(int(p['MaSP'][2:]) for p in existing) + 1
for p, orig, sale, body in cands:
    ma = 'SP%03d' % next_id
    next_id += 1
    imgs = []
    for j, im in enumerate(p['images'][:3]):
        url = im.get('src') if isinstance(im, dict) else im
        dest = IMG_DIR / ('%s-%d.jpg' % (ma.lower(), j + 1))
        if download(url, dest):
            imgs.append('assets/images/products/real/%s-%d.jpg' % (ma.lower(), j + 1))
        else:
            print('img fail', ma, j, flush=True)
    if not imgs:
        continue
    title = p['title'].strip()[:110]
    tags = p.get('tags') or []
    if isinstance(tags, str):
        tags = [tags]
    short = body[:150]
    detail = body[:600]
    brand = brand_ids[len(added) % len(brand_ids)]
    prod = {
        'MaSP': ma,
        'TenSP': title,
        'MaDM': 'DM01', 'MaTH': brand,
        'TenDM': 'Phòng khách', 'TenTH': brands[brand],
        'GiaGoc': orig, 'GiaKhuyenMai': sale,
        'DanhSachHinhAnh': imgs,
        'ThanhPhan': 'Chất liệu: ' + (', '.join(tags[:6]) if tags else 'vải bọc/gỗ tự nhiên theo mô tả sản phẩm'),
        'CongDung': short,
        'MoTaChiTiet': detail + ' Bảo hành theo chính sách nhà sản xuất; giao hàng và lắp đặt tận nhà.',
        'TonKho': 5 + (len(added) * 3) % 30,
        'LuotBan': 12 + (len(added) * 17) % 240,
        'LaNoiBat': len(added) < 8,
        'LaBanChay': len(added) % 3 == 0,
        'TrangThai': 'Hoạt động',
        'MauSac': [x.strip() for x in tags[:3]] or ['Tự nhiên'],
        'NgayThem': '2026-12-14',
        'TuKhoa': (title + ' phòng khách sofa ngồi ghế sofa sofa băng ' + ' '.join(tags[:6])).lower()[:350],
        'MoTaNgan': short[:180],
    }
    existing.append(prod)
    added.append(prod)
    print('added', ma, title, sale, len(imgs), flush=True)
    time.sleep(.2)

seed['version'] = 3
SEED.write_text(json.dumps(seed, ensure_ascii=False, indent=2), encoding='utf-8')
(ROOT / 'data' / 'products.json').write_text(json.dumps(existing, ensure_ascii=False, indent=2), encoding='utf-8')
print('DONE added', len(added), 'total', len(existing))
