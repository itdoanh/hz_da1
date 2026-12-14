# -*- coding: utf-8 -*-
"""Sinh báo cáo đồ án DOCX chuẩn Việt Nam cho đề tài website Nội thất HZ.
Chạy: python bao-cao/scripts/build_report.py
Output: bao-cao/BaoCao_DoAn_XayDungWebsiteCuaHangNoiThatHZ.docx
Không sửa bất kỳ mã nguồn website nào.
"""
from pathlib import Path
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "bao-cao" / "BaoCao_DoAn_XayDungWebsiteCuaHangNoiThatHZ.docx"
IMG = ROOT / "docs" / "review-images"

doc = Document()

# ---------- Khai báo trang A4, căn lề chuẩn Việt Nam ----------
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21), Cm(29.7)
sec.top_margin, sec.bottom_margin = Cm(2.0), Cm(2.0)
sec.left_margin, sec.right_margin = Cm(3.0), Cm(2.0)
sec.header_distance, sec.footer_distance = Cm(1.2), Cm(1.2)
sec.different_first_page_header_footer = True  # bìa không số trang

def set_run(r, size=13, bold=False, italic=False, caps=False):
    r.font.name = "Times New Roman"
    r._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    r.font.size = Pt(size); r.bold = bold; r.italic = italic
    if caps: r.font.all_caps = True
    return r

# ---------- Style mặc định ----------
st = doc.styles["Normal"]
st.font.name = "Times New Roman"; st.font.size = Pt(13)
st.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
st.paragraph_format.line_spacing = 1.3
st.paragraph_format.space_after = Pt(6)
st.paragraph_format.first_line_indent = Cm(1)

for name, size, caps in [("Heading 1", 16, True), ("Heading 2", 14, False), ("Heading 3", 13, False)]:
    h = doc.styles[name]
    h.font.name = "Times New Roman"; h.font.size = Pt(size); h.bold = True
    if name == "Heading 1": h.font.color.rgb = RGBColor(0x1F, 0x1F, 0x1F)
    h.paragraph_format.first_line_indent = Cm(0)
    h.paragraph_format.space_before = Pt(14 if name == "Heading 1" else 10)
    h.paragraph_format.space_after = Pt(6)
    h.paragraph_format.keep_with_next = True

# Số trang ở chân (trừ trang bìa)
foot = sec.footer.paragraphs[0]
foot.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = foot.add_run(); set_run(r, 12)
fld = OxmlElement("w:fldChar"); fld.set(qn("w:fldCharType"), "begin")
r._r.append(fld)
r2 = foot.add_run(); set_run(r2, 12)
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
r2._r.append(instr)
r3 = foot.add_run(); set_run(r3, 12)
fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
r3._r.append(fld2)

# ---------- Hàm trợ giúp ----------
def p(text="", bold=False, italic=False, size=13, align=None, indent=True,
      space_after=6, caps=False, center=False):
    par = doc.add_paragraph()
    if center or align == "C": par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif align: par.alignment = align
    if not indent: par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_after = Pt(space_after)
    if text:
        set_run(par.add_run(text), size=size, bold=bold, italic=italic, caps=caps)
    return par

def rich(parts, align=None, indent=True, space_after=6, size=13):
    """parts: list (text, bold, italic)"""
    par = doc.add_paragraph()
    if align: par.alignment = align
    if not indent: par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_after = Pt(space_after)
    for t, b, i in parts:
        set_run(par.add_run(t), size=size, bold=b, italic=i)
    return par

def bullet(text, bold_lead=None):
    par = doc.add_paragraph(style="List Bullet")
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.left_indent = Cm(1)
    par.paragraph_format.space_after = Pt(3)
    if bold_lead: set_run(par.add_run(bold_lead), bold=True)
    set_run(par.add_run(text))
    return par

def numbered(text, bold_lead=None):
    par = doc.add_paragraph(style="List Number")
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.left_indent = Cm(1)
    par.paragraph_format.space_after = Pt(3)
    if bold_lead: set_run(par.add_run(bold_lead), bold=True)
    set_run(par.add_run(text))
    return par

def h1(text): return doc.add_heading(text, level=1)
def h2(text): return doc.add_heading(text, level=2)
def h3(text): return doc.add_heading(text, level=3)

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear"); sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)

def table(headers, rows, widths=None, caption=None):
    if caption:
        cp = p(caption, size=12, indent=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=4)
        cp.runs[0].bold = True
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, htxt in enumerate(headers):
        c = t.rows[0].cells[i]; shade(c, "D9C7B4")
        par = c.paragraphs[0]; par.alignment = WD_ALIGN_PARAGRAPH.CENTER
        par.paragraph_format.first_line_indent = Cm(0)
        set_run(par.add_run(htxt), size=12, bold=True)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            par = cells[i].paragraphs[0]
            par.paragraph_format.first_line_indent = Cm(0)
            par.paragraph_format.space_after = Pt(2)
            set_run(par.add_run(str(val)), size=12)
    if widths:
        for i, w in enumerate(widths):
            for row in t.rows: row.cells[i].width = Cm(w)
    doc.add_paragraph().paragraph_format.space_after = Pt(4)
    return t

def figure(fname, caption, width=15.5):
    path = IMG / fname
    if not path.exists():
        p(f"[Thiếu ảnh: {fname}]", italic=True); return
    par = doc.add_paragraph(); par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.space_before = Pt(8)
    par.add_run().add_picture(str(path), width=Cm(width))
    cp = p(caption, size=12, italic=True, indent=False, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=10)

def code_block(text):
    for line in text.strip("\n").split("\n"):
        par = doc.add_paragraph()
        par.paragraph_format.first_line_indent = Cm(0)
        par.paragraph_format.left_indent = Cm(1)
        par.paragraph_format.space_after = Pt(0)
        set_run(par.add_run(line if line else " "), size=11)

# ================= TRANG BÌA =================
p("BỘ GIÁO DỤC VÀ ĐÀO TẠO", bold=True, center=True, indent=False, caps=True)
p("[Tên trường đại học / cao đẳng]", center=True, indent=False)
p("KHOA [Tên khoa]", center=True, indent=False, space_after=24)
p("[Bộ môn Lập trình Web]", italic=True, center=True, indent=False, space_after=36)

p("BÁO CÁO ĐỒ ÁN / TIỂU LUẬN", bold=True, size=16, center=True, indent=False, caps=True, space_after=18)
p("ĐỀ TÀI:", center=True, indent=False, space_after=6)
p("XÂY DỰNG WEBSITE CHO CỬA HÀNG", bold=True, size=20, center=True, indent=False, caps=True, space_after=2)
p("KINH DOANH NỘI THẤT", bold=True, size=20, center=True, indent=False, caps=True, space_after=36)

# Khung thông tin sinh viên
info = [
    ("Họ và tên sinh viên:", "[Họ và tên]"),
    ("Mã số sinh viên:", "[MSSV]"),
    ("Lớp:", "[Tên lớp]"),
    ("Ngành học:", "[Ngành học]"),
    ("Giảng viên hướng dẫn:", "[Họ tên giảng viên] — [Học vị/chức danh]"),
]
for label, val in info:
    par = doc.add_paragraph()
    par.paragraph_format.first_line_indent = Cm(0)
    par.paragraph_format.left_indent = Cm(4.5)
    par.paragraph_format.space_after = Pt(8)
    set_run(par.add_run(label + "  "), bold=True)
    set_run(par.add_run(val))

p("", space_after=18)
p("Năm học 2026 — 2027", center=True, indent=False)

doc.add_page_break()

# ================= MỤC LỤC (trường tự động) =================
h1("Mục lục")
p("Để cập nhật số trang: mở tài liệu trong Microsoft Word, nhấn chuột phải vào mục lục và chọn "
  "“Update Field” → “Update entire table”.", italic=True, size=12, indent=False)
toc_p = doc.add_paragraph()
toc_p.paragraph_format.first_line_indent = Cm(0)
run = toc_p.add_run()
f1 = OxmlElement("w:fldChar"); f1.set(qn("w:fldCharType"), "begin"); run._r.append(f1)
run2 = toc_p.add_run()
instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve")
instr.text = ' TOC \\o "1-3" \\h \\z \\u '
run2._r.append(instr)
run3 = toc_p.add_run()
f2 = OxmlElement("w:fldChar"); f2.set(qn("w:fldCharType"), "separate"); run3._r.append(f2)
run4 = toc_p.add_run("Mục lục sẽ hiển thị tại đây sau khi cập nhật trường (F9) trong Word.")
set_run(run4, size=12, italic=True)
run5 = toc_p.add_run()
f3 = OxmlElement("w:fldChar"); f3.set(qn("w:fldCharType"), "end"); run5._r.append(f3)

h1("Danh mục hình ảnh")
for cap in [
    "Hình 3.1. Giao diện trang chủ website Nội thất HZ",
    "Hình 3.2. Trang chủ trên điện thoại (375px)",
    "Hình 3.3. Tìm kiếm và lọc sản phẩm không dấu theo danh mục",
    "Hình 3.4. Trang chi tiết sản phẩm SP001",
    "Hình 3.5. Trang khuyến mãi",
    "Hình 3.6. Giỏ hàng",
    "Hình 3.7. Form đặt hàng và thanh toán",
    "Hình 3.8. Cổng thanh toán QR mô phỏng (VietQR)",
    "Hình 3.9. Đặt hàng thành công và tra cứu đơn hàng",
    "Hình 3.10. Chat AI tư vấn khách hàng",
    "Hình 3.11. Đăng nhập quản trị",
    "Hình 3.12. Trang tổng quan quản trị",
    "Hình 3.13. Quản lý sản phẩm (CRUD) trong Admin",
    "Hình 3.14. Quản lý đơn hàng trong Admin",
    "Hình 3.15. Thống kê và biểu đồ trong Admin",
]:
    p(cap, size=12, indent=False, space_after=2)

h1("Danh mục bảng biểu")
for cap in [
    "Bảng 1.1. So sánh website tĩnh và website động",
    "Bảng 2.1. Một số thẻ HTML thường dùng",
    "Bảng 2.2. Một số thuộc tính CSS cơ bản",
    "Bảng 3.1. Các trang của website",
    "Bảng 3.2. Trường thông tin của sản phẩm",
    "Bảng 3.3. Kết quả kiểm thử chức năng",
]:
    p(cap, size=12, indent=False, space_after=2)

h1("Lời mở đầu")
p("Cùng với sự phát triển của thương mại điện tử, website bán hàng đã trở thành kênh giới thiệu sản phẩm "
  "và tiếp nhận đơn hàng không thể thiếu của các cửa hàng kinh doanh, đặc biệt trong lĩnh vực nội thất — "
  "nơi khách hàng cần xem hình ảnh, kích thước, chất liệu và so sánh nhiều mẫu trước khi quyết định mua.")
p("Xuất phát từ nhu cầu thực tế đó, đồ án “Xây dựng website cho cửa hàng kinh doanh nội thất” được thực hiện "
  "nhằm xây dựng một website bán nội thất hoàn chỉnh gồm: giới thiệu cửa hàng, trưng bày danh mục sản phẩm, "
  "tìm kiếm và lọc sản phẩm, xem chi tiết sản phẩm, khuyến mãi, giỏ hàng, đặt hàng, thanh toán trực tuyến "
  "(mô phỏng), tra cứu đơn hàng và trang quản trị cho chủ cửa hàng.")
p("Bên cạnh các chức năng cơ bản theo yêu cầu đề tài, hệ thống còn có thêm các tính năng nâng cao như tìm kiếm "
  "theo công nghệ vector (TF–IDF, cosine similarity), gợi ý sản phẩm dựa trên hành vi xem hàng, trợ lý chat AI "
  "siêu nhẹ chạy trên trình duyệt và trang thống kê quản trị với biểu đồ trực quan, giúp nâng cao trải nghiệm "
  "người dùng và hỗ trợ chủ cửa hàng quản lý hiệu quả hơn.")
p("Báo cáo gồm ba chương: Chương I trình bày tổng quan về website và công cụ Dreamweaver; Chương II trình bày "
  "cơ sở lý thuyết về HTML, CSS và JavaScript; Chương III giới thiệu quy trình xây dựng website theo đề tài, "
  "các chức năng đã thực hiện và kết quả kiểm thử. Cuối báo cáo là phần Kết luận và Tài liệu tham khảo.")

# ================= CHƯƠNG I =================
doc.add_page_break()
h1("Chương I. Tổng quan về website")

h2("1.1. Các khái niệm cơ bản về website")
h3("1.1.1. Khái niệm website")
p("Website (hay trang web) là tập hợp các trang thông tin được trình bày dưới dạng văn bản, hình ảnh, âm thanh "
  "và video, được liên kết với nhau bằng các siêu liên kết (hyperlink) và được truy cập thông qua Internet bằng "
  "trình duyệt web. Mỗi website thường gồm nhiều trang con (trang chủ, trang giới thiệu, trang sản phẩm, trang "
  "liên hệ…) được tổ chức theo một cấu trúc thống nhất.")
p("Đối với cửa hàng kinh doanh nội thất, website đóng vai trò như một “cửa hàng mở cửa 24/7” trên môi trường số: "
  "khách hàng có thể xem danh mục sản phẩm mọi lúc, xem chi tiết từng mẫu nội thất, nhận tư vấn và đặt hàng mà "
  "không cần đến trực tiếp cửa hàng.")

h3("1.1.2. Cấu trúc cơ bản của một website")
p("Một website cơ bản thường gồm các thành phần sau:")
bullet("Phần đầu trang (Header): chứa logo, menu điều hướng, ô tìm kiếm và các liên kết chức năng như giỏ hàng.", "Header: ")
bullet("Phần nội dung chính (Main): hiển thị nội dung của từng trang (danh sách sản phẩm, chi tiết sản phẩm…).", "Main: ")
bullet("Phần chân trang (Footer): thông tin liên hệ, địa chỉ cửa hàng, các liên kết hỗ trợ.", "Footer: ")
bullet("Đường dẫn (URL) và tên miền (domain) để người dùng truy cập.", "URL/Domain: ")
bullet("Máy chủ (server) nơi lưu trữ mã nguồn và dữ liệu, hoặc trong phạm vi đồ án là các tệp HTML/CSS/JS chạy trên trình duyệt.", "Server: ")

h3("1.1.3. Web tĩnh")
p("Website tĩnh là website mà nội dung các trang được cố định trong tệp HTML. Mỗi trang là một tệp riêng, muốn "
  "thay đổi nội dung phải sửa trực tiếp tệp đó. Web tĩnh có tốc độ tải nhanh, dễ triển khai nhưng khó mở rộng "
  "khi số trang và dữ liệu lớn.")

h3("1.1.4. Web động")
p("Website động là website có nội dung được sinh ra từ chương trình và dữ liệu (cơ sở dữ liệu/về phía máy chủ). "
  "Người quản trị có thể thêm, sửa, xóa sản phẩm hoặc xử lý đơn hàng thông qua trang quản trị mà không cần sửa "
  "mã nguồn từng trang. Trong đồ án này, hệ thống được xây dựng theo hướng mô phỏng web động ngay trên trình "
  "duyệt: dữ liệu sản phẩm, giỏ hàng, đơn hàng được lưu bằng JSON và localStorage, nên thay đổi ở phía quản trị "
  "phản ánh tức thì sang phía khách hàng.")

table(["Tiêu chí", "Web tĩnh", "Web động"],
      [["Cách tạo nội dung", "Viết cố định trong tệp HTML", "Sinh từ chương trình/dữ liệu"],
       ["Cập nhật nội dung", "Phải sửa từng trang", "Qua trang quản trị, không sửa code"],
       ["Tốc độ/phù hợp", "Nhanh, trang ít nội dung", "Nhiều dữ liệu, nhiều chức năng"],
       ["Ví dụ trong đồ án", "Banner, trang giới thiệu (nội dung cố định)", "Danh sách sản phẩm, giỏ hàng, đơn hàng (lưu localStorage)"]],
      widths=[3.2, 5.2, 6.1], caption="Bảng 1.1. So sánh website tĩnh và website động")

h2("1.2. Phần mềm thiết kế và phát triển website Adobe Dreamweaver")
p("Adobe Dreamweaver là phần mềm chuyên dụng để thiết kế và phát triển website, hỗ trợ cả hai chế độ xem trực "
  "quan (Design) và xem mã nguồn (Code), đồng thời tích hợp sẵn máy chủ thử nghiệm, quản lý site (Site Management), "
  "kiểm tra liên kết hỏng và xem trước trên nhiều thiết bị (Live View).")
p("Trong đồ án, Dreamweaver được sử dụng để thiết kế giao diện các trang, quản lý cấu trúc thư mục và tệp của "
  "site, kiểm tra liên kết giữa các trang. Website giữ nguyên tính tương thích với Dreamweaver: sử dụng đường "
  "dẫn tương đối giữa các tệp, cấu trúc thư mục rõ ràng (css, js, data, assets/images) và các vùng có thể sửa "
  "được (Editable Regions) trong Template (.dwt) cho phần Header/Footer dùng chung, giúp người thiết kế tiếp tục "
  "chỉnh sửa giao diện bằng Dreamweaver mà không phá vỡ mã nguồn.")
p("Công cụ Photoshop được sử dụng để xử lý hình ảnh: thiết kế banner, chỉnh sửa ảnh sản phẩm (cắt nền, chỉnh sáng, "
  "chuẩn hoá tỉ lệ) và xuất ảnh với dung lượng tối ưu cho web (banner dưới 250KB, ảnh sản phẩm dưới 120KB) nhằm "
  "tăng tốc độ tải trang.")

# ================= CHƯƠNG II =================
doc.add_page_break()
h1("Chương II. Cơ sở lý thuyết")

h2("2.1. Tổng quan về HTML")
h3("2.1.1. Ngôn ngữ HTML")
p("HTML (HyperText Markup Language) là ngôn ngữ đánh dấu tiêu chuẩn để xây dựng cấu trúc và nội dung của trang "
  "web. HTML không phải là ngôn ngữ lập trình mà là ngôn ngữ mô tả: trình duyệt đọc các thẻ (tag) và hiển thị "
  "nội dung theo đúng cấu trúc đó. HTML5 (thế hệ hiện hành) bổ sung các thẻ ngữ nghĩa (semantic) như header, nav, "
  "main, section, article, footer giúp mã nguồn rõ ràng, thân thiện với công cụ tìm kiếm và trình đọc màn hình.")
h3("2.1.2. Cấu trúc của một trang HTML")
p("Một trang HTML cơ bản gồm phần đầu (head) chứa thông tin mô tả trang và phần thân (body) chứa nội dung hiển thị:")
code_block("""<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Trang chủ | Nội thất HZ</title>
</head>
<body>
  <header>...</header>
  <main>...</main>
  <footer>...</footer>
</body>
</html>""")
h3("2.1.3. Các thẻ của tập tin HTML")
table(["Thẻ", "Ý nghĩa", "Ví dụ sử dụng trong đồ án"],
      [["<header>", "Phần đầu trang", "Logo, menu, ô tìm kiếm, icon giỏ hàng"],
       ["<nav>", "Điều hướng", "Menu ngang: Trang chủ, Giới thiệu, Sản phẩm…"],
       ["<main>", "Nội dung chính", "Một thẻ duy nhất chứa nội dung từng trang"],
       ["<section>, <article>", "Khối nội dung", "Khối sản phẩm nổi bật, thẻ sản phẩm"],
       ["<h1>…<h6>", "Tiêu đề phân cấp", "Mỗi trang đúng một thẻ <h1>"],
       ["<img>", "Hình ảnh", "Ảnh sản phẩm, banner (bắt buộc có alt)"],
       ["<a>", "Liên kết", "Liên kết giữa các trang và lọc theo danh mục"],
       ["<form>, <input>", "Biểu mẫu", "Form tìm kiếm, đặt hàng, liên hệ"],
       ["<footer>", "Chân trang", "Địa chỉ, hotline, liên kết hỗ trợ"]],
      widths=[3.4, 3.6, 7.5], caption="Bảng 2.1. Một số thẻ HTML thường dùng")
h3("2.1.4. Chèn hình ảnh và thiết lập liên kết")
p("Hình ảnh được chèn bằng thẻ <img> với hai thuộc tính quan trọng là src (đường dẫn ảnh) và alt (văn bản thay "
  "thế, hiển thị khi ảnh lỗi và được trình đọc màn hình sử dụng). Liên kết được tạo bằng thẻ <a> với thuộc tính "
  "href. Trong đồ án, đường dẫn luôn dùng đường dẫn tương đối (ví dụ products.html?category=DM01) để website "
  "chạy được ở mọi môi trường và tương thích Dreamweaver. Tham số trên URL (?q=, ?category=, ?brand=, "
  "?promotion=1) được dùng để truyền điều kiện tìm kiếm/lọc giữa các trang.")

h2("2.2. Tổng quan về CSS")
h3("2.2.1. Ngôn ngữ CSS")
p("CSS (Cascading Style Sheets) là ngôn ngữ định dạng giao diện: quy định màu sắc, font chữ, kích thước, căn lề, "
  "bố cục… cho các phần tử HTML. Tách riêng CSS khỏi HTML giúp trang web dễ bảo trì và thay đổi giao diện đồng loạt. "
  "Đồ án sử dụng CSS3 với Flexbox, CSS Grid, biến CSS (CSS Variables) và phương pháp Mobile-First để giao diện "
  "hiển thị tốt trên điện thoại, máy tính bảng và máy tính để bàn.")
h3("2.2.2. Các thuộc tính cơ bản trong CSS")
table(["Nhóm thuộc tính", "Thuộc tính thường dùng", "Mục đích"],
      [["Chữ", "font-family, font-size, color", "Kiểu chữ, cỡ chữ, màu chữ"],
       ["Kích thước", "width, height, max-width", "Chiều rộng/chiều cao khối, giới hạn container 1280px"],
       ["Căn lề/khoảng cách", "margin, padding", "Khoảng cách trong/ngoài phần tử (lưới 8px)"],
       ["Bố cục", "display:flex/grid, position", "Xếp hàng/cột, header dính (sticky)"],
       ["Nền & viền", "background, border, border-radius", "Màu nền, viền, bo góc"],
       ["Hiệu ứng", "transition, :hover, :focus", "Chuyển động và trạng thái tương tác"]],
      widths=[3.4, 5.5, 5.6], caption="Bảng 2.2. Một số thuộc tính CSS cơ bản")
p("Ngoài ra, đồ án áp dụng quy ước đặt tên lớp theo BEM (Block–Element–Modifier, ví dụ hz-card__price--sale) và "
  "hệ thống design token qua biến CSS (--color-primary, --space-2…) để màu sắc, khoảng cách nhất quán toàn hệ thống.")

h2("2.3. Tổng quan về JavaScript")
h3("2.3.1. Ngôn ngữ JavaScript")
p("JavaScript là ngôn ngữ lập trình chạy trên trình duyệt, chịu trách nhiệm xử lý tương tác: tìm kiếm/lọc sản phẩm "
  "không tải lại trang, cập nhật giỏ hàng, kiểm tra dữ liệu nhập (validate form), đếm ngược khuyến mãi, mở chat AI… "
  "Đồ án sử dụng JavaScript ES6+ thuần kết hợp thư viện jQuery để thao tác DOM và xử lý sự kiện ngắn gọn, không dùng "
  "framework nặng theo yêu cầu đề tài và để tương thích Dreamweaver.")
h3("2.3.2. Các lệnh cơ bản trong JavaScript")
p("Một số lệnh cơ bản được sử dụng: khai báo biến (let, const), hàm (function), điều kiện (if/else), vòng lặp, "
  "mảng và đối tượng, truy xuất phần tử DOM bằng document.querySelector/chọn bằng jQuery, gọi hàm khi xảy ra sự kiện. "
  "Dữ liệu mô phỏng được tổ chức tách lớp: lớp dữ liệu/lưu trữ (data-store.js) ↔ lớp logic nghiệp vụ ↔ lớp giao "
  "diện (pages.js, ui-common.js), giúp mã nguồn dễ kiểm tra và bảo trì.")
h3("2.3.3. Đối tượng và sự kiện")
p("Trong JavaScript, mọi phần tử trên trang (nút bấm, ô nhập, hình ảnh) đều là đối tượng có thuộc tính và có thể "
  "phát sinh sự kiện (click, input, submit, change…). Việc “bắt” sự kiện và thay đổi giao diện ngay lập tức mà không "
  "tải lại trang là nền tảng của các chức năng như: gõ từ khóa tìm kiếm → gợi ý hiện ngay; bấm “Thêm vào giỏ” → badge "
  "giỏ hàng tăng; chọn bộ lọc → lưới sản phẩm cập nhật tức thì.")

# ================= CHƯƠNG III =================
doc.add_page_break()
h1("Chương III. Xây dựng website cửa hàng kinh doanh nội thất")

h2("3.1. Giới thiệu về website theo đề tài")
rich([("Mục đích: ", True, False),
      ("xây dựng website bán hàng cho cửa hàng nội thất HZ nhằm giới thiệu sản phẩm, hỗ trợ khách hàng tìm kiếm, "
       "chọn mua và đặt hàng trực tuyến; đồng thời cung cấp cho chủ cửa hàng trang quản trị để quản lý sản phẩm, "
       "đơn hàng và xem thống kê kinh doanh.", False, False)])
rich([("Đối tượng sử dụng: ", True, False),
      ("khách hàng mua nội thất (xem hàng, đặt hàng, tra cứu đơn) và quản trị viên cửa hàng (quản lý sản phẩm/đơn "
       "hàng, xem thống kê).", False, False)])
rich([("Tính năng chính: ", True, False),
      ("quản lý thông tin sản phẩm (tên, thương hiệu, giá bán/giá khuyến mãi, hình ảnh, thành phần/chất liệu, công "
       "dụng, mô tả chi tiết, kích thước, bảo hành, tồn kho); menu ngang gồm các trang Trang chủ, Giới thiệu, Sản "
       "phẩm, Khuyến mãi, Tra cứu đơn, Liên hệ; tìm kiếm theo tên/danh mục/thương hiệu; hiển thị sản phẩm nổi bật, "
       "bán chạy và chương trình khuyến mãi; giỏ hàng, đặt hàng, thanh toán trực tuyến mô phỏng; quản lý đơn hàng; "
       "chat AI tư vấn; tìm kiếm vector và gợi ý cá nhân hóa.", False, False)])
p("Hệ thống sử dụng HTML5/CSS3/JavaScript ES6+/jQuery thuần, dữ liệu JSON kết hợp localStorage (mô phỏng cơ sở "
  "dữ liệu phía trình duyệt), gồm 153 sản phẩm mẫu thuộc 5 danh mục không gian (Phòng khách, Phòng ngủ, Phòng ăn, "
  "Làm việc, Trang trí) và 4 thương hiệu.")
figure("01-index-hero.png", "Hình 3.1. Giao diện trang chủ website Nội thất HZ")

h2("3.2. Cấu trúc giao diện website")
p("Website tổ chức theo menu ngang ở header dùng chung cho mọi trang (sticky), kèm footer chứa thông tin liên hệ "
  "và liên kết hỗ trợ. Điều hướng Sản phẩm có menu thả xuống (mega menu) theo không gian và theo thương hiệu. "
  "Trên di động, menu chuyển thành drawer trượt. Giao diện theo phong cách “Modern Warm Minimalist + Japandi”: "
  "nền ấm, màu chủ đạo nâu gỗ (#5C4033), điểm nhấn cam đất (#C87D55), font Be Vietnam Pro và Playfair Display, "
  "lưới khoảng cách 8px, container tối đa 1280px; mỗi trang đúng một thẻ <h1>, mọi ảnh có alt, tương phản đạt "
  "WCAG AA.")
table(["#", "Trang", "Chức năng chính"],
      [["1", "Trang chủ (index.html)", "Banner slider, danh mục, sản phẩm nổi bật/bán chạy/giảm giá, đếm ngược"],
       ["2", "Giới thiệu (about.html)", "Câu chuyện thương hiệu, giá trị, quy trình"],
       ["3", "Sản phẩm (products.html)", "Tìm kiếm + lọc AND đa điều kiện, sắp xếp"],
       ["4", "Chi tiết (product-detail.html)", "Gallery, giá, chất liệu, công dụng, thêm giỏ/mua ngay"],
       ["5", "Khuyến mãi (promotions.html)", "Sản phẩm giảm giá, mã HZMA10, đếm ngược"],
       ["6", "Giỏ hàng (cart.html)", "Đổi số lượng, mã giảm, freeship theo ngưỡng"],
       ["7", "Thanh toán (checkout.html)", "Đặt hàng + thanh toán mô phỏng (COD/QR/thẻ/ví)"],
       ["8", "Tra cứu đơn (orders.html)", "Theo dõi trạng thái đơn, hủy đơn"],
       ["9", "Liên hệ (contact.html)", "Form tư vấn, thông tin cửa hàng, FAQ"],
       ["10", "Quản trị (admin.html)", "CRUD sản phẩm, đơn hàng, thống kê Chart.js, AI quản trị"]],
      widths=[0.9, 5.2, 8.4], caption="Bảng 3.1. Các trang của website")
figure("13-index-mobile.png", "Hình 3.2. Trang chủ trên điện thoại (375px)", width=9)

h2("3.3. Các trang và chức năng")
h3("3.3.1. Trang chủ")
p("Trang chủ gồm banner slider (nút trước/sau, chấm chuyển slide), khối danh mục theo không gian × thương hiệu, "
  "các lưới Sản phẩm nổi bật, Đang giảm giá mạnh, Bán chạy, dải ưu đãi cuối năm kèm đếm ngược và mã giảm giá "
  "HZMA10, thương hiệu đối tác, đánh giá khách hàng và khối “Gợi ý dành riêng cho bạn” (chỉ hiện khi đã có hành vi "
  "xem hàng). Thẻ sản phẩm có nút thêm vào giỏ nhanh; sản phẩm hết hàng bị khóa nút.")
h3("3.3.2. Các menu")
p("Menu ngang gồm: Trang chủ, Giới thiệu, Sản phẩm (có mega menu theo 5 danh mục và 4 thương hiệu), Khuyến mãi, "
  "Tra cứu đơn, Liên hệ. Header có ô tìm kiếm toàn cục (chuyển về trang Sản phẩm kèm từ khóa), biểu tượng giỏ hàng "
  "với badge số lượng luôn đồng bộ và liên kết Quản trị.")
h3("3.3.3. Tìm kiếm và lọc sản phẩm")
p("Chức năng tìm kiếm/lọc hợp nhất tại trang Sản phẩm thông qua tham số URL (?q=, ?category=, ?brand=, "
  "?promotion=1). Các điều kiện lọc kết hợp theo logic AND (phải thỏa tất cả), cập nhật tức thì không tải lại trang. "
  "Bộ lọc gồm: danh mục, thương hiệu, khoảng giá, còn hàng, sắp xếp (mới nhất/giá tăng/giá giảm/bán chạy). Ô tìm "
  "kiếm có gợi ý tự động (autocomplete) hoạt động cả với từ không dấu, ví dụ gõ “ghe an” vẫn ra “ghế ăn”.")
figure("02-products-filtered.png", "Hình 3.3. Tìm kiếm và lọc sản phẩm không dấu theo danh mục")
h3("3.3.4. Chi tiết sản phẩm")
p("Trang chi tiết hiển thị gallery ảnh, tên, thương hiệu, giá gốc/giá khuyến mãi kèm % giảm, tồn kho, thành phần/"
  "chất liệu, công dụng, mô tả chi tiết/kích thước/bảo hành, chọn số lượng, nút Thêm vào giỏ/Mua ngay, sản phẩm cùng "
  "danh mục và gợi ý cá nhân hóa. Nếu nhập mã sản phẩm không tồn tại, hệ thống thông báo thân thiện và dẫn về danh sách.")
figure("03-product-detail.png", "Hình 3.4. Trang chi tiết sản phẩm SP001")
table(["Trường", "Ý nghĩa", "Ví dụ"],
      [["Tên sản phẩm", "Tên mẫu nội thất", "Sofa vải Heron 3 chỗ"],
       ["Thương hiệu", "Nhãn hàng", "HZ Signature"],
       ["Giá gốc / Giá khuyến mãi", "Giá bán và giá ưu đãi", "28.900.000₫ / 19.900.000₫"],
       ["Hình ảnh", "Gallery minh họa", "assets/images/products/*.svg"],
       ["Thành phần/chất liệu", "Vật liệu cấu tạo", "Khung gỗ tự nhiên…"],
       ["Công dụng", "Mục đích sử dụng", "Dùng cho phòng khách, gia đình…"],
       ["Mô tả/kích thước/bảo hành/tồn kho", "Thông tin chi tiết", "Bảo hành 5 năm; tồn kho 14"]],
      widths=[4.2, 4.0, 6.3], caption="Bảng 3.2. Trường thông tin của sản phẩm")
h3("3.3.5. Khuyến mãi, giỏ hàng, đặt hàng và thanh toán")
p("Trang Khuyến mãi chỉ hiển thị sản phẩm có giá khuyến mãi nhỏ hơn giá gốc, sắp xếp theo % giảm giảm dần, có nút "
  "lấy mã HZMA10 (giảm 10% cho đơn từ 10 triệu) và đếm ngược kết thúc chương trình.")
figure("04-promotions.png", "Hình 3.5. Trang khuyến mãi")
p("Giỏ hàng lưu ở localStorage: tăng/giảm số lượng (không vượt tồn kho), xóa mục/toàn bộ, tạm tính, phí vận chuyển "
  "(miễn phí khi đạt ngưỡng freeship), áp mã giảm giá và tổng thanh toán.")
figure("05-cart.png", "Hình 3.6. Giỏ hàng")
p("Trang thanh toán gồm form thông tin nhận hàng được kiểm tra hợp lệ trước khi đặt (họ tên, số điện thoại Việt Nam "
  "10 số, email, tỉnh/quận/địa chỉ, đồng ý điều khoản) và các phương thức thanh toán trực tuyến mô phỏng: COD, QR "
  "VietQR tự sinh nội dung chuyển khoản, thẻ (kiểm tra định dạng/Luhn) và ví điện tử, kèm đếm ngược phiên thanh toán. "
  "Giỏ hàng chỉ bị xóa sau khi xác nhận thành công; hệ thống tạo mã đơn duy nhất dạng HZ-YYYYMMDD-XXXX, trừ tồn kho "
  "và đơn xuất hiện ngay ở trang tra cứu lẫn trang quản trị.")
figure("06-checkout.png", "Hình 3.7. Form đặt hàng và thanh toán")
figure("06b-checkout-after-place.png", "Hình 3.8. Cổng thanh toán QR mô phỏng (VietQR)")
figure("06c-order-success.png", "Hình 3.9. Đặt hàng thành công và tra cứu đơn hàng")
h3("3.3.6. Tra cứu đơn hàng, giới thiệu và liên hệ")
p("Khách nhập mã đơn hoặc số điện thoại để theo dõi đơn theo máy trạng thái: Chờ xác nhận → Đã xác nhận → Đang giao "
  "→ Hoàn thành; nhánh Đã hủy chỉ áp dụng khi đơn còn ở Chờ xác nhận và sẽ hoàn lại tồn kho. Trang Giới thiệu kể "
  "câu chuyện thương hiệu, giá trị và quy trình phục vụ. Trang Liên hệ có form tư vấn được kiểm tra hợp lệ (tên, "
  "email, số điện thoại, nội dung), lưu vào hệ thống để Admin xem và phản hồi.")
h3("3.3.7. Trang quản trị")
p("Trang quản trị (đăng nhập mô phỏng admin/hz123) gồm Tổng quan KPI, Quản lý sản phẩm (thêm/sửa/xóa với kiểm tra "
  "đầy đủ trường bắt buộc; thay đổi phản ánh tức thì sang phía khách), Quản lý đơn hàng (đổi trạng thái đúng máy "
  "trạng thái, xem chi tiết đơn), Thống kê với biểu đồ Chart.js (doanh thu 7 ngày, theo danh mục, theo trạng thái "
  "đơn, tồn kho theo danh mục, top bán chạy, sắp hết/hết hàng) và mục Liên hệ của khách.")
figure("11-admin-login.png", "Hình 3.11. Đăng nhập quản trị", width=11)
figure("12-admin-dashboard.png", "Hình 3.12. Trang tổng quan quản trị")
figure("13-admin-products.png", "Hình 3.13. Quản lý sản phẩm (CRUD) trong Admin")
figure("14-admin-orders.png", "Hình 3.14. Quản lý đơn hàng trong Admin")
figure("15-admin-stats.png", "Hình 3.15. Thống kê và biểu đồ trong Admin")

h2("3.4. Các chức năng nâng cao")
h3("3.4.1. Tìm kiếm vector (TF–IDF + Cosine)")
p("Thay vì chỉ so khớp chuỗi, hệ thống xây dựng chỉ mục vector TF–IDF cho từng sản phẩm từ các trường: tên, danh "
  "mục, thương hiệu, thành phần, công dụng, từ khóa, mô tả và màu sắc. Khi người dùng gõ truy vấn, hệ thống chuyển "
  "truy vấn thành vector (chuẩn hoá bỏ dấu tiếng Việt, mở rộng từ đồng nghĩa) rồi tính độ tương đồng cosine với từng "
  "sản phẩm để xếp hạng và gợi ý trong autocomplete. Chỉ mục được xây lại tự động khi dữ liệu sản phẩm thay đổi "
  "(nhận diện qua mã băm dữ liệu). Nhờ đó các truy vấn mơ hồ như “ghe an”, “sofa dưới 20 triệu” hay “quà tân gia” "
  "vẫn cho kết quả đúng ngữ nghĩa.")
h3("3.4.2. Gợi ý sản phẩm theo hành vi (Recommender)")
p("Hệ thống ghi lại các hành vi: xem sản phẩm, thêm vào giỏ, tìm kiếm. Từ đó tính điểm sở thích theo danh mục/"
  "thương hiệu (kèm suy giảm theo thời gian) để hiển thị khối “Gợi ý dành riêng cho bạn” ở trang chủ và trang chi "
  "tiết, đồng thời phân tích xu hướng từ khóa phục vụ trang quản trị.")
h3("3.4.3. Trợ lý chat AI và Admin AI")
p("Chat AI chạy hoàn toàn trên trình duyệt (không gọi dịch vụ ngoài): phân loại ý định tiếng Việt có dấu và không "
  "dấu (hỏi phí ship, bảo hành, đổi trả; tìm theo ngân sách; hỏi tồn kho theo mã sản phẩm; so sánh hai sản phẩm; "
  "mã giảm giá; sản phẩm mới…), trả lời kèm thẻ sản phẩm thật từ dữ liệu và dẫn về trang danh sách với bộ lọc tương "
  "ứng. Trên trang chi tiết, AI có thêm chips ngữ cảnh theo sản phẩm đang xem. Ở phía quản trị, Admin AI trả lời "
  "các câu hỏi thống kê (doanh thu hôm nay, đơn chờ xử lý, hàng sắp hết, nên nhập hàng gì…) chỉ bằng số liệu thật "
  "từ bộ máy thống kê, không bịa số liệu. Chat chỉ chủ động gợi ý nhẹ (badge) sau khi ghi nhận đủ hành vi, không tự "
  "mở gây phiền người dùng.")
figure("10-ai-chat.png", "Hình 3.10. Chat AI tư vấn khách hàng")

h2("3.5. Kiểm thử hệ thống")
p("Hệ thống đã được kiểm thử bằng cách mở trực tiếp trên trình duyệt thật (tự động hoá bằng công cụ điều khiển "
  "trình duyệt), thao tác thật các luồng: chuyển slide banner, tìm/lọc sản phẩm, thêm vào giỏ, đặt hàng QR mô phỏng "
  "sinh mã đơn HZ-20261211-LPRB, tra cứu đơn, gửi liên hệ, trò chuyện AI không dấu, đăng nhập và mở các tab quản "
  "trị; đồng thời kiểm tra tự động liên kết toàn hệ thống (không liên kết hỏng), mỗi trang đúng một <h1>, mọi ảnh "
  "đều có alt, cú pháp JavaScript hợp lệ, không lỗi console và không tràn ngang ở mobile 375px.")
table(["Hạng mục kiểm thử", "Kết quả"],
      [["Banner/chữ chồng chữ", "Đạt sau khi sửa — ảnh banner không còn chữ nướng trong SVG"],
       ["Liên kết toàn hệ thống", "Đạt — không có liên kết hỏng; 10/10 trang h1=1, img không thiếu alt"],
       ["Lọc ?q=ghe an&category=DM03", "Đạt — 16 thẻ sản phẩm đúng danh mục"],
       ["Giỏ hàng + badge", "Đạt — thêm SP001, badge = 1"],
       ["Đặt hàng QR mô phỏng", "Đạt — tạo mã đơn HZ-20261211-LPRB, trạng thái Chờ xác nhận"],
       ["Tra cứu đơn theo SĐT", "Đạt — thấy đơn vừa đặt"],
       ["Liên hệ / AI chat không dấu", "Đạt — gửi thành công; trả lời đúng truy vấn sofa <20 triệu"],
       ["Admin + biểu đồ Chart.js", "Đạt — 5 tab hoạt động, 4 biểu đồ"],
       ["Mobile 375px / console", "Đạt — không tràn ngang, không lỗi console đỏ"]],
      widths=[6.0, 8.5], caption="Bảng 3.3. Kết quả kiểm thử chức năng")

# ================= KẾT LUẬN =================
doc.add_page_break()
h1("Kết luận")
p("Đồ án đã hoàn thành việc xây dựng website cho cửa hàng kinh doanh nội thất HZ với đầy đủ các trang và chức năng "
  "theo yêu cầu đề tài: quản lý thông tin sản phẩm (tên, thương hiệu, giá bán, hình ảnh, thành phần, công dụng, mô "
  "tả chi tiết); tổ chức website theo menu ngang với các trang Trang chủ, Giới thiệu, Sản phẩm, Liên hệ và các trang "
  "mở rộng; tìm kiếm sản phẩm theo tên, danh mục và thương hiệu; hiển thị sản phẩm nổi bật, bán chạy và khuyến mãi. "
  "Giao diện được thiết kế bằng Dreamweaver (tương thích Template/đường dẫn tương đối) kết hợp Photoshop xử lý "
  "banner/ảnh sản phẩm.")
p("Bên cạnh mức “Đạt”, hệ thống đạt các tiêu chí mức “Khá” và “Tốt” nhờ thêm nhiều chức năng nâng cao: giỏ hàng, "
  "đặt hàng, quản lý đơn hàng, thanh toán trực tuyến mô phỏng (COD/QR/thẻ/ví với mã đơn chuẩn HZ-YYYYMMDD-XXXX); "
  "tìm kiếm vector TF–IDF, gợi ý cá nhân hóa theo hành vi, chat AI tư vấn và Admin AI; trang thống kê quản trị với "
  "biểu đồ Chart.js. Kết quả kiểm thử thực tế trên trình duyệt cho thấy các luồng cốt lõi hoạt động đúng và giao "
  "diện hiển thị tốt trên cả máy tính và điện thoại.")
p("Hạn chế và hướng phát triển: dữ liệu hiện được mô phỏng bằng JSON/localStorage phù hợp phạm vi đồ án; để vận "
  "hành thật cần thay bằng máy chủ và cơ sở dữ liệu, tích hợp cổng thanh toán thật, đăng nhập khách hàng, đánh giá "
  "sản phẩm và tối ưu ảnh bằng định dạng WebP. Đây là các hướng mở rộng tự nhiên từ nền tảng đã xây dựng.")

h1("Tài liệu tham khảo")
refs = [
    "[1] W3Schools, “HTML Tutorial”, https://www.w3schools.com/html/.",
    "[2] Mozilla Developer Network, “HTML: HyperText Markup Language”, https://developer.mozilla.org/en-US/docs/Web/HTML.",
    "[3] Mozilla Developer Network, “CSS: Cascading Style Sheets”, https://developer.mozilla.org/en-US/docs/Web/CSS.",
    "[4] Mozilla Developer Network, “JavaScript”, https://developer.mozilla.org/en-US/docs/Web/JavaScript.",
    "[5] jQuery API Documentation, https://api.jquery.com/.",
    "[6] Adobe, “Dreamweaver User Guide”, https://helpx.adobe.com/dreamweaver/user-guide.html.",
    "[7] Adobe, “Photoshop User Guide”, https://helpx.adobe.com/photoshop/user-guide.html.",
    "[8] Salton, G., Wong, A., Yang, C. S. (1975), “A Vector Space Model for Automatic Indexing”, Communications of the ACM.",
    "[9] Chart.js Documentation, https://www.chartjs.org/docs/latest/.",
    "[10] VietQR / NAPAS — tài liệu tham khảo thanh toán QR (mô phỏng trong đồ án).",
]
for ref in refs:
    par = p(ref, size=13, indent=False, space_after=4)
    par.paragraph_format.left_indent = Cm(1)
    par.paragraph_format.first_line_indent = Cm(-1)

doc.save(str(OUT))
print("Saved:", OUT)
