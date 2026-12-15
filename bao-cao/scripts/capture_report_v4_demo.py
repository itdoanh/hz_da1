# -*- coding: utf-8 -*-
"""Chụp lại các trang còn trống với DỮ LIỆU DEMO có sẵn (giỏ hàng, đơn, liên hệ,
hành vi gợi ý) — ghi đè các ảnh cũ trong bao-cao/report-images-v3.
Demo chỉ tồn tại trong localStorage của phiên chụp, không đụng dữ liệu thật."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import subprocess, sys, time, urllib.request

OUT = Path(r'C:\code\hz\bao-cao\report-images-v3')
BASE = 'http://localhost:8765'

try:
    urllib.request.urlopen(BASE + '/index.html', timeout=3)
except Exception:
    subprocess.Popen([sys.executable, '-m', 'http.server', '8765'], cwd=r'C:\code\hz',
                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    time.sleep(2)

SEED_JS = r"""
() => {
  const S = window.HZStore; if (!S) return 'no-store';
  const P = id => S.getProduct(id);
  const day = n => { const d = new Date(); d.setDate(d.getDate() - n); return d.toISOString(); };
  function line(id, qty){ const p = P(id); const price = p.GiaKhuyenMai || p.GiaGoc;
    return {MaSP:id, TenSPLuuTru:p.TenSP, SoLuong:qty, DonGia:price, ThanhTien:price*qty}; }
  function order(code, daysAgo, cust, phone, addr, status, pay, paid, items, promo){
    const sub = items.reduce((a,c)=>a+c.ThanhTien,0);
    const disc = promo==='HZMA10' ? Math.round(sub*0.10) : 0;
    const ship = sub-disc >= 5000000 ? 0 : 30000; const total = sub-disc+ship;
    return {MaDH:code, NgayDat:day(daysAgo), HoTenNguoiNhan:cust, SoDienThoai:phone,
      Email:'', DiaChiGiaoHang:addr, GhiChu:'', TongTienHang:sub, GiamGia:disc,
      PhiVanChuyen:ship, TongThanhToan:total, TrangThaiDonHang:status, CodeGiamGia:promo||'',
      ChiTiet:items, ThanhToan:{MaTT:'TXN'+code, PhuongThuc:pay, MaGiaoDich:'TXN'+code,
        SoTien:total, TrangThaiThanhToan:paid, ThoiGianThanhToan: paid==='Đã thanh toán' ? day(daysAgo) : null}};
  }
  const orders = [
    order('HZ-20261214-A1B2',0,'Nguyễn Văn An','0912345678','12 Lê Lợi, Hoàn Kiếm, Hà Nội','Chờ xác nhận','QR','Đã thanh toán',[line('SP001',1),line('SP005',1)],'HZMA10'),
    order('HZ-20261213-C3D4',1,'Trần Thị Bình','0987654321','45 Nguyễn Huệ, Quận 1, TP. Hồ Chí Minh','Đã xác nhận','COD','Chưa thanh toán',[line('SP002',1)],''),
    order('HZ-20261212-E5F6',2,'Lê Minh Quân','0905111222','8 Trần Phú, Hải Châu, Đà Nẵng','Đang giao','Ví điện tử','Đã thanh toán',[line('SP003',1),line('SP017',2)],''),
    order('HZ-20261211-G7H8',3,'Phạm Thu Hằng','0977333444','220 Cách Mạng Tháng 8, Ninh Kiều, Cần Thơ','Hoàn thành','Thẻ','Đã thanh toán',[line('SP025',1)],'WELCOME500'),
    order('HZ-20261209-J1K2',5,'Đỗ Quốc Bảo','0933444555','99 Quang Trung, Hà Đông, Hà Nội','Hoàn thành','QR','Đã thanh toán',[line('SP073',2),line('SP008',1)],''),
    order('HZ-20261208-L3M4',6,'Vũ Thanh Mai','0944555666','15 Hùng Vương, Hồng Bàng, Hải Phòng','Đã hủy','COD','Chưa thanh toán',[line('SP062',1)],''),
  ];
  S.saveOrders(orders);
  // Giỏ demo: SP001 + SP005 = 10.830.000đ (>= ngưỡng HZMA10, >= ngưỡng freeship 5tr)
  S.setCart([
    {MaSP:'SP001', SoLuong:1, BienTheMauSac:(P('SP001').MauSac||['Tự nhiên'])[0], DonGiaTaiThoiDiem:P('SP001').GiaKhuyenMai},
    {MaSP:'SP005', SoLuong:1, BienTheMauSac:(P('SP005').MauSac||['Tự nhiên'])[0], DonGiaTaiThoiDiem:P('SP005').GiaKhuyenMai},
  ]);
  S.write(S.CONTACTS_KEY, [
    {MaLH:'LH-DEMO-1', HoTen:'Nguyễn Văn An', Email:'an.nguyen@example.com', SoDienThoai:'0912345678', ChuDe:'Tư vấn sản phẩm', NoiDung:'Tôi cần tư vấn sofa cho phòng khách khoảng 20m2, ngân sách dưới 20 triệu.', NgayGui:day(0), TrangThaiXuLy:'Chưa xử lý'},
    {MaLH:'LH-DEMO-2', HoTen:'Trần Thị Bình', Email:'binh.tran@example.com', SoDienThoai:'0987654321', ChuDe:'Bảo hành', NoiDung:'Bàn làm việc Arren mua tháng trước bị trầy nhẹ mặt gỗ, cho tôi hỏi chính sách bảo hành.', NgayGui:day(1), TrangThaiXuLy:'Đã xử lý'},
    {MaLH:'LH-DEMO-3', HoTen:'Lê Minh Quân', Email:'quan.le@example.com', SoDienThoai:'0905111222', ChuDe:'Giao hàng & lắp đặt', NoiDung:'Cho hỏi thời gian giao giường ngủ Mori Base tại Đà Nẵng và có hỗ trợ lắp đặt không?', NgayGui:day(2), TrangThaiXuLy:'Chưa xử lý'},
  ]);
  // Hành vi gợi ý: xem/tìm thêm giỏ nhiều sự kiện để HZReco + xu hướng tìm kiếm có dữ liệu
  try {
    const R = window.HZReco;
    if (R) {
      ['SP001','SP002','SP005','SP017','SP025','SP062','SP073','SP008'].forEach(id => R.record('view', id));
      ['SP001','SP005'].forEach(id => R.record('quick_add', id));
      R.recordSearch('sofa ph\u00f2ng kh\u00e1ch'); R.recordSearch('b\u00e0n \u0103n g\u1ed7');
      R.recordSearch('sofa d\u01b0\u1edbi 20 tri\u1ec7u'); R.recordSearch('b\u00e0n l\u00e0m vi\u1ec7c nh\u1ecf');
    }
  } catch(e) {}
  return 'seeded orders=' + orders.length + ' cart=' + S.getCart().length;
}
"""

def shot(pg, name):
    pg.wait_for_timeout(1100)
    pg.screenshot(path=str(OUT / name))
    print('shot', name, flush=True)

def fill_checkout(pg):
    pg.locator('#co-name').fill('Nguyễn Văn An')
    pg.locator('#co-phone').fill('0912345678')
    pg.locator('#co-email').fill('an.nguyen@example.com')
    pg.locator('#co-province').select_option(label='Hà Nội')
    pg.locator('#co-district').fill('Hoàn Kiếm')
    pg.locator('#co-address').fill('12 Lê Lợi')
    pg.locator('#co-note').fill('Giao giờ hành chính, gọi trước 15 phút')
    pg.locator('#co-agree').check()
    pg.wait_for_timeout(500)

with sync_playwright() as p:
    b = p.chromium.launch(headless=True)
    pg = b.new_page(viewport={'width':1280,'height':800})
    pg.goto(BASE + '/index.html'); pg.wait_for_load_state('networkidle')
    print(pg.evaluate(SEED_JS), flush=True)

    # --- Giỏ hàng có hàng + áp mã HZMA10 ---
    pg.goto(BASE + '/cart.html'); pg.wait_for_load_state('networkidle')
    try:
        pg.locator('#hz-cart-promo').fill('HZMA10')
        pg.locator('#hz-apply-promo').click(); pg.wait_for_timeout(900)
    except Exception as e: print('promo', e)
    shot(pg, 'pc-07-cart.png')

    # --- Checkout đã điền dữ liệu demo ---
    pg.goto(BASE + '/checkout.html'); pg.wait_for_load_state('networkidle')
    fill_checkout(pg)
    shot(pg, 'pc-08-checkout.png')

    # --- Cổng QR VietQR mô phỏng ---
    try:
        pg.locator('#hz-place-order').click(); pg.wait_for_timeout(1800)
    except Exception as e: print('place order', e)
    shot(pg, 'pc-13b-qr-gateway.png')

    # --- Xác nhận thanh toán -> đơn thật mới vào orders (cùng phiên với 6 đơn demo) ---
    try:
        pg.locator('.hz-gateway-confirm').click(timeout=5000); pg.wait_for_timeout(2600)
    except Exception as e: print('gateway confirm', e)
    shot(pg, 'pc-09-orders.png')

    # --- Admin với dữ liệu demo đầy đủ ---
    pg.goto(BASE + '/admin.html'); pg.wait_for_load_state('networkidle')
    try:
        pg.locator('#ad-user').fill('admin'); pg.locator('#ad-pass').fill('hz123')
        pg.locator('#hz-login-form button[type=submit]').click(); pg.wait_for_timeout(1500)
    except Exception as e: print('admin login', e)
    shot(pg, 'pc-13-admin-dashboard.png')
    try: pg.locator('[data-pane="orders"]').click(); pg.wait_for_timeout(1200)
    except Exception: pass
    shot(pg, 'pc-15-admin-orders.png')
    try: pg.locator('[data-pane="analytics"]').click(); pg.wait_for_timeout(2000)
    except Exception as e: print('analytics', e)
    shot(pg, 'pc-16-admin-analytics.png')
    # Admin AI hỏi doanh thu (ảnh phụ, cuộn xuống ô AI)
    try:
        pg.locator('#hz-admin-ai-input').fill('Doanh thu hôm nay bao nhiêu? Đơn nào đang chờ xử lý?')
        pg.keyboard.press('Enter'); pg.wait_for_timeout(2000)
        pg.locator('#hz-admin-ai-box').scroll_into_view_if_needed(); pg.wait_for_timeout(700)
    except Exception as e: print('admin ai', e)
    shot(pg, 'pc-16b-admin-ai.png')
    try: pg.locator('[data-pane="contacts"]').click(); pg.wait_for_timeout(1200)
    except Exception: pass
    shot(pg, 'pc-17-admin-contacts.png')
    pg.close()

    # --- Mobile: giỏ hàng có dữ liệu demo ---
    ctx = b.new_context(viewport={'width':375,'height':812}, is_mobile=True, has_touch=True)
    m = ctx.new_page()
    m.goto(BASE + '/index.html'); m.wait_for_load_state('networkidle')
    print(m.evaluate(SEED_JS), flush=True)
    m.goto(BASE + '/cart.html'); m.wait_for_load_state('networkidle')
    shot(m, 'mb-06-cart.png')
    ctx.close()
    b.close()
print('DONE v4')
