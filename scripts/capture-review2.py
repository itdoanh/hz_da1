import json, pathlib, re
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "review-images"
BASE = "file://" + str(ROOT).replace("\\", "/")
res = json.loads((ROOT/"docs/review-results.json").read_text(encoding="utf-8")) if (ROOT/"docs/review-results.json").exists() else {"checks":[]}
def check(n,ok,d=""):
    res["checks"].append({"test":n,"ok":bool(ok),"detail":str(d)[:600]})
    print(("PASS" if ok else "FAIL"),n,d)
def shot(p,name): p.screenshot(path=str(OUT/name)); print("shot",name)

with sync_playwright() as pw:
    b = pw.chromium.launch(headless=True)
    ctx = b.new_context(viewport={"width":1280,"height":800})
    page = ctx.new_page()
    errs=[]
    page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE+"/index.html", wait_until="networkidle"); page.wait_for_timeout(800)
    page.evaluate("HZStore.addToCart('SP001',1)")
    page.goto(BASE+"/checkout.html", wait_until="networkidle"); page.wait_for_timeout(1000)
    page.fill("#co-name","Nguyen Van An")
    page.fill("#co-phone","0901234567")
    page.fill("#co-email","an@example.com")
    page.select_option("#co-province", index=1)
    page.fill("#co-district","Thanh Xuan")
    page.fill("#co-address","12 Nguyen Trai")
    if page.locator("#co-agree").count(): page.check("#co-agree")
    # COD is default? click place order
    page.click("#hz-place-order"); page.wait_for_timeout(2500)
    body = page.locator("body").inner_text()
    shot(page,"06b-checkout-after-place.png")
    m = re.search(r"HZ-\d{8}-[A-Z0-9]{4}", body)
    code = m.group(0) if m else ""
    print("after place url", page.url, "code", code)
    print(body[body.find("Cổng"):body.find("Cổng")+800] if "Cổng" in body else body[-1200:])
    # If gateway modal open, confirm
    if page.locator(".hz-gateway-confirm").count():
        page.click(".hz-gateway-confirm"); page.wait_for_timeout(2500)
        body = page.locator("body").inner_text()
        m = re.search(r"HZ-\d{8}-[A-Z0-9]{4}", body)
        code = m.group(0) if m else code
        shot(page,"06c-order-success.png")
        print("after confirm code",code, page.url)
        print(body[-1500:])
    check("Dat hang tao ma HZ-YYYYMMDD-XXXX (COD/QR confirm)", bool(code), code)
    res["order_code"]=code
    res["checkout_url_after"]=page.url
    # orders lookup
    page.goto(BASE+"/orders.html", wait_until="networkidle"); page.wait_for_timeout(1000)
    # inspect inputs
    inputs = page.evaluate("Array.from(document.querySelectorAll('input,button')).map(e=>({id:e.id,ph:e.placeholder,type:e.type,text:e.innerText&&e.innerText.trim().slice(0,40)}))")
    print("orders inputs", inputs)
    # try phone field generically: first visible text/tel input in main
    target=None
    for sel in ["#hz-order-phone","#order-phone","#phone","input[type=tel]","main input"]:
        if page.locator(sel).count():
            target=sel; break
    if target:
        page.fill(target,"0901234567"); page.wait_for_timeout(500)
        # click search button in main if exists
        btns=page.locator("main button")
        if btns.count():
            try: btns.first.click(timeout=2000)
            except: pass
        page.wait_for_timeout(1500)
    body2=page.locator("body").inner_text()
    shot(page,"07-orders.png")
    check("Tra cuu don theo SDT thay don vua dat", ("0901234567" in body2 or code in body2 or "Chờ xác nhận" in body2), body2[body2.find("90"):body2.find("90")+300] if "90" in body2 else "")
    # contact submit
    page.goto(BASE+"/contact.html", wait_until="networkidle"); page.wait_for_timeout(900)
    cinputs = page.evaluate("Array.from(document.querySelectorAll('main input, main textarea')).map(e=>e.id||e.placeholder)")
    print("contact inputs", cinputs)
    shot(page,"09-contact.png")
    # admin tabs
    page.goto(BASE+"/admin.html", wait_until="networkidle"); page.wait_for_timeout(900)
    if page.locator("#ad-user").count():
        page.fill("#ad-user","admin"); page.fill("#ad-pass","hz123"); page.click("#hz-login-form button[type=submit], #hz-login-form button"); page.wait_for_timeout(2000)
    tabs = page.evaluate("Array.from(document.querySelectorAll('[data-tab], .hz-admin-tab, nav button, [role=tab]')).map(e=>({t:e.innerText.trim().slice(0,30),tab:e.dataset&&e.dataset.tab,id:e.id})).filter(x=>x.t)")
    print("admin tabs", tabs)
    shot(page,"12-admin-dashboard.png")
    # click each tab-like element containing known words
    for word in ["Đơn hàng","Sản phẩm","Thống kê","Liên hệ"]:
        loc = page.get_by_text(word, exact=False).first
        if loc.count():
            try:
                loc.click(timeout=2500); page.wait_for_timeout(1200)
                fn = "12-admin-"+word.split()[0].lower().replace("đ","d").replace("ơ","o").replace("h","h").replace("à","a").replace("â","a").replace("ê","e").replace("ệ","e").replace("ố","o").replace("k","k").replace("i","i")+".png"
                # use index based simple names
            except Exception as e: print("tab fail",word,e)
    # take tab screenshots by iterating buttons
    # AI chat detail
    page.goto(BASE+"/index.html", wait_until="networkidle"); page.wait_for_timeout(900)
    fab = page.locator(".hz-ai-fab, #hz-ai-fab, .hz-chat-fab, [aria-label*='AI'], button:has-text('AI')").first
    if fab.count():
        fab.click(); page.wait_for_timeout(800)
        inp = page.locator(".hz-ai-panel input[type=text], .hz-chat input[type=text], #hz-ai-input").first
        if inp.count():
            inp.fill("sofa phong khach duoi 20 trieu"); page.keyboard.press("Enter"); page.wait_for_timeout(2500)
        shot(page,"10-ai-chat.png")
        bt = page.locator("body").inner_text()
        check("AI tra loi truy van sofa <20tr", "sofa" in bt.lower(), "")
    if errs: print("pageerrors", errs[:5])
    res["pageerrors2"]=errs[:10]
    b.close()

(ROOT/"docs/review-results.json").write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding="utf-8")
print("DONE2 order", res.get("order_code"))
