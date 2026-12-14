import os
R=os.path.join(os.path.dirname(__file__),'..')
def put(name,body,title,desc,extra_css=''):
    css='\n'.join(f'<link rel="stylesheet" href="css/{f}">' for f in ['tokens.css','reset.css','layout.css','components.css','pages.css'])
    if extra_css: css+=extra_css
    html=f'''<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title} | Nội thất HZ</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Be+Vietnam+Pro:wght@400;500;600;700;800&family=Playfair+Display:wght@600;700&display=swap" rel="stylesheet">
{css}
</head>
<body>
{HEADER}
<main class="hz-main">
{body}
</main>
{FOOTER}
<div class="hz-toast-zone" aria-live="polite"></div>
<script src="assets/js/jquery.min.js"></script>
<script src="assets/js/qrcode.min.js"></script>
<script src="js/seed-data.js"></script>
<script src="js/data-store.js"></script>
<script src="js/ui-common.js"></script>
<script src="js/search-filter.js"></script>
<script src="js/pages.js"></script>
</body>
</html>'''
    open(os.path.join(R,name),'w',encoding='utf-8').write(html)
HEADER='''<header class="hz-header">
 <div class="hz-container hz-header__inner">
  <button type="button" class="hz-icon-btn hz-hamburger" aria-label="Mở menu">☰</button>
  <a class="hz-logo" href="index.html" aria-label="Nội thất HZ - Trang chủ">HZ<span>.</span></a>
  <nav class="hz-nav" aria-label="Điều hướng chính">
   <a class="hz-nav__link" href="index.html">Trang chủ</a>
   <a class="hz-nav__link" href="about.html">Giới thiệu</a>
   <div class="hz-nav__item--mega">
     <a class="hz-nav__link" href="products.html" aria-haspopup="true">Sản phẩm ▾</a>
     <div class="hz-mega">
       <div><h3>Theo không gian</h3>
         <a href="products.html?category=DM01">Phòng khách</a><a href="products.html?category=DM02">Phòng ngủ</a><a href="products.html?category=DM03">Phòng ăn</a><a href="products.html?category=DM04">Làm việc</a><a href="products.html?category=DM05">Trang trí</a>
       </div>
       <div><h3>Theo thương hiệu</h3>
         <a href="products.html?brand=TH01">HZ Signature</a><a href="products.html?brand=TH02">Nordic Craft</a><a href="products.html?brand=TH03">WoodLine</a><a href="products.html?brand=TH04">Atelier Home</a>
         <a href="products.html"><b>Tất cả sản phẩm →</b></a>
       </div>
     </div>
   </div>
   <a class="hz-nav__link" href="promotions.html">Khuyến mãi</a>
   <a class="hz-nav__link" href="orders.html">Tra cứu đơn</a>
   <a class="hz-nav__link" href="contact.html">Liên hệ</a>
  </nav>
  <div class="hz-header__tools">
   <form class="hz-search" role="search" aria-label="Tìm kiếm sản phẩm"><input type="search" placeholder="Tìm sofa, bàn, đèn…" aria-label="Từ khóa tìm kiếm"><button type="submit" aria-label="Tìm kiếm">🔍</button></form>
   <button type="button" class="hz-icon-btn hz-search-toggle" aria-label="Mở tìm kiếm">🔍</button>
   <a class="hz-icon-btn" href="cart.html" aria-label="Giỏ hàng">🛒<span class="hz-badge hz-cart-count" style="display:none">0</span></a>
   <a class="hz-icon-btn" href="admin.html" aria-label="Quản trị">⚙️</a>
  </div>
 </div>
</header>
<div class="hz-drawer-overlay"></div>
<aside class="hz-drawer" aria-label="Menu di động">
 <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px"><span class="hz-logo">HZ<span>.</span></span><button type="button" class="hz-icon-btn hz-drawer__close" aria-label="Đóng menu">✕</button></div>
 <a href="index.html">Trang chủ</a><a href="about.html">Giới thiệu</a><a href="products.html">Sản phẩm</a><a href="products.html?promotion=1">Khuyến mãi</a><a href="orders.html">Tra cứu đơn hàng</a><a href="cart.html">Giỏ hàng</a><a href="contact.html">Liên hệ</a><a href="admin.html">Quản trị</a>
</aside>'''
FOOTER='''<footer class="hz-footer"><div class="hz-container">
 <div class="hz-footer__grid">
  <div><a class="hz-logo" href="index.html" style="color:#fff">HZ<span>.</span></a><p style="color:#D8C9BB;margin-top:10px;font-size:14px">Nội thất HZ — Không gian ấm áp, gỗ tự nhiên và chế tác tận tâm cho gia đình Việt.</p><p style="color:#D8C9BB;font-size:14px;margin-top:8px">📍 123 Nguyễn Trãi, Thanh Xuân, Hà Nội<br>☎ 1900 1234 • ✉ hello@hznoithat.vn</p></div>
  <div><h3>Khám phá</h3><a href="about.html">Giới thiệu</a><a href="products.html">Sản phẩm</a><a href="promotions.html">Khuyến mãi</a><a href="contact.html">Liên hệ</a></div>
  <div><h3>Danh mục</h3><a href="products.html?category=DM01">Phòng khách</a><a href="products.html?category=DM02">Phòng ngủ</a><a href="products.html?category=DM03">Phòng ăn</a><a href="products.html?category=DM04">Làm việc</a></div>
  <div><h3>Hỗ trợ</h3><a href="orders.html">Tra cứu đơn hàng</a><a href="cart.html">Giỏ hàng</a><a href="contact.html">Câu hỏi thường gặp</a><a href="admin.html">Quản trị</a></div>
 </div>
 <div class="hz-footer__bottom">© 2026 Nội thất HZ • Đồ án Web — Thanh toán trực tuyến là mô phỏng</div>
</div></footer>'''
CRUMB=lambda cur:f'<nav class="hz-breadcrumb hz-container" aria-label="Breadcrumb"><a href="index.html">Trang chủ</a> / {cur}</nav>'

# INDEX
put('index.html',f'''
<section class="hz-hero" aria-label="Banner chính">
 <div class="hz-hero__slide is-active"><img src="assets/images/banners/hero-1.svg" alt="Không gian phòng khách ấm áp với sofa HZ"><div class="hz-hero__content"><div class="hz-container"><div class="hz-hero__box"><h1>Không gian sống ấm áp, sang trọng</h1><p>Sofa, gỗ tự nhiên và ưu đãi tới 30% cho mùa lễ hội.</p><a class="hz-btn hz-btn--accent" href="products.html">Xem sản phẩm</a> <a class="hz-btn" href="promotions.html">Xem khuyến mãi</a></div></div></div></div>
 <div class="hz-hero__slide"><img src="assets/images/banners/hero-2.svg" alt="Nội thất gỗ óc chó cao cấp HZ"><div class="hz-hero__content"><div class="hz-container"><div class="hz-hero__box"><h2 style="color:#fff;font-size:clamp(28px,4vw,44px)">Gỗ óc chó cao cấp</h2><p>Bảo hành 5 năm • Giao lắp tận nhà trên toàn quốc.</p><a class="hz-btn hz-btn--accent" href="products.html?category=DM01">Khám phá ngay</a></div></div></div></div>
 <button type="button" class="hz-hero__arrow hz-hero__arrow--prev" aria-label="Banner trước">‹</button><button type="button" class="hz-hero__arrow hz-hero__arrow--next" aria-label="Banner sau">›</button>
 <div class="hz-hero__dots"><button type="button" class="hz-hero__dot is-active" aria-label="Banner 1"></button><button type="button" class="hz-hero__dot" aria-label="Banner 2"></button></div>
</section>
<div class="hz-container"><div class="hz-trust">
 <div class="hz-trust__item"><span class="hz-trust__icon">🚚</span><div><b>Giao lắp tận nhà</b><span>Miễn phí lắp đặt nội thành</span></div></div>
 <div class="hz-trust__item"><span class="hz-trust__icon">🛡️</span><div><b>Bảo hành 5 năm</b><span>Khung gỗ • 12 tháng phụ kiện</span></div></div>
 <div class="hz-trust__item"><span class="hz-trust__icon">↩️</span><div><b>Đổi trả 7 ngày</b><span>Lỗi nhà sản xuất, chưa sử dụng</span></div></div>
 <div class="hz-trust__item"><span class="hz-trust__icon">💬</span><div><b>Tư vấn miễn phí</b><span>Thiết kế phối cảnh cùng chuyên gia</span></div></div>
</div></div>
<section class="hz-section" style="padding-top:8px"><div class="hz-container">
 <div class="hz-section__head"><div><h2 class="hz-section__title">Danh mục không gian nổi bật</h2><p>Chọn không gian để khám phá bộ sưu tập phù hợp</p></div></div>
 <div class="hz-cat-grid" id="hz-cat-grid"></div>
</div></section>
<section class="hz-section hz-section--alt"><div class="hz-container">
 <div class="hz-section__head"><h2 class="hz-section__title">Sản phẩm nổi bật</h2><a class="hz-btn" href="products.html">Xem tất cả →</a></div>
 <div class="hz-grid-products" id="hz-home-featured"></div>
</div></section>
<section class="hz-section"><div class="hz-container">
 <div class="hz-promo-band"><div><h2>Ưu đãi cuối năm — kết thúc trong</h2><p>Giảm tới 30% + mã <b>HZMA10</b> giảm thêm 10% cho đơn từ 10 triệu.</p></div>
 <div><div class="hz-countdown"><div class="hz-countdown__cell"><b id="cd-d">0</b><span>NGÀY</span></div><div class="hz-countdown__cell"><b id="cd-h">00</b><span>GIỜ</span></div><div class="hz-countdown__cell"><b id="cd-m">00</b><span>PHÚT</span></div><div class="hz-countdown__cell"><b id="cd-s">00</b><span>GIÂY</span></div></div><br><a class="hz-btn hz-btn--accent" href="promotions.html">Lấy mã giảm giá</a></div></div>
 <div class="hz-section__head" style="margin-top:32px"><h2 class="hz-section__title">Đang giảm giá mạnh</h2><a class="hz-btn" href="products.html?promotion=1">Xem tất cả →</a></div>
 <div class="hz-grid-products" id="hz-home-promo"></div>
</div></section>
<section class="hz-section hz-section--alt"><div class="hz-container">
 <div class="hz-section__head"><h2 class="hz-section__title">Sản phẩm bán chạy</h2><a class="hz-btn" href="products.html?sort=sold">Xem tất cả →</a></div>
 <div class="hz-grid-products" id="hz-home-best"></div>
</div></section>
<section class="hz-section"><div class="hz-container">
 <div class="hz-section__head"><h2 class="hz-section__title">Thương hiệu đối tác</h2></div><div class="hz-brand-row" id="hz-brand-row"></div>
 <div class="hz-section__head" style="margin-top:40px"><h2 class="hz-section__title">Khách hàng nói gì?</h2></div>
 <div class="hz-review-grid">
  <div class="hz-review"><p class="hz-stars">★★★★★</p><p>“Sofa Heron rất êm, màu vải sang và đúng như hình ảnh. Đội giao hàng lắp đặt nhanh nhẹn.”</p><b>— Chị Lan, Hà Nội</b></div>
  <div class="hz-review"><p class="hz-stars">★★★★★</p><p>“Bàn ăn Nordic gỗ đẹp, chắc chắn. HZ tư vấn kích thước theo phòng ăn nhà mình rất nhiệt tình.”</p><b>— Anh Tuấn, TP.HCM</b></div>
  <div class="hz-review"><p class="hz-stars">★★★★★</p><p>“Đặt hàng và thanh toán QR tiện lợi, xem được trạng thái đơn theo thời gian thực.”</p><b>— Chị Mai, Đà Nẵng</b></div>
 </div>
</div></section>''','Trang chủ','Nội thất HZ - Sofa, bàn ghế gỗ tự nhiên, giao lắp tận nhà, bảo hành 5 năm')

# ABOUT
put('about.html',f'''{CRUMB('Giới thiệu')}
<section class="hz-hero"><div class="hz-hero__slide is-active"><img src="assets/images/banners/about-banner.svg" alt="Showroom và xưởng chế tạo nội thất HZ"><div class="hz-hero__content"><div class="hz-container"><div class="hz-hero__box"><h1>Câu chuyện thương hiệu HZ</h1><p>15 năm chế tác nội thất cho gia đình Việt.</p></div></div></div></div></section>
<section class="hz-section"><div class="hz-container">
 <div class="hz-about-grid hz-about-grid--3">
  <div class="hz-panel hz-reveal"><h2>🎯 Tầm nhìn</h2><p>Trở thành thương hiệu nội thất tin cậy nhất cho không gian sống Việt, nơi gỗ tự nhiên kể câu chuyện của mỗi gia đình.</p></div>
  <div class="hz-panel hz-reveal"><h2>🧭 Sứ mệnh</h2><p>Chế tác sản phẩm bền đẹp, đúng công năng và dễ bảo quản — với quy trình minh bạch từ xưởng đến ngôi nhà của bạn.</p></div>
  <div class="hz-panel hz-reveal"><h2>❤️ Giá trị cốt lõi</h2><p>Thật thà về chất liệu, tận tâm về dịch vụ, và đặt trải nghiệm của khách hàng lên trên mọi chỉ số.</p></div>
 </div>
 <div class="hz-about-grid" style="margin-top:32px">
  <img class="hz-reveal" loading="lazy" src="assets/images/products/phong-khach.svg" alt="Không gian phòng khách HZ" style="border-radius:var(--radius)">
  <div class="hz-reveal"><h2>Kết hợp truyền thống và hiện đại</h2><p>HZ bắt đầu từ một xưởng gỗ gia đình, nay sở hữu showroom tại Hà Nội và xưởng sản xuất 4.000 m²...</p><p>Mỗi sản phẩm trải qua kiểm định chất liệu, thử tải và hoàn thiện bề mặt ít nhất 12 công đoạn trước khi xuất xưởng.</p><a class="hz-btn hz-btn--primary" href="products.html" style="margin-top:12px">Xem bộ sưu tập</a></div>
 </div>
 <h2 style="margin:40px 0 16px" class="hz-reveal">Quy trình chế tác & kiểm định</h2>
 <div class="hz-about-grid hz-about-grid--4">
  <div class="hz-panel hz-reveal"><h3>1. Chọn gỗ</h3><p>Gỗ óc chó, sồi nhập khẩu đạt độ ẩm 8–12%.</p></div>
  <div class="hz-panel hz-reveal"><h3>2. Gia công</h3><p>Cắt, ghép mộng và mài mịn bằng máy CNC, kiểm tra tỉ lệ.</p></div>
  <div class="hz-panel hz-reveal"><h3>3. Hoàn thiện</h3><p>Phun phủ bảo vệ, thử tải và kiểm tra mối nối.</p></div>
  <div class="hz-panel hz-reveal"><h3>4. Giao lắp</h3><p>Đóng gói an toàn, giao và lắp đặt tận nhà.</p></div>
 </div>
 <h2 style="margin:40px 0 16px" class="hz-reveal">HZ qua những con số</h2>
 <div class="hz-about-grid hz-about-grid--4">
  <div class="hz-stat hz-reveal"><b data-count="15">0</b><span>Năm kinh nghiệm</span></div>
  <div class="hz-stat hz-reveal"><b data-count="1200">0</b><span>Mẫu thiết kế</span></div>
  <div class="hz-stat hz-reveal"><b data-count="25000">0</b><span>Khách hàng tin tưởng</span></div>
  <div class="hz-stat hz-reveal"><b data-count="6">0</b><span>Showroom toàn quốc</span></div>
 </div>
 <div class="hz-panel hz-reveal" style="margin-top:32px"><h2>Hệ thống showroom</h2><p>🏬 <b>Hà Nội:</b> 123 Nguyễn Trãi, Thanh Xuân • <b>TP.HCM:</b> 88 Cộng Hòa, Tân Bình • <b>Đà Nẵng:</b> 45 Lê Duẩn</p><p style="margin-top:10px"><a class="hz-btn hz-btn--primary" href="products.html">Xem sản phẩm</a> <a class="hz-btn" href="contact.html">Liên hệ tư vấn</a></p></div>
</div></section>''','Giới thiệu','Tìm hiểu câu chuyện và quy trình chế tạo nội thất HZ')

# PRODUCTS
put('products.html',f'''{CRUMB('Sản phẩm')}
<div class="hz-container"><h1 id="hz-products-title" style="font-size:34px">Tất cả sản phẩm</h1><p style="margin-bottom:16px;color:var(--color-text-muted)">Tìm kiếm & lọc theo danh mục, thương hiệu, khoảng giá — kết quả cập nhật tức thì.</p></div>
<div class="hz-container hz-shop">
 <aside class="hz-filter-panel" id="hz-filter-panel" aria-label="Bộ lọc sản phẩm">
  <div class="hz-field"><label for="hz-f-q">Tìm theo từ khóa</label><input class="hz-input" id="hz-f-q" type="search" placeholder="VD: sofa, đèn…"></div>
  <h3>Danh mục</h3><div id="hz-filter-cat"></div>
  <h3>Thương hiệu</h3><div id="hz-filter-brand"></div>
  <h3>Khoảng giá</h3><div class="hz-price-row"><div class="hz-field" style="margin:0"><label for="hz-f-min">Từ (₫)</label><input class="hz-input" id="hz-f-min" type="number" min="0" placeholder="0"></div><div class="hz-field" style="margin:0"><label for="hz-f-max">Đến (₫)</label><input class="hz-input" id="hz-f-max" type="number" min="0" placeholder="Tối đa"></div></div>
  <h3>Ưu đãi</h3><label class="hz-check"><input type="checkbox" id="hz-f-promo"> Chỉ sản phẩm đang khuyến mãi</label>
  <div style="display:flex;gap:8px;margin-top:16px;flex-wrap:wrap"><button type="button" class="hz-btn hz-btn--primary" id="hz-filter-apply">Áp dụng</button><button type="button" class="hz-btn" id="hz-clear-filters">Xóa tất cả</button></div>
 </aside>
 <div>
  <div class="hz-shop__toolbar"><button type="button" class="hz-btn hz-filter-toggle" id="hz-filter-toggle">☰ Bộ lọc</button><span id="hz-result-count" aria-live="polite">Đang tải…</span>
  <div class="hz-field" style="margin:0;display:flex;align-items:center;gap:8px"><label for="hz-sort" style="margin:0">Sắp xếp:</label><select class="hz-select" id="hz-sort" style="width:auto;min-height:42px"><option value="new">Mới nhất</option><option value="sold">Bán chạy</option><option value="price-asc">Giá: Thấp → Cao</option><option value="price-desc">Giá: Cao → Thấp</option></select></div></div>
  <div class="hz-chips" id="hz-chips" aria-label="Bộ lọc đang chọn"></div>
  <div class="hz-grid-products hz-grid-products--3" id="hz-products-grid"></div>
  <nav class="hz-pagination" id="hz-pagination" aria-label="Phân trang"></nav>
 </div>
</div>''','Sản phẩm','Danh sách nội thất HZ với tìm kiếm và lọc đa tiêu chí')

# DETAIL
put('product-detail.html',f'''<div id="hz-detail-wrap" class="hz-container">
<nav class="hz-breadcrumb" id="hz-detail-crumb" aria-label="Breadcrumb"></nav>
<div class="hz-detail">
 <div><div class="hz-gallery__main" id="hz-gallery-main"><img src="" alt="Ảnh sản phẩm"></div><div class="hz-gallery__thumbs" id="hz-gallery-thumbs"></div></div>
 <div>
  <span class="hz-detail__brand" id="hz-d-brand"></span><h1 class="hz-detail__title" id="hz-d-title"></h1>
  <p class="hz-detail__meta" id="hz-d-meta"></p>
  <div class="hz-detail__price" id="hz-d-price"></div>
  <p id="hz-d-stock" style="margin-bottom:14px"></p>
  <div class="hz-field"><label>Màu sắc / Hoàn thiện</label><div class="hz-variant" id="hz-d-variant"></div></div>
  <div class="hz-field"><label for="hz-d-qty">Số lượng</label><div style="display:flex;gap:10px;align-items:center"><span class="hz-qty"><button type="button" id="hz-d-qty-minus" aria-label="Giảm">−</button><input id="hz-d-qty" value="1" inputmode="numeric"><button type="button" id="hz-d-qty-plus" aria-label="Tăng">+</button></span></div></div>
  <div class="hz-detail__buy"><button type="button" class="hz-btn" id="hz-d-add">🛒 Thêm vào giỏ</button><button type="button" class="hz-btn hz-btn--accent" id="hz-d-buy">Mua ngay</button></div>
  <ul style="font-size:14px">
   <li>✓ Giao lắp tận nhà, bảo hành khung 5 năm</li><li>✓ Đổi trả 7 ngày nếu lỗi nhà sản xuất</li><li>✓ Miễn phí vận chuyển đơn từ 5.000.000₫</li>
  </ul>
 </div>
</div>
<section style="margin-top:40px">
 <div class="hz-tabs" role="tablist"><button type="button" class="hz-tabs__btn is-active" data-target="#hz-tab1">Mô tả & Kích thước</button><button type="button" class="hz-tabs__btn" data-target="#hz-tab2">Thành phần & Chất liệu</button><button type="button" class="hz-tabs__btn" data-target="#hz-tab3">Công dụng</button><button type="button" class="hz-tabs__btn" data-target="#hz-tab4">Bảo hành & Đánh giá</button></div>
 <div class="hz-tab-panel is-active" id="hz-tab1"></div><div class="hz-tab-panel" id="hz-tab2"></div><div class="hz-tab-panel" id="hz-tab3"></div><div class="hz-tab-panel" id="hz-tab4"></div>
</section>
<section class="hz-section"><div class="hz-section__head"><h2 class="hz-section__title">Sản phẩm liên quan</h2></div><div class="hz-grid-products" id="hz-related"></div></section>
</div>
<div class="hz-sticky-buy"><button type="button" class="hz-btn" id="hz-d-add-m">Thêm vào giỏ</button><button type="button" class="hz-btn hz-btn--accent" id="hz-d-buy-m">Mua ngay</button></div>
<script>document.addEventListener('click',function(e){{if(e.target.id==='hz-d-add-m')document.getElementById('hz-d-add').click();if(e.target.id==='hz-d-buy-m')document.getElementById('hz-d-buy').click();}});</script>''','Chi tiết sản phẩm','Mô tả, thành phần, công dụng và mua sản phẩm nội thất HZ')

# PROMOTIONS
put('promotions.html',f'''{CRUMB('Khuyến mãi')}
<div class="hz-container">
 <section class="hz-hero" style="border-radius:var(--radius)"><div class="hz-hero__slide is-active"><img src="assets/images/banners/promo-banner.svg" alt="Banner chương trình siêu ưu đãi cuối năm" style="height:min(360px,55vw)"><div class="hz-hero__content"><div class="hz-container"><div class="hz-hero__box"><h1>Siêu ưu đãi cuối năm</h1><p>Giảm tới 30% + mã giảm thêm cho đơn lớn.</p></div></div></div></div></section>
 <h2 style="font-size:28px;margin:28px 0 16px">Mã giảm giá đang có hiệu lực</h2>
 <div class="hz-voucher-grid" id="hz-voucher-grid"></div>
 <h2 style="font-size:28px;margin:36px 0 16px">Sản phẩm đang giảm giá</h2>
 <div class="hz-grid-products" id="hz-promo-products"></div>
 <div class="hz-panel" style="margin-top:32px"><h2>Điều khoản chương trình</h2><p>Mỗi đơn áp dụng tối đa 01 mã giảm giá. Mã phải còn hiệu lực và đạt đơn tối thiểu tại thời điểm đặt hàng. Phí vận chuyển miễn phí cho đơn từ 5.000.000₫ sau giảm giá hoặc khi dùng mã FREESHIP.</p></div>
</div>''','Khuyến mãi','Ưu đãi và mã giảm giá nội thất HZ')

# CART
put('cart.html',f'''{CRUMB('Giỏ hàng')}
<div class="hz-container"><h1 style="font-size:32px;margin-top:8px">Giỏ hàng</h1></div>
<div class="hz-container" id="hz-cart-wrap"></div>
<div class="hz-container hz-two-col" style="margin-top:8px">
 <div></div>
 <aside class="hz-summary" id="hz-cart-summary" aria-label="Tóm tắt đơn hàng"><h2>Tóm tắt đơn hàng</h2>
  <div class="hz-field"><label for="hz-cart-promo">Mã giảm giá</label><div style="display:flex;gap:8px"><input class="hz-input" id="hz-cart-promo" placeholder="VD: HZMA10" style="flex:1"><button type="button" class="hz-btn hz-btn--primary" id="hz-apply-promo">Áp dụng</button></div><div class="hz-field__error" id="hz-promo-error" role="alert"></div><div id="hz-applied-code" style="margin-top:8px"></div></div>
  <div class="hz-summary__row"><span>Tạm tính</span><b id="hz-sum-sub">0₫</b></div>
  <div class="hz-summary__row"><span>Giảm giá</span><b id="hz-sum-disc">0₫</b></div>
  <div class="hz-summary__row"><span>Phí vận chuyển (ước tính)</span><b id="hz-sum-ship">—</b></div>
  <p id="hz-ship-hint" style="font-size:13px;color:var(--color-accent-dark)"></p>
  <div class="hz-summary__row hz-summary__row--total"><span>Tổng cộng</span><span id="hz-sum-total">0₫</span></div>
  <a class="hz-btn hz-btn--accent" href="checkout.html" id="hz-to-checkout" style="width:100%;margin-top:12px">Tiến hành đặt hàng →</a>
  <a class="hz-btn" href="products.html" style="width:100%;margin-top:8px">Tiếp tục mua sắm</a>
 </aside>
</div>
<section class="hz-section"><div class="hz-container"><div class="hz-section__head"><h2 class="hz-section__title">Có thể bạn quan tâm</h2></div><div class="hz-grid-products" id="hz-cart-suggest"></div></div></section>
<script>document.addEventListener('click',function(e){{if(e.target.closest('#hz-apply-promo')){{var v=document.getElementById('hz-cart-promo');sessionStorage.setItem('hz_applied_promo',(v?v.value:'').trim());}}}});</script>''','Giỏ hàng','Giỏ hàng nội thất HZ với mã giảm giá và miễn phí vận chuyển')

# CHECKOUT
put('checkout.html',f'''{CRUMB('Đặt hàng & Thanh toán')}
<div class="hz-container" id="hz-checkout-wrap">
 <h1 style="font-size:32px;margin-top:8px">Đặt hàng & Thanh toán</h1>
 <div class="hz-steps"><span class="hz-steps__item is-done">❶ Giỏ hàng</span><span class="hz-steps__item is-active">❷ Đặt hàng & Thanh toán</span><span class="hz-steps__item">❸ Hoàn tất</span></div>
 <div class="hz-two-col">
  <div>
   <section class="hz-panel"><h2>Thông tin nhận hàng</h2>
    <div class="hz-form-grid">
     <div class="hz-field"><label for="co-name">Họ và tên <b>*</b></label><input class="hz-input" id="co-name" autocomplete="name"><div class="hz-field__error" id="err-co-name"></div></div>
     <div class="hz-field"><label for="co-phone">Số điện thoại <b>*</b></label><input class="hz-input" id="co-phone" inputmode="tel" placeholder="0901234567"><div class="hz-field__error" id="err-co-phone"></div></div>
     <div class="hz-field hz-field--full"><label for="co-email">Email <b>*</b></label><input class="hz-input" id="co-email" type="email" placeholder="ban@example.com"><div class="hz-field__error" id="err-co-email"></div></div>
     <div class="hz-field"><label for="co-province">Tỉnh / Thành phố <b>*</b></label><select class="hz-select" id="co-province"><option value="">Chọn tỉnh/thành</option><option>Hà Nội</option><option>TP. Hồ Chí Minh</option><option>Đà Nẵng</option><option>Hải Phòng</option><option>Cần Thơ</option><option>Khác</option></select><div class="hz-field__error" id="err-co-province"></div></div>
     <div class="hz-field"><label for="co-district">Quận / Huyện <b>*</b></label><input class="hz-input" id="co-district"><div class="hz-field__error" id="err-co-district"></div></div>
     <div class="hz-field hz-field--full"><label for="co-address">Địa chỉ chi tiết <b>*</b></label><input class="hz-input" id="co-address" placeholder="Số nhà, tên đường…"><div class="hz-field__error" id="err-co-address"></div></div>
     <div class="hz-field hz-field--full"><label for="co-note">Ghi chú</label><textarea class="hz-textarea" id="co-note" placeholder="Thời gian giao phù hợp, yêu cầu lắp đặt…"></textarea></div>
    </div>
   </section>
   <section class="hz-panel"><h2>Phương thức thanh toán</h2>
    <label class="hz-pay-option is-selected"><input type="radio" name="paymethod" value="qr" checked><span><b>▦ Thanh toán trực tuyến qua QR chuyển khoản</b><span>VietQR mô phỏng — quét mã để thanh toán ngay.</span></span></label>
    <label class="hz-pay-option"><input type="radio" name="paymethod" value="card"><span><b>💳 Thẻ ATM / Visa / Mastercard</b><span>Nhập thẻ trên cổng thanh toán mô phỏng an toàn.</span></span></label>
    <label class="hz-pay-option"><input type="radio" name="paymethod" value="wallet"><span><b>📱 Ví điện tử MoMo / VNPay</b><span>Xác nhận thanh toán qua ứng dụng ví.</span></span></label>
    <label class="hz-pay-option"><input type="radio" name="paymethod" value="cod"><span><b>💵 Thanh toán khi nhận hàng (COD)</b><span>Trả tiền mặt hoặc quẹt thẻ khi nhận và kiểm tra hàng.</span></span></label>
    <label class="hz-check" style="margin-top:10px"><input type="checkbox" id="co-agree"> Tôi đồng ý với điều khoản đặt hàng của HZ <b style="color:var(--color-danger)">*</b></label>
    <div class="hz-field__error" id="err-co-agree"></div>
    <div style="display:flex;gap:10px;flex-wrap:wrap;margin-top:16px"><a class="hz-btn" href="cart.html">← Về giỏ hàng</a><button type="button" class="hz-btn hz-btn--accent" id="hz-place-order" style="flex:1;min-width:200px">Hoàn tất đặt hàng</button></div>
   </section>
  </div>
  <aside class="hz-summary" aria-label="Tóm tắt đơn hàng"><h2>Đơn hàng của bạn</h2><div id="hz-co-lines"></div>
   <div class="hz-summary__row"><span>Tạm tính</span><b id="hz-co-sub">0₫</b></div>
   <div class="hz-summary__row"><span>Giảm giá</span><b id="hz-co-disc">0₫</b></div>
   <div class="hz-summary__row"><span>Phí vận chuyển</span><b id="hz-co-ship">—</b></div>
   <p id="hz-co-promo-note" style="font-size:13px"></p>
   <div class="hz-summary__row hz-summary__row--total"><span>Tổng thanh toán</span><span id="hz-co-total">0₫</span></div>
   <p style="font-size:13px;color:var(--color-text-muted);margin-top:8px">🔒 Thanh toán trực tuyến là mô phỏng — không có giao dịch tiền thật.</p>
  </aside>
 </div>
</div>
<div class="hz-modal-overlay" id="hz-gateway-modal" role="dialog" aria-modal="true" aria-label="Cổng thanh toán"><div class="hz-modal"><button type="button" class="hz-modal__close" aria-label="Đóng">✕</button><h2 class="hz-gateway-title">Cổng thanh toán</h2><div class="hz-gateway-body"></div></div></div>''','Đặt hàng','Đặt hàng và thanh toán trực tuyến mô phỏng tại Nội thất HZ')

# ORDERS
put('orders.html',f'''{CRUMB('Tra cứu đơn hàng')}
<div class="hz-container">
 <h1 style="font-size:32px">Đơn hàng của bạn</h1>
 <div id="hz-order-banner" style="display:none"></div>
 <section class="hz-panel"><h2>Tra cứu đơn hàng</h2><p style="margin-bottom:12px">Nhập <b>Mã đơn</b> (vd HZ-20261210-AB12) hoặc <b>Số điện thoại</b> đã dùng khi đặt.</p>
 <div style="display:flex;gap:8px;flex-wrap:wrap"><input class="hz-input" id="hz-order-query" placeholder="Mã đơn hoặc SĐT…" style="flex:1;min-width:220px"><button type="button" class="hz-btn hz-btn--primary" id="hz-search-order">Tra cứu</button></div></section>
 <div id="hz-orders-list"></div>
</div>
<div class="hz-modal-overlay" id="hz-cancel-modal"><div class="hz-modal"><button type="button" class="hz-modal__close" aria-label="Đóng">✕</button><h2>Xác nhận hủy đơn?</h2><p>Bạn chắc chắn muốn hủy đơn <b id="hz-cancel-code"></b>? Số lượng tồn kho sẽ được hoàn lại. Nếu đã thanh toán trực tuyến, trạng thái sẽ chuyển thành Hoàn tiền (mô phỏng).</p><div style="display:flex;gap:8px;justify-content:flex-end;margin-top:16px;flex-wrap:wrap"><button type="button" class="hz-btn" onclick="document.getElementById('hz-cancel-modal').classList.remove('is-open')">Không, giữ đơn</button><button type="button" class="hz-btn hz-btn--danger" id="hz-confirm-cancel">Xác nhận hủy</button></div></div></div>''','Tra cứu đơn hàng','Tra cứu và quản lý đơn hàng nội thất HZ')

# CONTACT
put('contact.html',f'''{CRUMB('Liên hệ')}
<div class="hz-container"><h1 style="font-size:32px;margin-bottom:16px">Liên hệ với HZ</h1>
 <div class="hz-two-col">
  <div>
   <section class="hz-panel"><h2>Thông tin cửa hàng</h2><ul class="hz-info-list">
    <li><span>📍</span><span><b>Showroom chính</b><br>123 Nguyễn Trãi, Thanh Xuân, Hà Nội</span></li>
    <li><span>☎</span><span><b>Hotline</b><br>1900 1234 (8:00–21:00 hằng ngày)</span></li>
    <li><span>✉</span><span><b>Email</b><br>hello@hznoithat.vn</span></li>
    <li><span>🕘</span><span><b>Giờ mở cửa</b><br>Thứ 2 – Chủ nhật: 8:00 – 21:00</span></li>
   </ul></section>
   <section class="hz-panel"><h2>Bản đồ showroom</h2><iframe class="hz-map" title="Bản đồ showroom HZ" loading="lazy" src="https://www.google.com/maps?q=Nguyen+Trai,+Thanh+Xuan,+Ha+Noi&output=embed"></iframe><p style="margin-top:8px"><a class="hz-btn" href="https://www.google.com/maps/search/?api=1&query=123+Nguyen+Trai+Thanh+Xuan+Ha+Noi" target="_blank" rel="noopener">Chỉ đường ↗</a></p></section>
   <section><h2 style="margin-bottom:12px">Câu hỏi thường gặp</h2>
    <div class="hz-faq-item"><button type="button" class="hz-faq-q"><span>HZ giao hàng trong bao lâu?</span><span>+</span></button><div class="hz-faq-a">Nội thành Hà Nội / TP.HCM: 1–3 ngày làm việc. Tỉnh khác: 3–7 ngày tùy khu vực, có hẹn trước với khách.</div></div>
    <div class="hz-faq-item"><button type="button" class="hz-faq-q"><span>Chính sách bảo hành và đổi trả?</span><span>+</span></button><div class="hz-faq-a">Khung gỗ bảo hành 5 năm, phụ kiện 12 tháng. Đổi trả trong 7 ngày nếu lỗi từ nhà sản xuất và sản phẩm chưa qua sử dụng.</div></div>
    <div class="hz-faq-item"><button type="button" class="hz-faq-q"><span>Có lắp đặt tại nhà không?</span><span>+</span></button><div class="hz-faq-a">Có đội ngũ giao lắp tận nhà tại các tỉnh có showroom; khu vực lân cận vui lòng liên hệ tư vấn.</div></div>
    <div class="hz-faq-item"><button type="button" class="hz-faq-q"><span>Thanh toán những phương thức nào?</span><span>+</span></button><div class="hz-faq-a">QR chuyển khoản, thẻ nội địa/quốc tế, ví điện tử MoMo/VNPay và COD khi nhận hàng.</div></div>
   </section>
  </div>
  <section class="hz-panel"><h2>Gửi yêu cầu tư vấn</h2><div id="hz-contact-success" style="display:none"></div>
   <form id="hz-contact-form" novalidate>
    <div class="hz-field"><label for="ct-name">Họ và tên <b>*</b></label><input class="hz-input" id="ct-name"><div class="hz-field__error" id="err-ct-name"></div></div>
    <div class="hz-field"><label for="ct-email">Email <b>*</b></label><input class="hz-input" id="ct-email" type="email"><div class="hz-field__error" id="err-ct-email"></div></div>
    <div class="hz-field"><label for="ct-phone">Số điện thoại</label><input class="hz-input" id="ct-phone" inputmode="tel"><div class="hz-field__error" id="err-ct-phone"></div></div>
    <div class="hz-field"><label for="ct-topic">Chủ đề</label><select class="hz-select" id="ct-topic"><option>Tư vấn thiết kế nội thất</option><option>Tư vấn sản phẩm</option><option>Khiếu nại / Bảo hành</option><option>Hợp tác kinh doanh</option><option>Khác</option></select></div>
    <div class="hz-field"><label for="ct-content">Nội dung yêu cầu <b>*</b></label><textarea class="hz-textarea" id="ct-content" placeholder="Mô tả nhu cầu, diện tích, phong cách mong muốn…"></textarea><div class="hz-field__error" id="err-ct-content"></div></div>
    <button type="submit" class="hz-btn hz-btn--primary" style="width:100%">Gửi yêu cầu</button>
   </form>
  </section>
 </div>
</div>''','Liên hệ','Liên hệ tư vấn nội thất HZ')

# ADMIN
put('admin.html',f'''<div class="hz-container" id="hz-admin-login" style="max-width:480px;margin-top:40px;display:none">
 <section class="hz-panel"><h1 style="font-size:28px">Quản trị HZ</h1><div class="hz-alert hz-alert--warning">Đăng nhập quản trị <b>mô phỏng</b> cho đồ án — tài khoản mặc định: <b>admin</b> / <b>hz123</b></div><div id="hz-login-error"></div>
 <form id="hz-login-form"><div class="hz-field"><label for="ad-user">Tài khoản</label><input class="hz-input" id="ad-user" autocomplete="username"></div><div class="hz-field"><label for="ad-pass">Mật khẩu</label><input class="hz-input" id="ad-pass" type="password" autocomplete="current-password"></div><button type="submit" class="hz-btn hz-btn--primary" style="width:100%">Đăng nhập</button></form>
 <p style="margin-top:12px;font-size:14px"><a href="index.html">← Về trang chủ</a></p></section>
</div>
<div id="hz-admin-app" style="display:none">
 <div class="hz-admin-layout">
  <aside class="hz-admin-side"><a class="hz-logo" href="index.html" style="color:#fff">HZ<span>.</span></a><p style="font-size:13px;color:#B9A695;margin:8px 0 20px">Khu vực quản trị (mô phỏng)</p>
   <nav aria-label="Quản trị"><button type="button" data-pane="dashboard" class="is-active">📊 Tổng quan</button><button type="button" data-pane="products">🪑 Sản phẩm</button><button type="button" data-pane="orders">📦 Đơn hàng</button><button type="button" data-pane="contacts">✉ Liên hệ</button><button type="button" id="hz-logout">🚪 Đăng xuất</button></nav>
   <p style="font-size:12px;color:#B9A695;margin-top:20px">Mọi thay đổi tại đây phản ánh tức thì sang giao diện khách hàng.</p>
  </aside>
  <main class="hz-admin-main">
   <section class="hz-admin-pane is-active" id="pane-dashboard"><h2 style="font-size:28px;margin-bottom:16px;font-family:var(--font-heading);color:var(--color-text)">Tổng quan</h2>
    <div class="hz-stat-grid">
     <div class="hz-stat"><b id="hz-stat-products">0</b><span>Sản phẩm đang bán</span></div>
     <div class="hz-stat"><b id="hz-stat-orders">0</b><span>Tổng đơn hàng</span></div>
     <div class="hz-stat"><b id="hz-stat-revenue" style="font-size:26px">0₫</b><span>Doanh thu (đơn chưa hủy)</span></div>
    </div>
    <div class="hz-panel" style="margin-top:20px"><h2>Thao tác nhanh</h2><div style="display:flex;gap:8px;flex-wrap:wrap"><button type="button" class="hz-btn hz-btn--primary" id="hz-admin-add-product">+ Thêm sản phẩm</button><button type="button" class="hz-btn" id="hz-reset-data">Khôi phục dữ liệu mẫu</button><a class="hz-btn" href="index.html">Xem trang khách</a></div></div>
   </section>
   <section class="hz-admin-pane" id="pane-products"><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px"><h2 style="font-size:24px">Quản lý sản phẩm</h2><div style="display:flex;gap:8px;flex-wrap:wrap"><input class="hz-input" id="hz-admin-product-search" placeholder="Tìm tên / Mã SP…" style="width:220px"><button type="button" class="hz-btn hz-btn--primary hz-admin-add-product">+ Thêm sản phẩm</button></div></div>
    <div class="hz-admin-table-wrap"><table class="hz-table"><thead><tr><th>Ảnh</th><th>Sản phẩm</th><th>Danh mục / Thương hiệu</th><th>Giá</th><th>Tồn kho</th><th>Phân loại</th><th>Trạng thái</th><th>Thao tác</th></tr></thead><tbody id="hz-admin-products-body"></tbody></table></div>
   </section>
   <section class="hz-admin-pane" id="pane-orders"><div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;justify-content:space-between;margin-bottom:12px"><h2 style="font-size:24px">Quản lý đơn hàng</h2><select class="hz-select" id="hz-admin-order-filter" style="width:auto"><option value="">Tất cả trạng thái</option><option>Chờ xác nhận</option><option>Đã xác nhận</option><option>Đang giao</option><option>Hoàn thành</option><option>Đã hủy</option></select></div>
    <div class="hz-admin-table-wrap"><table class="hz-table"><thead><tr><th>Mã đơn</th><th>Khách hàng</th><th>Tổng tiền / Thanh toán</th><th>Trạng thái</th><th>Chi tiết</th></tr></thead><tbody id="hz-admin-orders-body"></tbody></table></div>
   </section>
   <section class="hz-admin-pane" id="pane-contacts"><h2 style="font-size:24px;margin-bottom:12px">Tin nhắn liên hệ</h2>
    <div class="hz-admin-table-wrap"><table class="hz-table"><thead><tr><th>Người gửi</th><th>Chủ đề</th><th>Nội dung</th><th>Trạng thái</th><th>Thao tác</th></tr></thead><tbody id="hz-admin-contacts-body"></tbody></table></div>
   </section>
  </main>
 </div>
</div>
<div class="hz-modal-overlay" id="hz-product-modal"><div class="hz-modal" style="max-width:700px"><button type="button" class="hz-modal__close" aria-label="Đóng">✕</button><h2 id="hz-product-form-title">Sản phẩm</h2>
 <form id="hz-product-form" novalidate>
  <div class="hz-form-grid">
   <div class="hz-field"><label for="pf-id">Mã SP (để trống = tự sinh)</label><input class="hz-input" id="pf-id" placeholder="VD: SP015"></div>
   <div class="hz-field"><label for="pf-name">Tên sản phẩm <b>*</b></label><input class="hz-input" id="pf-name"><div class="hz-field__error" id="err-pf-name"></div></div>
   <div class="hz-field"><label for="pf-cat">Danh mục</label><select class="hz-select" id="pf-cat"></select></div>
   <div class="hz-field"><label for="pf-brand">Thương hiệu</label><select class="hz-select" id="pf-brand"></select></div>
   <div class="hz-field"><label for="pf-price">Giá gốc (₫) <b>*</b></label><input class="hz-input" id="pf-price" type="number" min="1"><div class="hz-field__error" id="err-pf-price"></div></div>
   <div class="hz-field"><label for="pf-sale">Giá khuyến mãi (₫)</label><input class="hz-input" id="pf-sale" type="number" min="0" placeholder="Để trống nếu không giảm"><div class="hz-field__error" id="err-pf-sale"></div></div>
   <div class="hz-field"><label for="pf-stock">Tồn kho</label><input class="hz-input" id="pf-stock" type="number" min="0"></div>
   <div class="hz-field"><label for="pf-status">Trạng thái</label><select class="hz-select" id="pf-status"><option>Hoạt động</option><option>Ngừng bán</option></select></div>
   <div class="hz-field hz-field--full"><label for="pf-img">Ảnh chính (đường dẫn)</label><input class="hz-input" id="pf-img" placeholder="assets/images/products/real/sp001-1.jpg"></div>
   <div class="hz-field hz-field--full"><label for="pf-comp">Thành phần / Chất liệu <b>*</b></label><textarea class="hz-textarea" id="pf-comp"></textarea><div class="hz-field__error" id="err-pf-comp"></div></div>
   <div class="hz-field hz-field--full"><label for="pf-use">Công dụng <b>*</b></label><textarea class="hz-textarea" id="pf-use"></textarea><div class="hz-field__error" id="err-pf-use"></div></div>
   <div class="hz-field hz-field--full"><label for="pf-desc">Mô tả chi tiết <b>*</b></label><textarea class="hz-textarea" id="pf-desc"></textarea><div class="hz-field__error" id="err-pf-desc"></div></div>
  </div>
  <label class="hz-check"><input type="checkbox" id="pf-feat"> Sản phẩm nổi bật</label><label class="hz-check"><input type="checkbox" id="pf-best"> Bán chạy</label>
  <button type="submit" class="hz-btn hz-btn--primary" style="width:100%;margin-top:14px">Lưu sản phẩm</button>
 </form></div></div>
<div class="hz-modal-overlay" id="hz-admin-order-modal"><div class="hz-modal" style="max-width:720px"><button type="button" class="hz-modal__close" aria-label="Đóng">✕</button><h2>Chi tiết đơn hàng</h2><div id="hz-admin-order-body"></div></div></div>''','Quản trị','Quản trị sản phẩm, đơn hàng và liên hệ Nội thất HZ')

print('pages built')
