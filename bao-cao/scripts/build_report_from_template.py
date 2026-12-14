# -*- coding: utf-8 -*-
"""Tạo báo cáo HZ theo đúng form mẫu của trường (file docx mẫu làm gốc)."""
from docx import Document
from docx.shared import Cm, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from pathlib import Path

ROOT = Path(r'C:\code\hz')
TEMPLATE = ROOT / 'Báo cáo trang web bán máy in - Phạm Ngọc Thịnh.docx'
OUT = ROOT / 'bao-cao' / 'BaoCao_HZ_theo_mau_truong.docx'
IMG = ROOT / 'docs' / 'review-images'
CHART = ROOT / 'bao-cao' / 'assets-report'

doc = Document(TEMPLATE)

# ---- helpers ----
def set_cell_text(cell, text, bold=False, size=13, align=None):
    cell.text = ''
    p = cell.paragraphs[0]
    if align is not None: p.alignment = align
    r = p.add_run(text)
    r.font.name = 'Times New Roman'; r.font.size = Pt(size); r.bold = bold
    r._element.rPr.rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    return p

def add_text(text, style=None, align=None, bold=False, size=None, indent=True):
    p = doc.add_paragraph(style=style)
    if align is not None: p.alignment = align
    pf = p.paragraph_format
    if style is None and indent:
        pf.first_line_indent = Cm(1.0)
    r = p.add_run(text)
    if bold: r.bold = True
    if size: r.font.size = Pt(size)
    return p

def add_bullet(text):
    return add_text('- ' + text, indent=False)

def add_img(name, caption=None, width=16.0, folder=IMG):
    p = doc.add_paragraph(style='bHinhAnh')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(folder / name), width=Cm(width))
    if caption:
        c = doc.add_paragraph(style='bHinhAnh')
        c.alignment = WD_ALIGN_PARAGRAPH.CENTER
        c.add_run(caption).italic = True
    return p

def add_page_break():
    doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)

def set_repeat_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement('w:tblHeader'); el.set(qn('w:val'), 'true'); trPr.append(el)

def add_table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers): set_cell_text(t.rows[0].cells[i], h, bold=True, size=12, align=WD_ALIGN_PARAGRAPH.CENTER)
    set_repeat_header(t.rows[0])
    for row in rows:
        cells = t.add_row().cells
        for i, v in enumerate(row): set_cell_text(cells[i], str(v), size=11)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths): r.cells[i].width = Cm(w)
    doc.add_paragraph()
    return t

# ============================================================
# 1. XÓA TOÀN BỘ NỘI DUNG CŨ (giữ sections/styles/lề của mẫu)
# ============================================================
body = doc.element.body
for child in list(body):
    if child.tag != qn('w:sectPr'):
        body.remove(child)

# ============================================================
# 2. TRANG BÌA (đúng khung mẫu của trường)
# ============================================================
cover = doc.add_table(rows=1, cols=1)
cover.alignment = WD_TABLE_ALIGNMENT.CENTER
cell = cover.cell(0, 0)
cell.text = ''
lines = [
    ('TRƯỜNG ĐẠI HỌC CÔNG NGHIỆP VIỆT – HUNG', 15, True),
    ('KHOA CÔNG NGHỆ THÔNG TIN', 14, True),
    ('', 8, False),
    ('', 8, False),
    ('', 8, False),
    ('ĐỒ ÁN HỌC PHẦN 2', 15, True),
    ('', 8, False),
    ('XÂY DỰNG WEBSITE CHO CỬA HÀNG', 18, True),
    ('KINH DOANH NỘI THẤT', 18, True),
    ('', 10, False),
    ('', 10, False),
    ('', 10, False),
    ('CHUYÊN NGÀNH: CÔNG NGHỆ THÔNG TIN', 14, False),
    ('', 8, False),
    ('', 8, False),
    ('HÀ NỘI, NĂM 2026', 14, False),
]
for text, size, bold in lines:
    p = cell.paragraphs[0] if text == lines[0][0] else cell.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text); run.font.name = 'Times New Roman'; run.font.size = Pt(size); run.bold = bold
    rPr = run._element.get_or_add_rPr(); rFonts = rPr.get_or_add_rFonts(); rFonts.set(qn('w:eastAsia'), 'Times New Roman')

add_page_break()

# ============================================================
# 3. PHIẾU GIAO ĐỀ TÀI
# ============================================================
def center(text, size=14, bold=False, style=None):
    p = doc.add_paragraph(style=style)
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(text)
    r.font.name = 'Times New Roman'; r.font.size = Pt(size); r.bold = bold
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'), 'Times New Roman')
    return p

center('PHIẾU GIAO ĐỀ TÀI', 16, True)
center('TRƯỜNG ĐẠI HỌC CÔNG NGHIỆP VIỆT-HUNG')
center('KHOA CÔNG NGHỆ THÔNG TIN')
doc.add_paragraph()
center('ĐỒ ÁN HỌC PHẦN 2', 14, True)
add_text('Hệ đào tạo: Cao đẳng, Đại học \t\t\tChuyên ngành: Công nghệ thông tin', indent=False)
add_text('Đề tài số: 01', indent=False)
add_text('Tên đề tài: Xây dựng website cho cửa hàng kinh doanh nội thất', indent=False, bold=True)

req = [
    ('1. Yêu cầu về kiến thức, kỹ năng:', True),
    ('Tìm hiểu các khái niệm cơ bản về lập trình web, nghiên cứu các ngôn ngữ định dạng web HTML, CSS, JavaScript, jQuery.', False),
    ('Sử dụng công cụ xây dựng web Dreamweaver để thiết kế.', False),
    ('Kết hợp sử dụng công cụ Photoshop để chỉnh sửa giao diện và banner.', False),
    ('2. Yêu cầu về chương trình:', True),
    ('Xây dựng hệ thống quản lý thông tin sản phẩm: tên sản phẩm, thương hiệu, giá bán, hình ảnh, thành phần, công dụng và mô tả chi tiết.', False),
    ('Tổ chức website theo menu ngang quản lý các trang thông tin: Trang chủ, Giới thiệu, Sản phẩm, Liên hệ.', False),
    ('Xây dựng chức năng tìm kiếm sản phẩm theo tên sản phẩm, danh mục hoặc thương hiệu.', False),
    ('Hiển thị các sản phẩm nổi bật, sản phẩm bán chạy và chương trình khuyến mãi.', False),
    ('3. Nộp kết quả:', True),
    ('Báo cáo (theo mẫu của bộ môn); mã nguồn chương trình, file báo cáo.', False),
    ('4. Đánh giá:', True),
    ('Mức đạt: Thực hiện được các yêu cầu về tìm hiểu lý thuyết và xây dựng được giao diện website cơ bản.', False),
    ('Mức khá: Đạt được các yêu cầu mức đạt và có thêm các chức năng nâng cao.', False),
    ('Mức tốt: Đạt được các yêu cầu mức khá, thiết kế website đẹp mắt, sáng tạo, có các chức năng nâng cao như giỏ hàng, đặt hàng, quản lý đơn hàng và thanh toán trực tuyến.', False),
    ('5. Các yêu cầu khác:', True),
    ('Gửi lịch làm việc cho GVHD; mỗi tuần phải liên hệ với GV hướng dẫn ít nhất 1 lần qua email.', False),
    ('Số lượng sinh viên tham gia tối đa: 02 sinh viên. Thời gian thực hiện: Theo lịch của bộ môn.', False),
]
for text, bold in req:
    add_text(text, indent=False, bold=bold)

add_text('Danh sách sinh viên thực hiện đề tài: Đỗ Ngọc Hải', indent=False)
add_text('Thời gian thực hiện: Theo lịch của bộ môn', indent=False)
add_text('Tài liệu tham khảo:', indent=False)
for t in ['[1] Giáo trình Lập trình Web – Khoa Công nghệ thông tin, Trường ĐHCN Việt-Hung.',
          '[2] W3Schools – HTML, CSS, JavaScript, jQuery (https://www.w3schools.com).',
          '[3] Tài liệu Adobe Dreamweaver 2021 và Adobe Photoshop.',
          '[4] Tài liệu nội bộ dự án HZ: docs/00 ÷ docs/12 (thư mục gốc dự án).']:
    add_text(t, indent=False)

add_page_break()

# form "Thông qua tổ bộ môn / Người biên soạn"
for _ in range(3): doc.add_paragraph()
t = doc.add_table(rows=2, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER
set_cell_text(t.cell(0,0), 'Thông qua tổ bộ môn', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
set_cell_text(t.cell(0,1), 'Người biên soạn', bold=True, align=WD_ALIGN_PARAGRAPH.CENTER)
set_cell_text(t.cell(1,0), '', align=WD_ALIGN_PARAGRAPH.CENTER)
set_cell_text(t.cell(1,1), 'Phan Mạnh Chung\n0988456586\ntoi.ck2@gmail.com', align=WD_ALIGN_PARAGRAPH.CENTER)
add_page_break()

# ============================================================
# 4. PHIẾU NHẬN XÉT (giữ nguyên form của trường)
# ============================================================
center('NHẬN XÉT ĐỒ ÁN HỌC PHẦN', 15, True)
center('XÂY DỰNG WEBSITE CHO CỬA HÀNG KINH DOANH NỘI THẤT')
center('Chuyên ngành: Công nghệ thông tin')
doc.add_paragraph()
add_text('(Nhận xét của GV hướng dẫn\t\tNhận xét của GV phản biện)', indent=False)
doc.add_paragraph()
add_text('Họ tên sinh viên: Đỗ Ngọc Hải', indent=False)
add_text('Tên đề tài: Xây dựng website cho cửa hàng kinh doanh nội thất', indent=False)
add_text('Người nhận xét (họ tên, học hàm, học vị):', indent=False)
add_text('Đơn vị công tác (nếu có):', indent=False)
add_text('Ý KIẾN NHẬN XÉT', indent=False, bold=True)
for q in [
    '1. Về nội dung & đánh giá thực hiện nhiệm vụ nghiên cứu của đề tài:',
    '2. Về phương pháp nghiên cứu, độ tin cậy của các số liệu:',
    '3. Về kết quả của đề tài:',
    '4. Những thiếu sót và vấn đề cần làm rõ (nếu có):',
    '5. Ý kiến kết luận (mức độ đáp ứng yêu cầu đối với đồ án học phần):',
    '6. Câu hỏi người nhận xét dành cho sinh viên (nếu có):',
]:
    add_text(q, indent=False)
    for _ in range(3): doc.add_paragraph()
add_text('Kết luận:    Đồng ý /   Không đồng ý cho phép sinh viên được tham dự bảo vệ kết quả trước hội đồng.', indent=False)
add_page_break()
center('ĐÁNH GIÁ ĐIỂM', 14, True)
for _ in range(6): doc.add_paragraph()
add_text('Ngày………tháng……. năm…….', indent=False)
center('NGƯỜI NHẬN XÉT', 13, True)
center('(chữ ký & họ tên)')
add_page_break()

# ============================================================
# 5. LỜI MỞ ĐẦU
# ============================================================
doc.add_paragraph('LỜI MỞ ĐẦU', style='Chuong')
add_text('Trong thời đại công nghệ số, mua sắm trực tuyến đã trở thành xu hướng phổ biến. Các cửa hàng nội thất truyền thống nếu chỉ bán tại showroom sẽ gặp khó khăn trong việc giới thiệu sản phẩm đến khách hàng ở xa, cập nhật giá và khuyến mãi, cũng như quản lý đơn hàng. Việc xây dựng một website bán hàng với giao diện thân thiện, tìm kiếm tiện lợi và quản lý tập trung là giải pháp thiết thực cho bài toán này.')
add_text('Đồ án "Xây dựng website cho cửa hàng kinh doanh nội thất" được thực hiện nhằm xây dựng một hệ thống hoàn chỉnh phục vụ khách hàng và quản trị viên: khách xem sản phẩm, tìm kiếm theo tên/danh mục/thương hiệu, dùng voucher, thêm vào giỏ, đặt hàng và thanh toán mô phỏng; quản trị viên quản lý sản phẩm, đơn hàng, liên hệ và xem thống kê.')
add_text('Em xin gửi lời cảm ơn chân thành đến Ban Giám Hiệu Trường Đại học Công nghiệp Việt-Hung, Khoa Công nghệ thông tin, và thầy Phan Mạnh Chung đã tận tình hướng dẫn trong suốt quá trình thực hiện đồ án.')
doc.add_paragraph('NHẬT KÝ THỰC HIỆN ĐỀ TÀI', style='Chuong')
add_table(['Thời gian', 'Công việc', 'Ghi chú'], [
    ['Tuần 1', 'Nhận đề tài, tìm hiểu lý thuyết HTML/CSS/JS/jQuery, công cụ Dreamweaver và Photoshop', 'GVHD'],
    ['Tuần 2', 'Khảo sát yêu cầu, xây dựng sơ đồ trang, design system và tài liệu docs/00÷02', 'Email GVHD'],
    ['Tuần 3', 'Xây dựng cấu trúc 10 trang HTML, CSS tokens/BEM và dữ liệu JSON mẫu', 'Email GVHD'],
    ['Tuần 4', 'Code luồng khách: danh sách/lọc/tìm kiếm, chi tiết, giỏ hàng, checkout, đơn hàng', 'Email GVHD'],
    ['Tuần 5', 'Code trang quản trị, thống kê Chart.js, AI chat và tìm kiếm vector', 'Email GVHD'],
    ['Tuần 6', 'Kiểm thử, chụp ảnh toàn hệ thống, hoàn thiện báo cáo và mã nguồn', 'Nộp bài'],
], widths=[3.0, 10.5, 3.0])

# ============================================================
# 6. MỤC LỤC (trường tự cập nhật khi mở Word)
# ============================================================
doc.add_paragraph('MỤC LỤC', style='Chuong')
toc_p = doc.add_paragraph()
run = toc_p.add_run()
fld = OxmlElement('w:fldChar'); fld.set(qn('w:fldCharType'), 'begin'); run._r.append(fld)
run2 = toc_p.add_run(); instr = OxmlElement('w:instrText'); instr.set(qn('xml:space'), 'preserve'); instr.text = ' TOC \\o "1-3" \\h \\z \\u '; run2._r.append(instr)
run3 = toc_p.add_run(); fld2 = OxmlElement('w:fldChar'); fld2.set(qn('w:fldCharType'), 'separate'); run3._r.append(fld2)
run4 = toc_p.add_run('(Mở file trong Word → chuột phải → Update Field để cập nhật số trang)')
run4.italic = True
run5 = toc_p.add_run(); fld3 = OxmlElement('w:fldChar'); fld3.set(qn('w:fldCharType'), 'end'); run5._r.append(fld3)

add_page_break()
# Daniel: danh mục hình ảnh sẽ chèn cuối tài liệu

# ============================================================
# 7. CHƯƠNG 1 — CƠ SỞ LÝ THUYẾT
# ============================================================
doc.add_paragraph('Chương 1: Cơ sở lý thuyết', style='Chuong')

doc.add_paragraph('1.1. Giới thiệu về ứng dụng web', style='Bac1')
add_text('Ứng dụng web là chương trình được truy cập qua trình duyệt trên mạng Internet hoặc mạng nội bộ, không cần cài đặt riêng trên máy khách.Ưu điểm chính là dễ triển khai, cập nhật tập trung ở máy chủ và truy cập được từ nhiều thiết bị. Website bán hàng là dạng ứng dụng web phổ biến, gồm giao diện khách hàng và khu vực quản trị.')
add_text('Đồ án này xây dựng ứng dụng web tĩnh phía khách với dữ liệu mô phỏng lưu bằng JSON/localStorage. Cách tiếp cận này phù hợp với yêu cầu môn học: không cần máy chủ cơ sở dữ liệu, vẫn demo được đầy đủ luồng mua hàng và quản lý.')

doc.add_paragraph('1.2. Ngôn ngữ HTML', style='Bac1')
doc.add_paragraph('1.2.1. HTML là gì', style='Bac2')
add_text('HTML (HyperText Markup Language) là ngôn ngữ đánh dấu dùng để cấu trúc nội dung trang web. Mỗi phần tử được bao bởi thẻ (tag) như <header>, <nav>, <main>, <section>, <article>, <footer>. HTML5 bổ sung các thẻ ngữ nghĩa giúp trình duyệt, công cụ tìm kiếm và trình đọc màn hình hiểu cấu trúc trang.')
doc.add_paragraph('1.2.2. Cấu trúc một trang HTML', style='Bac2')
add_text('Một trang HTML chuẩn gồm khai báo <!DOCTYPE html>, phần <head> (khai báo charset, viewport, title, meta description, liên kết CSS) và phần <body> chứa nội dung. Trong dự án, mỗi trang có đúng một thẻ <h1>, mọi hình ảnh có thuộc tính alt và các liên kết đều dùng đường dẫn tương đối để tương thích Dreamweaver.')

doc.add_paragraph('1.3. CSS', style='Bac1')
doc.add_paragraph('1.3.1. CSS là gì', style='Bac2')
add_text('CSS (Cascading Style Sheets) là ngôn ngữ dùng để trình bày cho tài liệu HTML: màu sắc, font chữ, khoảng cách, bố cục và đáp ứng thiết bị. CSS giúp tách biệt nội dung và hình thức, dễ bảo trì và thống nhất toàn site.')
doc.add_paragraph('1.3.2. Phương pháp thiết kế trong dự án', style='Bac2')
add_text('Dự án dùng CSS Variables (design tokens) trong css/tokens.css cho màu, font, khoảng cách; quy tắc đặt tên BEM (Block__Element--Modifier); lưới 8px, container 1280px; thiết kế Mobile-First với breakpoint 576px và 992px. Nhờ đó chỉ cần đổi token là đổi toàn bộ giao diện.')

doc.add_paragraph('1.4. JavaScript và jQuery', style='Bac1')
doc.add_paragraph('1.4.1. JavaScript là gì', style='Bac2')
add_text('JavaScript là ngôn ngữ kịch bản chạy phía trình duyệt, cho phép xử lý sự kiện, validate form, thay đổi DOM và lưu dữ liệu localStorage mà không cần tải lại trang. Dự án dùng JavaScript ES6+ thuần, tổ chức theo 3 lớp: Data/Storage (data-store.js), Business Logic (search-filter.js, recommender.js, hz-ai.js) và UI (ui-common.js, pages.js).')
doc.add_paragraph('1.4.2. Vai trò của jQuery', style='Bac2')
add_text('jQuery là thư viện JavaScript nhỏ gọn giúp chọn phần tử và xử lý sự kiện ngắn gọn, tương thích tốt với Dreamweaver. Dự án dùng jQuery cho các tác vụ DOM như cập nhật giỏ hàng, lọc sản phẩm tức thì, modal thanh toán và hiệu ứng accordion.')

doc.add_paragraph('1.5. Công cụ Dreamweaver và Photoshop', style='Bac1')
doc.add_paragraph('1.5.1. Adobe Dreamweaver 2021', style='Bac2')
add_text('Dreamweaver là công cụ thiết kế và quản lý website trực quan. Dự án định nghĩa Site "Noi that HZ" trỏ tới thư mục gốc, dùng template .dwt (hz-client.dwt, hz-admin.dwt) với các vùng Editable Region và đường dẫn tương đối. Nhờ đó mã nguồn vừa soạn được trong Dreamweaver, vừa mở được trong VS Code/Cursor mà không xung đột.')
doc.add_paragraph('1.5.2. Adobe Photoshop', style='Bac2')
add_text('Photoshop được dùng để xử lý ảnh banner, hình sản phẩm và tài liệu design system trước khi xuất sang định dạng web nhẹ (SVG/PNG). Nguyên tắc dự án: banner dưới 250KB, ảnh sản phẩm dưới 120KB, tỷ lệ 1:1 hoặc 4:3 thống nhất.')

doc.add_paragraph('1.6. Dữ liệu JSON và localStorage', style='Bac1')
add_text('Thay vì cơ sở dữ liệu máy chủ, dự án dùng các file JSON (data/seed.json, data/products.json, data/ai-corpus.json) làm dữ liệu khởi tạo và localStorage (khóa hz_store_v3, hz_cart, hz_orders, hz_contacts) làm kho lưu trong trình duyệt. Mọi thay đổi của Admin đều ghi vào cùng kho nên khách hàng thấy ngay sau khi tải lại trang.')

# ============================================================
# 8. CHƯƠNG 2 — PHÂN TÍCH THIẾT KẾ HỆ THỐNG
# ============================================================
doc.add_paragraph('Chương 2: Phân tích và thiết kế hệ thống', style='Chuong')
doc.add_paragraph('2.1. Xác định yêu cầu', style='Bac1')
doc.add_paragraph('2.1.1. Yêu cầu chức năng', style='Bac2')
for t in [
    'Khách hàng: xem danh sách/lọc/tìm kiếm sản phẩm theo tên, danh mục, thương hiệu; xem chi tiết, khuyến mãi; thêm vào giỏ; nhập/chọn voucher; đặt hàng; thanh toán mô phỏng (QR/thẻ/ví/COD); tra cứu đơn; gửi liên hệ; chat AI.',
    'Quản trị: đăng nhập mô phỏng; thêm/sửa/xóa sản phẩm; xem và cập nhật trạng thái đơn; xử lý liên hệ; xem 4 biểu đồ thống kê.',
    'Yêu cầu phi chức năng: giao diện đẹp, Mobile-First, WCAG AA, 1 <h1>/trang, ảnh có alt, liên kết tương đối, tương thích Dreamweaver, không framework nặng.',
]: add_bullet(t)

doc.add_paragraph('2.1.2. Sơ đồ use case và kiến trúc', style='Bac2')
add_text('Hệ thống có hai tác nhân chính: Khách hàng và Quản trị viên. Khách thực hiện các use case: Xem sản phẩm, Tìm kiếm/lọc, Đặt hàng, Thanh toán, Tra cứu đơn, Gửi liên hệ. Quản trị thực hiện: Quản lý sản phẩm, Quản lý đơn hàng, Xử lý liên hệ, Xem thống kê. Sơ đồ use case và sơ đồ kiến trúc 3 lớp được trình bày trong các hình dưới đây.')
add_img('diagram-usecase.png', 'Hình 2.1. Sơ đồ use case hệ thống', 15.5, CHART)
add_img('diagram-architecture.png', 'Hình 2.2. Kiến trúc 3 lớp Data – Business – UI', 15.5, CHART)

doc.add_paragraph('2.2. Mô hình dữ liệu', style='Bac1')
doc.add_paragraph('2.2.1. Các thực thể chính', style='Bac2')
add_text('Kho dữ liệu gồm 6 thực thể: DANH_MUC (5 danh mục), THUONG_HIEU (4 thương hiệu), SAN_PHAM (153 sản phẩm), KHUYEN_MAI (3 mã voucher), DON_HANG và LIEN_HE. Giỏ hàng tách riêng trong localStorage. Mỗi sản phẩm bắt buộc có: MaSP, TenSP, MaDM, MaTH, GiaGoc, GiaKhuyenMai, DanhSachHinhAnh, ThanhPhan, CongDung, MoTaChiTiet, TonKho, LuotBan, TrangThai.')
add_img('diagram-erd.png', 'Hình 2.3. Sơ đồ thực thể – quan hệ (ERD)', 15.5, CHART)
add_table(['Thực thể', 'Trường chính', 'Quan hệ'], [
    ['SAN_PHAM', 'MaSP, TenSP, GiaGoc, GiaKhuyenMai, TonKho', 'Nhiều SP thuộc 1 danh mục / 1 thương hiệu'],
    ['DON_HANG', 'MaDH, TongThanhToan, TrangThaiDonHang', 'Chứa nhiều CHI_TIET_DON_HANG'],
    ['KHUYEN_MAI', 'CodeGiamGia, LoaiGiam, GiaTriGiam', 'Áp dụng cho giỏ/đơn'],
    ['LIEN_HE', 'HoTen, Email, NoiDung, TrangThaiXuLy', 'Độc lập, Admin xử lý'],
], widths=[3.6, 7.0, 5.9])

doc.add_paragraph('2.2.2. Mã hóa đơn và máy trạng thái', style='Bac2')
add_text('Mã đơn duy nhất dạng HZ-YYYYMMDD-XXXX. Trạng thái: Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành, có nhánh Đã hủy (chỉ từ Chờ xác nhận, hoàn tồn kho). Thanh toán là mô phỏng; chỉ xóa giỏ sau khi xác nhận thành công.')
add_img('diagram-order-state.png', 'Hình 2.4. Máy trạng thái đơn hàng', 15.5, CHART)
add_img('diagram-sitemap.png', 'Hình 2.5. Sơ đồ trang web (10 trang)', 15.5, CHART)

doc.add_paragraph('2.3. Cấu trúc trang web', style='Bac1')
add_table(['Trang', 'Chức năng chính'], [
    ['index.html', 'Trang chủ: banner, sản phẩm nổi bật/bán chạy/khuyến mãi'],
    ['about.html', 'Giới thiệu cửa hàng'],
    ['products.html', 'Danh sách sản phẩm, lọc AND, tìm kiếm vector'],
    ['product-detail.html', 'Chi tiết, gallery, chất liệu/công dụng, thêm giỏ'],
    ['promotions.html', 'Voucher và sản phẩm khuyến mãi'],
    ['cart.html', 'Giỏ hàng, áp mã giảm giá'],
    ['checkout.html', 'Điền thông tin, voucher, chọn phương thức thanh toán'],
    ['orders.html', 'Tra cứu đơn, hủy đơn'],
    ['contact.html', 'Form liên hệ + FAQ'],
    ['admin.html', 'Quản trị sản phẩm, đơn, liên hệ, thống kê'],
], widths=[4.5, 12.0])

# ============================================================
# 9. CHƯƠNG 3 — GIAO DIỆN VÀ CHỨC NĂNG
# ============================================================
doc.add_paragraph('Chương 3: Giao diện và chức năng của website', style='Chuong')
doc.add_paragraph('3.1. Giao diện của website', style='Bac1')

def ui_sec(title, img, caption, note):
    doc.add_paragraph(title, style='Bac2')
    add_text(note)
    add_img(img, caption, 16.0)

ui_sec('3.1.1. Giao diện trang chủ', '01-index-hero.png', 'Hình 3.1. Giao diện trang chủ',
       'Trang chủ dùng banner không chữ chồng lấp (text nằm trong HTML, SVG chỉ là nền), thanh điều hướng ngang và 3 khu vực sản phẩm.')
ui_sec('3.1.2. Giao diện danh sách sản phẩm và lọc', '02-products-filtered.png', 'Hình 3.2. Danh sách sản phẩm đã lọc',
       'Bộ lọc AND theo từ khóa, danh mục, thương hiệu, khoảng giá và khuyến mãi; kết quả cập nhật tức thì, đồng bộ URL params.')
ui_sec('3.1.3. Giao diện chi tiết sản phẩm', '03-product-detail.png', 'Hình 3.3. Chi tiết sản phẩm',
       'Trang chi tiết hiển thị gallery, giá gốc/giá KM, thành phần, công dụng, kích thước, bảo hành và nút thêm giỏ.')
ui_sec('3.1.4. Giao diện trang khuyến mãi', '04-promotions.png', 'Hình 3.4. Trang khuyến mãi',
       'Các voucher còn hạn được hiển thị kèm nút sao chép mã; sản phẩm giảm giá hiển thị riêng.')
ui_sec('3.1.5. Giao diện giỏ hàng', '05-cart.png', 'Hình 3.5. Giỏ hàng',
       'Giỏ hàng cho phép đổi số lượng theo tồn kho, xóa dòng, nhập mã giảm giá và xem tóm tắt tiền.')
ui_sec('3.1.6. Giao diện đặt hàng và voucher', '06-checkout.png', 'Hình 3.6. Trang đặt hàng',
       'Form nhận hàng, phương thức thanh toán, ô nhập/chọn voucher ngay trong tóm tắt đơn và checkbox điều khoản.')
ui_sec('3.1.7. Cổng thanh toán mô phỏng', '06b-checkout-after-place.png', 'Hình 3.7. Cổng thanh toán QR',
       'QR VietQR tự sinh nội dung chuyển khoản, có bộ đếm ngược phiên; không có giao dịch tiền thật.')
ui_sec('3.1.8. Giao diện xác nhận và tra cứu đơn', '07-orders.png', 'Hình 3.8. Tra cứu đơn hàng',
       'Sau khi đặt thành công hiện banner mã đơn; tra cứu theo mã hoặc SĐT, xem timeline trạng thái.')
ui_sec('3.1.9. Giao diện liên hệ', '09-contact.png', 'Hình 3.9. Trang liên hệ',
       'Form liên hệ validate đầy đủ, lưu vào kho dùng chung để Admin xử lý.')
ui_sec('3.1.10. Giao diện chat AI', '10-ai-chat.png', 'Hình 3.10. Trợ lý chat AI',
       'Chatbot chạy hoàn toàn trên trình duyệt, trả lời 29 intent tiếng Việt và gợi ý sản phẩm.')
ui_sec('3.1.11. Giao diện đăng nhập quản trị', '11-admin-login.png', 'Hình 3.11. Đăng nhập Admin',
       'Đăng nhập mô phỏng;Phiên được lưu trong sessionStorage.')
ui_sec('3.1.12. Giao diện tổng quan Admin', '12-admin-dashboard.png', 'Hình 3.12. Tổng quan Admin',
       'Các thẻ KPI: số sản phẩm, số đơn, doanh thu và đơn chờ xử lý.')
ui_sec('3.1.13. Quản lý sản phẩm', '13-admin-products.png', 'Hình 3.13. Quản lý sản phẩm',
       'Thêm/sửa/xóa sản phẩm với đầy đủ trường; thay đổi phản ánh tức thì sang phía khách.')
ui_sec('3.1.14. Quản lý đơn hàng', '14-admin-orders.png', 'Hình 3.14. Quản lý đơn hàng',
       'Lọc đơn theo trạng thái, xem chi tiết và chuyển trạng thái hợp lệ theo máy trạng thái.')
ui_sec('3.1.15. Thống kê biểu đồ', '15-admin-stats.png', 'Hình 3.15. Thống kê Admin',
       '4 biểu đồ Chart.js: doanh thu, đơn hàng, tồn kho và cơ cấu sản phẩm.')
ui_sec('3.1.16. Quản lý liên hệ và giao diện mobile', '16-admin-contacts.png', 'Hình 3.16. Quản lý liên hệ',
       'Tin nhắn khách hiển thị tại Admin; giao diện mobile được kiểm tra riêng (xem thêm hình 3.17).')
add_img('13-index-mobile.png', 'Hình 3.17. Giao diện trên điện thoại', 9.5)

doc.add_paragraph('3.2. Chức năng cơ bản của trang web', style='Bac1')
for t in ['Quản lý thông tin sản phẩm: tên, thương hiệu, giá, ảnh, thành phần, công dụng, mô tả chi tiết.',
          'Menu ngang quản lý các trang: Trang chủ, Giới thiệu, Sản phẩm, Khuyến mãi, Liên hệ.',
          'Tìm kiếm sản phẩm theo tên, danh mục hoặc thương hiệu; lọc AND nhiều điều kiện.',
          'Hiển thị sản phẩm nổi bật, bán chạy và chương trình khuyến mãi.']:
    add_bullet(t)
doc.add_paragraph('3.3. Chức năng nâng cao (mức tốt)', style='Bac1')
for t in ['Giỏ hàng localStorage, badge cập nhật mọi trang, freeship theo ngưỡng.',
          'Đặt hàng, voucher, thanh toán mô phỏng QR/thẻ/ví/COD, mã đơn HZ-YYYYMMDD-XXXX.',
          'Quản lý đơn hàng theo máy trạng thái; Admin CRUD đồng bộ sang khách.',
          'Tìm kiếm vector TF-IDF, gợi ý theo hành vi, chat AI và Admin AI, 4 biểu đồ thống kê.']:
    add_bullet(t)
add_text('Biểu đồ dữ liệu thực của dự án (153 sản phẩm, 5 danh mục, 4 thương hiệu) được trình bày trong các hình dưới đây.')
add_img('chart-category.png', 'Hình 3.18. Phân bố sản phẩm theo danh mục', 14.0, CHART)
add_img('chart-brand.png', 'Hình 3.19. Phân bố sản phẩm theo thương hiệu', 14.0, CHART)
add_img('chart-price.png', 'Hình 3.20. Phân bố giá khuyến mãi', 14.0, CHART)
add_img('chart-best.png', 'Hình 3.21. Top 8 sản phẩm bán chạy', 14.0, CHART)

# ============================================================
# 10. KẾT LUẬN VÀ TÀI LIỆU THAM KHẢO
# ============================================================
doc.add_paragraph('KẾT LUẬN', style='Chuong')
add_text('Website Nội thất HZ đã được xây dựng hoàn chỉnh với 10 trang, đáp ứng đầy đủ các yêu cầu của đề tài ở mức tốt: giao diện đẹp mắt theo phong cách Modern Warm Minimalist/Japandi, menu ngang, tìm kiếm theo tên/danh mục/thương hiệu, hiển thị sản phẩm nổi bật/bán chạy/khuyến mãi, giỏ hàng, đặt hàng, voucher, thanh toán trực tuyến mô phỏng, quản lý đơn hàng và thống kê.')
add_text('Toàn bộ mã nguồn dùng HTML5/CSS3/JS ES6+/jQuery thuần, JSON + localStorage, tương thích Adobe Dreamweaver 2021 với template .dwt và đường dẫn tương đối. Đồ án cũng bổ sung các chức năng nâng cao: tìm kiếm vector TF-IDF, gợi ý theo hành vi, chat AI và Admin AI — vượt mức tốt theo thang đánh giá của bộ môn.')
add_text('Hướng phát triển tiếp theo: thay localStorage bằng cơ sở dữ liệu và API thật, tích hợp cổng thanh toán thật, và triển khai hosting để cửa hàng sử dụng thực tế.')

doc.add_paragraph('TÀI LIỆU THAM KHẢO', style='Chuong')
for t in [
    '[1] W3Schools. HTML Tutorial. https://www.w3schools.com/html/',
    '[2] W3Schools. CSS Tutorial. https://www.w3schools.com/css/',
    '[3] W3Schools. JavaScript Tutorial. https://www.w3schools.com/js/',
    '[4] W3Schools. jQuery Tutorial. https://www.w3schools.com/jquery/',
    '[5] Adobe. Dreamweaver 2021 User Guide. https://helpx.adobe.com/dreamweaver.html',
    '[6] Adobe. Photoshop User Guide. https://helpx.adobe.com/photoshop.html',
    '[7] Tài liệu dự án HZ: docs/00-tong-quan.md ÷ docs/12-review-toan-he-thong.md.',
]: add_text(t, indent=False)

doc.add_paragraph('DANH MỤC CÁC HÌNH ẢNH', style='Chuong')
figures = [
    'Hình 2.1. Sơ đồ use case hệ thống', 'Hình 2.2. Kiến trúc 3 lớp Data – Business – UI',
    'Hình 2.3. Sơ đồ ERD', 'Hình 2.4. Máy trạng thái đơn hàng', 'Hình 2.5. Sơ đồ trang web',
] + ['Hình 3.%d. %s' % (i, t) for i, t in enumerate([
    'Giao diện trang chủ', 'Danh sách sản phẩm đã lọc', 'Chi tiết sản phẩm', 'Trang khuyến mãi',
    'Giỏ hàng', 'Trang đặt hàng', 'Cổng thanh toán QR', 'Tra cứu đơn hàng', 'Trang liên hệ',
    'Trợ lý chat AI', 'Đăng nhập Admin', 'Tổng quan Admin', 'Quản lý sản phẩm',
    'Quản lý đơn hàng', 'Thống kê Admin', 'Quản lý liên hệ', 'Giao diện mobile',
    'Phân bố theo danh mục', 'Phân bố theo thương hiệu', 'Phân bố giá', 'Top 8 bán chạy',
], 1)]
for f in figures:
    p = doc.add_paragraph(style='toc 1'); p.add_run(f)

# ---- update fields on open ----
settings = doc.settings.element
update = OxmlElement('w:updateFields'); update.set(qn('w:val'), 'true'); settings.append(update)

doc.save(str(OUT))
print('Saved:', OUT, 'paragraphs:', len(doc.paragraphs), 'tables:', len(doc.tables))
