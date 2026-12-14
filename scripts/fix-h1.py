import pathlib
root = pathlib.Path(__file__).resolve().parent.parent
def patch(rel, pairs):
    p = root/rel
    t = p.read_text(encoding='utf-8')
    for a,b in pairs:
        if a not in t: print('MISS', rel, a[:60])
        t = t.replace(a,b)
    p.write_text(t, encoding='utf-8')

# cart: add h1 before cart wrap content
patch('cart.html', [('<div class="hz-container" id="hz-cart-wrap"></div>',
 '<div class="hz-container"><h1 style="font-size:32px;margin-top:8px">Giỏ hàng</h1></div>\n<div class="hz-container" id="hz-cart-wrap"></div>')])
# checkout: add h1
patch('checkout.html', [('<div class="hz-steps">',
 '<h1 style="font-size:32px;margin-top:8px">Đặt hàng & Thanh toán</h1>\n <div class="hz-steps">')])
# admin: dashboard title h1 -> h2 (login keeps the single h1)
patch('admin.html', [('<h1 style="font-size:28px;margin-bottom:16px">Tổng quan</h1>',
 '<h2 style="font-size:28px;margin-bottom:16px;font-family:var(--font-heading);color:var(--color-text)">Tổng quan</h2>')])

# Same fixes in generator so rebuilds stay clean
patch('scripts/build-pages.py', [
 ("<div class=\"hz-container\" id=\"hz-cart-wrap\"></div>",
  "<div class=\"hz-container\"><h1 style=\"font-size:32px;margin-top:8px\">Giỏ hàng</h1></div>\n<div class=\"hz-container\" id=\"hz-cart-wrap\"></div>"),
 ("<div class=\"hz-steps\">",
  "<h1 style=\"font-size:32px;margin-top:8px\">Đặt hàng & Thanh toán</h1>\n <div class=\"hz-steps\">"),
 ("<h1 style=\"font-size:28px;margin-bottom:16px\">Tổng quan</h1>",
  "<h2 style=\"font-size:28px;margin-bottom:16px;font-family:var(--font-heading);color:var(--color-text)\">Tổng quan</h2>"),
])
print('h1 fixed')
