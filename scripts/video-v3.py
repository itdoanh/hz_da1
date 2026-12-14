# -*- coding: utf-8 -*-
"""
HZ video v3 — dung lai tu dau, tieng Viet chuan.
- Quay lan 1: ngang 1280x720 (ban chinh, day du tinh nang dac biet).
- Quay lan 2: doc mobile 720x1280 (ban phu).
- Ban doc chinh: canh quay ngang thu nho o giua nen moc doc (720x1280),
  chen doan mobile doc nguyen khung.
- Giong doc: nu vi-VN-HoaiMyNeural (da kiem chung Whisper lang=vi, p=1.00),
  kich ban viet so bang chu, khong doc chu viet tat "AI".
OpenMontage (C:\\code\\OpenMontage): venv + tools da kiem tra; pipeline
animated-explainer cua OM dung cho huong kich ban/giong doc, phan quay man
hinh trang dung Playwright quay truc tiep (OM khong co cong cu quay webapp
trong repo) roi dung bang FFmpeg nhu OM compose stage.
"""
import asyncio, json, os, re, subprocess, threading, time, urllib.request
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORK = ROOT / 'video' / '_build3'
RAWL, RAWM = WORK / 'raw_land', WORK / 'raw_mob'
VOICE, SEG, SEGL = WORK / 'voice', WORK / 'seg', WORK / 'segL'
SEGV = WORK / 'segV'
OUTL = ROOT / 'video' / 'hz-gioi-thieu-ngang-v3.mp4'
OUTV = ROOT / 'video' / 'hz-gioi-thieu-doc-v3.mp4'
BASE = 'http://localhost:8000'
VOICE_ID = 'vi-VN-HoaiMyNeural'
RATE = '-2%'

def log(*a): print('[v3]', *a, flush=True)

SCENES = [
 dict(id='hook', kind='card', title='NỘI THẤT HZ', sub='153 sản phẩm • Chạy ngay trên trình duyệt',
      cap='Nội thất HZ — một cửa hàng trọn vẹn trong trình duyệt',
      vo='Chào bạn. Đây là Nội thất HZ, một cửa hàng nội thất với một trăm năm mươi ba mẫu sản phẩm. Không máy chủ, không phí dịch vụ, mà vẫn có tìm kiếm thông minh và trợ lý trí tuệ nhân tạo chạy ngay trên trình duyệt của bạn.'),
 dict(id='home', kind='land', title='Trang chủ', sub='Theo không gian sống',
      cap='Trang chủ — phòng khách, phòng ngủ, phòng ăn, làm việc, trang trí',
      vo='Trang chủ mở ra theo từng không gian quen thuộc: phòng khách, phòng ngủ, phòng ăn, góc làm việc và trang trí. Sản phẩm nổi bật, bán chạy và đang khuyến mãi hiện ra ngay, chuyển trang mượt mà, không tải lại.'),
 dict(id='search', kind='land', title='Tìm kiếm thông minh', sub='Gõ không dấu, tìm ra đúng món',
      cap='Tìm kiếm vectơ — gõ vài chữ, gợi ý tức thì, không cần dấu',
      vo='Điểm hay nhất là tìm kiếm. Bạn chỉ cần gõ vài chữ không dấu, hệ thống gợi ý tức thì theo độ khớp của từng sản phẩm. Gõ tên một món đồ, kết quả hiện ra kèm hình ảnh và giá bán ngay dưới ô tìm kiếm.'),
 dict(id='detail', kind='land', title='Chi tiết sản phẩm', sub='Giá • tồn kho • chất liệu • bảo hành',
      cap='Sofa vải Heron — giá khuyến mãi, còn hàng, khung bảo hành năm năm',
      vo='Mở chi tiết một bộ sofa, bạn thấy giá khuyến mãi, số lượng còn trong kho, màu sắc, mô tả, chất liệu và công dụng. Khung sản phẩm bảo hành năm năm. Mọi sản phẩm trong kho đều đầy đủ các thông tin này.'),
 dict(id='ai-context', kind='land', title='Trợ lý hiểu ngữ cảnh', sub='Đang xem sản phẩm nào, trợ lý biết ngay',
      cap='Trợ lý nhận diện sản phẩm đang xem — hỏi giá, chất liệu, còn hàng',
      vo='Và đây là phần đáng chú ý nhất. Khi bạn đang xem một sản phẩm, trợ lý trí tuệ nhân tạo tự nhận diện đúng sản phẩm đó. Hỏi giá hay chất liệu, trợ lý trả lời đúng theo từng câu hỏi, kèm các gợi ý ngay bên dưới.'),
 dict(id='ai-sofa', kind='land', title='Hỏi bằng nhu cầu thật', sub='Đúng loại đồ • đúng không gian • đúng ngân sách',
      cap='“Sofa phòng khách dưới 20 triệu” — lọc đúng loại, đúng tầm tiền',
      vo='Ra khỏi trang chi tiết, trợ lý vẫn hiểu nhu cầu thật. Một câu nói như cần sofa cho phòng khách dưới hai mươi triệu sẽ được tách thành đúng loại sofa, đúng phòng khách, đúng ngân sách, rồi mới xếp hạng. Không còn trả nhầm đèn bàn hay giường ngủ.'),
 dict(id='mobile', kind='mob', title='Giao diện điện thoại', sub='Dọc, gọn, dễ chạm',
      cap='Bản mobile — cuộn dọc, nút giỏ và trợ lý luôn trong tầm tay',
      vo='Trên điện thoại, mọi thứ thu gọn theo chiều dọc: cuộn trang mượt, nút giỏ hàng và nút trợ lý luôn trong tầm tay. Đây là bản phụ, còn toàn bộ demo vừa rồi được quay trên màn hình ngang rộng để nhìn rõ từng chi tiết.'),
 dict(id='buy', kind='land', title='Mua hàng & thanh toán', sub='Giỏ • mã giảm • QR • mã đơn',
      cap='Thêm giỏ, áp mã HZMA10, điền thông tin, quét QR mô phỏng, nhận mã đơn',
      vo='Luồng mua hàng khép kín trong vài chạm: thêm vào giỏ, áp mã giảm giá, điền thông tin giao hàng, rồi thanh toán trực tuyến mô phỏng bằng mã QR. Đặt thành công sẽ nhận mã đơn duy nhất để tra cứu trạng thái giao hàng bất cứ lúc nào.'),
 dict(id='orders', kind='land', title='Tra cứu đơn hàng', sub='Mã đơn • trạng thái giao hàng',
      cap='Tra cứu đơn — theo dõi từ chờ xác nhận tới hoàn thành',
      vo='Trang tra cứu cho bạn theo dõi đơn hàng qua từng chặng: chờ xác nhận, đã xác nhận, đang giao và hoàn thành. Muốn hủy một đơn chưa được duyệt, bạn hủy ngay tại đây và tồn kho được hoàn lại tự động.'),
 dict(id='admin', kind='land', title='Khu quản trị', sub='Sản phẩm • đơn hàng • kho dùng chung',
      cap='Quản trị — sửa giá, tồn kho phản ánh tức thì sang phía khách',
      vo='Ở khu quản trị, đăng nhập bằng tài khoản quản trị để xem tổng quan, sửa sản phẩm và xử lý đơn hàng. Mọi thay đổi về giá hay tồn kho phản ánh tức thì sang phía khách, vì hai bên dùng chung một kho dữ liệu trên trình duyệt.'),
 dict(id='admin-ai', kind='land', title='Trợ lý quản trị', sub='Doanh thu • tồn kho • nhập hàng',
      cap='Trợ lý quản trị — trả lời từ dữ liệu thật, biểu đồ doanh thu',
      vo='Trợ lý quản trị trả lời từ dữ liệu thật: doanh thu hôm nay, đơn đang chờ, mặt hàng sắp hết và nên nhập thêm món gì. Bên cạnh là biểu đồ doanh thu bảy ngày và theo từng danh mục, giúp quyết định nhập hàng nhanh và chắc.'),
 dict(id='tech', kind='card', title='Công nghệ nền', sub='Chạy hết trên trình duyệt của bạn',
      cap='Một trăm năm mươi ba sản phẩm → chỉ mục vectơ → lọc cứng → xếp hạng',
      vo='Nền tảng công nghệ gồm bốn lớp. Kho dữ liệu lưu ngay trên trình duyệt. Chỉ mục vectơ tự nạp lại mỗi khi danh mục thay đổi. Bộ gợi ý học từ hành vi xem và tìm kiếm của bạn. Và trợ lý siêu nhẹ gồm phân loại ý định tiếng Việt cùng truy hồi sản phẩm. Tất cả đều chạy trên máy của bạn.'),
 dict(id='outro', kind='card', title='Thử ngay hôm nay', sub='Hỏi trợ lý một câu: “sofa dưới 20 triệu”',
      cap='Nội thất HZ — cảm ơn bạn đã xem',
      vo='Cảm ơn bạn đã xem. Toàn bộ hệ thống khách hàng, quản trị, tìm kiếm vectơ và trợ lý trí tuệ nhân tạo đều nằm trong một thư mục tĩnh. Hãy thử mở trang chủ và hỏi trợ lý một câu, ví dụ sofa phòng khách dưới hai mươi triệu.'),
]
BY_ID = {s['id']: s for s in SCENES}

def ensure_server():
    try:
        urllib.request.urlopen(BASE + '/index.html', timeout=2); return
    except Exception:
        pass
    srv = ThreadingHTTPServer(('127.0.0.1', 8000), partial(SimpleHTTPRequestHandler, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start(); time.sleep(1)

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace')
    if r.returncode != 0:
        print((r.stderr or '')[-3000:]); raise SystemExit(1)
    return r

def dur_of(p):
    r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'json', str(p)], capture_output=True, text=True)
    return float(json.loads(r.stdout)['format']['duration'])

def font(sz, bold=True):
    from PIL import ImageFont
    name = 'arialbd.ttf' if bold else 'arial.ttf'
    return ImageFont.truetype(str(Path(os.environ.get('WINDIR', 'C:/Windows')) / 'Fonts' / name), sz)

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ''
    for w in words:
        t = (cur + ' ' + w).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def make_card(path, W, H, title, sub):
    from PIL import Image, ImageDraw
    img = Image.new('RGB', (W, H), (251, 246, 240)); d = ImageDraw.Draw(img)
    bw, bh = int(W * 0.78), int(H * 0.42); x0, y0 = (W - bw) // 2, (H - bh) // 2
    d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 36, fill=(92, 64, 51))
    f = font(max(34, W // 16))
    y = y0 + bh // 2 - f.size
    w = d.textlength(title, font=f); d.text(((W - w) / 2, y), title, font=f, fill=(255, 255, 255))
    f2 = font(max(20, W // 36), False); y += int(f.size * 1.5)
    w = d.textlength(sub, font=f2); d.text(((W - w) / 2, y), sub, font=f2, fill=(255, 217, 168))
    f3 = font(max(18, W // 40), False); t = 'Sofa  •  Gỗ tự nhiên  •  Giao lắp tận nhà'
    w = d.textlength(t, font=f3); d.text(((W - w) / 2, y0 + bh + 26), t, font=f3, fill=(92, 64, 51))
    img.save(path)

def make_tech(path, W, H):
    from PIL import Image, ImageDraw
    img = Image.new('RGB', (W, H), (43, 30, 23)); d = ImageDraw.Draw(img)
    def center(y, txt, f, fill):
        w = d.textlength(txt, font=f); d.text(((W - w) / 2, y), txt, font=f, fill=fill)
    center(int(H * 0.10), 'CÔNG NGHỆ NỀN', font(max(30, W // 18)), (255, 255, 255))
    center(int(H * 0.10) + W // 14, 'Chạy hết trên trình duyệt của bạn', font(max(18, W // 36), False), (237, 228, 218))
    boxes = [('153 sản phẩm', 'kho dữ liệu trên máy'), ('Chỉ mục vectơ', 'tự nạp khi danh mục đổi'),
             ('Lọc cứng 3 lớp', 'loại đồ → phòng → ngân sách'), ('Trợ lý siêu nhẹ', 'ý định tiếng Việt + truy hồi')]
    bw = int(W * 0.82); bh = int(H * 0.115); gap = int(H * 0.035); y = int(H * 0.24)
    for i, (a, b) in enumerate(boxes):
        d.rounded_rectangle([(W - bw) // 2, y, (W + bw) // 2, y + bh], 24, fill=(255, 255, 255))
        f = font(max(24, W // 26)); w = d.textlength(a, font=f); d.text(((W - w) / 2, y + bh * 0.12), a, font=f, fill=(92, 64, 51))
        f = font(max(16, W // 44), False); w = d.textlength(b, font=f); d.text(((W - w) / 2, y + bh * 0.58), b, font=f, fill=(120, 100, 88))
        y += bh
        if i < 3:
            d.polygon([(W // 2 - 14, y + 4), (W // 2 + 14, y + 4), (W // 2, y + 4 + gap - 8)], fill=(255, 180, 90))
            y += gap
    center(int(H * 0.90), 'Không máy chủ • Không phí dịch vụ trí tuệ nhân tạo', font(max(16, W // 40), False), (255, 217, 168))
    img.save(path)

def make_overlays(prefix, W, H, title, sub, cap):
    from PIL import Image, ImageDraw
    top = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(top)
    tw = int(W * 0.94); th = int(H * 0.11)
    d.rounded_rectangle([W * 0.03, H * 0.025, W * 0.03 + tw, H * 0.025 + th], 20, fill=(43, 30, 23, 228))
    f = font(max(20, int(W * 0.034)))
    w = d.textlength(title, font=f); d.text(((W - w) / 2, H * 0.025 + th * 0.10), title, font=f, fill=(255, 255, 255))
    if sub:
        f2 = font(max(15, int(W * 0.023)), False)
        w = d.textlength(sub, font=f2); d.text(((W - w) / 2, H * 0.025 + th * 0.55), sub, font=f2, fill=(255, 217, 168))
    top.save(f'{prefix}-t.png')
    bot = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(bot)
    f3 = font(max(18, int(W * 0.028)))
    lines = wrap(d, cap, f3, int(W * 0.86))
    lh = int(f3.size * 1.35); bh = lh * len(lines) + int(H * 0.03); y0 = H - bh - H * 0.025
    d.rounded_rectangle([W * 0.03, y0, W * 0.97, H - H * 0.025], 20, fill=(43, 30, 23, 225))
    y = y0 + int(H * 0.015)
    for ln in lines:
        w = d.textlength(ln, font=f3); d.text(((W - w) / 2, y), ln, font=f3, fill=(255, 255, 255)); y += lh
    bot.save(f'{prefix}-b.png')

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
                await edge_tts.Communicate(part, VOICE_ID, rate=RATE).save(str(tmp))
                if tmp.exists() and tmp.stat().st_size > 400: ok = True; break
            except Exception as e:
                log('tts retry', s['id'], i, attempt, str(e)[:80])
            await asyncio.sleep(2 + attempt * 2)
        if not ok: raise RuntimeError(f'TTS failed {s["id"]} part {i} ({VOICE_ID})')
        blobs.append(tmp)
    lst = VOICE / f".{s['id']}-list.txt"
    lst.write_text(''.join(f"file '{b.resolve().as_posix()}'\n" for b in blobs), encoding='utf-8')
    run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c:a', 'libmp3lame', '-b:a', '128k', str(out)])
    for b in blobs: b.unlink(missing_ok=True)
    log('voice done', s['id'], f"{dur_of(out):.1f}s")

async def tts_all():
    for s in SCENES: await tts_scene(s)

SEED_ORDERS = json.dumps([
 {"MaDH":"HZ-20261210-DEMO","NgayDat":"2026-12-10T09:30:00","HoTenNguoiNhan":"Nguyễn Văn An","SoDienThoai":"0901234567","Email":"an@example.com","DiaChiGiaoHang":"12 Nguyễn Trãi, Quận 1, TP. Hồ Chí Minh","GhiChu":"Giao giờ hành chính","TongTienHang":19900000,"GiamGia":1990000,"PhiVanChuyen":0,"TongThanhToan":17910000,"TrangThaiDonHang":"Đang giao","CodeGiamGia":"HZMA10","ChiTiet":[{"MaSP":"SP001","TenSPLuuTru":"Sofa vải Heron 3 chỗ","SoLuong":1,"DonGia":19900000,"ThanhTien":19900000}],"ThanhToan":{"MaTT":"TXN1","PhuongThuc":"QR","MaGiaoDich":"TXNDEMO1","SoTien":17910000,"TrangThaiThanhToan":"Đã thanh toán","ThoiGianThanhToan":"2026-12-10T09:32:00"}},
 {"MaDH":"HZ-20261211-DEMO","NgayDat":"2026-12-11T08:15:00","HoTenNguoiNhan":"Trần Thị Bình","SoDienThoai":"0912345678","Email":"binh@example.com","DiaChiGiaoHang":"45 Lê Lợi, Hải Châu, Đà Nẵng","GhiChu":"","TongTienHang":8500000,"GiamGia":0,"PhiVanChuyen":30000,"TongThanhToan":8530000,"TrangThaiDonHang":"Chờ xác nhận","CodeGiamGia":"","ChiTiet":[{"MaSP":"SP002","TenSPLuuTru":"Bàn ăn gỗ sồi 6 ghế","SoLuong":1,"DonGia":8500000,"ThanhTien":8500000}],"ThanhToan":{"MaTT":"TXN2","PhuongThuc":"COD","MaGiaoDich":"TXNDEMO2","SoTien":8530000,"TrangThaiThanhToan":"Chưa thanh toán","ThoiGianThanhToan":None}},
], ensure_ascii=False)

def record():
    from playwright.sync_api import sync_playwright
    videos = {}
    for d in (RAWL, RAWM): d.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as pw:
        browser = pw.chromium.launch(headless=True)
        def safe(fn, *a):
            try: fn(*a)
            except Exception as e: log('step warn', str(e)[:140])
        def land(name, fn, seed_orders=False):
            c = browser.new_context(viewport={'width': 1280, 'height': 720}, record_video_dir=str(RAWL), record_video_size={'width': 1280, 'height': 720})
            if seed_orders:
                c.add_init_script(f"try{{localStorage.setItem('hz_orders', {json.dumps(SEED_ORDERS)});}}catch(e){{}}")
            p = c.new_page()
            try: fn(p)
            except Exception as e: log('land warn', name, str(e)[:160])
            v = p.video.path() if p.video else None
            p.wait_for_timeout(500); c.close()
            if v: videos[name] = Path(v)
            log('land recorded', name)
        def scroll(p, expr, w=1500):
            safe(lambda: p.evaluate(expr)); p.wait_for_timeout(w)
        def go(p, path, wait=1800):
            p.goto(BASE + path); p.wait_for_timeout(wait)

        def f_home(p):
            go(p, '/index.html')
            scroll(p, "window.scrollTo({top:520,behavior:'smooth'})", 1800)
            scroll(p, "window.scrollTo({top:1200,behavior:'smooth'})", 1800)
        def f_search(p):
            go(p, '/index.html', 1600)
            safe(lambda: p.locator('.hz-search input').first.click(timeout=8000))
            safe(lambda: p.locator('.hz-search input').first.fill('sofa phong khach'))
            p.wait_for_timeout(2600)
            scroll(p, "window.scrollTo({top:480,behavior:'smooth'})", 1500)
        def f_detail(p):
            go(p, '/product-detail.html?id=SP001', 2200)
            scroll(p, "document.querySelector('.hz-detail__buy')?.scrollIntoView({behavior:'smooth',block:'center'})", 1600)
            p.wait_for_timeout(1500)
        def f_ai_context(p):
            go(p, '/product-detail.html?id=SP001', 2000)
            safe(lambda: p.locator('#hz-chat-fab').click(timeout=6000)); p.wait_for_timeout(1100)
            safe(lambda: p.locator('.hz-chat-chip', has_text='giá bao nhiêu').first.click(timeout=3000)); p.wait_for_timeout(3600)
            safe(lambda: p.locator('.hz-chat-chip', has_text='Chất liệu').first.click(timeout=3000)); p.wait_for_timeout(3600)
        def f_ai_sofa(p):
            go(p, '/index.html', 1800)
            safe(lambda: p.locator('#hz-chat-fab').click(timeout=6000)); p.wait_for_timeout(1000)
            safe(lambda: p.fill('#hz-chat-input', 'Tôi cần sofa cho phòng khách dưới 20 triệu'))
            safe(lambda: p.locator('#hz-chat-form button[type=submit]').click(timeout=3000)); p.wait_for_timeout(4500)
            scroll(p, "document.querySelector('#hz-chat-log')?.scrollTo({top:99999})", 1400)
        def f_buy(p):
            go(p, '/product-detail.html?id=SP001', 2000)
            safe(lambda: p.locator('#hz-d-add').click(timeout=6000)); p.wait_for_timeout(1600)
            go(p, '/cart.html', 1800)
            safe(lambda: p.fill('#hz-cart-promo', 'HZMA10'))
            safe(lambda: p.locator('#hz-apply-promo').click(timeout=3000)); p.wait_for_timeout(1500)
            go(p, '/checkout.html', 1800)
            safe(lambda: p.fill('#co-name', 'Nguyễn Văn An'))
            safe(lambda: p.fill('#co-phone', '0901234567'))
            safe(lambda: p.fill('#co-email', 'an@example.com'))
            safe(lambda: p.select_option('#co-province', label='TP. Hồ Chí Minh'))
            safe(lambda: p.fill('#co-district', 'Quận 1'))
            safe(lambda: p.fill('#co-address', '12 Nguyễn Trãi'))
            safe(lambda: p.locator('#co-agree').check(timeout=3000))
            p.wait_for_timeout(900)
            scroll(p, "window.scrollTo({top:420,behavior:'smooth'})", 1200)
            safe(lambda: p.locator('#hz-place-order').click(timeout=4000))
            p.wait_for_timeout(2600)
            safe(lambda: p.locator('.hz-gateway-confirm').click(timeout=4000))
            p.wait_for_timeout(3200)
        def f_orders(p):
            go(p, '/orders.html', 2000)
            safe(lambda: p.fill('#hz-order-query', '0901234567'))
            safe(lambda: p.locator('#hz-search-order').click(timeout=3000)); p.wait_for_timeout(1600)
            scroll(p, "window.scrollTo({top:380,behavior:'smooth'})", 1600)
        def login(p):
            go(p, '/admin.html', 1700)
            safe(lambda: p.fill('#ad-user', 'admin')); safe(lambda: p.fill('#ad-pass', 'hz123'))
            safe(lambda: p.locator('#hz-login-form button[type=submit]').click(timeout=3000)); p.wait_for_timeout(2800)
        def f_admin(p):
            login(p); scroll(p, "window.scrollTo({top:480,behavior:'smooth'})", 1600)
        def f_admin_ai(p):
            login(p)
            safe(lambda: p.locator('button[data-pane=analytics]').click(timeout=3000)); p.wait_for_timeout(2000)
            safe(lambda: p.fill('#hz-admin-ai-input', 'Doanh thu hôm nay thế nào?'))
            safe(lambda: p.locator('#hz-admin-ai-form button').first.click(timeout=3000)); p.wait_for_timeout(3800)
            scroll(p, "document.querySelector('#hz-admin-ai-log')?.scrollTo({top:99999})", 1400)

        land('home', f_home); land('search', f_search); land('detail', f_detail)
        land('ai-context', f_ai_context); land('ai-sofa', f_ai_sofa)
        land('buy', f_buy); land('orders', f_orders, seed_orders=True)
        land('admin', f_admin); land('admin-ai', f_admin_ai)

        c = browser.new_context(viewport={'width': 720, 'height': 1280}, record_video_dir=str(RAWM),
                                record_video_size={'width': 720, 'height': 1280}, is_mobile=True, has_touch=True,
                                user_agent='Mozilla/5.0 (Linux; Android 13; Pixel 7) AppleWebKit/537.36 Chrome/120 Mobile Safari/537.36')
        p = c.new_page()
        try:
            go(p, '/index.html', 2000)
            scroll(p, "window.scrollTo({top:800,behavior:'smooth'})", 1900)
            safe(lambda: p.locator('#hz-chat-fab').click(timeout=6000)); p.wait_for_timeout(1000)
            safe(lambda: p.locator('.hz-chat-chip', has_text='phù hợp với tôi').first.click(timeout=3000))
            p.wait_for_timeout(3800)
        except Exception as e:
            log('mob warn', str(e)[:160])
        v = p.video.path() if p.video else None
        p.wait_for_timeout(500); c.close()
        if v: videos['mobile'] = Path(v)
        log('mob recorded')
        browser.close()
    return videos

def build_clean(videos):
    """Segment sach 1280x720 (video+voice, chua caption) cho moi scene."""
    make_card(WORK / 'cardL-hook.png', 1280, 720, 'NỘI THẤT HZ', '153 sản phẩm • Chạy ngay trên trình duyệt')
    make_card(WORK / 'cardL-outro.png', 1280, 720, 'Thử ngay hôm nay', 'Hỏi trợ lý: “sofa dưới 20 triệu”')
    make_tech(WORK / 'cardL-tech.png', 1280, 720)
    make_card(WORK / 'cardV-hook.png', 720, 1280, 'NỘI THẤT HZ', '153 sản phẩm • Chạy ngay trên trình duyệt')
    make_card(WORK / 'cardV-outro.png', 720, 1280, 'Thử ngay hôm nay', 'Hỏi trợ lý: “sofa dưới 20 triệu”')
    make_tech(WORK / 'cardV-tech.png', 720, 1280)
    cards = {'hook': 'cardL-hook.png', 'outro': 'cardL-outro.png', 'tech': 'cardL-tech.png'}
    for i, s in enumerate(SCENES):
        dur = dur_of(s['voice']) + 0.6
        seg = SEG / f"seg{i:02d}-{s['id']}.mp4"
        fade = f"fade=t=in:st=0:d=0.35,fade=t=out:st={max(dur - 0.35, 0.2):.2f}:d=0.35"
        aud = f"[1:a]apad,atrim=0:{dur:.2f},asetpts=N/SR/T[a]"
        if s['kind'] == 'card':
            fc = (f"[0:v]scale=1280:720:flags=lanczos,zoompan=z='min(1+0.0009*on,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1280x720:fps=30,"
                  f"tpad=stop_mode=clone:stop_duration=60,{fade},setsar=1[v];{aud}")
            cmd = ['ffmpeg', '-y', '-loop', '1', '-framerate', '30', '-i', str(WORK / cards[s['id']]), '-i', str(s['voice']),
                   '-filter_complex', fc, '-map', '[v]', '-map', '[a]']
        elif s['kind'] == 'mob':
            src = videos.get('mobile')
            fc = (f"[0:v]split[a][b];[a]scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,boxblur=18:2,eq=brightness=-0.08[bg];"
                  f"[b]scale=405:720:flags=lanczos[fg];[bg][fg]overlay=438:0,{fade},setsar=1[v];{aud}")
            cmd = ['ffmpeg', '-y', '-i', str(src), '-i', str(s['voice']), '-filter_complex', fc, '-map', '[v]', '-map', '[a]']
        else:
            src = videos.get(s['id'])
            fc = (f"[0:v]scale=1280:720:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=60,{fade},setsar=1[v];{aud}")
            cmd = ['ffmpeg', '-y', '-i', str(src), '-i', str(s['voice']), '-filter_complex', fc, '-map', '[v]', '-map', '[a]']
        cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-t', f'{dur:.2f}', '-r', '30', str(seg)]
        log('clean seg', s['id'], f'{dur:.1f}s'); run(cmd)
    return [(s, SEG / f"seg{i:02d}-{s['id']}.mp4") for i, s in enumerate(SCENES)]

def finish(segs, videos, landscape):
    """Pass caption + dinh dang theo ban: ngang 1280x720 hoac doc 720x1280."""
    W, H = (1280, 720) if landscape else (720, 1280)
    outdir = SEGL if landscape else SEGV
    cardsV = {'hook': 'cardV-hook.png', 'outro': 'cardV-outro.png', 'tech': 'cardV-tech.png'}
    finals = []
    for s, clean in segs:
        dur = dur_of(clean); seg = outdir / clean.name; finals.append(seg)
        pre = str(WORK / f"cap{'L' if landscape else 'V'}-{s['id']}")
        make_overlays(pre, W, H, s['title'], s.get('sub', ''), s['cap'])
        topb, botb = pre + '-t.png', pre + '-b.png'
        aud = "[3:a]apad,atrim=0:" + f"{dur:.2f}" + ",asetpts=N/SR/T[a]"
        if not landscape and s['kind'] == 'card':
            fc = (f"[0:v]scale=720:1280:flags=lanczos,zoompan=z='min(1+0.0009*on,1.10)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=720x1280:fps=30,"
                  f"tpad=stop_mode=clone:stop_duration=60,setsar=1[v0];[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];{aud}")
            cmd = ['ffmpeg', '-y', '-loop', '1', '-framerate', '30', '-i', str(WORK / cardsV[s['id']]),
                   '-loop', '1', '-framerate', '30', '-i', topb, '-loop', '1', '-framerate', '30', '-i', botb,
                   '-i', str(clean), '-filter_complex', fc, '-map', '[vout]', '-map', '[a]']
        elif not landscape and s['kind'] == 'mob':
            src = videos.get('mobile')
            fc = (f"[0:v]scale=720:1280:flags=lanczos,fps=30,tpad=stop_mode=clone:stop_duration=60,setsar=1[v0];"
                  f"[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];{aud}")
            cmd = ['ffmpeg', '-y', '-i', str(src),
                   '-loop', '1', '-framerate', '30', '-i', topb, '-loop', '1', '-framerate', '30', '-i', botb,
                   '-i', str(clean), '-filter_complex', fc, '-map', '[vout]', '-map', '[a]']
        elif landscape:
            fc = (f"[0:v]setsar=1[v0];[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];{aud}")
            cmd = ['ffmpeg', '-y', '-i', str(clean),
                   '-loop', '1', '-framerate', '30', '-i', topb, '-loop', '1', '-framerate', '30', '-i', botb,
                   '-i', str(clean), '-filter_complex', fc, '-map', '[vout]', '-map', '[a]']
        else:  # doc: canh ngang nho o giua nen moc
            fc = (f"[0:v]split[a][b];[a]scale=720:1280:force_original_aspect_ratio=increase,crop=720:1280,boxblur=18:2,eq=brightness=-0.08[bg];"
                  f"[b]scale=720:405:flags=lanczos[fg];[bg][fg]overlay=0:438[v0];[v0][1:v]overlay=0:0[v1];[v1][2:v]overlay=0:0[vout];{aud}")
            cmd = ['ffmpeg', '-y', '-i', str(clean),
                   '-loop', '1', '-framerate', '30', '-i', topb, '-loop', '1', '-framerate', '30', '-i', botb,
                   '-i', str(clean), '-filter_complex', fc, '-map', '[vout]', '-map', '[a]']
        cmd += ['-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-t', f'{dur:.2f}', '-r', '30', str(seg)]
        log(('L' if landscape else 'V'), 'seg', s['id']); run(cmd)
    lst = outdir / 'concat.txt'
    lst.write_text(''.join(f"file '{p.as_posix()}'\n" for p in finals), encoding='utf-8')
    out = OUTL if landscape else OUTV
    run(['ffmpeg', '-y', '-f', 'concat', '-safe', '0', '-i', str(lst), '-c:v', 'libx264', '-pix_fmt', 'yuv420p',
         '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', str(out)])
    log('DONE', out.name, f"{out.stat().st_size/1e6:.1f}MB", f"{dur_of(out):.0f}s")
    return out

def main():
    for d in (WORK, RAWL, RAWM, VOICE, SEG, SEGL, SEGV): d.mkdir(parents=True, exist_ok=True)
    ensure_server()
    asyncio.run(tts_all())
    videos = record()
    segs = build_clean(videos)
    finish(segs, videos, landscape=True)
    finish(segs, videos, landscape=False)

if __name__ == '__main__':
    main()
