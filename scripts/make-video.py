import asyncio, json, os, subprocess, sys, tempfile, threading, time
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / 'video' / '_build'
RAW = WORK / 'raw'
VOICE_DIR = WORK / 'voice'
CAP_DIR = WORK / 'captions'
OUT = ROOT / 'video' / 'hz-gioi-thieu-doc.mp4'
BASE = 'http://localhost:8000'
W, H = 720, 1280

def log(*a): print('[video]', *a, flush=True)

# ---------- script / scenes (narration + on-screen caption) ----------
SCENES = [
 dict(id='intro', cap='NỘI THẤT HZ\nSofa • Gỗ tự nhiên • Giao lắp tận nhà',
      vo='Xin chào, đây là Nội thất HZ — website cửa hàng nội thất với một trăm năm mươi ba sản phẩm: xanh, chạy thuần HTML, CSS, JavaScript và jQuery kèm kho dữ liệu JSON lưu ngay trên trình duyệt. Không máy chủ, không tốn phí API, vẫn chạy đủ giao diện khách hàng, quản trị, tìm kiếm vectơ và trợ lý AI siêu nhẹ.'),
 dict(id='home', cap='Trang chủ — theo không gian\nphòng khách • ngủ • ăn • làm việc • trang trí',
      vo='Ở phía khách hàng, trang chủ mở đầu bằng banner và các khối theo không gian, theo thương hiệu. Sản phẩm đang giảm giá, sản phẩm bán chạy và gợi ý dành riêng cho bạn đều được cá nhân hoá ngay trên thiết bị, dựa trên những gì bạn vừa xem.'),
 dict(id='search', cap='Tìm kiếm vectơ TF-IDF\nthanh lọc theo loại • phòng • ngân sách',
      vo='Điểm hay nhất nằm ở tìm kiếm. Bạn gõ vài chữ không dấu, hệ thống dùng chỉ mục vectơ TF-IDF và độ tương đồng cosine để gợi ý tức thì. Khi hỏi AI "sofa cho phòng khách dưới hai mươi triệu", hệ thống lọc cứng theo đúng loại sofa, đúng phòng khách và đúng ngân sách trước khi xếp hạng — không còn trả nhầm đèn bàn hay giường.'),
 dict(id='detail', cap='Trang chi tiết SP001\nmô tả • chất liệu • kích thước • bảo hành',
      vo='Mở chi tiết một sản phẩm, bạn thấy giá khuyến mãi, tồn kho, màu sắc, mô tả, thành phần chất liệu, công dụng và bảo hành khung năm năm. Mọi sản phẩm trong kho đều đủ các trường này, đúng chuẩn của một cửa hàng thật.'),
 dict(id='ai-context', cap='AI nhận diện sản phẩm đang xem:\ngiá • tồn kho • mô tả • chất liệu • tương tự',
      vo='Và đây là phần đáng chú ý: khi đang xem sản phẩm nào, trợ lý AI tự nhận diện đúng sản phẩm đó. Hỏi giá, mô tả, chất liệu, còn hàng hay mẫu tương tự, AI trả lời đúng kèm gợi ý câu hỏi theo từng sản phẩm, thay vì trả lời chung chung.'),
 dict(id='ai-sofa', cap='Hỏi AI:\n"sofa phòng khách dưới 20 triệu"',
      vo='Ra ngoài trang chi tiết, AI vẫn hiểu nhu cầu tự nhiên. Một câu nói như cần sofa cho phòng khách dưới hai mươi triệu sẽ được bóc tách ngân sách, loại sản phẩm và không gian, rồi truy hồi đúng danh mục. Toàn bộ quá trình chạy ngay trong trình duyệt, không gửi dữ liệu đi đâu.'),
 dict(id='cart', cap='Giỏ hàng • mã HZMA10\nthanh toán mô phỏng • tra cứu đơn HZ-…',
      vo='Luồng mua hàng khép kín: thêm vào giỏ, áp mã khuyến mãi, thanh toán mô phỏng bằng COD, VietQR, thẻ hoặc ví, tạo mã đơn duy nhất và tra cứu trạng thái đơn theo thời gian thực trên trang tra cứu đơn hàng.'),
 dict(id='admin', cap='Quản trị admin / hz123\nCRUD • đơn hàng • biểu đồ Chart.js',
      vo='Phía quản trị cho phép đăng nhập mô phỏng, quản lý sản phẩm và đơn hàng. Mọi thay đổi như sửa giá hay tồn kho phản ánh tức thì sang phía khách hàng vì dùng chung một kho dữ liệu, và chỉ mục vectơ tự nạp lại mỗi khi danh mục thay đổi.'),
 dict(id='admin-ai', cap='Admin AI phân tích từ dữ liệu thật:\ndoanh thu • đơn chờ • sắp hết hàng • nên nhập gì',
      vo='Ô chat AI quản trị trả lời từ dữ liệu thật: doanh thu, đơn chờ xử lý, sản phẩm sắp hết hàng và đề xuất nên nhập hàng gì. Bên cạnh là biểu đồ thống kê doanh thu bảy ngày và theo danh mục bằng Chart.js.'),
 dict(id='tech', cap='Công nghệ nền\nJWT? Không — localStorage • TF-IDF • Recommender • Light AI',
      vo='Về công nghệ: dữ liệu lưu bằng JSON và localStorage, tìm kiếm vectơ TF-IDF tự học lại khi có sản phẩm mới, bộ gợi ý học hành vi bằng học có suy giảm theo thời gian, còn trợ lý AI là mô hình siêu nhẹ gồm phân loại ý định tiếng Việt và truy hồi sản phẩm. Tất cả tương thích Dreamweaver, đường dẫn tương đối, chuẩn WCAG.'),
 dict(id='outro', cap='NỘI THẤT HZ\nCảm ơn bạn đã xem — thử hỏi AI một câu nhé!',
      vo='Cảm ơn bạn đã xem. Toàn hệ thống khách hàng, quản trị, vectơ tìm kiếm và AI huấn luyện đều chạy ngay trên máy của bạn. Hãy thử mở trang chủ và hỏi trợ lý AI một câu, ví dụ sofa phòng khách dưới hai mươi triệu.'),
]
for s in SCENES: s['cap'] = s['cap'].replace('JWT? Không — ', '')

# ---------- helpers ----------
def ensure_server():
    import urllib.request
    try:
        urllib.request.urlopen(BASE + '/index.html', timeout=2); return None
    except Exception:
        log('starting local server on :8000')
        srv = ThreadingHTTPServer(('127.0.0.1', 8000), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        time.sleep(1); return srv

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    if r.returncode != 0:
        log('FAIL', ' '.join(str(c) for c in cmd[:6])); log((r.stderr or '')[-1500:])
        raise SystemExit(1)
    return r

def ffprobe_dur(path):
    r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(path)], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])

def make_title_card(path, small, big, sub):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new('RGB', (W, H), (251, 246, 240))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([60, 430, W-60, 850], 36, fill=(92, 64, 51))
    def font(size, bold=True):
        name = 'arialbd.ttf' if bold else 'arial.ttf'
        return ImageFont.truetype(str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/name), size)
    def center(y, text, fnt, fill):
        w = d.textlength(text, font=fnt); d.text(((W-w)/2, y), text, font=fnt, fill=fill)
    center(478, small, font(34, False), (237, 228, 218))
    center(545, big, font(96), (255, 255, 255))
    center(660, sub, font(34, False), (255, 217, 168))
    center(900, 'Sofa  •  Gỗ tự nhiên  •  Giao lắp tận nhà', font(32, False), (92, 64, 51))
    img.save(path)

def make_caption_png(path, lines):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    fnt = ImageFont.truetype(str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/'arialbd.ttf'), 40)
    lh = 54; box_h = lh * len(lines) + 36; y0 = H - box_h - 28
    d.rounded_rectangle([28, y0, W-28, H-28], 24, fill=(43, 30, 23, 215))
    y = y0 + 18
    for ln in lines:
        w = d.textlength(ln, font=fnt)
        d.text(((W-w)/2, y), ln, font=fnt, fill=(255, 255, 255, 255)); y += lh
    img.save(path)

async def tts_one(text, out, voices=('vi-VN-NamMinhNeural', 'vi-VN-HoaiMyNeural', 'en-US-AriaNeural')):
    import edge_tts
    last = None
    for attempt in range(6):
        voice = voices[attempt % len(voices)]
        try:
            comm = edge_tts.Communicate(text, voice, rate='-4%')
            await comm.save(str(out))
            if out.exists() and out.stat().st_size > 500:
                return True
        except Exception as e:
            last = e
        await asyncio.sleep(2 + attempt * 2)
    log('TTS FAIL', str(last)[:160])
    return False

async def tts_all():
    import re
    for s in SCENES:
        out = VOICE_DIR / f"{s['id']}.mp3"
        s['voice'] = out
        if out.exists() and out.stat().st_size > 1000:
            log('voice cached', s['id']); continue
        log('TTS', s['id'])
        parts = [p.strip() for p in re.split(r'(?<=[.!?])\s+', s['vo']) if p.strip()]
        blobs = []
        ok = True
        for pi, part in enumerate(parts):
            tmp = VOICE_DIR / f".{s['id']}-{pi}.mp3"
            if not await tts_one(part, tmp):
                ok = False; break
            blobs.append(tmp.read_bytes())
        if ok and blobs:
            out.write_bytes(b''.join(blobs))
            for b in [VOICE_DIR / f".{s['id']}-{i}.mp3" for i in range(len(parts))]:
                try: b.unlink()
                except Exception: pass
        else:
            raise RuntimeError(f"TTS failed for scene {s['id']}")

def record_scenes():
    from playwright.sync_api import sync_playwright
    videos = {}
    RAW.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        def ctx():
            return browser.new_context(viewport={'width': W, 'height': H},
                record_video_dir=str(RAW), record_video_size={'width': W, 'height': H},
                is_mobile=True, has_touch=True, device_scale_factor=1,
                user_agent='Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36')
        def scroll_to(page, expr, wait=900):
            try: page.evaluate(expr)
            except Exception: pass
            page.wait_for_timeout(wait)
        def shoot(name, fn):
            c = ctx(); page = c.new_page()
            try: fn(page)
            except Exception as e: log('scene warn', name, str(e)[:200])
            vpath = page.video.path() if page.video else None
            page.wait_for_timeout(400); c.close()
            if vpath: videos[name] = Path(vpath)
            log('recorded', name)
        shoot('home', lambda p: (p.goto(BASE+'/index.html'), p.wait_for_timeout(1800),
              scroll_to(p, "window.scrollTo({top:600,behavior:'smooth'})", 1600),
              scroll_to(p, "window.scrollTo({top:1400,behavior:'smooth'})", 1600)))
        def f_search(p):
            p.goto(BASE+'/products.html'); p.wait_for_timeout(1500)
            try:
                tog=p.locator('.hz-search-toggle').first
                if tog.is_visible(timeout=2000): tog.click(); p.wait_for_timeout(900)
            except Exception: pass
            inp = p.locator('.hz-search input').first; inp.click(timeout=8000)
            inp.fill('sofa'); p.wait_for_timeout(1600)
            scroll_to(p, "window.scrollTo({top:500,behavior:'smooth'})", 1500)
        shoot('search', f_search)
        def f_detail(p):
            p.goto(BASE+'/product-detail.html?id=SP001'); p.wait_for_timeout(2000)
            scroll_to(p, "document.querySelector('.hz-detail__buy')?.scrollIntoView({behavior:'smooth',block:'center'})", 1400)
            try: p.get_by_text('Mô tả & Kích thước').first.click(timeout=2500)
            except Exception: pass
            p.wait_for_timeout(1600)
        shoot('detail', f_detail)
        def f_ai_context(p):
            p.goto(BASE+'/product-detail.html?id=SP001'); p.wait_for_timeout(1800)
            p.locator('#hz-chat-fab').click(); p.wait_for_timeout(900)
            try: p.locator('.hz-chat-chip', has_text='giá bao nhiêu').first.click(timeout=3000)
            except Exception: pass
            p.wait_for_timeout(3200)
            try: p.locator('.hz-chat-chip', has_text='Mô tả sản phẩm').first.click(timeout=3000)
            except Exception: pass
            p.wait_for_timeout(3200)
        shoot('ai-context', f_ai_context)
        def f_ai_sofa(p):
            p.goto(BASE+'/index.html'); p.wait_for_timeout(1500)
            p.locator('#hz-chat-fab').click(); p.wait_for_timeout(800)
            p.fill('#hz-chat-input', 'Tôi cần sofa cho phòng khách dưới 20 triệu')
            p.locator('#hz-chat-form button[type=submit]').click(); p.wait_for_timeout(3800)
            scroll_to(p, "document.querySelector('#hz-chat-log')?.scrollTo({top:99999})", 1200)
        shoot('ai-sofa', f_ai_sofa)
        def f_cart(p):
            p.goto(BASE+'/product-detail.html?id=SP001'); p.wait_for_timeout(1800)
            p.locator('#hz-d-add').click(); p.wait_for_timeout(1500)
            p.goto(BASE+'/cart.html'); p.wait_for_timeout(1800)
            scroll_to(p, "window.scrollTo({top:450,behavior:'smooth'})", 1500)
        shoot('cart', f_cart)
        def f_admin(p):
            p.goto(BASE+'/admin.html'); p.wait_for_timeout(1500)
            p.fill('#ad-user', 'admin'); p.fill('#ad-pass', 'hz123')
            p.locator('#hz-login-form button[type=submit]').click(); p.wait_for_timeout(2500)
            scroll_to(p, "window.scrollTo({top:500,behavior:'smooth'})", 1500)
        shoot('admin', f_admin)
        def f_admin_ai(p):
            p.goto(BASE+'/admin.html'); p.wait_for_timeout(1500)
            p.fill('#ad-user', 'admin'); p.fill('#ad-pass', 'hz123')
            p.locator('#hz-login-form button[type=submit]').click(); p.wait_for_timeout(2200)
            try: p.locator('button[data-pane=analytics]').click(timeout=3000)
            except Exception: pass
            p.wait_for_timeout(1800)
            p.fill('#hz-admin-ai-input', 'Doanh thu hôm nay thế nào?')
            p.locator('#hz-admin-ai-form button').click(); p.wait_for_timeout(3200)
            scroll_to(p, "document.querySelector('#hz-admin-ai-log')?.scrollTo({top:99999})", 1200)
        shoot('admin-ai', f_admin_ai)
        browser.close()
    return videos

def main():
    for d in (RAW, VOICE_DIR, CAP_DIR): d.mkdir(parents=True, exist_ok=True)
    ensure_server()
    asyncio.run(tts_all())
    for s in SCENES:
        v = s.get('voice')
        if v and Path(v).exists():
            tmpfix = VOICE_DIR / (Path(v).stem + '-fixed.mp3')
            r = subprocess.run(['ffmpeg','-y','-v','error','-i',str(v),'-c:a','libmp3lame','-b:a','128k',str(tmpfix)], capture_output=True, text=True)
            if r.returncode == 0 and tmpfix.exists() and tmpfix.stat().st_size > 1000:
                tmpfix.replace(v); log('voice re-encoded', s['id'])
    videos = record_scenes()
    make_title_card(WORK/'card-intro.png', 'NỘI THẤT HZ', 'HZ', 'Giới thiệu toàn hệ thống')
    make_title_card(WORK/'card-outro.png', 'CẢM ƠN BẠN ĐÃ XEM', 'HZ.', 'Hãy thử hỏi AI một câu nhé')
    segs = []
    for i, s in enumerate(SCENES):
        cap = CAP_DIR / f"{s['id']}.png"; make_caption_png(cap, s['cap'].split('\n'))
        dur = ffprobe_dur(s['voice']) + 0.6
        seg = WORK / f"seg{i:02d}-{s['id']}.mp4"; segs.append(seg)
        is_card = s['id'] in ('intro','outro','tech')
        if is_card:
            chain = "[0:v]scale=1440:2560:flags=lanczos,zoompan=z='min(1+0.0009*on,1.18)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=30,tpad=stop_mode=clone:stop_duration=90,"
        else:
            chain = "[0:v]scale=720:1280:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=90,"
        fc = (chain +
              f'fade=t=in:st=0:d=0.35,fade=t=out:st={max(dur-0.35,0.1):.2f}:d=0.35,setsar=1[v0];'
              '[v0][1:v]overlay=0:0:format=auto[v1];'
              '[2:a]apad,atrim=0:' + f'{dur:.2f}' + ',asetpts=N/SR/T[a]')
        if s['id'] in ('intro', 'outro'):
            src_args = ['-loop','1','-framerate','30','-i', str(WORK/f"card-{s['id']}.png")]
        else:
            src_args = ['-i', str(videos.get(s['id']) or WORK/'card-intro.png')]
        cmd = (['ffmpeg','-y'] + src_args +
               ['-loop','1','-framerate','30','-i', str(cap), '-i', str(s['voice']),
               '-filter_complex', fc, '-map','[v1]','-map','[a]','-c:v','libx264','-pix_fmt','yuv420p',
               '-c:a','aac','-b:a','128k','-t', f'{dur:.2f}','-r','30', str(seg)])
        log('seg', s['id'], f'{dur:.1f}s'); run(cmd)
    concat_list = WORK/'concat.txt'
    concat_list.write_text(''.join(f"file '{s.as_posix()}'\n" for s in segs), encoding='utf-8')
    OUT.parent.mkdir(parents=True, exist_ok=True)
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(concat_list),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(OUT)])
    total = sum(ffprobe_dur(s) for s in segs)
    log('DONE', OUT, f'{OUT.stat().st_size/1e6:.1f}MB', f'{total:.0f}s')

if __name__ == '__main__':
    main()
