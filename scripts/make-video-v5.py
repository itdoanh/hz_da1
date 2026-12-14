# -*- coding: utf-8 -*-
"""HZ video v5 — single vertical 1080x1920 masterpiece.
OpenMontage screen-demo / real_capture. Vietnamese-only voice (locked).
Layout: top hook text zone, middle device frame (mobile full OR desktop-small),
bottom caption in safe zone. Cards (intro/stats/tech/outro) rendered with PIL.
"""
import asyncio, json, os, re, subprocess, sys, tempfile, threading, time
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / "video" / "_v5"
RAW = WORK / "raw"; VOICE_DIR = WORK / "voice"; CAP_DIR = WORK / "caps"; CARD_DIR = WORK / "cards"
OUT = ROOT / "video" / "hz-gioi-thieu-v5.mp4"
SRT = ROOT / "video" / "hz-gioi-thieu-v5.srt"
BASE = "http://127.0.0.1:8765"
W, H, FPS = 1080, 1920, 30
VOICE = "vi-VN-NamMinhNeural"
FONTS = Path(os.environ.get("WINDIR", "C:/Windows")) / "Fonts"

def log(*a): print("[v5]", *a, flush=True)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if r.returncode != 0:
        log("FAIL", " ".join(str(c)[:80] for c in cmd[:8])); log((r.stderr or "")[-2000:])
        raise SystemExit(1)
    return r

def dur_of(p):
    r = subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","json",str(p)], capture_output=True, text=True)
    return float(json.loads(r.stdout)["format"]["duration"])

def trim_silence(src, dst):
    """Trim leading/trailing silence >0.35s, loudnorm light. Returns trimmed path (fallback src)."""
    r = subprocess.run(["ffmpeg","-y","-v","info","-i",str(src),"-af",
        "silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08:detection=peak,"
        "areverse,silenceremove=start_periods=1:start_threshold=-50dB:start_silence=0.08:detection=peak,areverse,"
        "loudnorm=I=-16:TP=-1.5:LRA=11",
        "-ar","44100","-ac","1","-c:a","libmp3lame","-b:a","160k",str(dst)], capture_output=True, text=True)
    if r.returncode == 0 and dst.exists() and dst.stat().st_size > 2000:
        return dst
    return src

# ---------------- narration script (Vietnamese only, numbers spelled out) ----------------
SCENES = [
 dict(id="hook", kind="mobile", hook="GÕ KHÔNG DẤU.\nNÓ VẪN HIỂU.", cap=["Gõ không dấu — nó vẫn hiểu."],
      vo="Gõ không dấu, nó vẫn hiểu. Mở trang chủ, gõ vài chữ thiếu dấu, gợi ý hiện ra ngay."),
 dict(id="home", kind="desktop", hook="MỘT WEBSITE\nKHÔNG MÁY CHỦ", cap=["Trang chủ HZ — 153 sản phẩm, chạy thẳng trên trình duyệt."],
      vo="Một website nội thất thường cần máy chủ và phí A P I. Nhưng Nội thất H Z thì không. Một trăm năm mươi ba sản phẩm, chạy thẳng trên trình duyệt."),
 dict(id="stats", kind="card_stats", hook="", cap=["153 sản phẩm · 0 máy chủ · 0 phí API"],
      vo="Một trăm năm mươi ba sản phẩm. Không máy chủ. Không tốn một đồng phí A P I."),
 dict(id="search", kind="desktop", hook="TÌM KIẾM\nVECTOR", cap=["Gõ vài chữ — xếp theo độ liên quan nhất."],
      vo="Bạn gõ vài chữ, hệ thống đối chiếu cả trăm sản phẩm rồi xếp theo độ liên quan. Thiếu dấu, thiếu chữ, vẫn tìm đúng."),
 dict(id="ai_sofa", kind="mobile", hook="HỎI NHƯ\nNÓI CHUYỆN", cap=["“Sofa phòng khách dưới 20 triệu” — lọc đúng loại, đúng phòng, đúng ngân sách."],
      vo="Nhưng hay nhất là hỏi như đang nói chuyện. Cần sofa phòng khách dưới hai mươi triệu, nó lọc đúng loại, đúng phòng, đúng túi tiền. Không trả nhầm đèn bàn."),
 dict(id="ai_ctx", kind="desktop", hook="HIỂU SẢN PHẨM\nĐANG XEM", cap=["Đang xem SP001 — hỏi giá, chất liệu, còn hàng: trả lời đúng."],
      vo="Đang xem sản phẩm nào, nó hiểu đúng sản phẩm đó. Hỏi giá, hỏi chất liệu, hỏi còn hàng, trả lời đúng từng thứ một."),
 dict(id="cart", kind="mobile", hook="MUA HÀNG\nKHÉP KÍN", cap=["Thêm giỏ → áp mã HZMA10 → thanh toán mô phỏng."],
      vo="Thêm vào giỏ, áp mã giảm giá H Z M A mười, giảm đúng mười phần trăm. Thanh toán mô phỏng bằng QR, thẻ hoặc ví. Xong xuôi mới xóa giỏ."),
 dict(id="admin", kind="desktop", hook="QUẢN TRỊ\nTHỐNG KÊ THẬT", cap=["Admin: doanh thu, đơn chờ, sắp hết hàng — tính từ dữ liệu thật."],
      vo="Phía quản trị nhìn thấy doanh thu, đơn chờ xử lý và hàng sắp hết. Tất cả tính từ dữ liệu thật, không bịa một con số nào."),
 dict(id="admin_ai", kind="desktop", hook="ADMIN AI\nTRẢ LỜI BẰNG SỐ", cap=["Hỏi “Doanh thu hôm nay?” — Admin AI trả đúng số đang có."],
      vo="Hỏi Admin AI một câu, nó trả lời bằng con số đang có trên hệ thống, ngay tức thì."),
 dict(id="tech", kind="cards3", hook="", cap=["Công nghệ khác biệt — tự nạpindex · học thói quen · AI offline"],
      vo="Đằng sau là ba thứ ít đồ án nào có. Chỉ mục tự nạp lại khi có sản phẩm mới. Gợi ý học theo thói quen xem của bạn. Và trợ lý AI chạy hoàn toàn ngoại tuyến."),
 dict(id="outro", kind="card_outro", hook="", cap=["Hãy thử hỏi AI một câu nhé."],
      vo="Không máy chủ, không phí A P I, vậy mà vẫn có AI. Hãy thử mở trang chủ và hỏi nó một câu. Ví dụ, sofa phòng khách dưới hai mươi triệu."),
]

# ---------------- PIL rendering ----------------
from PIL import Image, ImageDraw, ImageFont

def pil_font(size, bold=True):
    name = "arialbd.ttf" if bold else "arial.ttf"
    return ImageFont.truetype(str(FONTS / name), size)

BROWN_D = (59, 40, 30); BROWN = (92, 64, 51); CREAM = (251, 246, 240)
PEACH = (255, 217, 168); WHITE = (255, 255, 255); INK = (43, 30, 23)

def wrap(draw, text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

TOP_H = 540
DEV_H = 1080
BOT_H = 300

def make_top_hook(path, hook_text, cap_lines):
    """Top zone 1080x540: hook big text + thin rule."""
    img = Image.new("RGB", (W, TOP_H), CREAM)
    d = ImageDraw.Draw(img)
    lines = hook_text.split("\n")
    f = pil_font(108, True)
    total_h = len(lines) * 132
    y = max(36, (TOP_H - total_h)//2)
    for ln in lines:
        w = d.textlength(ln, font=f)
        d.text(((W-w)/2, y), ln, font=f, fill=BROWN_D)
        y += 132
    d.line([(W//2-140, y+6), (W//2+140, y+6)], fill=BROWN, width=6)
    img.save(path)
    return path

def make_caption(path, lines):
    img = Image.new("RGBA", (W, H), (0,0,0,0))
    d = ImageDraw.Draw(img)
    f = pil_font(46, True)
    all_lines = []
    for ln in lines: all_lines += wrap(d, ln, f, W-120)
    lh = 62; box_h = lh*len(all_lines) + 44
    y0 = 1660 - box_h  # end inside universal safe zone (260..1660), overlapping device lower edge
    d.rounded_rectangle([36, y0, W-36, y0+box_h], 28, fill=(43,30,23,225))
    y = y0 + 22
    for ln in all_lines:
        w = d.textlength(ln, font=f)
        d.text(((W-w)/2, y), ln, font=f, fill=WHITE); y += lh
    img.save(path)

def make_overlay_bg(path):
    """Full-canvas background for compositing: cream top, warm gradient body."""
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    for y in range(760, H):
        t = (y-760)/(H-760)
        c = tuple(int(CREAM[i]*(1-t) + (243,231,218)[i]*t) for i in range(3))
        d.line([(0,y),(W,y)], fill=c)
    # device frame area (mobile): rounded rect shadow zone drawn by ffmpeg scale instead; keep subtle frame
    d.rounded_rectangle([36, 756, W-36, 1540], 40, outline=(200,180,160), width=4)
    img.save(path)

def make_card_stats(path):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    def center_text(y, text, size, color, bold=True):
        f = pil_font(size, bold); w = d.textlength(text, font=f)
        d.text(((W-w)/2, y), text, font=f, fill=color); return y + int(size*1.35)
    y = 520
    y = center_text(y, "NỘI THẤT HZ", 54, BROWN, False)
    y += 30
    for big, small in [("153", "sản phẩm"), ("0", "máy chủ"), ("0₫", "phí API")]:
        d.rounded_rectangle([140, y, W-140, y+230], 36, fill=BROWN)
        f1 = pil_font(140, True); w1 = d.textlength(big, font=f1)
        d.text(((W-w1)/2, y+18), big, font=f1, fill=WHITE)
        f2 = pil_font(48, False); w2 = d.textlength(small, font=f2)
        d.text(((W-w2)/2, y+165), small, font=f2, fill=PEACH)
        y += 270
    img.save(path)

def make_card_tech(path, idx):
    cards = [
        ("TỰ NẠP INDEX", "Thêm sản phẩm mới,\ntìm kiếm tự học lại ngay\n— không tải lại trang."),
        ("HỌC THÓI QUEN CỦA BẠN", "Gợi ý dựa trên những gì\nbạn đã xem, đã tìm,\nđã thêm vào giỏ."),
        ("AI SIÊU NHẸ · OFFLINE", "29 ý định tiếng Việt,\nhiểu cả câu không dấu.\nChạy ngay trên trình duyệt."),
    ]
    title, body = cards[idx]
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([70, 560, W-70, 1360], 44, fill=BROWN)
    f = pil_font(78, True)
    lines = wrap(d, title, f, W-260)
    y = 660
    for ln in lines:
        w = d.textlength(ln, font=f); d.text(((W-w)/2, y), ln, font=f, fill=WHITE); y += 105
    y += 40
    f2 = pil_font(54, False)
    for ln in body.split("\n"):
        w = d.textlength(ln, font=f2); d.text(((W-w)/2, y), ln, font=f2, fill=PEACH); y += 82
    f3 = pil_font(44, False)
    t = f"{idx+1} / 3"; w = d.textlength(t, font=f3)
    d.text(((W-w)/2, 1420), t, font=f3, fill=BROWN)
    img.save(path)

def make_card_outro(path):
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    def ct(y, text, size, color, bold=True):
        f = pil_font(size, bold); w = d.textlength(text, font=f)
        d.text(((W-w)/2, y), text, font=f, fill=color); return y + int(size*1.4)
    y = 480
    y = ct(y, "KHÔNG MÁY CHỦ.", 92, BROWN_D)
    y = ct(y, "KHÔNG PHÍ API.", 92, BROWN_D)
    y = ct(y, "VẪN CÓ AI.", 92, BROWN)
    y += 80
    y = ct(y, "Hãy thử hỏi AI một câu:", 56, BROWN, False)
    y = ct(y, "“Sofa phòng khách dưới 20 triệu?”", 60, BROWN_D)
    y += 60
    ct(y, "NỘI THẤT HZ", 72, BROWN)
    img.save(path)

# ---------------- server ----------------
def ensure_server():
    import urllib.request
    try:
        urllib.request.urlopen(BASE + "/index.html", timeout=2); return None
    except Exception:
        log("starting server :8765")
        srv = ThreadingHTTPServer(("127.0.0.1", 8765), partial_handler())
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        time.sleep(1); return srv

def partial_handler():
    class H(SimpleHTTPRequestHandler):
        def __init__(self, *a, **k): super().__init__(*a, directory=str(ROOT), **k)
        def log_message(self, *a): pass
    return H

# ---------------- TTS (Vietnamese ONLY) ----------------
async def tts_one(text, out):
    import edge_tts
    comm = edge_tts.Communicate(text, VOICE, rate="+2%")
    await comm.save(str(out))
    return out.exists() and out.stat().st_size > 800

async def tts_all():
    for s in SCENES:
        raw = VOICE_DIR / f"{s['id']}-raw.mp3"
        fixed = VOICE_DIR / f"{s['id']}.mp3"
        s["voice_raw"] = raw; s["voice"] = fixed
        if fixed.exists() and fixed.stat().st_size > 2000:
            log("voice cached", s["id"]); continue
        parts = [p.strip() for p in re.split(r"(?<=[.!?])\s+", s["vo"]) if p.strip()]
        blobs = []
        for pi, part in enumerate(parts):
            tmp = VOICE_DIR / f".{s['id']}-{pi}.mp3"
            ok = False
            for attempt in range(5):
                try:
                    if await tts_one(part, tmp): ok = True; break
                except Exception as e:
                    log("tts retry", s["id"], pi, str(e)[:100]); await asyncio.sleep(2+attempt*2)
            if not ok: raise RuntimeError(f"TTS failed {s['id']} part {pi}")
            blobs.append(tmp.read_bytes()); tmp.unlink(missing_ok=True)
        raw.write_bytes(b"".join(blobs))
        trimmed = trim_silence(raw, fixed)
        if trimmed != fixed:
            fixed.write_bytes(Path(trimmed).read_bytes())
        log("voice done", s["id"], f"{dur_of(fixed):.1f}s")

# ---------------- Playwright recording ----------------
UA_MOBILE = "Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36"

def record_all():
    from playwright.sync_api import sync_playwright
    RAW.mkdir(parents=True, exist_ok=True)
    done = {}
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        def open_ctx(mobile):
            if mobile:
                return browser.new_context(viewport={"width": 720, "height": 1280}, is_mobile=True, has_touch=True,
                                           device_scale_factor=2, user_agent=UA_MOBILE,
                                           record_video_dir=str(RAW), record_video_size={"width": 720, "height": 1280})
            return browser.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=1,
                                       record_video_dir=str(RAW), record_video_size={"width": 1280, "height": 720})
        def shoot(name, mobile, fn):
            c = open_ctx(mobile); p = c.new_page()
            try: fn(p)
            except Exception as e: log("scene warn", name, str(e)[:220])
            p.wait_for_timeout(500)
            v = p.video.path() if p.video else None
            c.close()
            if v: done[name] = Path(v); log("recorded", name)
        def safe(fn):
            try: fn()
            except Exception as e: log("step warn", str(e)[:140])

        def f_hook(p):
            p.goto(BASE + "/index.html"); p.wait_for_timeout(3400)
            safe(lambda: p.evaluate("""()=>{const s=document.querySelector('.hz-search'); s.classList.add('is-open'); s.scrollIntoView({block:'center'}); const i=s.querySelector('input'); i.focus();}"""))
            p.wait_for_timeout(900)
            safe(lambda: p.keyboard.type("ghe an go", delay=260))
            p.wait_for_timeout(3000)
            safe(lambda: p.evaluate("document.querySelector('#hz-ac-global')?.scrollIntoView({block:'center'})"))
            p.wait_for_timeout(2200)
        shoot("hook", True, f_hook)

        def f_home(p):
            p.goto(BASE + "/index.html"); p.wait_for_timeout(2000)
            p.evaluate("window.scrollTo({top:0})"); p.wait_for_timeout(1200)
            p.evaluate("window.scrollTo({top:650,behavior:'smooth'})"); p.wait_for_timeout(2200)
            p.evaluate("window.scrollTo({top:1350,behavior:'smooth'})"); p.wait_for_timeout(2200)
        shoot("home", False, f_home)

        def f_search(p):
            p.goto(BASE + "/index.html"); p.wait_for_timeout(2000)
            inp = p.locator(".hz-search input").first
            safe(lambda: inp.click(timeout=6000))
            for ch in "sofa":
                inp.type(ch, delay=200)
            p.wait_for_timeout(2800)
            safe(lambda: p.keyboard.press("Enter")); p.wait_for_timeout(2600)
            p.evaluate("window.scrollTo({top:500,behavior:'smooth'})"); p.wait_for_timeout(2000)
        shoot("search", False, f_search)

        def chat_open(p):
            safe(lambda: p.locator("#hz-chat-fab").click(timeout=6000)); p.wait_for_timeout(1100)

        def f_ai_sofa(p):
            p.goto(BASE + "/index.html"); p.wait_for_timeout(2000)
            chat_open(p)
            inp = p.locator("#hz-chat-input")
            safe(lambda: inp.click(timeout=6000))
            for ch in "Tôi cần sofa phòng khách dưới 20 triệu":
                inp.type(ch, delay=55)
            p.wait_for_timeout(500)
            safe(lambda: p.locator('#hz-chat-form button[type="submit"]').click(timeout=4000))
            p.wait_for_timeout(4200)
            safe(lambda: p.evaluate("document.querySelector('#hz-chat-log')?.scrollTo({top:99999})"))
            p.wait_for_timeout(2200)
        shoot("ai_sofa", True, f_ai_sofa)

        def f_ai_ctx(p):
            p.goto(BASE + "/product-detail.html?id=SP001"); p.wait_for_timeout(2200)
            chat_open(p)
            p.wait_for_timeout(800)
            safe(lambda: p.locator(".hz-chat-chip", has_text="giá bao nhiêu").first.click(timeout=3000))
            p.wait_for_timeout(3600)
            safe(lambda: p.locator(".hz-chat-chip", has_text="hất liệu").first.click(timeout=3000))
            p.wait_for_timeout(3600)
            safe(lambda: p.evaluate("document.querySelector('#hz-chat-log')?.scrollTo({top:99999})"))
            p.wait_for_timeout(1500)
        shoot("ai_ctx", False, f_ai_ctx)

        def f_cart(p):
            p.goto(BASE + "/products.html"); p.wait_for_timeout(2000)
            safe(lambda: p.locator("text=Thêm vào giỏ").first.click(timeout=5000)); p.wait_for_timeout(1600)
            p.goto(BASE + "/cart.html"); p.wait_for_timeout(2200)
            inp = p.locator("#hz-cart-promo")
            safe(lambda: inp.click(timeout=5000))
            safe(lambda: inp.fill("HZMA10")); p.wait_for_timeout(700)
            safe(lambda: p.locator("#hz-apply-promo").click(timeout=4000)); p.wait_for_timeout(2600)
            p.evaluate("window.scrollTo({top:420,behavior:'smooth'})"); p.wait_for_timeout(1800)
        shoot("cart", True, f_cart)

        def login(p):
            p.goto(BASE + "/admin.html"); p.wait_for_timeout(1800)
            safe(lambda: p.fill("#ad-user", "admin")); safe(lambda: p.fill("#ad-pass", "hz123"))
            safe(lambda: p.locator('#hz-login-form button[type="submit"]').click(timeout=4000))
            p.wait_for_timeout(2600)

        def f_admin(p):
            login(p)
            safe(lambda: p.locator("button[data-pane='analytics']").click(timeout=4000)); p.wait_for_timeout(3000)
            p.evaluate("window.scrollTo({top:350,behavior:'smooth'})"); p.wait_for_timeout(2200)
            p.evaluate("window.scrollTo({top:850,behavior:'smooth'})"); p.wait_for_timeout(2000)
        shoot("admin", False, f_admin)

        def f_admin_ai(p):
            login(p)
            safe(lambda: p.locator("button[data-pane='analytics']").click(timeout=4000)); p.wait_for_timeout(2600)
            inp = p.locator("#hz-admin-ai-input")
            safe(lambda: inp.click(timeout=5000))
            for ch in "Doanh thu hôm nay thế nào?":
                inp.type(ch, delay=60)
            p.wait_for_timeout(500)
            safe(lambda: p.locator("#hz-admin-ai-form button").first.click(timeout=4000) or p.keyboard.press("Enter"))
            p.wait_for_timeout(4200)
            safe(lambda: p.evaluate("document.querySelector('#hz-admin-ai-log')?.scrollTo({top:99999})"))
            p.wait_for_timeout(2000)
        shoot("admin_ai", False, f_admin_ai)
        browser.close()
    return done

# ---------------- music (Pixabay via yt-free direct? use ffmpeg synth fallback if none) ----------------
def get_music(total):
    """Try pixabay_music tool from OpenMontage venv; fallback: gentle synth pad via ffmpeg (no copyright risk)."""
    cand = WORK / "music.mp3"
    if cand.exists() and cand.stat().st_size > 50000: return cand
    # Fallback synth: soft chord pad loop (sine mix) — quiet background, ducked anyway.
    dur = total + 6
    fc = ("aevalsrc=0.5*sin(2*PI*220*t)*exp(-0.15*mod(t,4))+aevalsrc=0.5*sin(2*PI*277.18*t)*exp(-0.15*mod(t,4))")
    # simpler: two sines + tremolo via aeval
    expr = "0.35*sin(2*PI*220*t)+0.25*sin(2*PI*329.63*t)+0.2*sin(2*PI*440*t)"
    r = subprocess.run(["ffmpeg","-y","-v","error","-f","lavfi","-i",f"aevalsrc={expr}:d={dur}:s=44100",
                        "-af","lowpass=f=1200,volume=0.5,afade=t=in:st=0:d=1,afade=t=out:st=" + str(max(dur-2,1)) + ":d=2",
                        "-c:a","libmp3lame","-b:a","160k",str(cand)], capture_output=True, text=True)
    if r.returncode != 0:
        log("music synth fail", (r.stderr or "")[-400:])
        return None
    log("music ready (synth pad)")
    return cand

# ---------------- compose ----------------
def srt_ts(sec):
    h = int(sec//3600); m = int((sec%3600)//60); s = sec%60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int((s-int(s))*1000):03d}"

def compose(videos):
    for d in (CAP_DIR, CARD_DIR): d.mkdir(parents=True, exist_ok=True)
    bg = CARD_DIR / "bg.png"; make_overlay_bg(bg)
    stats_card = CARD_DIR / "stats.png"; make_card_stats(stats_card)
    outro_card = CARD_DIR / "outro.png"; make_card_outro(outro_card)
    tech_cards = []
    for i in range(3):
        cp = CARD_DIR / f"tech{i}.png"; make_card_tech(cp, i); tech_cards.append(cp)

    segs = []
    srt_events = []
    t_off = 0.0
    for i, s in enumerate(SCENES):
        vdur = dur_of(s["voice"])
        seg_dur = vdur + 0.5
        cap = CAP_DIR / f"{s['id']}.png"; make_caption(cap, s["cap"])
        seg = WORK / f"seg{i:02d}-{s['id']}.mp4"; segs.append(seg)
        srt_events.append((t_off + 0.15, t_off + seg_dur - 0.1, " ".join(s["cap"])))
        kind = s["kind"]
        log("seg", s["id"], kind, f"+{seg_dur:.1f}s cur={t_off:.1f}")

        if kind in ("card_stats", "card_outro") or kind == "cards3":
            still = stats_card if kind == "card_stats" else (outro_card if kind == "card_outro" else tech_cards[0])
            # cards3 handled below as 3 sub-segments
            if kind == "cards3":
                sub_dur = seg_dur / 3.0
                for ci, cp in enumerate(tech_cards):
                    sub = WORK / f"seg{i:02d}t{ci}-{s['id']}.mp4"
                    a0 = vdur * ci / 3.0
                    fc = (f"[0:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=60,trim=duration={sub_dur:.2f},setpts=PTS-STARTPTS,"
                          f"fade=t=in:st=0:d=0.3,fade=t=out:st={max(sub_dur-0.3,0.1):.2f}:d=0.3,setsar=1[v0];"
                          f"[v0][1:v]overlay=0:0:format=auto[v];"
                          f"[2:a]atrim=start={a0:.2f}:end={a0+sub_dur:.2f},asetpts=N/SR/T,apad,atrim=0:{sub_dur:.2f}[a]")
                    cmd = ["ffmpeg","-y","-loop","1","-framerate",str(FPS),"-i",str(cp),
                           "-loop","1","-framerate",str(FPS),"-i",str(cap),
                           "-i",str(s["voice"]),
                           "-filter_complex",fc,"-map","[v]","-map","[a]",
                           "-c:v","libx264","-pix_fmt","yuv420p","-c:a","aac","-b:a","128k","-r",str(FPS),"-t",f"{sub_dur:.2f}",str(sub)]
                    run(cmd)
                s["sub_segs"] = [WORK / f"seg{i:02d}t{ci}-{s['id']}.mp4" for ci in range(3)]
                s["seg_dur"] = seg_dur
                t_off += seg_dur
                continue
            fc = (f"[0:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=90,trim=duration={seg_dur:.2f},setpts=PTS-STARTPTS,"
                  f"fade=t=in:st=0:d=0.3,fade=t=out:st={max(seg_dur-0.3,0.1):.2f}:d=0.3,setsar=1[v0];"
                  f"[v0][1:v]overlay=0:0:format=auto[v]")
            cmd = ["ffmpeg","-y","-loop","1","-framerate",str(FPS),"-i",str(still),
                   "-loop","1","-framerate",str(FPS),"-i",str(cap),
                   "-i",str(s["voice"]),
                   "-filter_complex", fc + f";[2:a]apad,atrim=0:{seg_dur:.2f},asetpts=N/SR/T[a]",
                   "-map","[v]","-map","[a]","-c:v","libx264","-pix_fmt","yuv420p",
                   "-c:a","aac","-b:a","128k","-r",str(FPS),"-t",f"{seg_dur:.2f}",str(seg)]
            run(cmd)
        else:
            src = videos.get(s["id"])
            if not src or not Path(src).exists():
                log("missing recording", s["id"], "-> fallback stats card")
                src_is_video = False
            else:
                src_is_video = True
            hook_png = CAP_DIR / f"{s['id']}-hook.png"
            make_top_hook(hook_png, s.get("hook") or "NỘI THẤT HZ", s["cap"])
            if src_is_video and str(src).endswith((".webm",".mp4")):
                # Blurred cover background + sharp device in frame 540..1620 (1080 tall), top hook 540, bottom 300.
                if kind == "mobile":
                    chain_bg = "fps=30,tpad=stop_mode=clone:stop_duration=90,trim=duration=PLACEHOLDER,setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.03"
                    chain_dev = ("scale=608:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
                                 "pad=1080:1080:(ow-iw)/2:0:color=0x00000000,setsar=1")
                else:
                    chain_bg = "fps=30,tpad=stop_mode=clone:stop_duration=90,trim=duration=PLACEHOLDER,setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,gblur=sigma=28,eq=brightness=-0.03"
                    chain_dev = ("scale=1080:1080:force_original_aspect_ratio=decrease:flags=lanczos,"
                                 "pad=1080:1080:(ow-iw)/2:(oh-ih)/2:color=0x00000000,setsar=1")
                fc = (f"[0:v]split=2[bg0][dev0];"
                      f"[bg0]{chain_bg.replace('PLACEHOLDER', f'{seg_dur:.2f}'),setsar=1[bg];"
                      f"[dev0]fps={FPS},tpad=stop_mode=clone:stop_duration=90,trim=duration={seg_dur:.2f},setpts=PTS-STARTPTS,{chain_dev}[dev];"
                      f"[bg][dev]overlay=(W-w)/2:540[framed];"
                      f"[framed]fade=t=in:st=0:d=0.3,fade=t=out:st={max(seg_dur-0.3,0.1):.2f}:d=0.3[v0];"
                      f"[v0][1:v]overlay=0:0:format=auto[v1];"
                      f"[v1][2:v]overlay=0:0:format=auto[v]")
                cmd = ["ffmpeg","-y","-i",str(src),
                       "-loop","1","-framerate",str(FPS),"-i",str(hook_png),
                       "-loop","1","-framerate",str(FPS),"-i",str(cap),
                       "-i",str(s["voice"]),
                       "-filter_complex", fc + f";[3:a]apad,atrim=0:{seg_dur:.2f},asetpts=N/SR/T[a]",
                       "-map","[v]","-map","[a]","-c:v","libx264","-pix_fmt","yuv420p",
                       "-c:a","aac","-b:a","128k","-r",str(FPS),"-t",f"{seg_dur:.2f}",str(seg)]
                run(cmd)
            else:
                # fallback: stats card still
                still = stats_card
                fc = (f"[0:v]scale={W}:{H},fps={FPS},tpad=stop_mode=clone:stop_duration=90,trim=duration={seg_dur:.2f},setpts=PTS-STARTPTS,"
                      f"fade=t=in:st=0:d=0.3,fade=t=out:st={max(seg_dur-0.3,0.1):.2f}:d=0.3,setsar=1[v0];"
                      f"[v0][1:v]overlay=0:0:format=auto[v]")
                cmd = ["ffmpeg","-y","-loop","1","-framerate",str(FPS),"-i",str(still),
                       "-loop","1","-framerate",str(FPS),"-i",str(cap),
                       "-i",str(s["voice"]),
                       "-filter_complex", fc + f";[2:a]apad,atrim=0:{seg_dur:.2f},asetpts=N/SR/T[a]",
                       "-map","[v]","-map","[a]","-c:v","libx264","-pix_fmt","yuv420p",
                       "-c:a","aac","-b:a","128k","-r",str(FPS),"-t",f"{seg_dur:.2f}",str(seg)]
                run(cmd)
        s["seg_dur"] = seg_dur
        t_off += seg_dur

    # expand cards3 subsegs into concat list in order
    ordered = []
    for i, s in enumerate(SCENES):
        if s["kind"] == "cards3":
            ordered += s.get("sub_segs", [])
        else:
            ordered.append(WORK / f"seg{i:02d}-{s['id']}.mp4")
    concat_list = WORK / "concat.txt"
    concat_list.write_text("".join(f"file '{p.as_posix()}'\n" for p in ordered), encoding="utf-8")
    silent = WORK / "assembled-silent-audio.mp4"
    run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(concat_list),"-c","copy",str(silent)])
    total = dur_of(silent)
    log("assembled", f"{total:.1f}s")

    music = get_music(total)
    # final mix: assembled already contains voice per segment; mix music ducked under everything
    if music:
        fc = ("[0:a]loudnorm=I=-14:TP=-1.0:LRA=11[voice];"
              f"[1:a]atrim=0:{total:.2f},volume=0.16[mus];"
              "[voice][mus]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,"
              "loudnorm=I=-14:TP=-1.0:LRA=11[a]")
        run(["ffmpeg","-y","-i",str(silent),"-i",str(music),"-filter_complex",fc,
             "-map","0:v","-map","[a]","-c:v","copy","-c:a","aac","-b:a","160k",
             "-movflags","+faststart",str(OUT)])
    else:
        run(["ffmpeg","-y","-i",str(silent),"-c","copy","-movflags","+faststart",str(OUT)])

    # SRT
    lines = []
    for n, (a, b, txt) in enumerate(srt_events, 1):
        lines.append(str(n)); lines.append(f"{srt_ts(a)} --> {srt_ts(b)}"); lines.append(txt); lines.append("")
    SRT.write_text("\n".join(lines), encoding="utf-8-sig")
    log("DONE", OUT, f"{OUT.stat().st_size/1e6:.1f}MB", f"{dur_of(OUT):.1f}s", "srt:", SRT)

def main():
    for d in (WORK, RAW, VOICE_DIR, CAP_DIR, CARD_DIR): d.mkdir(parents=True, exist_ok=True)
    ensure_server()
    asyncio.run(tts_all())
    videos = record_all()
    (WORK / "videos.json").write_text(json.dumps({k: str(v) for k, v in videos.items()}, ensure_ascii=False, indent=2), encoding="utf-8")
    compose(videos)

if __name__ == "__main__":
    main()
