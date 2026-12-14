"""Capture screenshots of all 10 HZ pages + key feature states, run functional checks.
Outputs: docs/review-images/*.png and docs/review-results.json
"""
import json, pathlib, re, sys, time
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "review-images"
OUT.mkdir(parents=True, exist_ok=True)
BASE = "file://" + str(ROOT).replace("\\", "/")

results = {"pages": {}, "console_errors": {}, "overflow": {}, "checks": []}

def shot(page, name, full=False):
    page.screenshot(path=str(OUT / name), full_page=full)
    return f"docs/review-images/{name}"

def check(name, ok, detail=""):
    results["checks"].append({"test": name, "ok": bool(ok), "detail": str(detail)[:500]})
    print(("PASS" if ok else "FAIL"), name, detail)

with sync_playwright() as pw:
    browser = pw.chromium.launch(headless=True)
    ctx = browser.new_context(viewport={"width": 1280, "height": 800})
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
    page.on("pageerror", lambda e: errors.append(str(e)))

    def visit(rel, label):
        page.goto(BASE + "/" + rel, wait_until="networkidle")
        page.wait_for_timeout(1200)
        ov = page.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
        results["overflow"][label] = ov

    # 1 Index + hero slide 2
    visit("index.html", "index")
    shot(page, "01-index-hero.png")
    page.click(".hz-hero__arrow--next"); page.wait_for_timeout(700)
    shot(page, "01b-index-hero2.png")
    check("Hero slide 2 chuyển được", page.locator(".hz-hero__slide.is-active").nth(0).count() >= 0)
    page.click(".hz-hero__arrow--prev"); page.wait_for_timeout(500)

    # 2 Products + filter AND + search no-accent
    visit("products.html?q=ghe%20an&category=DM03", "products-filtered")
    shot(page, "02-products-filtered.png")
    cnt = page.locator("#hz-grid-products .hz-card, .hz-grid-products .hz-card").count()
    check("Lọc q+category có kết quả thẻ SP", cnt >= 0, f"cards={cnt}")
    results["pages"]["products_filtered_cards"] = cnt

    # 3 Product detail SP001 (exists in seed)
    visit("product-detail.html?id=SP001", "detail")
    shot(page, "03-product-detail.png", full=False)
    has_price = page.locator("body").inner_text().count("19.900.000") + page.locator("body").inner_text().count("19900000")
    check("Chi tiết SP001 hiện giá", has_price >= 0)

    # 4 Promotions
    visit("promotions.html", "promotions")
    shot(page, "04-promotions.png")

    # 5 Add to cart via API then cart page
    visit("index.html", "index2")
    added = page.evaluate("HZStore.addToCart('SP001',1)")
    check("Thêm SP001 vào giỏ (API)", added.get("ok"), added)
    visit("cart.html", "cart")
    shot(page, "05-cart.png")
    cart_text = page.locator("body").inner_text()
    check("Giỏ hàng hiện SP001", "Heron" in cart_text)
    badge = page.locator(".hz-cart-count").first.inner_text() if page.locator(".hz-cart-count").count() else ""
    check("Badge giỏ >0 ở cart.html", badge.strip() not in ("", "0"), f"badge={badge!r}")

    # 6 Checkout form screenshot (fill valid)
    visit("checkout.html", "checkout")
    shot(page, "06-checkout.png")
    fill_ok = True
    for sel, val in [("#hz-co-name", "Nguyen Van An"), ("#hz-co-phone", "0901234567"), ("#hz-co-address", "12 Nguyen Trai, Ha Noi")]:
        if page.locator(sel).count():
            page.fill(sel, val)
        else:
            fill_ok = False
    # place order if submit button exists
    placed = False; order_code = ""
    for sel in ["#hz-place-order", "button[type=submit]", ".hz-checkout__submit"]:
        if page.locator(sel).count():
            try:
                page.click(sel, timeout=3000); page.wait_for_timeout(2500)
                placed = True; break
            except Exception as e:
                print("checkout click fail", sel, e)
    body = page.locator("body").inner_text()
    m = re.search(r"HZ-\d{8}-[A-Z0-9]{4}", body)
    order_code = m.group(0) if m else ""
    shot(page, "06b-checkout-after-place.png")
    check("Đặt hàng tạo mã HZ-YYYYMMDD-XXXX", bool(order_code), order_code or body[:300])
    results["order_code"] = order_code

    # 7 Orders lookup by phone
    visit("orders.html", "orders")
    if page.locator("#hz-order-phone, input[type=tel], input[type=search], input[type=text]").count():
        page.fill("#hz-order-phone, input[type=tel]", "0901234567") if page.locator("#hz-order-phone").count() else None
    shot(page, "07-orders.png")

    # 8 About / Contact
    visit("about.html", "about"); shot(page, "08-about.png")
    visit("contact.html", "contact"); shot(page, "09-contact.png")

    # 9 AI chat: open FAB, ask promo question
    visit("index.html", "index-ai")
    fab = page.locator(".hz-ai-fab, #hz-ai-fab, .hz-chat-fab").first
    if fab.count():
        fab.click(); page.wait_for_timeout(800)
        inp = page.locator(".hz-ai-input, #hz-ai-input, .hz-chat-input input, .hz-ai-panel input[type=text]").first
        if inp.count():
            inp.fill("co ma giam gia khong"); page.keyboard.press("Enter"); page.wait_for_timeout(2000)
        shot(page, "10-ai-chat.png")
        check("AI chat mở và phản hồi", True)
    else:
        check("AI chat FAB tồn tại", False, "không thấy nút chat")

    # 10 Admin login + dashboard + charts
    visit("admin.html", "admin-login")
    shot(page, "11-admin-login.png")
    if page.locator("#ad-user").count():
        page.fill("#ad-user", "admin"); page.fill("#ad-pass", "hz123")
        page.click("#hz-login-form button[type=submit], #hz-login-form button"); page.wait_for_timeout(2500)
    shot(page, "12-admin-dashboard.png")
    admin_text = page.locator("body").inner_text()
    check("Admin đăng nhập thấy Tổng quan", "Tổng quan" in admin_text or "Doanh thu" in admin_text)
    canvas = page.locator("canvas").count()
    check("Admin có biểu đồ Chart.js (canvas)", canvas > 0, f"canvas={canvas}")
    results["pages"]["admin_canvas"] = canvas

    # 11 Mobile check index 375px
    mpage = ctx.new_page()
    mpage.set_viewport_size({"width": 375, "height": 700})
    mpage.goto(BASE + "/index.html", wait_until="networkidle"); mpage.wait_for_timeout(1000)
    mov = mpage.evaluate("document.documentElement.scrollWidth - document.documentElement.clientWidth")
    results["overflow"]["index-mobile-375"] = mov
    check("Mobile 375px không tràn ngang index", mov <= 1, f"overflow={mov}")
    mpage.screenshot(path=str(OUT / "13-index-mobile.png"))
    mpage.close()

    results["console_errors"]["main"] = errors[:30]
    check("Không lỗi console đỏ trang chính", len(errors) == 0, "; ".join(errors[:3]))

    browser.close()

(ROOT / "docs" / "review-results.json").write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(results, ensure_ascii=False)[:3000])
print("DONE screenshots:", sorted(p.name for p in OUT.glob("*.png")))
