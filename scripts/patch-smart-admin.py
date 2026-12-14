import pathlib
R=pathlib.Path(__file__).resolve().parent.parent
def patch(rel,pairs):
    p=R/rel; t=p.read_text(encoding='utf-8')
    for a,b in pairs:
        if a not in t: print('MISS',rel,a[:70])
        else: t=t.replace(a,b)
    p.write_text(t,encoding='utf-8')

# 1) bump store version so expanded catalog (53) loads
patch('js/data-store.js', [("hz_store_v1","hz_store_v2")])

# 2) search-filter: use vector scoring when q present
patch('js/search-filter.js', [(
"  var list=products.filter(function(p){",
"""  var vectorRank=null;
  if(state.q&&global.HZVector){ try{ var vr=global.HZVector.search(state.q,products,{limit:200,includeZero:false}); vectorRank={}; vr.forEach(function(r,i){vectorRank[r.product.MaSP]=vr.length-i;}); }catch(e){} }
  var list=products.filter(function(p){"""
),(
"""  else if(state.sort==='new')list.sort(function(a,b){return String(b.NgayThem||b.MaSP).localeCompare(String(a.NgayThem||a.MaSP));});""",
"""  else if(state.sort==='new'){ if(vectorRank){ list.sort(function(a,b){return ((vectorRank[b.MaSP]||0)-(vectorRank[a.MaSP]||0))||String(b.NgayThem||b.MaSP).localeCompare(String(a.NgayThem||a.MaSP));}); } else list.sort(function(a,b){return String(b.NgayThem||b.MaSP).localeCompare(String(a.NgayThem||a.MaSP));}); }"""
)])

# 3) pages.js: record buy/view behavior + similar products on detail
patch('js/pages.js', [
# detail: record view + similar
("""    var rel=S.getProducts().filter(function(x){return x.MaSP!==p.MaSP&&x.TrangThai==='Hoạt động'&&(x.MaDM===p.MaDM||x.MaTH===p.MaTH);}).slice(0,4);
    renderCards('#hz-related',rel);""",
"""    if(global.HZReco)global.HZReco.record('view',p.MaSP);
    var rel=[]; try{ if(global.HZVector){ rel=global.HZVector.similar(p.MaSP,S.getProducts(),4).map(function(r){return r.product;}); } }catch(e){}
    if(!rel.length)rel=S.getProducts().filter(function(x){return x.MaSP!==p.MaSP&&x.TrangThai==='Hoạt động'&&(x.MaDM===p.MaDM||x.MaTH===p.MaTH);}).slice(0,4);
    renderCards('#hz-related',rel);"""),
])

# 4) ui-common: record quick-add behavior
patch('js/ui-common.js', [(
"    var id=$(this).data('id'); var r=global.HZStore.addToCart(id,1);",
"    var id=$(this).data('id'); var r=global.HZStore.addToCart(id,1); if(r.ok&&global.HZReco)global.HZReco.record('quick_add',id);"
)])

# 5) CSS additions
css_add = """
/* SMART SEARCH + RECO + ADMIN ANALYTICS */
.hz-search-wrap{position:relative}
.hz-ac{position:absolute;top:calc(100% + 8px);left:0;right:0;min-width:280px;background:#fff;border:1px solid var(--color-border);border-radius:var(--radius);box-shadow:var(--shadow);z-index:120;overflow:hidden;display:none;max-height:420px;overflow-y:auto}
.hz-ac.is-open{display:block}
.hz-ac__head{padding:8px 12px;font-size:12px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:var(--color-text-muted);background:var(--color-cream)}
.hz-ac__item{display:flex;gap:10px;align-items:center;padding:8px 12px;width:100%;text-align:left;background:#fff;border:0}
.hz-ac__item:hover,.hz-ac__item.is-active{background:#FBF3EC}
.hz-ac__item img{width:44px;height:44px;object-fit:cover;border-radius:6px;border:1px solid var(--color-border)}
.hz-ac__trend{display:flex;gap:6px;flex-wrap:wrap;padding:10px 12px}
.hz-ac__chip{padding:4px 10px;border-radius:16px;border:1px solid var(--color-border);background:#fff;font-size:13px;font-weight:600}
.hz-ac__chip:hover{border-color:var(--color-accent);color:var(--color-accent-dark)}
.hz-reco-reason{font-size:12.5px;color:var(--color-accent-dark);font-weight:600}
.hz-admin-kpis{display:grid;grid-template-columns:repeat(2,1fr);gap:var(--space-2)}
@media(min-width:992px){.hz-admin-kpis{grid-template-columns:repeat(4,1fr)}}
.hz-kpi{background:#fff;border:1px solid var(--color-border);border-radius:var(--radius);padding:var(--space-2)}
.hz-kpi b{display:block;font-family:var(--font-heading);font-size:26px;color:var(--color-primary)}
.hz-kpi span{font-size:13px;color:var(--color-text-muted)}
.hz-charts{display:grid;gap:var(--space-2)}
@media(min-width:992px){.hz-charts{grid-template-columns:1fr 1fr}}
.hz-chart-card{background:#fff;border:1px solid var(--color-border);border-radius:var(--radius);padding:var(--space-2)}
.hz-chart-card h3{margin-bottom:12px}
.hz-chart-card canvas{max-height:280px}
.hz-rank-num{display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--color-primary);color:#fff;font-weight:800;font-size:13px;margin-right:8px}
"""
p=R/'css/pages.css'; p.write_text(p.read_text(encoding='utf-8')+"\n"+css_add,encoding='utf-8')

# 6) HTML pages: wrap search form + autocomplete, scripts, reco section on index
for f in sorted(R.glob('*.html')):
    t=f.read_text(encoding='utf-8')
    # wrap search form
    t=t.replace('<form class="hz-search" role="search" aria-label="Tìm kiếm sản phẩm">',
                '<div class="hz-search-wrap"><form class="hz-search" role="search" aria-label="Tìm kiếm sản phẩm">')
    # close wrap after form (form ends with </button></form>)
    t=t.replace('aria-label="Tìm kiếm">🔍</button></form>',
                'aria-label="Tìm kiếm">🔍</button></form><div class="hz-ac" id="hz-ac-global" role="listbox" aria-label="Gợi ý tìm kiếm thông minh"></div></div>')
    # scripts before pages.js
    extra=''
    if f.name=='admin.html': extra+='<script src="assets/js/chart.min.js"></script>\n'
    extra+='<script src="js/vector-search.js"></script>\n<script src="js/recommender.js"></script>\n<script src="js/smart-search.js"></script>\n'
    if f.name=='admin.html': extra+='<script src="js/admin-stats.js"></script>\n'
    if 'js/vector-search.js' not in t:
        t=t.replace('<script src="js/pages.js"></script>', extra+'<script src="js/pages.js"></script>')
    # home reco section before </main>
    if f.name=='index.html' and 'id="hz-reco-grid"' not in t:
        reco='''<section class="hz-section hz-section--alt" id="hz-reco-section" style="display:none"><div class="hz-container"><div class="hz-section__head"><div><h2 class="hz-section__title">Gợi ý dành riêng cho bạn</h2><p id="hz-reco-sub">Dựa trên sản phẩm bạn đã xem và thêm vào giỏ trên thiết bị này.</p></div></div><div class="hz-grid-products" id="hz-reco-grid"></div></div></section>\n'''
        t=t.replace('</main>', reco+'</main>')
    # products page reco strip
    if f.name=='products.html' and 'id="hz-reco-row"' not in t:
        t=t.replace('</main>', '<section class="hz-section" id="hz-reco-row" style="display:none;padding-top:8px"><div class="hz-container"><h2 style="font-size:24px;margin-bottom:12px">Có thể bạn cũng thích</h2><div class="hz-grid-products" id="hz-reco-grid"></div><div id="hz-reco-chips" style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"></div></div></section>\n</main>')
    f.write_text(t,encoding='utf-8')

# 7) Admin: add analytics pane button + section
patch('admin.html', [
('<button type="button" data-pane="contacts">✉ Liên hệ</button>',
 '<button type="button" data-pane="contacts">✉ Liên hệ</button><button type="button" data-pane="analytics">📈 Thống kê &amp; Tìm kiếm</button>'),
("""   <section class="hz-admin-pane" id="pane-contacts">""",
"""   <section class="hz-admin-pane" id="pane-analytics"><h2 style="font-size:24px;margin-bottom:16px">Thống kê &amp; Tìm kiếm thông minh</h2>
    <div class="hz-admin-kpis" id="hz-kpis"></div>
    <div class="hz-charts" style="margin-top:16px">
      <div class="hz-chart-card"><h3>Doanh thu theo ngày (7 ngày)</h3><canvas id="hz-chart-revenue" aria-label="Biểu đồ doanh thu"></canvas></div>
      <div class="hz-chart-card"><h3>Đơn hàng theo trạng thái</h3><canvas id="hz-chart-orders" aria-label="Biểu đồ trạng thái đơn"></canvas></div>
      <div class="hz-chart-card"><h3>Doanh thu theo danh mục</h3><canvas id="hz-chart-category" aria-label="Biểu đồ danh mục"></canvas></div>
      <div class="hz-chart-card"><h3>Tồn kho theo danh mục</h3><canvas id="hz-chart-stock" aria-label="Biểu đồ tồn kho"></canvas></div>
    </div>
    <div class="hz-charts" style="margin-top:16px">
      <div class="hz-chart-card"><h3>Top sản phẩm bán chạy</h3><div id="hz-top-products"></div></div>
      <div class="hz-chart-card"><h3>Sắp hết hàng cần nhập</h3><div id="hz-low-stock"></div></div>
      <div class="hz-chart-card"><h3>Xu hướng tìm kiếm trên thiết bị này</h3><div id="hz-trending"></div></div>
      <div class="hz-chart-card"><h3>Chỉ mục vector (TF-IDF)</h3><div id="hz-vector-status"></div><p style="font-size:13px;color:var(--color-text-muted);margin-top:8px">Index tự nạp lại khi Admin thêm/sửa/xóa sản phẩm (theo hàm băm danh mục). Tại máy chỉ đạo bằng script cũng có thể dựng lại file tĩnh:</p><code style="font-size:12px">python scripts/build-vector-index.py</code><div style="display:flex;gap:8px;flex-wrap:wrap;margin-top:12px"><button type="button" class="hz-btn hz-btn--primary" id="hz-rebuild-vector">Nạp lại index ngay</button><button type="button" class="hz-btn" id="hz-export-csv">Xuất báo cáo CSV</button></div></div>
    </div>
   </section>
   <section class="hz-admin-pane" id="pane-contacts">"""),
])
print('patched smart+admin')
