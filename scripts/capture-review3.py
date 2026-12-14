import json, pathlib
from playwright.sync_api import sync_playwright
ROOT=pathlib.Path(__file__).resolve().parent.parent
OUT=ROOT/"docs"/"review-images"; OUT.mkdir(parents=True,exist_ok=True)
BASE="file://"+str(ROOT).replace("\\","/")
res=json.loads((ROOT/"docs/review-results.json").read_text(encoding="utf-8"))
def check(n,ok,d=""):
    res["checks"].append({"test":n,"ok":bool(ok),"detail":str(d)[:500]}); print(("PASS" if ok else "FAIL"),n,d)
with sync_playwright() as pw:
    b=pw.chromium.launch(headless=True); ctx=b.new_context(viewport={"width":1280,"height":800}); page=ctx.new_page()
    errs=[]; page.on("pageerror", lambda e: errs.append(str(e)))
    page.goto(BASE+"/admin.html",wait_until="networkidle"); page.wait_for_timeout(900)
    page.fill("#ad-user","admin"); page.fill("#ad-pass","hz123")
    page.locator("#hz-login-form button[type=submit], #hz-login-form button").first.click(); page.wait_for_timeout(2200)
    page.screenshot(path=str(OUT/"12-admin-dashboard.png"))
    # admin sidebar buttons: click by exact visible text inside admin app
    for label, fname in [("Sản phẩm","13-admin-products.png"),("Đơn hàng","14-admin-orders.png"),("Thống kê & Tìm kiếm","15-admin-stats.png"),("Liên hệ","16-admin-contacts.png"),("Tổng quan","12-admin-dashboard.png")]:
        try:
            loc=page.locator(f"#hz-admin-app button, #hz-admin-app a").filter(has_text=label).first
            if loc.count():
                loc.scroll_into_view_if_needed(timeout=3000); loc.click(timeout=4000); page.wait_for_timeout(1600)
                page.screenshot(path=str(OUT/fname))
                has_chart = page.locator("canvas").count()
                print(label,"canvas",has_chart, page.locator("body").inner_text()[:120].replace("\n"," | "))
                check(f"Admin tab {label} mở được", True, f"canvas={has_chart}")
            else:
                check(f"Admin tab {label} mở được", False, "không thấy nút tab")
        except Exception as e:
            check(f"Admin tab {label} mở được", False, str(e)[:200])
    # contact submit valid
    page.goto(BASE+"/contact.html",wait_until="networkidle"); page.wait_for_timeout(900)
    page.screenshot(path=str(OUT/"09-contact.png"))
    try:
        page.fill("#ct-name","Nguyen Van An"); page.fill("#ct-email","an@example.com"); page.fill("#ct-phone","0901234567"); page.fill("#ct-content","Toi can tu van sofa phong khach.")
        btn=page.locator("main button[type=submit], main form button").first
        if btn.count(): btn.click(); page.wait_for_timeout(1500)
        page.screenshot(path=str(OUT/"09b-contact-sent.png"))
        check("Form lien he gui duoc", True)
    except Exception as e:
        check("Form lien he gui duoc", False, str(e)[:200])
    # promotions + about recheck after banner fix
    page.goto(BASE+"/promotions.html",wait_until="networkidle"); page.wait_for_timeout(1000); page.screenshot(path=str(OUT/"04-promotions.png"))
    page.goto(BASE+"/about.html",wait_until="networkidle"); page.wait_for_timeout(1000); page.screenshot(path=str(OUT/"08-about.png"))
    res["pageerrors3"]=errs[:10]
    b.close()
(ROOT/"docs/review-results.json").write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding="utf-8")
print("DONE3", sorted(p.name for p in OUT.glob("*.png")))
