import asyncio, json, os, re, subprocess, threading, time, urllib.request
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / 'video' / '_build2'
RAWL = WORK / 'raw_land'; RAWM = WORK / 'raw_mob'
VOICE = WORK / 'voice'; CAPD = WORK / 'captions'; SEG = WORK / 'seg'
OUT = ROOT / 'video' / 'hz-gioi-thieu-doc-v2.mp4'
BASE = 'http://localhost:8000'
VW, VH = 720, 1280
VOICE_ID = 'vi-VN-NamMinhNeural'   # ONLY Vietnamese voice - no fallback

def log(*a): print('[v2]', *a, flush=True)

SCENES = [
 dict(id='hook', kind='card', title='NỘI THẤT HZ', sub='Cửa hàng trong trình duyệt',
      cap='NỘI THẤT HZ — 153 sản phẩm, không máy chủ',
      vo='Một cửa hàng nội thất với hơn một trăm rưỡi mẫu sản phẩm. Không máy chủ. Không phí dịch vụ. Vẫn tìm kiếm thông minh, vẫn có trợ lý A I ngay trên trình duyệt. Đây là Nội thất HZ.'),
 dict(id='home', kind='land', title='Trang chủ', sub='Không gian sống',
      cap='Trang chủ — theo không gian và thương hiệu',
      vo='Trang chủ mở ra bằng các không gian quen thuộc: phòng khách, phòng ngủ, phòng ăn, nơi làm việc và góc trang trí. Sản phẩm nổi bật, đang giảm giá và bán chạy hiện ra ngay, không cần tải lại trang.'),
 dict(id='search', kind='land', title='Tìm kiếm thông minh', sub='Gõ không dấu, tìm ra đúng món',
      cap='Tìm kiếm vectơ — gõ vài chữ, gợi ý tức thì',
      vo='Điểm hay nhất là tìm kiếm. Bạn chỉ cần gõ vài chữ không dấu, hệ thống gợi ý tức thì theo độ khớp của từng sản phẩm. Gõ tên một món đồ, kết quả hiện ra kèm hình ảnh và giá bán ngay dưới ô tìm kiếm.'),
 dict(id='detail', kind='land', title='Chi tiết sản phẩm', sub='Mô tả • chất liệu • bảo hành',
      cap='Chi tiết SP001 — giá, tồn kho, chất liệu, bảo hành',
      vo='Mở chi tiết một bộ sofa, bạn thấy giá khuyến mãi, số lượng còn trong kho, màu sắc, mô tả, chất liệu và công dụng. Khung sản phẩm bảo hành năm năm. Mọi sản phẩm trong kho đều đầy đủ các thông tin này.'),
 dict(id='ai-context', kind='land', title='A I hiểu ngữ cảnh', sub='Đang xem sản phẩm nào, AI biết ngay',
      cap='AI nhận diện sản phẩm đang xem',
      vo='Và đây là phần đáng chú ý. Khi bạn đang xem một sản phẩm, trợ lý A I tự nhận diện đúng sản phẩm đó. Hỏi giá, mô tả, chất liệu hay còn hàng hay không, A I trả lời đúng theo từng câu hỏi, kèm các gợi ý ngay bên dưới.'),
 dict(id='ai-sofa', kind='land', title='Hỏi bằng nhu cầu thật', sub='Loại đồ • không gian • ngân sách',
      cap='“Sofa phòng khách dưới 20 triệu” — lọc đúng loại',
      vo='Ra khỏi trang chi tiết, A I vẫn hiểu nhu cầu thật. Một câu nói như cần sofa cho phòng khách dưới hai mươi triệu sẽ được tách thành đúng loại sofa, đúng phòng khách, đúng ngân sách, rồi mới xếp hạng. Không còn trả nhầm đèn bàn hay giường ngủ.'),
 dict(id='mobile', kind='mob', title='Giao diện mobile', sub='Dọc, gọn, dễ chạm',
      cap='Bản mobile — cuộn dọc, chat A I ngay dưới màn hình',
      vo='Trên điện thoại, mọi thứ thu gọn theo chiều dọc: cuộn trang mượt, nút giỏ hàng và nút A I luôn trong tầm tay. Đây là bản phụ, còn toàn bộ demo vừa rồi được quay trên màn hình ngang rộng để nhìn rõ từng chi tiết.'),
 dict(id='cart', kind='land', title='Mua hàng & thanh toán', sub='Giỏ hàng • mã giảm • tra cứu đơn',
      cap='Giỏ hàng — thêm món, áp mã, thanh toán mô phỏng',
      vo='Luồng mua hàng khép kín trong vài chạm: thêm vào giỏ, áp mã giảm giá, thanh toán mô phỏng rồi nhận mã đơn duy nhất để tra cứu trạng thái giao hàng bất cứ lúc nào.'),
 dict(id='admin', kind='land', title='Quản trị', sub='Đăng nhập admin • đơn hàng • kho',
      cap='Quản trị — sản phẩm và đơn hàng dùng chung kho dữ liệu',
      vo='Ở khu quản trị, đăng nhập bằng tài khoản quản trị để xem tổng quan, sửa sản phẩm và xử lý đơn hàng. Mọi thay đổi về giá hay tồn kho phản ánh tức thì sang phía khách, vì hai bên dùng chung một kho dữ liệu.'),
 dict(id='admin-ai', kind='land', title='A I quản trị', sub='Doanh thu • tồn kho • nhập hàng',
      cap='Admin A I — phân tích từ dữ liệu thật, biểu đồ Chart.js',
      vo='Ô chat A I quản trị trả lời từ dữ liệu thật: doanh thu hôm nay, đơn đang chờ, mặt hàng sắp hết và nên nhập thêm món gì. Bên cạnh là biểu đồ doanh thu bảy ngày và theo từng danh mục.'),
 dict(id='tech', kind='card', title='Công nghệ nền', sub='Chạy hết trên trình duyệt',
      cap='153 sản phẩm → vectơ TF-IDF → lọc cứng → xếp hạng',
      vo='Nền tảng công nghệ gồm bốn lớp. Kho dữ liệu lưu ngay trên trình duyệt. Chỉ mục vectơ tự nạp lại mỗi khi danh mục thay đổi. Bộ gợi ý học từ hành vi xem và tìm kiếm của bạn. Và trợ lý A I siêu nhẹ gồm phân loại ý định tiếng Việt cùng truy hồi sản phẩm. Tất cả đều chạy trên máy của bạn.'),
 dict(id='outro', kind='card', title='Thử ngay', sub='Hỏi A I một câu',
      cap='NỘI THẤT HZ — cảm ơn bạn đã xem',
      vo='Cảm ơn bạn đã xem. Toàn bộ hệ thống khách hàng, quản trị, tìm kiếm vectơ và trợ lý A I đều nằm trong một thư mục tĩnh. Hãy thử mở trang chủ và hỏi A I một câu, ví dụ sofa phòng khách dưới hai mươi triệu.'),
]

def ensure_server():
    try: urllib.request.urlopen(BASE+'/index.html', timeout=2); return
    except Exception:
        srv = ThreadingHTTPServer(('127.0.0.1',8000), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
        threading.Thread(target=srv.serve_forever, daemon=True).start(); time.sleep(1)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        print((r.stderr or '')[-2000:]); raise SystemExit(1)
    return r

def dur_of(p):
    r = subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','json',str(p)], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])

def font(sz, bold=True):
    from PIL import ImageFont
    name = 'arialbd.ttf' if bold else 'arial.ttf'
    return ImageFont.truetype(str(Path(os.environ.get('WINDIR','C:/Windows'))/'Fonts'/name), sz)

def make_card(path, title_lines, sub, accent='HZ'):
    from PIL import Image, ImageDraw
    img = Image.new('RGB', (VW, VH), (251,246,240)); d = ImageDraw.Draw(img)
    d.rounded_rectangle([56,420,VW-56,860], 36, fill=(92,64,51))
    y = 485
    for ln in title_lines:
        f = font(62); w = d.textlength(ln, font=f); d.text(((VW-w)/2, y), ln, font=f, fill=(255,255,255)); y += 86
    f = font(36, False); w = d.textlength(sub, font=f); d.text(((VW-w)/2, y+16), sub, font=f, fill=(255,217,168))
    f = font(30, False); t = 'Sofa  •  Gỗ tự nhiên  •  Giao lắp tận nhà'
    w = d.textlength(t, font=f); d.text(((VW-w)/2, 905), t, font=f, fill=(92,64,51))
    img.save(path)

def make_tech(path):
    from PIL import Image, ImageDraw
    img = Image.new('RGB', (VW, VH), (43,30,23)); d = ImageDraw.Draw(img)
    def center(y, txt, f, fill):
        w = d.textlength(txt, font=f); d.text(((VW-w)/2, y), txt, font=f, fill=fill)
    center(150, 'CÔNG NGHỆ NỀN', font(52), (255,255,255))
    center(225, 'Chạy hết trên trình duyệt của bạn', font(32, False), (237,228,218))
    boxes = [('153 sản phẩm','kho dữ liệu trên máy'),('Chỉ mục vectơ','tự nạp khi danh mục đổi'),
             ('Lọc cứng 3 lớp','loại đồ → phòng → ngân sách'),('Trợ lý A I','ý định tiếng Việt + truy hồi')]
    y = 330
    for a, b in boxes:
        d.rounded_rectangle([80,y,VW-80,y+150], 28, fill=(255,255,255))
        f = font(46); w = d.textlength(a, font=f); d.text(((VW-w)/2, y+22), a, font=f, fill=(92,64,51))
        f = font(32, False); w = d.textlength(b, font=f); d.text(((VW-w)/2, y+92), b, font=f, fill=(120,100,88))
        y += 185
        if (a,b) != boxes[-1]:
            d.polygon([(VW/2-16,y-28),(VW/2+16,y-28),(VW/2,y-4)], fill=(255,180,90))
    center(1120, 'Không máy chủ • Không phí dịch vụ A I', font(32, False), (255,217,168))
    img.save(path)

def make_caption(path, title, sub):
    from PIL import Image, ImageDraw
    img = Image.new('RGBA', (VW, VH), (0,0,0,0)); d = ImageDraw.Draw(img)
    # top title bar
    d.rounded_rectangle([28,28,VW-28,158], 24, fill=(43,30,23,225))
    f = font(44); w = d.textlength(title, font=f); d.text(((VW-w)/2, 44), title, font=f, fill=(255,255,255))
    if sub:
        f2 = font(30, False); w = d.textlength(sub, font=f2); d.text(((VW-w)/2, 104), sub, font=f2, fill=(255,217,168))
    # bottom caption (scene cap set later by caller via second image? use title here only)
    img.save(path)

def make_bottomcap(path, lines):
    from PIL import Image, ImageDraw
    img = Image.new('RGBA', (VW, VH), (0,0,0,0)); d = ImageDraw.Draw(img)
    f = font(38); lh = 52; bh = lh*len(lines)+34; y0 = VH-bh-26
    d.rounded_rectangle([28,y0,VW-28,VH-26], 24, fill=(43,30,23,220))
    y = y0+17
    for ln in lines:
        w = d.textlength(ln, font=f); d.text(((VW-w)/2, y), ln, font=f, fill=(255,255,255)); y += lh
    img.save(path)

async def tts_scene(s):
    import edge_tts
    out = VOICE / f"{s['id']}.mp3"; s['voice'] = out
    if out.exists() and out.stat().st_size > 2000:
        log('voice cached', s['id']); return
    parts = [p.strip() for p in re.split(r'(?<=[.!?])\s+', s['vo']) if p.strip()]
    blobs = []
    for i, part in enumerate(parts):
        tmp = VOICE / f".{s['id']}-{i}.mp3"; ok = False
        for attempt in range(8):
            try:
                await edge_tts.Communicate(part, VOICE_ID, rate='-2%').save(str(tmp))
                if tmp.exists() and tmp.stat().st_size > 400: ok = True; break
            except Exception as e:
                log('tts retry', s['id'], i, attempt, str(e)[:80])
            await asyncio.sleep(2+attempt*2)
        if not ok: raise RuntimeError(f'TTS failed {s["id"]} part {i} (voice {VOICE_ID})')
        blobs.append(tmp)
    lst = VOICE / f".{s['id']}-list.txt"
    lst.write_text(''.join(f"file '{b.resolve().as_posix()}'\n" for b in blobs), encoding='utf-8')
    run(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',str(lst),'-c:a','libmp3lame','-b:a','128k',str(out)])
    for b in blobs: b.unlink(missing_ok=True)
    log('voice done', s['id'], f"{dur_of(out):.1f}s")

async def tts_all():
    for s in SCENES: await tts_scene(s)

def record():
    from playwright.sync_api import sync_playwright
    videos = {}
    for d in (RAWL, RAWM): d.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        def land(fn_name):
            c = browser.new_context(viewport={'width':1280,'height':720}, record_video_dir=str(RAWL),
                                    record_video_size={'width':1280,'height':720})
            p = c.new_page()
            try: LAND[fn_name](p)
            except Exception as e: log('land warn', fn_name, str(e)[:160])
            v = p.video.path() if p.video else None
            p.wait_for_timeout(400); c.close()
            if v: videos[fn_name] = Path(v)
            log('land recorded', fn_name)
        def mob():
            c = browser.new_context(viewport={'width':VW,'height':VH}, record_video_dir=str(RAWM),
                                    record_video_size={'width':VW,'height':VH}, is_mobile=True, has_touch=True,
                                    user_agent='Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36')
            p = c.new_page()
            try:
                p.goto(BASE+'/index.html'); p.wait_for_timeout(1800)
                p.evaluate("window.scrollTo({top:700,behavior:'smooth'})"); p.wait_for_timeout(1800)
                p.locator('#hz-chat-fab').click(); p.wait_for_timeout(900)
                try: p.locator('.hz-chat-chip', has_text='phù hợp với tôi').first.click(timeout=3000)
                except Exception: pass
                p.wait_for_timeout(3400)
            except Exception as e: log('mob warn', str(e)[:160])
            v = p.video.path() if p.video else None
            p.wait_for_timeout(400); c.close()
            if v: videos['mobile'] = Path(v)
            log('mob recorded')
        land('home'); land('search'); land('detail'); land('ai-context'); land('ai-sofa'); land('cart'); land('admin'); land('admin-ai')
        mob()
        browser.close()
    return videos

def _scroll(p, expr, w=1500):
    try: p.evaluate(expr)
    except Exception: pass
    p.wait_for_timeout(w)

LAND = {
 'home': lambda p: (p.goto(BASE+'/index.html'), p.wait_for_timeout(1800),
   _scroll(p, "window.scrollTo({top:520,behavior:'smooth'})", 1700),
   _scroll(p, "window.scrollTo({top:1150,behavior:'smooth'})", 1700)),
 'search': lambda p: (p.goto(BASE+'/index.html'), p.wait_for_timeout(1600),
   p.locator('.hz-search input').first.click(timeout=8000),
   p.locator('.hz-search input').first.fill('sofa'), p.wait_for_timeout(2400),
   _scroll(p, "window.scrollTo({top:420,behavior:'smooth'})", 1500)),
 'detail': lambda p: (p.goto(BASE+'/product-detail.html?id=SP001'), p.wait_for_timeout(2000),
   _scroll(p, "document.querySelector('.hz-detail__buy')?.scrollIntoView({behavior:'smooth',block:'center'})", 1500),
   p.wait_for_timeout(1400)),
 'ai-context': lambda p: (p.goto(BASE+'/product-detail.html?id=SP001'), p.wait_for_timeout(1800),
   p.locator('#hz-chat-fab').click(), p.wait_for_timeout(1000),
   p.locator('.hz-chat-chip', has_text='giá bao nhiêu').first.click(timeout=3000), p.wait_for_timeout(3400),
   p.locator('.hz-chat-chip', has_text='Mô tả sản phẩm').first.click(timeout=3000), p.wait_for_timeout(3400)),
 'ai-sofa': lambda p: (p.goto(BASE+'/index.html'), p.wait_for_timeout(1600),
   p.locator('#hz-chat-fab').click(), p.wait_for_timeout(900),
   p.fill('#hz-chat-input', 'Tôi cần sofa cho phòng khách dưới 20 triệu'),
   p.locator('#hz-chat-form button[type=submit]').click(), p.wait_for_timeout(4200),
   _scroll(p, "document.querySelector('#hz-chat-log')?.scrollTo({top:99999})", 1300)),
 'cart': lambda p: (p.goto(BASE+'/product-detail.html?id=SP001'), p.wait_for_timeout(1800),
   p.locator('#hz-d-add').click(), p.wait_for_timeout(1500),
   p.goto(BASE+'/cart.html'), p.wait_for_timeout(1900),
   _scroll(p, "window.scrollTo({top:380,behavior:'smooth'})", 1500)),
 'admin': lambda p: (p.goto(BASE+'/admin.html'), p.wait_for_timeout(1600),
   p.fill('#ad-user','admin'), p.fill('#ad-pass','hz123'),
   p.locator('#hz-login-form button[type=submit]').click(), p.wait_for_timeout(2600),
   _scroll(p, "window.scrollTo({top:460,behavior:'smooth'})", 1500)),
 'admin-ai': lambda p: (p.goto(BASE+'/admin.html'), p.wait_for_timeout(1600),
   p.fill('#ad-user','admin'), p.fill('#ad-pass','hz123'),
   p.locator('#hz-login-form button[type=submit]').click(), p.wait_for_timeout(2300),
   p.locator('button[data-pane=analytics]').click(timeout=3000), p.wait_for_timeout(1900),
   p.fill('#hz-admin-ai-input','Doanh thu hôm nay thế nào?'),
   p.locator('#hz-admin-ai-form button').click(), p.wait_for_timeout(3400),
   _scroll(p, "document.querySelector('#hz-admin-ai-log')?.scrollTo({top:99999})", 1300)),
}

def build():
    videos = record()
    make_card(WORK/'card-hook.png', ['NỘI THẤT HZ'], '153 sản phẩm • Không máy chủ', 'HZ')
    make_card(WORK/'card-outro.png', ['Thử ngay hôm nay'], 'Hỏi A I: “sofa dưới 20 triệu”', 'HZ')
    make_tech(WORK/'card-tech.png')
    segs = []
    for i, s in enumerate(SCENES):
        dur = dur_of(s['voice']) + 0.5
        top = WORK/f"top-{s['id']}.png"; bot = WORK/f"bot-{s['id']}.png"
        make_caption(top, s['title'], s.get('sub',''))
        make_bottomcap(bot, s['cap'].split('\n'))
        seg = SEG/f"seg{i:02d}-{s['id']}.mp4"; segs.append(seg)
        fade = f"fade=t=in:st=0:d=0.3,fade=t=out:st={max(dur-0.3,0.1):.2f}:d=0.3"
        aud = f"[9:a]apad,atrim=0:{dur:.2f},asetpts=N/SR/T[a]"
        if s['kind'] == 'card':
            card = {'hook':'card-hook.png','outro':'card-outro.png','tech':'card-tech.png'}[s['id']]
            fc = (f"[0:v]scale=1440:2560:flags=lanczos,zoompan=z='min(1+0.0007*on,1.14)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=30,tpad=stop_mode=clone:stop_duration=60,{fade},setsar=1[v0];"
                  f"[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];{aud}")
            inputs = ['-loop','1','-framerate','30','-i',str(WORK/card),'-loop','1','-framerate','30','-i',str(top),'-loop','1','-framerate','30','-i',str(bot)]
            # audio index differs; rebuild with explicit map below
            fc = fc.replace('[9:a]','[3:a]')
            cmd = ['ffmpeg','-y']+inputs+['-i',str(s['voice']),'-filter_complex',fc,'-map','[vout]','-map','[a]']
        elif s['kind'] == 'mob':
            src = videos.get('mobile')
            fc = (f"[0:v]scale=720:1280:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=60,{fade},setsar=1[v0];"
                  f"[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];[3:a]apad,atrim=0:{dur:.2f},asetpts=N/SR/T[a]")
            cmd = ['ffmpeg','-y','-i',str(src),'-loop','1','-framerate','30','-i',str(top),'-loop','1','-framerate','30','-i',str(bot),'-i',str(s['voice']),'-filter_complex',fc,'-map','[vout]','-map','[a]']
        else:
            src = videos.get(s['id'])
            # blurred fill background + small landscape window centred (y=250..655)
            fc = (f"[0:v]split[a][b];"
                  f"[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=18:2,eq=brightness=-0.08[bg];"
                  f"[b]scale=720:405:flags=lanczos[fg];"
                  f"[bg][fg]overlay=0:250,{fade},setsar=1[v0];"
                  f"[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];[3:a]apad,atrim=0:{dur:.2f},asetpts=N/SR/T[a]")
            cmd = ['ffmpeg','-y','-i',str(src),'-loop','1','-framerate','30','-i',str(top),'-loop','1','-framerate','30','-i',str(bot),'-i',str(s['voice']),'-filter_complex',fc,'-map','[vout]','-map','[a]']
        cmd += ['-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-t',f'{dur:.2f}','-r','30',str(seg)]
        log('seg', s['id'], f'{dur:.1f}s'); run(cmd)
    lst = WORK/'concat.txt'
    lst.write_text(''.join(f"file '{s.as_posix()}'\n" for s in segs), encoding='utf-8')
    run(['ffmpeg','-y','-f','concat','-safe','0','-i',str(lst),'-c:v','libx264','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart',str(OUT)])
    # copy over old name too
    import shutil; shutil.copy(OUT, ROOT/'video'/'hz-gioi-thieu-doc.mp4')
    log('DONE', OUT, f"{OUT.stat().st_size/1e6:.1f}MB", f"{dur_of(OUT):.0f}s")

def main():
    for d in (WORK, RAWL, RAWM, VOICE, CAPD, SEG): d.mkdir(parents=True, exist_ok=True)
    ensure_server()
    asyncio.run(tts_all())
    build()

if __name__ == '__main__':
    main()
