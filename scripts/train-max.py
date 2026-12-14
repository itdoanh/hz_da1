# -*- coding: utf-8 -*-
"""Huấn luyện tối đa HZ Light AI + TF-IDF trên TOÀN BỘ catalog thật hiện có.

- Giữ nguyên 31 intent/FAQ gốc từ scripts/train-final.py (không phá routing).
- Bổ sung intent/example sinh tự động từ 128 SP: tên, mã, thương hiệu, chất liệu, tầm giá, phòng.
- Corpus retrieval: MaSP + TenSP + TenDM + TenTH + ThanhPhan + CongDung + TuKhoa + MoTaChiTiet + MoTaNgan.
- Vector index: TF-IDF (1+ln tf)*(ln((N+1)/(df+1))+1), chuẩn L2, đúng skill hz-vector-search.
"""
import json, math, re, unicodedata, collections, importlib.util
from pathlib import Path

ROOT = Path(r'C:\code\hz')
seed = json.loads((ROOT / 'data/seed.json').read_text(encoding='utf-8'))
products = seed['products']

# reuse legacy INTENTS/FAQ as the base (import module without re-running its file writes)
spec = importlib.util.spec_from_file_location('train_final', ROOT / 'scripts/train-final.py')
legacy = importlib.util.module_from_spec(spec)
spec.loader.exec_module(legacy)
INTENTS = [dict(i) for i in legacy.INTENTS]
FAQ = dict(legacy.FAQ)

def I(i, ex, ans): return {'id': i, 'examples': ex, 'answer': ans}

# ---- facts from ALL real products ----
cats = {c['MaDM']: c['TenDM'] for c in seed['categories']}
brands = {b['MaTH']: b['TenTH'] for b in seed['brands']}
prices = sorted(p['GiaKhuyenMai'] or p['GiaGoc'] for p in products)
bands = [
    ('duoi 5 trieu', 0, 5_000_000),
    ('tu 5 den 10 trieu', 5_000_000, 10_000_000),
    ('tu 10 den 20 trieu', 10_000_000, 20_000_000),
    ('tren 20 trieu', 20_000_000, 10**12),
]

# 1) intent theo từng danh mục phòng (7 câu thật + 3 auto)
room_examples = {
    'DM01': ['sofa phòng khách', 'bàn sofa phòng khách', 'kệ tivi phòng khách', 'ghế thư giãn phòng khách',
             'nội thất phòng khách đẹp', 'mua sofa cho phòng khách', 'bàn trà phòng khách gỗ'],
    'DM02': ['giường ngủ', 'tủ quần áo', 'bàn trang điểm', 'nội thất phòng ngủ', 'giường tủ phòng ngủ',
             'mua giường ngủ gỗ tự nhiên', 'tủ đầu giường'],
    'DM03': ['bàn ăn', 'ghế ăn', 'bộ bàn ăn 6 ghế', 'bàn ăn mặt đá', 'nội thất phòng ăn',
             'mua bàn ăn cho 6 người', 'bàn ghế ăn gỗ'],
    'DM04': ['bàn làm việc', 'ghế làm việc', 'bàn học', 'nội thất làm việc', 'bàn làm việc gỗ',
             'mua bàn làm việc tại nhà', 'ghế văn phòng êm'],
    'DM05': ['đèn bàn', 'đèn trang trí', 'thảm trang trí', 'tranh treo tường', 'kệ trang trí',
             'chậu cây trang trí', 'phụ kiện trang trí nhà'],
}
for dm, name in cats.items():
    INTENTS.append(I('room_' + dm.lower(),
                     room_examples.get(dm, []) + ['đồ cho ' + name.lower(), 'nội thất ' + name.lower(), 'mua cho ' + name.lower()],
                     '__ROOM_' + dm + '__'))

# 2) intent theo 4 thương hiệu thật
for th, name in brands.items():
    INTENTS.append(I('brand_' + th.lower(),
                     [name.lower(), 'sản phẩm ' + name.lower(), 'hàng ' + name.lower(), 'mua ' + name.lower(),
                      'có ' + name.lower() + ' không', name.lower() + ' có gì'],
                     '__BRAND_' + th + '__'))

# 3) intent theo khoảng giá thật (dán nhãn từ dữ liệu)
for label, lo, hi in bands:
    ex = ['sản phẩm ' + label, 'đồ ' + label, 'mua ' + label, 'nội thất ' + label,
          'tầm giá ' + label, 'có đồ ' + label + ' không']
    if hi <= 5_000_000: ex.append('đồ dưới 5 triệu')
    if lo == 10_000_000: ex.append('sofa dưới 20 triệu')
    INTENTS.append(I('budget_' + str(int(lo)), ex, '__BUDGET_%d_%d__' % (lo, hi)))

# 4) intent chất liệu xuất hiện thật trong tags/mô tả
materials = {'go oc cho': ['gỗ óc chó', 'óc chó'], 'go soi': ['gỗ sồi', 'sồi'],
             'go tu nhien': ['gỗ tự nhiên', 'gỗ nguyên thanh'], 'da that': ['da thật', 'bọc da'],
             'vai': ['vải', 'vải linen', 'boucle'], 'da pu': ['da PU', 'da công nghiệp']}
for mid, kws in materials.items():
    INTENTS.append(I('material_' + mid, kws + ['chất liệu ' + kws[0], 'mua ' + kws[0], 'có ' + kws[0] + ' không'], '__MATERIAL_' + mid + '__'))

# 5) intent tra cứu theo mã sản phẩm thật (mẫu đại diện + auto theo mọi SP)
codes = [p['MaSP'] for p in products]
INTENTS.append(I('product_code',
                 [' mã ' + c.lower() for c in codes[:40]] + ['sp001', 'cho tôi xem ' + codes[0].lower(), 'có ' + codes[1].lower() + ' không'],
                 '__PRODUCT_CODE__'))

# 6) intent bán chạy / nổi bật theo TÊN SP thật (top 12 mẫu)
for p in sorted(products, key=lambda x: -(x.get('LuotBan') or 0))[:12]:
    INTENTS.append(I('hot_' + p['MaSP'].lower(),
                     [p['TenSP'].lower(), 'mua ' + p['TenSP'].lower(), p['TenSP'].lower() + ' giá bao nhiêu'],
                     '__HOT_' + p['MaSP'] + '__'))

# 7) intent tên sản phẩm cho TOÀN BỘ 128 SP (mỗi SP 2 câu: tên + "tên giá bao nhiêu")
for p in products:
    INTENTS.append(I('item_' + p['MaSP'].lower(),
                     [p['TenSP'].lower(), p['TenSP'].lower() + ' giá bao nhiêu'],
                     '__ITEM_' + p['MaSP'] + '__'))

FAQ['catalog'] = 'HZ đang có %d sản phẩm nội thất thật (%s), phân bố tại 5 phòng: %s. Bạn nhắn tên/tầm giá/chất liệu, HZ lọc ngay.' % (
    len(products), ', '.join(brands.values()), ', '.join(cats.values()))
FAQ['price_range'] = 'Catalog HZ dao động từ %s đến %s (giá khuyến mãi). Nhắn "dưới 10 triệu" hoặc "từ 5 đến 20 triệu" để HZ lọc đúng tầm.' % (
    '{:,}₫'.format(prices[0]).replace(',', '.'), '{:,}₫'.format(prices[-1]).replace(',', '.'))

n_ex = sum(len(i['examples']) for i in INTENTS)
corpus_docs = []
for p in products:
    text = ' '.join([p.get('MaSP', ''), p['TenSP'], p.get('TenDM', ''), p.get('TenTH', ''),
                     p.get('ThanhPhan', ''), p.get('CongDung', ''), p.get('TuKhoa', ''),
                     p.get('MoTaChiTiet', ''), p.get('MoTaNgan', '')])
    corpus_docs.append({'MaSP': p['MaSP'], 'text': text})

out = {'version': 4, 'model': 'hz-light-ai-v4-max-all-products',
       'products': len(products), 'categories': seed['categories'], 'brands': seed['brands'],
       'faq': FAQ, 'intents': INTENTS, 'corpus': corpus_docs}
(ROOT / 'data/ai-corpus.json').write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding='utf-8')
(ROOT / 'js/ai-corpus.js').write_text('window.HZ_AI_CORPUS=' + json.dumps(out, ensure_ascii=False) + ';\n', encoding='utf-8')
print('AI corpus v4:', len(corpus_docs), 'products |', len(INTENTS), 'intents |', n_ex, 'examples |', len(FAQ), 'faq')

# ---- TF-IDF vector index (full text, L2 normalized) ----
def strip_accents(s):
    s = str(s or '').replace('đ', 'd').replace('Đ', 'D')
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn').lower()

STOP = set('va o cua la co cho trong voi cac nhung mot nhieu duoc ma sp tendm tenth thanh phan cong dung tu khoa mo ta chi tiet ngan'.split())
def tokens(s): return [t for t in re.findall(r'[a-z0-9]+', strip_accents(s)) if len(t) > 1 and t not in STOP]

docs = []
for p in products:
    text = ' '.join([p.get('MaSP', ''), p['TenSP'], p.get('TenDM', ''), p.get('TenTH', ''),
                     p.get('ThanhPhan', ''), p.get('CongDung', ''), p.get('TuKhoa', ''),
                     p.get('MoTaChiTiet', ''), p.get('MoTaNgan', '')])
    docs.append(tokens(text))
N = len(docs)
df = collections.Counter()
for d in docs:
    for t in set(d): df[t] += 1
idf = {t: round(math.log((N + 1) / (c + 1)) + 1, 4) for t, c in df.items()}
index = []
for p, d in zip(products, docs):
    tf = collections.Counter(d)
    vec = {t: round((1 + math.log(c)) * idf[t], 4) for t, c in tf.items()}
    norm = math.sqrt(sum(v * v for v in vec.values())) or 1
    vec = {t: round(v / norm, 4) for t, v in vec.items()}
    index.append({'MaSP': p['MaSP'], 'tokens': vec})
vout = {'version': 2, 'model': 'tfidf-fulltext-cosine-v2', 'nDocs': N, 'vocabSize': len(idf),
        'idfTop': sorted(idf.items(), key=lambda x: -x[1])[:30], 'normalized': True, 'products': index}
(ROOT / 'data/vector-index.json').write_text(json.dumps(vout, ensure_ascii=False, indent=1), encoding='utf-8')
print('Vector index v2:', N, 'docs |', len(idf), 'vocab -> data/vector-index.json')
