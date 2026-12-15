# -*- coding: utf-8 -*-
"""Chụp ảnh giao diện mới nhất cho báo cáo v3 (PC 1280 + mobile 375)."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import time
OUT = Path(r'C:\code\hz\bao-cao\report-images-v3')
OUT.mkdir(parents=True, exist_ok=True)
BASE = 'http://localhost:8765'

def shot(page, name):
    page.wait_for_timeout(1100)
    page.screenshot(path=str(OUT / name))
    print('shot', name)

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    # ---- DESKTOP ----
    pg = b.new_page(viewport={'width':1280,'height':800})
    pg.goto(BASE+'/index.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-01-home.png')
    pg.evaluate("window.scrollTo(0,650)"); shot(pg,'pc-02-home-sections.png')
    pg.goto(BASE+'/about.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-03-about.png')
    pg.goto(BASE+'/products.html?category=DM01'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-04-products.png')
    pg.goto(BASE+'/product-detail.html?id=SP001'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-05-detail.png')
    pg.goto(BASE+'/promotions.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-06-promotions.png')
    # add to cart via quick add on home then cart
    pg.goto(BASE+'/index.html'); pg.wait_for_load_state('networkidle')
    try:
        pg.locator('.hz-quick-add').first.click(timeout=5000); pg.wait_for_timeout(700)
    except Exception as e: print('quickadd', e)
    pg.goto(BASE+'/cart.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-07-cart.png')
    pg.goto(BASE+'/checkout.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-08-checkout.png')
    pg.goto(BASE+'/orders.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-09-orders.png')
    pg.goto(BASE+'/contact.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-10-contact.png')
    # AI chat desktop
    try:
        pg.locator('.hz-chat-fab').first.click(timeout=5000); pg.wait_for_timeout(800)
        pg.locator('.hz-chat-form input').fill('sofa dưới 20 triệu')
        pg.keyboard.press('Enter'); pg.wait_for_timeout(2200)
    except Exception as e: print('ai chat', e)
    shot(pg,'pc-11-ai-chat.png')
    pg.keyboard.press('Escape')
    # Admin
    pg.goto(BASE+'/admin.html'); pg.wait_for_load_state('networkidle'); shot(pg,'pc-12-admin-login.png')
    try:
        pg.locator('#ad-user').fill('admin'); pg.locator('#ad-pass').fill('hz123')
        pg.locator('#hz-login-form button[type=submit]').click(); pg.wait_for_timeout(1400)
    except Exception as e: print('admin login', e)
    shot(pg,'pc-13-admin-dashboard.png')
    try: pg.locator('[data-pane="products"]').click(); pg.wait_for_timeout(1100)
    except Exception: pass
    shot(pg,'pc-14-admin-products.png')
    try: pg.locator('[data-pane="orders"]').click(); pg.wait_for_timeout(1100)
    except Exception: pass
    shot(pg,'pc-15-admin-orders.png')
    try: pg.locator('[data-pane="analytics"]').click(); pg.wait_for_timeout(1600)
    except Exception as e: print('analytics pane', e)
    shot(pg,'pc-16-admin-analytics.png')
    try: pg.locator('[data-pane="contacts"]').click(); pg.wait_for_timeout(1100)
    except Exception: pass
    shot(pg,'pc-17-admin-contacts.png')
    pg.close()
    # ---- MOBILE ----
    ctx = b.new_context(viewport={'width':375,'height':812}, is_mobile=True, has_touch=True)
    m = ctx.new_page()
    m.goto(BASE+'/index.html'); m.wait_for_load_state('networkidle'); shot(m,'mb-01-home.png')
    # mobile search open + type
    try:
        m.locator('.hz-search-toggle').click(timeout=5000); m.wait_for_timeout(600)
        m.locator('.hz-search input').first.fill('sofa'); m.wait_for_timeout(1500)
    except Exception as e: print('mb search', e)
    shot(m,'mb-02-home-search.png')
    try: m.locator('.hz-search-toggle').click(timeout=5000); m.wait_for_timeout(500)
    except Exception: pass
    # drawer
    try: m.locator('.hz-hamburger').click(timeout=5000); m.wait_for_timeout(700)
    except Exception: pass
    shot(m,'mb-03-home-drawer.png')
    try: m.keyboard.press('Escape'); m.locator('.hz-drawer__close').click(timeout=3000)
    except Exception: pass
    m.goto(BASE+'/products.html'); m.wait_for_load_state('networkidle'); shot(m,'mb-04-products.png')
    m.goto(BASE+'/product-detail.html?id=SP001'); m.wait_for_load_state('networkidle'); shot(m,'mb-05-detail.png')
    m.goto(BASE+'/cart.html'); m.wait_for_load_state('networkidle'); shot(m,'mb-06-cart.png')
    m.goto(BASE+'/about.html'); m.wait_for_load_state('networkidle'); shot(m,'mb-07-about.png')
    # mobile AI
    try:
        m.locator('.hz-chat-fab').first.click(timeout=5000); m.wait_for_timeout(800)
        m.locator('.hz-chat-form input').fill('so sánh bàn làm việc Arren và bàn ăn Anton')
        m.keyboard.press('Enter'); m.wait_for_timeout(2400)
    except Exception as e: print('mb ai', e)
    shot(m,'mb-08-ai-chat.png')
    ctx.close()
    b.close()
print('DONE', OUT)
