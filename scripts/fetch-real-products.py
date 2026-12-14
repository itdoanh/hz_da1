# -*- coding: utf-8 -*-
"""Tải catalog thật từ các nguồn Shopify công khai (phục vụ đồ án)."""
import json, time, urllib.request
from pathlib import Path
ROOT = Path(r'C:\code\hz\bao-cao')
SOURCES = [
    ('pinonliving', 'https://pinonliving.vn/collections/tat-ca-san-pham/products.json?limit=250&page={page}'),
    ('moho', 'https://moho.com.vn/collections/all/products.json?limit=250&page={page}'),
]
all_products = []
for name, url_tpl in SOURCES:
    for page in range(1, 7):
        url = url_tpl.format(page=page)
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                data = json.load(r)
            products = data.get('products', [])
        except Exception as e:
            print(name, page, 'ERR', e); break
        print(name, page, 'products', len(products), flush=True)
        if not products: break
        for p in products:
            p['_source'] = name
        all_products.extend(products)
        if len(products) < 50: break
        time.sleep(.4)
out = ROOT / 'real-catalog-raw.json'
out.write_text(json.dumps({'products': all_products}, ensure_ascii=False), encoding='utf-8')
print('TOTAL', len(all_products), '->', out)
