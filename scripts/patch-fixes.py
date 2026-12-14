import pathlib
root=pathlib.Path(__file__).resolve().parent.parent

def patch(path, pairs):
    p=root/path
    t=p.read_text(encoding='utf-8')
    for a,b in pairs:
        if a not in t:
            print('MISS', path, a[:70])
        t=t.replace(a,b)
    p.write_text(t,encoding='utf-8')

# pages.css: 3-col grid for products page on desktop
patch('css/pages.css', [(
"/* PRODUCTS */",
"/* PRODUCTS */\n.hz-grid-products--3{grid-template-columns:repeat(2,1fr)}\n@media(min-width:992px){.hz-grid-products--3{grid-template-columns:repeat(3,1fr)}}\n@media(max-width:575px){.hz-grid-products--3{grid-template-columns:repeat(2,1fr)}}"
)])

# build script: duplicate id fix + grid class
patch('scripts/build-pages.py', [
 ('<button type="button" class="hz-btn hz-btn--primary" id="hz-admin-add-product">+ Thêm sản phẩm</button></div></div>\n    <div class="hz-admin-table-wrap">',
  '<button type="button" class="hz-btn hz-btn--primary hz-admin-add-product">+ Thêm sản phẩm</button></div></div>\n    <div class="hz-admin-table-wrap">'),
 ('<div class="hz-grid-products" id="hz-products-grid" style="grid-template-columns:repeat(2,1fr)"></div>',
  '<div class="hz-grid-products hz-grid-products--3" id="hz-products-grid"></div>'),
])

# generated HTML files (already built)
patch('admin.html', [
 ('<button type="button" class="hz-btn hz-btn--primary" id="hz-admin-add-product">+ Thêm sản phẩm</button></div></div>',
  '<button type="button" class="hz-btn hz-btn--primary hz-admin-add-product">+ Thêm sản phẩm</button></div></div>'),
])
patch('products.html', [
 ('<div class="hz-grid-products" id="hz-products-grid" style="grid-template-columns:repeat(2,1fr)"></div>',
  '<div class="hz-grid-products hz-grid-products--3" id="hz-products-grid"></div>'),
])

# pages.js: buyNow restore cart excluding purchased item
patch('js/pages.js', [
 ("""    var prevCart=S.getCart();
    var order=S.createOrder({customer:customer(),calc:calc,promoCode:savedCode||'',paymentMethod:method,paymentStatus:status,code:code});
    if(buyNow){ S.setCart(prevCart); } // Mua ngay chi dung SP da chon, giu nguyen gio hang cu""",
  """    var prevCart=S.getCart().map(function(i){return {MaSP:i.MaSP,SoLuong:i.SoLuong,BienTheMauSac:i.BienTheMauSac,DonGiaTaiThoiDiem:i.DonGiaTaiThoiDiem};});
    var order=S.createOrder({customer:customer(),calc:calc,promoCode:savedCode||'',paymentMethod:method,paymentStatus:status,code:code});
    if(buyNow&&bn){ // Mua ngay: hoan lai gio cu (tru so luong vua mua khoi gio)
      var restored=prevCart.map(function(i){
        if(i.MaSP===bn.MaSP&&(i.BienTheMauSac||'')===(bn.BienTheMauSac||'')){ i.SoLuong-=bn.SoLuong; }
        return i;
      }).filter(function(i){return i.SoLuong>0;});
      S.setCart(restored);
    }"""),
])
print('patched')
