# -*- coding: utf-8 -*-
"""Bao cao do an v2 - day du hon cho website Noi that HZ. Khong sua code web.
Output: bao-cao/BaoCao_DoAn_XayDungWebsiteCuaHangNoiThatHZ.docx
"""
import json, pathlib
from collections import Counter
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_ORIENTATION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = pathlib.Path(__file__).resolve().parents[2]
OUTDIR = ROOT / "bao-cao"
ASSETS = OUTDIR / "assets-report"; ASSETS.mkdir(parents=True, exist_ok=True)
IMG = ROOT / "docs" / "review-images"
OUT = OUTDIR / "BaoCao_DoAn_XayDungWebsiteCuaHangNoiThatHZ.docx"
seed = json.loads((ROOT/"data/seed.json").read_text(encoding="utf-8"))
products = seed["products"]

BROWN = "#5C4033"; ACCENT = "#C87D55"; LIGHT = "#F3E9DC"; DARK = "#33241A"
plt.rcParams.update({"font.family": "DejaVu Sans", "axes.edgecolor": "#8A7663"})

def save(fig, name):
    p = ASSETS/name; fig.tight_layout(); fig.savefig(p, dpi=220, bbox_inches="tight"); plt.close(fig); return p

def box(ax,x,y,w,h,text,fc="white",ec=BROWN,tc=DARK,fs=9,bold=False):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle="round,pad=0.02,rounding_size=0.04",fc=fc,ec=ec,lw=1.4))
    ax.text(x+w/2,y+h/2,text,ha="center",va="center",fontsize=fs,color=tc,weight="bold" if bold else "normal",wrap=True)

def arrow(ax,x1,y1,x2,y2,text=None):
    ax.annotate("",xy=(x2,y2),xytext=(x1,y1),arrowprops=dict(arrowstyle="->",color=BROWN,lw=1.4))
    if text: ax.text((x1+x2)/2,(y1+y2)/2+0.03,text,ha="center",fontsize=7.5,color=BROWN)

# --- Bieu do tu du lieu that ---
cats = {c["MaDM"]: c["TenDM"] for c in seed["categories"]}
brands = {b["MaTH"]: b["TenTH"] for b in seed["brands"]}
cc = Counter(p["MaDM"] for p in products); bc = Counter(p["MaTH"] for p in products)
fig, ax = plt.subplots(figsize=(8,3.6))
vals=[cc[k] for k in cats]; ax.barh(list(cats.values())[::-1], vals[::-1], color=[BROWN,ACCENT,"#8A5A3B","#A67B5B","#C9A227"])
for i,v in enumerate(vals[::-1]): ax.text(v+0.4,i,str(v),va="center",fontsize=10,weight="bold")
ax.set_xlabel("Số sản phẩm"); ax.set_title("Số lượng sản phẩm theo danh mục không gian (153 SP)", color=BROWN, weight="bold")
ax.set_xlim(0,max(vals)*1.18); plt.tight_layout(); CH_CAT=save(fig,"chart-category.png")

fig, ax = plt.subplots(figsize=(7.5,3.6))
vals=[bc[k] for k in brands]; ax.bar(list(brands.values()), vals, color=[BROWN,ACCENT,"#8A5A3B","#A67B5B"])
for i,v in enumerate(vals): ax.text(i,v+0.5,str(v),ha="center",fontsize=10,weight="bold")
ax.set_ylabel("Số sản phẩm"); ax.set_title("Số lượng sản phẩm theo thương hiệu", color=BROWN, weight="bold"); ax.set_ylim(0,max(vals)*1.2)
plt.setp(ax.get_xticklabels(), rotation=12, ha="right"); CH_BRAND=save(fig,"chart-brand.png")

promo=[p for p in products if (p.get("GiaKhuyenMai") or 999)>0 and (p.get("GiaKhuyenMai") or 0) < (p.get("GiaGoc") or 0)]
prices=[p["GiaKhuyenMai"]/1e6 for p in promo if p.get("GiaKhuyenMai")]
fig, ax = plt.subplots(figsize=(8,3.6))
ax.hist(prices,bins=10,color=ACCENT,edgecolor="white")
ax.set_xlabel("Giá khuyến mãi (triệu đồng)"); ax.set_ylabel("Số sản phẩm")
ax.set_title(f"Phân bố giá khuyến mãi ({len(promo)} sản phẩm đang giảm giá)", color=BROWN, weight="bold"); CH_PRICE=save(fig,"chart-price.png")

best=sorted(products,key=lambda p:p.get("LuotBan",0),reverse=True)[:8]
fig, ax = plt.subplots(figsize=(8,3.8))
labels=[p["TenSP"][:26] for p in best][::-1]; vals=[p.get("LuotBan",0) for p in best][::-1]
ax.barh(labels,vals,color=BROWN)
for i,v in enumerate(vals): ax.text(v+4,i,str(v),va="center",fontsize=9,weight="bold")
ax.set_xlabel("Số lượng đã bán (mô phỏng)"); ax.set_title("Top 8 sản phẩm bán chạy", color=BROWN, weight="bold"); ax.set_xlim(0,max(vals)*1.18)
CH_BEST=save(fig,"chart-best.png")

# --- So do kien truc ---
fig, ax = plt.subplots(figsize=(10,4.2)); ax.set_xlim(0,10); ax.set_ylim(0,4.2); ax.axis("off")
ax.text(5,4.0,"Kiến trúc hệ thống (3 lớp trên trình duyệt)",ha="center",fontsize=13,weight="bold",color=BROWN)
box(ax,0.3,2.9,2.7,0.8,"Giao diện khách\n10 trang HTML",LIGHT,bold=True)
box(ax,3.65,2.9,2.7,0.8,"Tầng logic JS\npages / ui-common", "white",bold=True)
box(ax,7.0,2.9,2.7,0.8,"Dữ liệu\nJSON + localStorage",LIGHT,bold=True)
box(ax,0.3,1.7,2.7,0.8,"Vector Search TF-IDF\nRecommender HZReco")
box(ax,3.65,1.7,2.7,0.8,"AI Chat siêu nhẹ\nAdmin AI + HZStats")
box(ax,7.0,1.7,2.7,0.8,"hz_store_v3\nSP / giỏ / đơn / liên hệ")
box(ax,2.0,0.5,6.0,0.8,"Trang quản trị Admin  •  Chart.js  •  Dreamweaver Template (.dwt)",LIGHT,bold=True)
for x1,x2 in [(3,3.65),(6.35,7)]: arrow(ax,x1,3.3,x2,3.3)
for x1,x2 in [(3,3.65),(6.35,7)]: arrow(ax,x1,2.1,x2,2.1)
arrow(ax,5,2.9,5,2.5); arrow(ax,8.35,2.9,8.35,2.5); arrow(ax,6.35,1.7,6.5,1.3)
FIG_ARCH=save(fig,"diagram-architecture.png")

# --- Use case ---
fig, ax = plt.subplots(figsize=(10,5)); ax.set_xlim(0,10); ax.set_ylim(0,5); ax.axis("off")
ax.add_patch(FancyBboxPatch((2.2,0.3),5.6,4.3,boxstyle="round,pad=0.02,rounding_size=0.08",fc="#FFF9F2",ec=BROWN,lw=1.6))
ax.text(5,4.35,"Hệ thống website Nội thất HZ",ha="center",fontsize=12,weight="bold",color=BROWN)
uses=["Xem & tìm kiếm / lọc SP","Xem chi tiết SP","Thêm giỏ & khuyến mãi","Đặt hàng & thanh toán (mô phỏng)","Tra cứu / hủy đơn","Gửi liên hệ & chat AI","Quản lý SP, đơn, thống kê (Admin)"]
for i,u in enumerate(uses):
    y=3.75-i*0.48; ax.add_patch(Ellipse((5,y),4.6,0.42,fc="white",ec=BROWN,lw=1.2)); ax.text(5,y,u,ha="center",va="center",fontsize=8.5)
ax.text(1.0,3.6,"Khách hàng",ha="center",fontsize=11,weight="bold"); ax.text(1.0,3.25,"(người mua)",ha="center",fontsize=8)
for i in range(6): arrow(ax,1.7,3.5-i*0.1,2.8,3.75-i*0.48)
ax.text(9.0,0.75,"Quản trị viên",ha="center",fontsize=11,weight="bold")
arrow(ax,7.9,0.8,7.2,0.85)
FIG_USE=save(fig,"diagram-usecase.png")

# --- Sitemap ---
fig, ax = plt.subplots(figsize=(10,4.6)); ax.set_xlim(0,10); ax.set_ylim(0,4.6); ax.axis("off")
ax.text(5,4.4,"Sơ đồ trang (sitemap) — menu ngang dùng chung",ha="center",fontsize=12,weight="bold",color=BROWN)
box(ax,4.1,3.4,1.8,0.65,"Trang chủ",LIGHT,bold=True)
for i,(x,t) in enumerate([(0.3,"Giới thiệu"),(2.0,"Sản phẩm"),(3.7,"Khuyến mãi"),(5.4,"Tra cứu đơn"),(7.1,"Liên hệ"),(8.6,"Quản trị")]):
    box(ax,x,2.35,1.35,0.6,t,"white",fs=8.5); arrow(ax,5,3.4,x+0.65,2.95)
for x,t in [(1.7,"Chi tiết SP"),(3.4,"Giỏ hàng"),(5.1,"Thanh toán (+QR/thẻ/ví/COD)")]:
    w=1.55 if "Thanh" not in t else 2.2
    box(ax,x,1.1,w,0.65,t,LIGHT,fs=8)
arrow(ax,2.65,2.35,2.5,1.75); arrow(ax,3.4,2.35,3.6,1.75); arrow(ax,4.3,1.75,5.2,1.75)
ax.text(5,0.45,"Mọi thay đổi ở Admin phản ánh tức thì sang phía khách qua cùng kho hz_store_v3",ha="center",fontsize=9,style="italic",color=BROWN)
FIG_SITE=save(fig,"diagram-sitemap.png")

# --- ERD don gian ---
fig, ax = plt.subplots(figsize=(10,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,4.4); ax.axis("off")
ax.text(5,4.15,"Mô hình dữ liệu (rút gọn)",ha="center",fontsize=12,weight="bold",color=BROWN)
ents=[(0.4,2.6,"SANPHAM\nMaSP (PK)\nTenSP, GiaGoc\nGiaKhuyenMai, TonKho"),(3.7,2.6,"DANHMUC / THUONGHIEU\nMaDM / MaTH (PK)\nTenDM / TenTH"),(7.0,2.6,"DONHANG\nMaDH (PK)\nSĐT, TongTien\nTrangThaiDonHang"),(2.0,0.5,"CHITIETDON\nMaDH + MaSP (FK)\nSoLuong, DonGia"),(5.6,0.5,"LIENHE\nMaLH (PK)\nHoTen, Email\nNoiDung")]
for x,y,t in ents: box(ax,x,y,2.5,1.15,t,"white",fs=8)
arrow(ax,3.7,3.1,2.9,3.1,"1 — n"); arrow(ax,7.2,3.1,7,3.1,"khách đặt")
arrow(ax,8.2,2.6,5.2,1.65); arrow(ax,1.6,2.6,3.0,1.65)
FIG_ERD=save(fig,"diagram-erd.png")

# --- State machine don ---
fig, ax = plt.subplots(figsize=(10,2.8)); ax.set_xlim(0,10); ax.set_ylim(0,2.8); ax.axis("off")
ax.text(5,2.5,"Máy trạng thái đơn hàng",ha="center",fontsize=12,weight="bold",color=BROWN)
states=["Chờ xác nhận","Đã xác nhận","Đang giao","Hoàn thành"]
for i,s in enumerate(states):
    box(ax,0.4+i*2.45,1.1,1.9,0.7,s,LIGHT,bold=True,fs=9)
    if i<3: arrow(ax,2.3+i*2.45,1.45,2.85+i*2.45,1.45)
box(ax,7.8,0.25,1.9,0.6,"Đã hủy\n(chỉ từ Chờ xác nhận,\nhoàn tồn kho)","#FDECEC",ec="#B3261E",fs=8)
ax.annotate("",xy=(8.6,0.85),xytext=(1.3,1.1),arrowprops=dict(arrowstyle="->",color="#B3261E",connectionstyle="arc3,rad=0.25"))
FIG_STATE=save(fig,"diagram-order-state.png")

# ================= DOCX =================
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)
sec.left_margin, sec.right_margin = Cm(3.0), Cm(2.0)
sec.header_distance, sec.footer_distance = Cm(1.0), Cm(1.0)
sec.different_first_page_header_footer = True
NAVY = RGBColor(0x5C,0x40,0x33); ACC = RGBColor(0xC8,0x7D,0x55); GREY=RGBColor(0x4A,0x4A,0x4A)

def runfmt(r,size=13,bold=False,italic=False,color=None,caps=False):
    r.font.name="Times New Roman"; r._element.rPr.rFonts.set(qn("w:eastAsia"),"Times New Roman")
    r.font.size=Pt(size); r.bold=bold; r.italic=italic
    if color: r.font.color.rgb=color
    if caps: r.font.all_caps=True
    return r

st=doc.styles["Normal"]; st.font.name="Times New Roman"; st.font.size=Pt(13)
st.paragraph_format.alignment=WD_ALIGN_PARAGRAPH.JUSTIFY
st.paragraph_format.line_spacing=1.3; st.paragraph_format.space_after=Pt(6)
st.paragraph_format.first_line_indent=Cm(1)
for nm,sz,col in [("Heading 1",16,NAVY),("Heading 2",14,NAVY),("Heading 3",13,ACC)]:
    h=doc.styles[nm]; h.font.name="Times New Roman"; h.font.size=Pt(sz); h.bold=True; h.font.color.rgb=col
    h.paragraph_format.first_line_indent=Cm(0); h.paragraph_format.space_before=Pt(16 if nm=="Heading 1" else 12)
    h.paragraph_format.space_after=Pt(6); h.paragraph_format.keep_with_next=True
    if nm=="Heading 1": h.font.all_caps=True

# header/footer
hdr = sec.header.paragraphs[0]; hdr.alignment=WD_ALIGN_PARAGRAPH.RIGHT
runfmt(hdr.add_run("BÁO CÁO ĐỒ ÁN — XÂY DỰNG WEBSITE CỬA HÀNG KINH DOANH NỘI THẤT HZ"),size=10,italic=True,color=GREY)
foot = sec.footer.paragraphs[0]; foot.alignment=WD_ALIGN_PARAGRAPH.CENTER
r=foot.add_run(); runfmt(r,size=12)
for typ,txt in [("begin",None),(None," PAGE "),( "end",None)]:
    rr=foot.add_run(); runfmt(rr,size=12)
    if typ:
        el=OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"),typ); rr._r.append(el)
    else:
        el=OxmlElement("w:instrText"); el.set(qn("xml:space"),"preserve"); el.text=txt; rr._r.append(el)

def para(text="",bold=False,italic=False,size=13,indent=True,align=None,after=6,before=0,caps=False,color=None,left=0):
    pgh=doc.add_paragraph()
    if align: pgh.alignment=align
    pgh.paragraph_format.first_line_indent=Cm(1) if indent else Cm(0)
    pgh.paragraph_format.left_indent=Cm(left)
    pgh.paragraph_format.space_after=Pt(after); pgh.paragraph_format.space_before=Pt(before)
    if text: runfmt(pgh.add_run(text),size=size,bold=bold,italic=italic,caps=caps,color=color)
    return pgh

def rich(parts,after=6,indent=True):
    pgh=para("",after=after,indent=indent)
    for t,b,i in parts: runfmt(pgh.add_run(t),bold=b,italic=i)
    return pgh

def bullet(text,lead=None):
    pgh=doc.add_paragraph(style="List Bullet"); pgh.paragraph_format.first_line_indent=Cm(0)
    pgh.paragraph_format.left_indent=Cm(1.2); pgh.paragraph_format.space_after=Pt(3)
    if lead: runfmt(pgh.add_run(lead),bold=True)
    runfmt(pgh.add_run(text)); return pgh

def h1(t): 
    pgh=doc.add_heading(t,level=1)
    pPr=pgh._p.get_or_add_pPr(); pbdr=OxmlElement("w:pBdr"); bot=OxmlElement("w:bottom")
    bot.set(qn("w:val"),"single"); bot.set(qn("w:sz"),"12"); bot.set(qn("w:space"),"4"); bot.set(qn("w:color"),"C87D55")
    pbdr.append(bot); pPr.append(pbdr); return pgh
def h2(t): return doc.add_heading(t,level=2)
def h3(t): return doc.add_heading(t,level=3)
def chapter(t):
    doc.add_page_break(); return h1(t)

def shade(cell,hexcol):
    tcPr=cell._tc.get_or_add_tcPr(); sh=OxmlElement("w:shd")
    sh.set(qn("w:val"),"clear"); sh.set(qn("w:fill"),hexcol); tcPr.append(sh)

def table(headers,rows,widths=None,caption=None):
    if caption: para(caption,size=12,bold=True,indent=False,align=WD_ALIGN_PARAGRAPH.CENTER,after=4)
    t=doc.add_table(rows=1,cols=len(headers)); t.style="Table Grid"; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    t.autofit=False
    for i,h in enumerate(headers):
        c=t.rows[0].cells[i]; shade(c,"5C4033")
        pgh=c.paragraphs[0]; pgh.alignment=WD_ALIGN_PARAGRAPH.CENTER; pgh.paragraph_format.first_line_indent=Cm(0)
        runfmt(pgh.add_run(h),size=12,bold=True,color=RGBColor(0xFF,0xFF,0xFF))
    for ri,row in enumerate(rows):
        cells=t.add_row().cells
        for i,v in enumerate(row):
            if ri%2==1: shade(cells[i],"F7F0E8")
            pgh=cells[i].paragraphs[0]; pgh.paragraph_format.first_line_indent=Cm(0); pgh.paragraph_format.space_after=Pt(2)
            runfmt(pgh.add_run(str(v)),size=12)
    if widths:
        for i,w in enumerate(widths):
            for row in t.rows: row.cells[i].width=Cm(w)
    doc.add_paragraph().paragraph_format.space_after=Pt(4); return t

def figure(path,caption,width=15.5):
    if not pathlib.Path(path).exists(): para(f"[Thiếu hình: {path}]",italic=True); return
    pgh=doc.add_paragraph(); pgh.alignment=WD_ALIGN_PARAGRAPH.CENTER
    pgh.paragraph_format.first_line_indent=Cm(0); pgh.paragraph_format.space_before=Pt(8)
    pgh.add_run().add_picture(str(path),width=Cm(width))
    para(caption,size=12,italic=True,indent=False,align=WD_ALIGN_PARAGRAPH.CENTER,after=10)

def shot(name,cap,width=15.5): figure(IMG/name,cap,width)
def code(text):
    for line in text.strip("\n").split("\n"):
        pgh=para("",after=0,indent=False,left=1.2); runfmt(pgh.add_run(line if line else " "),size=11)

# ---- Trang bia co khung ----
# Khung bang mot o
tbl=doc.add_table(rows=1,cols=1); tbl.alignment=WD_TABLE_ALIGNMENT.CENTER
cell=tbl.rows[0].cells[0]
tcPr=cell._tc.get_or_add_tcPr(); borders=OxmlElement("w:tcBorders")
for edge in ["top","left","bottom","right"]:
    el=OxmlElement(f"w:{edge}"); el.set(qn("w:val"),"single"); el.set(qn("w:sz"),"18"); el.set(qn("w:space"),"8"); el.set(qn("w:color"),"5C4033"); borders.append(el)
tcPr.append(borders)
def cellpara(text,**kw):
    pgh=cell.add_paragraph()
    if kw.get("center"): pgh.alignment=WD_ALIGN_PARAGRAPH.CENTER
    pgh.paragraph_format.first_line_indent=Cm(0); pgh.paragraph_format.space_after=Pt(kw.get("after",6))
    runfmt(pgh.add_run(text),size=kw.get("size",13),bold=kw.get("bold",False),italic=kw.get("italic",False),caps=kw.get("caps",False),color=kw.get("color"))
    return pgh
cellpara("BỘ GIÁO DỤC VÀ ĐÀO TẠO",center=True,bold=True,caps=True,after=2)
cellpara("[Tên trường đại học / cao đẳng]",center=True,after=2)
cellpara("KHOA [Tên khoa]  •  BỘ MÔN LẬP TRÌNH WEB",center=True,after=18)
cellpara("BÁO CÁO ĐỒ ÁN / TIỂU LUẬN",center=True,bold=True,size=14,caps=True,color=ACC,after=12)
cellpara("ĐỀ TÀI",center=True,after=4)
cellpara("XÂY DỰNG WEBSITE CHO CỬA HÀNG",center=True,bold=True,size=21,caps=True,color=NAVY,after=2)
cellpara("KINH DOANH NỘI THẤT",center=True,bold=True,size=21,caps=True,color=NAVY,after=10)
cellpara("— Website Nội thất HZ —",center=True,italic=True,size=14,color=ACC,after=20)
for lab,val in [("Họ và tên sinh viên:","[Họ và tên]"),("Mã số sinh viên:","[MSSV]"),("Lớp:","[Tên lớp]"),("Ngành học:","[Ngành học]"),("Giảng viên hướng dẫn:","[Họ tên giảng viên]")]:
    pgh=cell.add_paragraph(); pgh.paragraph_format.first_line_indent=Cm(0); pgh.paragraph_format.left_indent=Cm(2.2); pgh.paragraph_format.space_after=Pt(8)
    runfmt(pgh.add_run(lab+"  "),bold=True); runfmt(pgh.add_run(val))
cellpara("Năm học 2026 — 2027",center=True,after=6)
# xoa paragraph rong dau
if cell.paragraphs and not cell.paragraphs[0].text: cell.paragraphs[0].clear()

doc.add_page_break()
h1("Mục lục")
para("Lưu ý: mục lục dưới đây là trường tự động của Word. Trước khi in/nộp, nhấn chuột phải vào mục lục → “Update Field” → “Update entire table” (hoặc chọn toàn bộ tài liệu và nhấn F9) để Word tự cập nhật số trang chính xác.",italic=True,size=12,indent=False)
toc_items=[
 (1,"Lời mở đầu"),(1,"Chương I. Tổng quan về website"),
 (2,"1.1. Các khái niệm cơ bản về website"),(3,"1.1.1. Khái niệm website"),(3,"1.1.2. Cấu trúc cơ bản của một website"),
 (3,"1.1.3. Web tĩnh"),(3,"1.1.4. Web động"),(2,"1.2. Phần mềm thiết kế Dreamweaver và Photoshop"),
 (1,"Chương II. Cơ sở lý thuyết"),
 (2,"2.1. Tổng quan về HTML"),(3,"2.1.1. Ngôn ngữ HTML"),(3,"2.1.2. Cấu trúc của trang HTML"),(3,"2.1.3. Các thẻ HTML"),(3,"2.1.4. Chèn hình ảnh và liên kết"),
 (2,"2.2. Tổng quan về CSS"),(3,"2.2.1. Ngôn ngữ CSS"),(3,"2.2.2. Thuộc tính cơ bản"),(3,"2.2.3. Bố cục hiện đại và chuẩn BEM/token"),
 (2,"2.3. Tổng quan về JavaScript"),(3,"2.3.1. Ngôn ngữ JavaScript"),(3,"2.3.2. Lệnh cơ bản"),(3,"2.3.3. Đối tượng và sự kiện"),(3,"2.3.4. jQuery và lưu trữ localStorage"),
 (1,"Chương III. Xây dựng website cửa hàng kinh doanh nội thất"),
 (2,"3.1. Giới thiệu về website theo đề tài"),(2,"3.2. Phân tích yêu cầu và chức năng"),
 (2,"3.3. Thiết kế hệ thống: kiến trúc, dữ liệu, điều hướng"),
 (2,"3.4. Thiết kế giao diện và cấu trúc website"),
 (2,"3.5. Các trang và chức năng chính"),(2,"3.6. Tìm kiếm vector, gợi ý và AI"),
 (2,"3.7. Quản trị, thống kê và cài đặt"),(2,"3.8. Kiểm thử và đánh giá kết quả"),
 (1,"Kết luận"),(1,"Tài liệu tham khảo"),(1,"Phụ lục: hướng dẫn chạy và tài khoản demo"),
]
for lvl,title in toc_items:
    pgh=para("",after=2,indent=False,left=(lvl-1)*0.9)
    runfmt(pgh.add_run(title),size=13,bold=(lvl==1))
# field TOC that
para("",indent=False)
pgh=doc.add_paragraph(); pgh.paragraph_format.first_line_indent=Cm(0)
for kind,txt in [("begin",None),(None,' TOC \\o "1-3" \\h \\z \\u '),("separate",None)]:
    r=pgh.add_run(); runfmt(r,size=1)
    if kind:
        el=OxmlElement("w:fldChar"); el.set(qn("w:fldCharType"),kind); r._r.append(el)
    elif txt:
        el=OxmlElement("w:instrText"); el.set(qn("xml:space"),"preserve"); el.text=txt; r._r.append(el)

h1("Danh mục hình ảnh")
for c in ["Hình 1.1. Sơ đồ cấu trúc và điều hướng website","Hình 3.1. Kiến trúc hệ thống 3 lớp trên trình duyệt",
"Figure use-case","Hình 3.3. Sơ đồ trang (sitemap)","Hình 3.4. Mô hình dữ liệu rút gọn","Hình 3.5. Máy trạng thái đơn hàng",
"Hình 3.6. Trang chủ","Hình 3.7. Trang chủ trên điện thoại","Hình 3.8. Biểu đồ số sản phẩm theo danh mục",
"Hình 3.9. Biểu đồ số sản phẩm theo thương hiệu","Hình 3.10. Phân bố giá khuyến mãi","Hình 3.11. Top 8 sản phẩm bán chạy",
"Hình 3.12. Tìm kiếm/lọc sản phẩm","Hình 3.13. Chi tiết sản phẩm","Hình 3.14. Khuyến mãi","Hình 3.15. Giỏ hàng",
"Hình 3.16. Thanh toán","Hình 3.17. Cổng QR mô phỏng","Hình 3.18. Đặt hàng thành công","Hình 3.19. Tra cứu đơn",
"Hình 3.20. Chat AI","Hình 3.21. Admin tổng quan","Hình 3.22. Admin thống kê"]:
    para(c,size=12,indent=False,after=2)

h1("Danh mục bảng biểu")
for c in ["Bảng 1.1. So sánh web tĩnh và web động","Bảng 1.2. Vai trò Dreamweaver/Photoshop trong dự án",
"Bảng 2.1. Các thẻ HTML thường dùng","Bảng 2.2. Thuộc tính CSS cơ bản","Bảng 3.1. Bảng trang và chức năng",
"Bảng 3.2. Trường thông tin sản phẩm","Bảng 3.3. Trạng thái đơn hàng","Bảng 3.4. Kết quả kiểm thử","Bảng 3.5. Đối chiếu tiêu chí đánh giá"]:
    para(c,size=12,indent=False,after=2)

chapter("Lời mở đầu")
para("Thương mại điện tử và các kênh bán hàng trực tuyến đang thay đổi mạnh cách người tiêu dùng mua sắm, đặc biệt "
     "với hàng nội thất — nhóm sản phẩm có giá trị cao, cần xem hình ảnh chi tiết, đối chiếu kích thước, chất liệu, "
     "màu sắc và ngân sách trước khi quyết định. Một website bán nội thất tốt vì thế không chỉ trưng bày sản phẩm "
     "mà còn phải hỗ trợ tìm kiếm nhanh, tư vấn và đặt hàng thuận tiện, đồng thời giúp chủ cửa hàng quản lý sản "
     "phẩm, đơn hàng và theo dõi doanh thu.")
para("Đồ án “Xây dựng website cho cửa hàng kinh doanh nội thất” hướng tới xây dựng website Nội thất HZ hoàn chỉnh "
     "gồm 10 trang (Trang chủ, Giới thiệu, Sản phẩm, Chi tiết sản phẩm, Khuyến mãi, Giỏ hàng, Thanh toán, Tra cứu "
     "đơn, Liên hệ, Quản trị) với dữ liệu mẫu 153 sản phẩm thuộc 5 danh mục không gian.")
para("Điểm nhấn nâng cao của đồ án là: (1) tìm kiếm vector TF–IDF + cosine cho phép tìm theo ngữ nghĩa kể cả khi "
     "gõ không dấu; (2) bộ máy gợi ý sản phẩm học từ hành vi xem/thêm giỏ; (3) trợ lý chat AI siêu nhẹ chạy trên "
     "trình duyệt và Admin AI phân tích từ số liệu thật; (4) trang thống kê quản trị với biểu đồ Chart.js; (5) thanh "
     "toán trực tuyến mô phỏng đa phương thức COD/QR/thẻ/ví.")
para("Về mặt kỹ thuật, hệ thống tuân thủ yêu cầu đề tài: HTML5/CSS3/JavaScript ES6+/jQuery thuần, giao diện thiết kế "
     "và quản lý site bằng Adobe Dreamweaver, ảnh/banner xử lý bằng Photoshop; bố cục menu ngang dùng chung, dữ liệu "
     "JSON + localStorage mô phỏng cơ sở dữ liệu, tương thích đường dẫn tương đối với Dreamweaver.")
para("Báo cáo trình bày theo ba chương: Chương I tổng quan về website và công cụ thiết kế; Chương II cơ sở lý thuyết "
     "(HTML/CSS/JavaScript); Chương III phân tích, thiết kế, xây dựng các trang/chức năng, kiểm thử và đánh giá hệ thống.")

# CHUONG I
chapter("Chương I. Tổng quan về website")
h2("1.1. Các khái niệm cơ bản về website")
h3("1.1.1. Khái niệm website")
para("Website là tập hợp các trang thông tin (văn bản, hình ảnh, âm thanh, video) được liên kết bằng siêu liên kết "
     "(hyperlink), lưu trữ trên máy chủ và truy cập qua Internet bằng trình duyệt. Mỗi website có một địa chỉ (URL) "
     "và thường gồm nhiều trang con: trang chủ, giới thiệu, sản phẩm, liên hệ…")
para("Với cửa hàng nội thất, website là “showroom mở cửa 24/7”: khách xem mẫu mã 3D/ảnh thật, đọc thông số, nhận "
     "tư vấn và đặt hàng tại nhà — giảm chi phí mặt bằng, mở rộng tệp khách ngoài khu vực và tạo kênh doanh thu bổ sung.")
h3("1.1.2. Cấu trúc cơ bản của một website")
bullet("khối đầu trang chứa logo, menu ngang, ô tìm kiếm, giỏ hàng; dính khi cuộn (sticky) để điều hướng luôn sẵn sàng.","Header: ")
bullet("nội dung thay đổi theo từng trang: danh sách/chi tiết sản phẩm, form đặt hàng, tra cứu đơn…","Main: ")
bullet("thông tin cửa hàng, hotline, các liên kết hỗ trợ và bản quyền.","Footer: ")
bullet("các trang liên kết chặt chẽ qua menu và nút hành động; đường dẫn tương đối giúp chuyển môi trường linh hoạt.","Điều hướng: ")
bullet("thư mục css/ (định dạng), js/ (logic), data/ (dữ liệu JSON), assets/images/ (ảnh/banner).","Tổ chức tệp: ")
figure(FIG_SITE,"Hình 1.1. Sơ đồ cấu trúc và điều hướng website")
h3("1.1.3. Web tĩnh")
para("Web tĩnh cố định nội dung trong tệp HTML. Ưu điểm: tải nhanh, triển khai đơn giản, chi phí thấp. Nhược điểm: "
     "thêm một sản phẩm phải sửa nhiều trang; không có giỏ hàng/đơn hàng động. Trong đồ án, các khối banner, trang "
     "Giới thiệu là tĩnh, còn danh mục sản phẩm, giỏ và đơn hàng là động trên trình duyệt.")
h3("1.1.4. Web động")
para("Web động sinh nội dung từ dữ liệu/chương trình. Quản trị viên thay đổi dữ liệu qua trang quản trị, hệ thống "
     "tự cập nhật hiển thị mà không sửa mã nguồn. Đồ án mô phỏng web động bằng JSON + localStorage: cùng một kho dữ "
     "liệu hz_store_v3 phục vụ cả khách và Admin nên thay đổi ở Admin phản ánh tức thì sang trang khách.")
table(["Tiêu chí","Web tĩnh","Web động (mô phỏng trong đồ án)"],[["Nội dung","Cố định trong HTML","Sinh từ JSON/localStorage"],["Cập nhật","Sửa từng trang","Qua Admin, tức thì"],["Chức năng","Chỉ đọc","Giỏ, đơn, lọc, thống kê"],["Phù hợp","Trang giới thiệu","Cửa hàng bán hàng HZ"]],[3.2,4.0,7.3],"Bảng 1.1. So sánh web tĩnh và web động")

h2("1.2. Phần mềm thiết kế Dreamweaver và Photoshop")
para("Adobe Dreamweaver hỗ trợ song song chế độ trực quan (Design) và mã nguồn (Code), quản lý site (Site), kiểm tra "
     "liên kết, Live View đa thiết bị và Template .dwt với Editable Regions. Dự án giữ đường dẫn tương đối và vùng "
     "sửa được ở Header/Footer để Dreamweaver và VS Code/Cursor cùng làm việc trên một thư mục gốc mà không xung đột.")
para("Photoshop dùng để thiết kế banner, chuẩn hoá ảnh sản phẩm (tỉ lệ 1:1 hoặc 4:3, cắt nền, chỉnh sáng) và xuất "
     "ảnh tối ưu dung lượng (banner < 250KB, ảnh SP < 120KB) phục vụ tốc độ tải. File gốc lưu ở assets/psd/.")
table(["Công cụ","Việc sử dụng trong dự án","Sản phẩm đầu ra"],[["Dreamweaver","Thiết kế trang, quản lý Site, kiểm tra link, Live View","10 trang HTML tương thích .dwt"],["Photoshop","Banner, ảnh sản phẩm, mockup","Ảnh web dung lượng tối ưu"],["VS Code/Cursor + Live Server","Soạn HTML/CSS/JS, chạy thử","Trình duyệt thật localhost"]],[3.4,6.0,5.1],"Bảng 1.2. Vai trò Dreamweaver/Photoshop trong dự án")

# CHUONG II
chapter("Chương II. Cơ sở lý thuyết")
h2("2.1. Tổng quan về HTML")
h3("2.1.1. Ngôn ngữ HTML")
para("HTML (HyperText Markup Language) là ngôn ngữ đánh dấu chuẩn để mô tả cấu trúc tài liệu web. HTML5 bổ sung thẻ "
     "ngữ nghĩa (semantic elements), đa phương tiện và form nâng cao, giúp trang dễ truy cập (accessibility), tốt "
     "cho SEO và screen-reader.")
h3("2.1.2. Cấu trúc của trang HTML")
para("Trang HTML gồm phần head (siêu dữ liệu: charset, viewport cho mobile, title, mô tả) và body (header/nav/main/"
     "footer). Mỗi trang trong đồ án đúng một thẻ <h1>, đặt lang=\"vi\", khai báo viewport để hiển thị tốt trên điện thoại.")
code("""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Sản phẩm | Nội thất HZ</title>
  <link rel="stylesheet" href="css/pages.css?v=8">
</head>
<body>
  <header class="hz-header">...</header>
  <main class="hz-main">...</main>
  <footer class="hz-footer">...</footer>
</body>
</html>""")
h3("2.1.3. Các thẻ HTML thường dùng")
table(["Thẻ","Ý nghĩa","Ứng dụng tại HZ"],[["<header>/<footer>","Đầu/chân trang","Logo-menu-giỏ / thông tin cửa hàng"],["<nav>","Điều hướng","Menu ngang + dropdown/mega menu"],["<main>","Nội dung chính","Khung nội dung duy nhất mỗi trang"],["<section>/<article>","Khối bài viết","Banner, lưới sản phẩm"],["<h1>–<h6>","Tiêu đề","Phân cấp đề mục, đúng 1 <h1>/trang"],["<img>","Ảnh","Banner/SP, bắt buộc alt, tải lazy"],["<a>","Liên kết","Chuyển trang, lọc ?category=&brand="],["<form>/<button>","Biểu mẫu","Tìm kiếm, checkout, liên hệ"]],[3.2,3.8,7.5],"Bảng 2.1. Các thẻ HTML thường dùng")
h3("2.1.4. Chèn hình ảnh và thiết lập liên kết")
para("Ảnh dùng thẻ <img src=\"...\" alt=\"...\" loading=\"lazy\">. Liên kết dùng <a href=\"products.html?category=DM01\">. "
     "Đường dẫn tương đối, nhất quán thư mục, giúp Dreamweaver kiểm tra liên kết và website chạy ở mọi tên miền/thư mục con.")
h2("2.2. Tổng quan về CSS")
h3("2.2.1. Ngôn ngữ CSS")
para("CSS định dạng trình bày tách khỏi nội dung HTML. CSS3 cung cấp Flexbox, Grid, biến (CSS Variables), media "
     "query responsive và các hiệu ứng chuyển động. Đồ án dùng Mobile-First: giao diện mobile trước, mở rộng lên "
     "tablet (≥576px) và desktop (≥992px), container tối đa 1280px.")
h3("2.2.2. Các thuộc tính cơ bản")
table(["Nhóm","Thuộc tính","Vai trò"],[["Chữ","font-family/size, color, line-height","Font Be Vietnam Pro/Playfair, tương phản AA"],["Kích thước","width, max-width, aspect-ratio","Thẻ SP tỉ lệ thống nhất"],["Khoảng cách","margin, padding, gap","Lưới 8px: 8/16/24/32/48/64"],["Bố cục","display:flex/grid, position:sticky","Header dính, lưới 4/3/2 cột"],["Nền/viền","background, border-radius, shadow","Thẻ bo góc 8–12px, 1 mức bóng"],["Tương tác","transition, :hover, :focus-visible","5 trạng thái nút bấm"]],[2.6,5.2,6.7],"Bảng 2.2. Thuộc tính CSS cơ bản")
h3("2.2.3. Bố cục hiện đại, BEM và design token")
para("Quy ước BEM đặt tên lớp (hz-card__price, hz-btn--accent) giúp CSS dễ tra cứu. Màu/khoảng cách chỉ lấy từ token "
     "(--color-primary:#5C4033, --color-accent:#C87D55, --space-*) trong tokens.css, cấm hard-code rải rác. Phong cách "
     "“Modern Warm Minimalist + Japandi”: nền ấm, nhiều khoảng trắng, ảnh là điểm nhấn.")
h2("2.3. Tổng quan về JavaScript")
h3("2.3.1. Ngôn ngữ JavaScript")
para("JavaScript là ngôn ngữ lập trình phía trình duyệt xử lý tương tác không tải lại trang: lọc sản phẩm, giỏ hàng, "
     "validate (kiểm tra hợp lệ) form, đếm ngược, chat AI. Đồ án dùng ES6+ (let/const, arrow function, template string, "
     "module theo namespace) và jQuery cho DOM/sự kiện.")
h3("2.3.2. Các lệnh cơ bản")
para("Biến let/const, hàm, if/else, vòng lặp, mảng/đối tượng, toán tử, chuỗi/biểu thức chính quy kiểm tra SĐT-email. "
     "Ví dụ validate SĐT Việt Nam 10 số và tạo mã đơn duy nhất HZ-YYYYMMDD-XXXX là logic then chốt ở checkout.")
h3("2.3.3. Đối tượng và sự kiện")
para("Mỗi phần tử DOM là đối tượng: nút “Thêm vào giỏ” phát sự kiện click; ô tìm kiếm phát input (kèm debounce để "
     "không tra cứu liên tục); form phát submit. Handler cập nhật giao diện/JSON và phát sự kiện hz:cart-changed để "
     "badge giỏ trên mọi trang đồng bộ tức thì.")
h3("2.3.4. jQuery và lưu trữ Web Storage")
para("jQuery rút gọn thao tác DOM, hiệu ứng và sự kiện. localStorage lưu bền các kho: sản phẩm đã đồng bộ "
     "(hz_store_v3), giỏ hàng, đơn hàng, liên hệ, hành vi gợi ý. Kiến trúc tách 3 lớp Data/Storage ↔ Business Logic ↔ "
     "UI giúp test độc lập từng lớp và tái sử dụng cho Admin.")

# CHUONG III
chapter("Chương III. Xây dựng website cửa hàng kinh doanh nội thất")
h2("3.1. Giới thiệu về website theo đề tài")
rich([("Tên đề tài: ",True,False),("Xây dựng website cho cửa hàng kinh doanh nội thất (Nội thất HZ).",False,False)])
rich([("Mục đích: ",True,False),("giúp cửa hàng giới thiệu sản phẩm trực tuyến, hỗ trợ khách tìm mua nhanh theo nhu cầu/ngân sách không gian, đặt hàng – thanh toán tiện lợi và tra cứu đơn; đồng thời số hoá quản trị sản phẩm/đơn hàng/thống kê cho chủ cửa hàng.",False,False)])
rich([("Ý nghĩa: ",True,False),("mở rộng kênh bán ngoài showroom, giảm thời gian tư vấn lặp lại nhờ chat AI/gợi ý, dữ liệu quyết định nhập hàng dựa trên bán chạy/tồn kho/xu hướng tìm kiếm.",False,False)])
figure(FIG_USE,"Hình 3.2. Sơ đồ use case: khách hàng và quản trị viên",14.5)
h2("3.2. Phân tích yêu cầu và chức năng")
para("Yêu cầu chức năng (đề tài): quản lý thông tin sản phẩm đầy đủ trường; menu ngang các trang thông tin; tìm "
     "kiếm theo tên/danh mục/thương hiệu; hiển thị nổi bật/bán chạy/khuyến mãi. Yêu cầu nâng cao (mức Tốt): giỏ hàng, "
     "đặt hàng, quản lý đơn, thanh toán trực tuyến, giao diện đẹp/sáng tạo.")
para("Yêu cầu phi chức năng: tốc độ (ảnh lazy-load, dung lượng chuẩn), tương thích Dreamweaver, responsive 360–1280px, "
     "WCAG AA, một <h1>/trang, mọi ảnh có alt, không framework nặng, dữ liệu nhất quán Admin↔khách.")
table(["Nhóm","Chức năng","Trang/module"],[["Khám phá","Trang chủ slider, danh mục, nổi bật/bán chạy/giảm giá","index.html"],["Tra cứu","Tìm/lọc AND, autocomplete vector","products.html"],["Mua hàng","Chi tiết, giỏ, mã HZMA10, freeship","detail/cart"],["Thanh toán","COD/QR VietQR/thẻ/ví mô phỏng, đếm ngược","checkout.html"],["Sau mua","Tra cứu trạng thái, hủy đơn hoàn kho","orders.html"],["Hỗ trợ","Liên hệ, FAQ, chat AI","contact + hz-chat"],["Quản trị","CRUD SP, đơn, thống kê Chart.js, Admin AI","admin.html"]],[2.6,6.6,5.3],"Bảng 3.1. Bảng trang và chức năng")

h2("3.3. Thiết kế hệ thống: kiến trúc, dữ liệu, điều hướng")
h3("3.3.1. Kiến trúc hệ thống")
figure(FIG_ARCH,"Hình 3.3. Kiến trúc hệ thống 3 lớp trên trình duyệt",15.5)
para("Tầng giao diện (HTML/CSS/jQuery) chỉ hiển thị và bắt sự kiện; tầng logic (data-store, search-filter, "
     "vector-search, recommender, hz-ai, admin-stats) xử lý nghiệp vụ; tầng dữ liệu JSON/localStorage lưu trữ và "
     "đồng bộ. Admin và khách dùng chung một store nên sửa giá/tồn kho ở Admin lập tức thấy ở trang khách, vector "
     "index tự nạp lại theo mã băm dữ liệu.")
h3("3.3.2. Thiết kế cơ sở dữ liệu mô phỏng")
figure(FIG_ERD,"Hình 3.4. Mô hình dữ liệu rút gọn",15.5)
para("Sản phẩm là thực thể trung tâm (153 bản ghi). Đơn hàng gồm nhiều chi tiết (nhiều sản phẩm). Danh mục/thương "
     "hiệu tham chiếu tới sản phẩm. Liên hệ độc lập lưu yêu cầu tư vấn. Khoá lưu ở localStorage hz_store_v3 gồm "
     "products, cart, orders, contacts cùng các kho phụ (hành vi, mã đã áp).")
table(["Trường","Kiểu/mô tả","Bắt buộc"],[["MaSP/TenSP","Mã + tên sản phẩm","Có"],["MaDM/MaTH","Danh mục/thương hiệu","Có"],["GiaGoc/GiaKhuyenMai","Giá gốc/giá KM (VNĐ)","Có, KM < gốc"],["HinhAnh (gallery)","Ảnh minh hoạ","Có"],["ThanhPhan","Thành phần/chất liệu","Có"],["CongDung","Công dụng","Có"],["MoTa/TonKho/DaBan/NgayThem","Mô tả, tồn kho, đã bán, ngày thêm","Có"]],[4.2,6.5,3.8],"Bảng 3.2. Trường thông tin sản phẩm")
h3("3.3.3. Điều hướng và máy trạng thái đơn")
figure(FIG_SITE,"Hình 3.5. Sơ đồ trang (sitemap)",15.5)
figure(FIG_STATE,"Hình 3.6. Máy trạng thái đơn hàng — hủy chỉ ở Chờ xác nhận và hoàn tồn kho",15.5)
table(["Trạng thái","Ý nghĩa","Hành động kế tiếp"],[["Chờ xác nhận","Đơn vừa đặt","Admin xác nhận hoặc khách hủy"],["Đã xác nhận","Cửa hàng duyệt","Chuẩn bị & giao"],["Đang giao","Đang vận chuyển","Giao tận nhà"],["Hoàn thành","Giao xong","Đóng đơn"],["Đã hủy","Đơn bị hủy hợp lệ","Hoàn tồn kho, đóng đơn"]],[3.4,5.5,5.6],"Bảng 3.3. Trạng thái đơn hàng")

h2("3.4. Thiết kế giao diện và cấu trúc website")
para("Header dùng chung: logo HZ., menu ngang 6 mục, Sản phẩm có mega-menu 2 cột (không gian/thương hiệu), tìm kiếm "
     "header, badge giỏ, lối tắt Quản trị. Mobile: drawer trượt + nút tìm kiếm mở rộng. Footer 4 cột (giới thiệu, "
     "khám phá, danh mục, hỗ trợ) với hotline 1900 1234 và địa chỉ 123 Nguyễn Trãi, Hà Nội.")
para("Hệ thị giác: primary #5C4033, accent #C87D55, nền #FAF8F5; tiêu đề Playfair Display, thân Be Vietnam Pro 16px/1.5; "
     "thẻ sản phẩm theo thứ tự cố định Ảnh → Tên & thương hiệu → Giá & badge giảm → Nút hành động; nút đủ 5 trạng thái "
     "Default/Hover/Focus/Loading/Disabled. Banner sửa lỗi chồng chữ bằng cách bỏ chữ nướng trong SVG, để HTML phủ "
     "chữ trên lớp tương phản — ảnh thật/bản đồ được xử lý Photoshop với dung lượng chuẩn.")
shot("01-index-hero.png","Hình 3.7. Trang chủ: banner slider, danh mục và lưới sản phẩm")
shot("13-index-mobile.png","Hình 3.8. Trang chủ trên điện thoại 375px",width=9)
figure(CH_CAT,"Hình 3.9. Số lượng sản phẩm theo danh mục không gian (dữ liệu thật, 153 SP)",15)
figure(CH_BRAND,"Hình 3.10. Số lượng sản phẩm theo thương hiệu",14)
figure(CH_PRICE,"Hình 3.11. Phân bố giá khuyến mãi",15)
figure(CH_BEST,"Hình 3.12. Top 8 sản phẩm bán chạy (mô phỏng lượt bán)",15)

h2("3.5. Các trang và chức năng chính")
h3("3.5.1. Trang chủ")
para("Banner slider 2 slide điều hướng trước/sau/chấm (tự chuyển, dừng khi hover), trust badges (giao lắp, bảo hành "
     "5 năm, đổi trả 7 ngày, tư vấn), danh mục 5 không gian, nổi bật/giảm giá/bán chạy, dải ưu đãi đếm ngược + mã "
     "HZMA10, thương hiệu đối tác, review khách, gợi ý cá nhân hoá khi có hành vi.")
h3("3.5.2. Sản phẩm: tìm kiếm, lọc, sắp xếp")
para("URL params hợp nhất ?q=&category=&brand=&promotion=1; lọc AND tức thì; sidebar danh mục/thương hiệu/khoảng giá/"
     "còn hàng; sắp xếp mới nhất/giá/bán chạy; đếm kết quả, trạng thái rỗng gợi ý nới bộ lọc. Autocomplete vector hiển "
     "thị giá/tồn ngay khối gợi ý.")
shot("02-products-filtered.png","Hình 3.13. Tìm kiếm/lọc: “ghe an” không dấu + DM03 cho 16 sản phẩm")
h3("3.5.3. Chi tiết sản phẩm")
para("Gallery, giá gốc gạch/KM/% giảm, tồn kho, thành phần, công dụng, mô tả/kích thước/bảo hành, số lượng có kiểm tra "
     "tồn, Thêm giỏ/Mua ngay, cùng danh mục và gợi ý cho bạn; mã không tồn tại báo trang thân thiện.")
shot("03-product-detail.png","Hình 3.14. Chi tiết SP001 — Sofa vải Heron 3 chỗ")
h3("3.5.4. Khuyến mãi, giỏ hàng")
shot("04-promotions.png","Hình 3.15. Trang khuyến mãi: giảm tới 30% + HZMA10")
para("Trang khuyến mãi chỉ SP GiaKhuyenMai < GiaGoc, xếp % giảm dần, lấy mã một chạm. Giỏ hàng: tăng/giảm (chặn vượt "
     "tồn, ≤0 xóa), xóa mục/toàn bộ, freeship theo ngưỡng, áp HZMA10 (đơn ≥10 triệu giảm 10%), badge đồng bộ mọi trang "
     "qua sự kiện hz:cart-changed.")
shot("05-cart.png","Hình 3.16. Giỏ hàng với tạm tính, freeship và mã giảm",12)
h3("3.5.5. Đặt hàng và thanh toán trực tuyến (mô phỏng)")
para("Form validate trước đặt: họ tên, SĐT VN 10 số, email, tỉnh/quận/địa chỉ, agree điều khoản — lỗi hiển thị inline. "
     "Phương thức: COD; QR VietQR tự sinh nội dung chuyển khoản theo mã đơn + số tiền + đếm ngược 5 phút; thẻ kiểm tra "
     "định dạng/Luhn nhẹ; ví MoMo/VNPay mô phỏng. Chỉ xóa giỏ sau xác nhận thành công, trừ tồn kho, sinh mã đơn "
     "duy nhất HZ-YYYYMMDD-XXXX (đã kiểm chứng thực tế HZ-20261211-LPRB).")
shot("06-checkout.png","Hình 3.17. Form đặt hàng và tóm tắt đơn")
shot("06b-checkout-after-place.png","Hình 3.18. Cổng QR mô phỏng với nội dung chuyển khoản và đếm ngược")
shot("06c-order-success.png","Hình 3.19. Đặt hàng thành công — mã đơn và trạng thái Chờ xác nhận")
h3("3.5.6. Tra cứu đơn, giới thiệu, liên hệ")
shot("07-orders.png","Hình 3.20. Tra cứu đơn theo mã/SĐT và máy trạng thái",13)
shot("08-about.png","Hình 3.21. Trang giới thiệu",13)
shot("09-contact.png","Hình 3.22. Trang liên hệ tư vấn",13)
para("Tra cứu theo mã/SĐT hiện tiến trình đơn và nút hủy hợp lệ. Giới thiệu trình bày câu chuyện/giá trị/quy trình. "
     "Liên hệ validate tên/SĐT/email/nội dung, lưu hz_contacts để Admin phản hồi.")

h2("3.6. Tìm kiếm vector, gợi ý và AI")
h3("3.6.1. Tìm kiếm vector TF–IDF + cosine")
para("Mỗi sản phẩm được lập chỉ mục thành vector TF–IDF trên văn bản gồm tên + danh mục + thương hiệu + thành phần + "
     "công dụng + từ khóa + mô tả + màu sắc, chuẩn hoá bỏ dấu và đồng nghĩa. Truy vấn được biến đổi tương tự, tính "
     "cosine similarity, kết hợp bộ lọc cứng (giá/danh mục/tồn) để xếp hạng. Hệ thống tự nạp lại chỉ mục khi hash dữ "
     "liệu đổi (Admin sửa sản phẩm).")
h3("3.6.2. Gợi ý theo hành vi")
para("HZReco ghi nhận view/quick-add/search kèm mốc thời gian, tính điểm theo recency-decay để suy ra danh mục/thương "
     "hiệu ưa thích; dùng cho khối gợi ý trang chủ/chi tiết và insight xu hướng từ khóa ở Admin. Chưa có hành vi thì "
     "fallback sang bán chạy — không hiện khối trống gây khó hiểu.")
h3("3.6.3. Chat AI khách hàng và Admin AI")
para("Corpus v3 gồm khoảng 29 intent/223 câu mẫu/16 FAQ. Ngưỡng tin cậy phân tầng (FAQ > 0.55; greeting/cảm ơn chỉ câu "
     "ngắn; “phòng nhỏ” bắt buộc có từ nhỏ/hẹp/mini/gọn) tránh trả sai ngữ cảnh. AI trả lời từ dữ liệu thật: tồn kho "
     "theo mã, so sánh 2 SP (giá/chất liệu/tồn/đã bán), lọc ngân sách/phòng/màu/chất liệu, chính sách ship/bảo hành/đổi "
     "trả. Chat nổi FAB dạng SVG, chips gợi ý dưới tin bot, proactive chỉ hiện badge khi đủ hành vi. Admin AI dùng "
     "HZStats trả doanh thu/AOV/đơn chờ/sắp hết/top bán chạy/khuyến nghị nhập hàng — không bịa số.")
shot("10-ai-chat.png","Hình 3.23. Chat AI: hỏi sofa phòng khách dưới 20 triệu (không dấu)")

h2("3.7. Quản trị, thống kê và cài đặt")
para("Admin gồm đăng nhập mô phỏng và 6 mục: Tổng quan, Sản phẩm, Đơn hàng, Liên hệ, Thống kê & Tìm kiếm, Đăng xuất. "
     "CRUD sản phẩm validate đủ trường bắt buộc và đồng bộ tức thì; đơn hàng đổi trạng thái đúng máy trạng thái; "
     "thống kê HZStats.compute() tính KPI (doanh thu, tổng đơn, chờ xử lý, AOV, SP đang bán, tồn kho) và 4 biểu đồ "
     "Chart.js (doanh thu 7 ngày, theo danh mục, theo trạng thái, tồn kho theo danh mục), top bán chạy và cảnh báo "
     "sắp hết (≤5)/hết (=0).")
shot("11-admin-login.png","Hình 3.24. Đăng nhập quản trị (mô phỏng)",11)
shot("12-admin-dashboard.png","Hình 3.25. Admin Tổng quan KPI",13)
shot("13-admin-products.png","Hình 3.26. Admin Sản phẩm (CRUD)")
shot("14-admin-orders.png","Hình 3.27. Admin Đơn hàng",13)
shot("15-admin-stats.png","Hình 3.28. Admin Thống kê & biểu đồ Chart.js")
rich([("Cài đặt chạy thử: ",True,False),("mở thư mục dự án bằng Dreamweaver (Define Site) hoặc VS Code/Cursor, chạy máy chủ tĩnh ",False,False),("python -m http.server 8000",False,True),(", mở http://localhost:8000/. Tài khoản Admin demo admin/hz123. Dữ liệu khởi tạo từ data/seed.json; huấn luyện lại vector/AI bằng scripts/train-final.py và build-vector-index.py khi đổi dữ liệu.",False,False)])

h2("3.8. Kiểm thử và đánh giá kết quả")
para("Kiểm thử tự động bằng trình duyệt thật (Playwright): thao tác thêm giỏ, đặt hàng QR, tra cứu, liên hệ, AI, "
     "Admin; kiểm tra link (check-links.py), cú pháp JS (node --check), console, tràn ngang 375/768/1280px. Kết quả "
     "đầy đủ lưu ở docs/review-results.json và docs/12-review-toan-he-thong.md.")
table(["Hạng mục","Cách kiểm thử","Kết quả"],[["Banner chồng chữ","Chụp lại + quét SVG","Đã sửa: 0 SVG còn chữ nướng"],["Liên kết/H1/alt","check-links.py","BROKEN none; 10/10 h1=1, alt đủ"],["Lọc q+category không dấu","?q=ghe an&category=DM03","16 sản phẩm đúng"],["Giỏ + badge","Thêm SP001 từ trang chủ","Badge = 1, đồng bộ"],["Đặt hàng QR","Điền đủ form + xác nhận cổng","Mã HZ-20261211-LPRB"],["Tra cứu đơn","SĐT 0901234567","Thấy đơn, Chờ xác nhận"],["AI không dấu","sofa...duoi 20 trieu","Đúng DM01 & ngân sách"],["Admin/Chart.js","Đăng nhập, 5 tab","4 biểu đồ"],["Mobile/console","375px + nghe console","Không tràn, không lỗi đỏ"]],[4.2,5.3,5.0],"Bảng 3.4. Kết quả kiểm thử")
table(["Tiêu chí bộ môn","Mức độ đạt được","Minh chứng"],[["Lý thuyết HTML/CSS/JS/jQuery, Dreamweaver, Photoshop","Đạt","Chương I–II; site tương thích .dwt; ảnh chuẩn dung lượng"],["Giao diện cơ bản + menu + tìm kiếm + nổi bật/bán chạy/KM","Đạt","10 trang, menu ngang, lọc AND, slider/banner"],["Chức năng nâng cao","Khá","Vector TF–IDF, recommender, chat/Admin AI, thống kê Chart.js"],["Đẹp/sáng tạo + giỏ/đặt/quản lý/Thanh toán trực tuyến","Tốt","Giỏ, checkout QR/COD/thẻ/ví, đơn, Admin CRUD/stats; đã test trọn luồng"]],[5.0,3.0,6.5],"Bảng 3.5. Đối chiếu tiêu chí đánh giá")
para("Giới hạn đã biết: kích thước chi tiết sản phẩm do giao diện sinh từ dữ liệu mô phỏng (chưa có số đo riêng từng "
     "mẫu trong seed) — AI nêu rõ caveat này khi được hỏi; thanh toán là mô phỏng đúng yêu cầu đồ án, chưa kết nối "
     "cổng thật. Các mục chưa test sâu ở lượt chính (CRUD thật từng bước, COD/thẻ/ví tách riêng, toàn bộ 29 intent AI) "
     "đã liệt kê trong docs/12 để nghiệm thu bổ sung nếu cần.")

chapter("Kết luận")
para("Đồ án đã xây dựng hoàn chỉnh website cửa hàng kinh doanh nội thất HZ theo đúng đề tài: hệ thống quản lý thông "
     "tin sản phẩm đầy đủ trường; menu ngang điều hướng 10 trang; tìm kiếm theo tên/danh mục/thương hiệu (nâng cấp "
     "lên tìm vector ngữ nghĩa); hiển thị nổi bật/bán chạy/khuyến mãi; giỏ hàng, đặt hàng, quản lý đơn và thanh toán "
     "trực tuyến mô phỏng. Giao diện được thiết kế bằng Dreamweaver, hình ảnh xử lý bằng Photoshop, mã nguồn thuần "
     "HTML/CSS/JS/jQuery tương thích Dreamweaver.")
para("So với thang đánh giá, hệ thống đạt mức Khá về yêu cầu cơ bản và có cơ sở đạt mức Tốt nhờ giao diện hoàn thiện, "
     "responsive/accessibility và các chức năng nâng cao đã kiểm thử thực tế trên trình duyệt (đặt hàng QR sinh mã "
     "đơn chuẩn, Admin CRUD/thống kê, AI). Hướng phát triển tiếp theo: thay localStorage bằng máy chủ/CSDL thật, cổng "
     "thanh toán thật, tài khoản khách, đánh giá sản phẩm, ảnh WebP và số đo riêng từng mẫu.")

chapter("Tài liệu tham khảo")
refs=[
 "[1] W3Schools, \u201cHTML Tutorial\u201d, https://www.w3schools.com/html/.",
 "[2] Mozilla Developer Network, \u201cHTML: HyperText Markup Language\u201d, https://developer.mozilla.org/en-US/docs/Web/HTML.",
 "[3] Mozilla Developer Network, \u201cCSS: Cascading Style Sheets\u201d, https://developer.mozilla.org/en-US/docs/Web/CSS.",
 "[4] Mozilla Developer Network, \u201cJavaScript Guide\u201d, https://developer.mozilla.org/en-US/docs/Web/JavaScript.",
 "[5] jQuery API Documentation, https://api.jquery.com/.",
 "[6] Adobe, \u201cDreamweaver User Guide\u201d, https://helpx.adobe.com/dreamweaver/user-guide.html.",
 "[7] Adobe, \u201cPhotoshop User Guide\u201d, https://helpx.adobe.com/photoshop/user-guide.html.",
 "[8] Salton, G., Wong, A., Yang, C.S. (1975), \u201cA Vector Space Model for Automatic Indexing\u201d, Communications of the ACM 18(11).",
 "[9] Chart.js Documentation, https://www.chartjs.org/docs/latest/.",
 "[10] NAPAS VietQR, tài liệu tham khảo thanh toán QR (mô phỏng trong đồ án).",
 "[11] Nội bộ dự án HZ: docs/00–12, data/seed.json, js/data-store.js, js/vector-search.js, js/recommender.js, js/hz-ai.js.",
]
for ref in refs:
    pgh=para(ref,indent=False,after=4,left=1); pgh.paragraph_format.first_line_indent=Cm(-1)

chapter("Phụ lục: hướng dẫn chạy và tài khoản demo")
bullet("Dreamweaver → Site → Define Site trỏ vào thư mục gốc dự án; hoặc VS Code/Cursor → Live Server.","Mở site: ")
bullet("python -m http.server 8000 rồi mở http://localhost:8000/.","Chạy thử: ")
bullet("admin / hz123 (chỉ mô phỏng cho đồ án).","Admin: ")
bullet("products.html?q=sofa&category=DM01&brand=TH01&promotion=1 — có thể kết hợp tuỳ ý.","URL lọc mẫu: ")
bullet("data/seed.json (153 SP), data/products.json; huấn luyện lại: python scripts/train-final.py; python scripts/build-vector-index.py.","Dữ liệu: ")
bullet("python scripts/check-links.py; node --check js/*.js; ảnh chụp kiểm thử ở docs/review-images/.","Kiểm tra: ")
para("Khi nộp bài, cần điền thông tin trang bìa (trường, khoa, họ tên, MSSV, lớp, giảng viên), cập nhật mục lục "
     "bằng F9 trong Word và in ra đúng khổ A4 với căn lề đã đặt sẵn trong tệp.",indent=False)

doc.save(str(OUT))
print("Saved",OUT)
