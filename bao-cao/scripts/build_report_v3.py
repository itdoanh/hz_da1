# -*- coding: utf-8 -*-
"""Báo cáo v3 HZ — theo outline Chương I/II/III của đề tài, giữ form mẫu trường.
Nguồn: file docx mẫu 'Báo cáo trang web bán máy in' (styles/lề giữ nguyên).
Số liệu: 148 SP, 5 danh mục, 4 thương hiệu, 3 voucher (data/products.json hiện hành).
Ảnh: bao-cao/report-images-v3 (PC 1280 + mobile 375, chụp 14/12/2026) + assets-report.
"""
from docx import Document
from docx.shared import Cm, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from pathlib import Path
import json, collections

ROOT = Path(r'C:\code\hz')
TEMPLATE = ROOT / 'Báo cáo trang web bán máy in - Phạm Ngọc Thịnh.docx'
OUT = ROOT / 'bao-cao' / 'BaoCao_HZ_v4_theo_mau_de_tai.docx'
IMG = ROOT / 'bao-cao' / 'report-images-v3'
CHART = ROOT / 'bao-cao' / 'assets-report'
OLDIMG = ROOT / 'docs' / 'review-images'

# ---------- biểu đồ số liệu thật (148 SP) ----------
products = json.loads((ROOT/'data/products.json').read_text(encoding='utf-8'))
cats = collections.Counter(p['TenDM'] for p in products)
brands = collections.Counter(p['TenTH'] for p in products)
top8 = sorted(products, key=lambda x: -x.get('LuotBan',0))[:8]
def make_charts():
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    plt.rcParams['font.family']='DejaVu Sans'
    C1,C2,C3='#5C4033','#C87D55','#8A6D5B'
    fig,ax=plt.subplots(figsize=(8,3.6))
    ax.barh(list(cats.keys())[::-1], list(cats.values())[::-1], color=[C1,C2,C3,C1,C2])
    for i,v in enumerate(list(cats.values())[::-1]): ax.text(v+0.6,i,str(v),va='center',fontsize=11)
    ax.set_title('Phân bố sản phẩm theo danh mục (148 SP)',fontsize=13,weight='bold'); ax.set_xlim(0,max(cats.values())*1.18)
    fig.tight_layout(); fig.savefig(CHART/'chart-category-v3.png',dpi=180); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,3.2))
    ax.bar(list(brands.keys()), list(brands.values()), color=C2)
    for i,v in enumerate(brands.values()): ax.text(i,v+0.7,str(v),ha='center',fontsize=11)
    ax.set_title('Phân bố sản phẩm theo thương hiệu',fontsize=13,weight='bold'); ax.set_ylim(0,max(brands.values())*1.2)
    fig.tight_layout(); fig.savefig(CHART/'chart-brand-v3.png',dpi=180); plt.close(fig)
    fig,ax=plt.subplots(figsize=(8,4.0))
    names=[p['TenSP'][:26] for p in top8][::-1]; vals=[p['LuotBan'] for p in top8][::-1]
    ax.barh(names,vals,color=C1)
    for i,v in enumerate(vals): ax.text(v+4,i,str(v),va='center',fontsize=10)
    ax.set_title('Top 8 sản phẩm bán chạy (theo lượt bán)',fontsize=13,weight='bold'); ax.set_xlim(0,max(vals)*1.18)
    fig.tight_layout(); fig.savefig(CHART/'chart-best-v3.png',dpi=180); plt.close(fig)
    promo=[p for p in products if p.get('GiaKhuyenMai',0)<p.get('GiaGoc',0)]
    import statistics
    fig,ax=plt.subplots(figsize=(8,3.4))
    ax.hist([p['GiaKhuyenMai']/1e6 for p in promo],bins=10,color=C2,edgecolor='white')
    ax.set_title(f'Phân bố giá khuyến mãi ({len(promo)}/{len(products)} SP có giảm giá, triệu đồng)',fontsize=12,weight='bold')
    ax.set_xlabel('Giá khuyến mãi (triệu đồng)'); ax.set_ylabel('Số sản phẩm')
    fig.tight_layout(); fig.savefig(CHART/'chart-price-v3.png',dpi=180); plt.close(fig)
make_charts()

doc = Document(TEMPLATE)
def set_cell_text(cell, text, bold=False, size=13, align=None):
    cell.text=''
    p=cell.paragraphs[0]
    if align is not None: p.alignment=align
    r=p.add_run(text); r.font.name='Times New Roman'; r.font.size=Pt(size); r.bold=bold
    r._element.rPr.rFonts.set(qn('w:eastAsia'),'Times New Roman')
    return p
def add_text(text, style=None, align=None, bold=False, size=None, indent=True):
    p=doc.add_paragraph(style=style)
    if align is not None: p.alignment=align
    if style is None and indent: p.paragraph_format.first_line_indent=Cm(1.0)
    r=p.add_run(text)
    r.font.name='Times New Roman'
    if bold: r.bold=True
    if size: r.font.size=Pt(size)
    return p
def add_bullet(text): return add_text('- '+text, indent=False)
def add_code(text):
    p=doc.add_paragraph(); p.paragraph_format.left_indent=Cm(1.2); p.paragraph_format.space_before=Pt(4); p.paragraph_format.space_after=Pt(6)
    try: pPr=p._p.get_or_add_pPr(); shd=OxmlElement('w:shd'); shd.set(qn('w:fill'),'F2ECE5'); pPr.append(shd)
    except Exception: pass
    for ln in text.strip('\n').split('\n'):
        r=p.add_run(ln+'\n'); r.font.name='Consolas'; r.font.size=Pt(10.5)
    return p
fig_no=[0]
def add_img(name, caption, width=16.0, folder=IMG):
    src=folder/name
    if not src.exists(): print('MISSING',src); return
    p=doc.add_paragraph(style='bHinhAnh'); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    p.add_run().add_picture(str(src), width=Cm(width))
    c=doc.add_paragraph(style='bHinhAnh'); c.alignment=WD_ALIGN_PARAGRAPH.CENTER
    c.add_run(caption).italic=True
    return p
def add_page_break(): doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
def set_repeat_header(row):
    trPr=row._tr.get_or_add_trPr(); el=OxmlElement('w:tblHeader'); el.set(qn('w:val'),'true'); trPr.append(el)
def add_table(headers, rows, widths=None, hsize=12, bsize=11):
    t=doc.add_table(rows=1, cols=len(headers)); t.style='Table Grid'; t.alignment=WD_TABLE_ALIGNMENT.CENTER
    for i,h in enumerate(headers): set_cell_text(t.rows[0].cells[i],h,bold=True,size=hsize,align=WD_ALIGN_PARAGRAPH.CENTER)
    set_repeat_header(t.rows[0])
    for row in rows:
        cells=t.add_row().cells
        for i,v in enumerate(row): set_cell_text(cells[i],str(v),size=bsize)
    if widths:
        for r in t.rows:
            for i,w in enumerate(widths): r.cells[i].width=Cm(w)
    doc.add_paragraph(); return t
def h_chuong(t): doc.add_paragraph(t, style='Chuong')
def h1(t): doc.add_paragraph(t, style='Bac1')
def h2(t): doc.add_paragraph(t, style='Bac2')
def center(text,size=14,bold=False,style=None):
    p=doc.add_paragraph(style=style); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    r=p.add_run(text); r.font.name='Times New Roman'; r.font.size=Pt(size); r.bold=bold
    r._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Times New Roman'); return p

# xóa nội dung cũ, giữ styles/sections của mẫu
body=doc.element.body
for child in list(body):
    if child.tag!=qn('w:sectPr'): body.remove(child)

# ===== TRANG BÌA =====
cover=doc.add_table(rows=1,cols=1); cover.alignment=WD_TABLE_ALIGNMENT.CENTER
cell=cover.cell(0,0); cell.text=''
lines=[('TRƯỜNG ĐẠI HỌC CÔNG NGHIỆP VIỆT – HUNG',15,True),('KHOA CÔNG NGHỆ THÔNG TIN',14,True),('',8,False),('',8,False),('',8,False),
('ĐỒ ÁN HỌC PHẦN 2',15,True),('',8,False),('XÂY DỰNG WEBSITE CHO CỬA HÀNG',18,True),('KINH DOANH NỘI THẤT',18,True),('',10,False),('',10,False),('',10,False),
('CHUYÊN NGÀNH: CÔNG NGHỆ THÔNG TIN',14,False),('',8,False),('',8,False),('HÀ NỘI, NĂM 2026',14,False)]
for idx,(text,size,bold) in enumerate(lines):
    p=cell.paragraphs[0] if idx==0 else cell.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER
    run=p.add_run(text); run.font.name='Times New Roman'; run.font.size=Pt(size); run.bold=bold
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn('w:eastAsia'),'Times New Roman')
add_page_break()

# ===== PHIẾU GIAO ĐỀ TÀI =====
center('PHIẾU GIAO ĐỀ TÀI',16,True); center('TRƯỜNG ĐẠI HỌC CÔNG NGHIỆP VIỆT-HUNG'); center('KHOA CÔNG NGHỆ THÔNG TIN')
doc.add_paragraph(); center('ĐỒ ÁN HỌC PHẦN 2',14,True)
add_text('Hệ đào tạo: Cao đẳng, Đại học \t\t\tChuyên ngành: Công nghệ thông tin',indent=False)
add_text('Đề tài số: 01',indent=False); add_text('Tên đề tài: Xây dựng website cho cửa hàng kinh doanh nội thất',indent=False,bold=True)
for text,bold in [
 ('1. Yêu cầu về kiến thức, kỹ năng:',True),
 ('Tìm hiểu các khái niệm cơ bản về lập trình web, nghiên cứu các ngôn ngữ định dạng web HTML, CSS, JavaScript, jQuery.',False),
 ('Sử dụng công cụ xây dựng web Dreamweaver để thiết kế.',False),
 ('Kết hợp sử dụng công cụ Photoshop để chỉnh sửa giao diện và banner.',False),
 ('2. Yêu cầu về chương trình:',True),
 ('Xây dựng hệ thống quản lý thông tin sản phẩm: tên sản phẩm, thương hiệu, giá bán, hình ảnh, thành phần, công dụng và mô tả chi tiết.',False),
 ('Tổ chức website theo menu ngang quản lý các trang thông tin: Trang chủ, Giới thiệu, Sản phẩm, Liên hệ.',False),
 ('Xây dựng chức năng tìm kiếm sản phẩm theo tên sản phẩm, danh mục hoặc thương hiệu.',False),
 ('Hiển thị các sản phẩm nổi bật, sản phẩm bán chạy và chương trình khuyến mãi.',False),
 ('3. Nộp kết quả:',True),
 ('Báo cáo (theo mẫu của bộ môn); mã nguồn chương trình, file báo cáo.',False),
 ('4. Đánh giá:',True),
 ('Mức đạt: Thực hiện được các yêu cầu về tìm hiểu lý thuyết và xây dựng được giao diện website cơ bản.',False),
 ('Mức khá: Đạt được các yêu cầu mức đạt và có thêm các chức năng nâng cao.',False),
 ('Mức tốt: Đạt được các yêu cầu mức khá, thiết kế website đẹp mắt, sáng tạo, có các chức năng nâng cao như giỏ hàng, đặt hàng, quản lý đơn hàng và thanh toán trực tuyến.',False),
 ('5. Các yêu cầu khác:',True),
 ('Gửi lịch làm việc cho GVHD; mỗi tuần phải liên hệ với GV hướng dẫn ít nhất 1 lần qua email.',False),
 ('Số lượng sinh viên tham gia tối đa: 02 sinh viên. Thời gian thực hiện: Theo lịch của bộ môn.',False),
]: add_text(text,indent=False,bold=bold)
add_text('Danh sách sinh viên thực hiện đề tài: Đỗ Ngọc Hải',indent=False)
add_text('Thời gian thực hiện: Theo lịch của bộ môn',indent=False)
add_text('Tài liệu tham khảo:',indent=False)
for t in ['[1] Giáo trình Lập trình Web – Khoa Công nghệ thông tin, Trường ĐHCN Việt-Hung.','[2] W3Schools – HTML, CSS, JavaScript, jQuery (https://www.w3schools.com).','[3] Tài liệu Adobe Dreamweaver 2021 và Adobe Photoshop.','[4] Tài liệu nội bộ dự án HZ: docs/00 ÷ docs/12 (thư mục gốc dự án).']:
    add_text(t,indent=False)
add_page_break()
for _ in range(3): doc.add_paragraph()
t=doc.add_table(rows=2,cols=2); t.alignment=WD_TABLE_ALIGNMENT.CENTER
set_cell_text(t.cell(0,0),'Thông qua tổ bộ môn',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER)
set_cell_text(t.cell(0,1),'Người biên soạn',bold=True,align=WD_ALIGN_PARAGRAPH.CENTER)
set_cell_text(t.cell(1,0),'',align=WD_ALIGN_PARAGRAPH.CENTER)
set_cell_text(t.cell(1,1),'Phan Mạnh Chung\n0988456586\ntoi.ck2@gmail.com',align=WD_ALIGN_PARAGRAPH.CENTER)
add_page_break()

# ===== NHẬN XÉT =====
center('NHẬN XÉT ĐỒ ÁN HỌC PHẦN',15,True); center('XÂY DỰNG WEBSITE CHO CỬA HÀNG KINH DOANH NỘI THẤT'); center('Chuyên ngành: Công nghệ thông tin')
doc.add_paragraph(); add_text('(Nhận xét của GV hướng dẫn\t\tNhận xét của GV phản biện)',indent=False); doc.add_paragraph()
add_text('Họ tên sinh viên: Đỗ Ngọc Hải',indent=False); add_text('Tên đề tài: Xây dựng website cho cửa hàng kinh doanh nội thất',indent=False)
add_text('Người nhận xét (họ tên, học hàm, học vị):',indent=False); add_text('Đơn vị công tác (nếu có):',indent=False)
add_text('Ý KIẾN NHẬN XÉT',indent=False,bold=True)
for q in ['1. Về nội dung & đánh giá thực hiện nhiệm vụ nghiên cứu của đề tài:','2. Về phương pháp nghiên cứu, độ tin cậy của các số liệu:','3. Về kết quả của đề tài:','4. Những thiếu sót và vấn đề cần làm rõ (nếu có):','5. Ý kiến kết luận (mức độ đáp ứng yêu cầu đối với đồ án học phần):','6. Câu hỏi người nhận xét dành cho sinh viên (nếu có):']:
    add_text(q,indent=False)
    for _ in range(3): doc.add_paragraph()
add_text('Kết luận:    Đồng ý /   Không đồng ý cho phép sinh viên được tham dự bảo vệ kết quả trước hội đồng.',indent=False)
add_page_break(); center('ĐÁNH GIÁ ĐIỂM',14,True)
for _ in range(6): doc.add_paragraph()
add_text('Ngày………tháng……. năm…….',indent=False); center('NGƯỜI NHẬN XÉT',13,True); center('(chữ ký & họ tên)')
add_page_break()

# ===== LỜI MỞ ĐẦU + NHẬT KÝ + MỤC LỤC =====
h_chuong('LỜI MỞ ĐẦU')
add_text('Trong thời đại công nghệ số, mua sắm trực tuyến đã trở thành xu hướng phổ biến. Các cửa hàng nội thất truyền thống nếu chỉ bán tại showroom sẽ gặp khó khăn trong việc giới thiệu sản phẩm đến khách hàng ở xa, cập nhật giá và khuyến mãi, cũng như quản lý đơn hàng. Việc xây dựng một website bán hàng với giao diện thân thiện, tìm kiếm tiện lợi và quản lý tập trung là giải pháp thiết thực cho bài toán này.')
add_text('Đồ án "Xây dựng website cho cửa hàng kinh doanh nội thất" (thương hiệu HZ) được thực hiện nhằm xây dựng một hệ thống hoàn chỉnh phục vụ khách hàng và quản trị viên: khách xem sản phẩm, tìm kiếm theo tên/danh mục/thương hiệu/khoảng giá, dùng voucher, thêm vào giỏ, đặt hàng và thanh toán trực tuyến mô phỏng; quản trị viên quản lý sản phẩm, đơn hàng, liên hệ và xem thống kê bằng biểu đồ.')

add_text('Điểm nhấn của đồ án bên cạnh các yêu cầu cơ bản của bộ môn là các chức năng nâng cao chạy hoàn toàn trên trình duyệt: tìm kiếm vector TF-IDF có bỏ dấu tiếng Việt và tự nạp lại chỉ mục khi Admin thêm sản phẩm mới; hệ gợi ý cá nhân hóa học từ hành vi xem/tìm/mua có suy giảm theo thời gian; trợ lý AI siêu nhẹ (HZ Light AI) trả lời câu hỏi bằng tiếng Việt có dấu hoặc không dấu, gợi ý sản phẩm kèm thẻ bấm được và phân tích quản trị cho Admin; trang quản trị thống kê thời gian thực bằng Chart.js. Toàn bộ hệ thống dùng HTML5/CSS3/JavaScript ES6+/jQuery thuần, dữ liệu JSON + localStorage, tương thích Adobe Dreamweaver.')
add_text('Em xin gửi lời cảm ơn chân thành đến Ban Giám Hiệu Trường Đại học Công nghiệp Việt-Hung, Khoa Công nghệ thông tin, và thầy Phan Mạnh Chung đã tận tình hướng dẫn trong suốt quá trình thực hiện đồ án.')
h_chuong('NHẬT KÝ THỰC HIỆN ĐỀ TÀI')
add_table(['Thời gian','Công việc','Ghi chú'],[
 ['Tuần 1','Nhận đề tài, tìm hiểu lý thuyết HTML/CSS/JS/jQuery, công cụ Dreamweaver và Photoshop','GVHD'],
 ['Tuần 2','Khảo sát yêu cầu, xây dựng sơ đồ trang, design system và tài liệu docs/00÷02','Email GVHD'],
 ['Tuần 3','Xây dựng cấu trúc 10 trang HTML, CSS tokens/BEM và dữ liệu JSON mẫu (148 SP)','Email GVHD'],
 ['Tuần 4','Code luồng khách: danh sách/lọc/tìm kiếm vector, chi tiết, giỏ hàng, checkout QR, đơn hàng','Email GVHD'],
 ['Tuần 5','Code trang quản trị, thống kê Chart.js, Chat AI khách + Admin AI, gợi ý theo hành vi','Email GVHD'],
 ['Tuần 6','Kiểm thử trên trình duyệt thật (PC + mobile), chụp ảnh giao diện, hoàn thiện báo cáo','Nộp bài'],
],widths=[3.0,10.5,3.0])
h_chuong('MỤC LỤC')
toc_p=doc.add_paragraph(); run=toc_p.add_run()
fld=OxmlElement('w:fldChar'); fld.set(qn('w:fldCharType'),'begin'); run._r.append(fld)
run2=toc_p.add_run(); instr=OxmlElement('w:instrText'); instr.set(qn('xml:space'),'preserve'); instr.text=' TOC \\o "1-3" \\h \\z \\u '; run2._r.append(instr)
run3=toc_p.add_run(); fld2=OxmlElement('w:fldChar'); fld2.set(qn('w:fldCharType'),'separate'); run3._r.append(fld2)
run4=toc_p.add_run('(Mở file trong Word → chuột phải → Update Field để cập nhật số trang)'); run4.italic=True
run5=toc_p.add_run(); fld3=OxmlElement('w:fldChar'); fld3.set(qn('w:fldCharType'),'end'); run5._r.append(fld3)
add_page_break()

# ============================================================
# CHƯƠNG I — TỔNG QUAN VỀ WEBSITE
# ============================================================
h_chuong('CHƯƠNG I: TỔNG QUAN VỀ WEBSITE')
h1('1.1. Các khái niệm cơ bản về website')
h2('1.1.1. Khái niệm website')
add_text('Website (trang web/tập hợp các trang web) là một hệ thống thông tin được tổ chức trên Internet hoặc mạng nội bộ, bao gồm các trang tài liệu được liên kết với nhau bằng siêu liên kết (hyperlink), được truy cập qua trình duyệt web bằng địa chỉ URL. Mỗi trang web là một tập tin HTML kết hợp CSS để trình bày và JavaScript để tương tác; người dùng không cần cài đặt phần mềm riêng mà chỉ cần trình duyệt.')
add_text('Theo quy mô sử dụng, website phục vụ nhiều mục đích: giới thiệu thông tin, thương mại điện tử (bán hàng trực tuyến), dịch vụ trực tuyến, mạng xã hội, cổng thông tin... Đề tài của đồ án thuộc loại website thương mại điện tử phục vụ bán hàng nội thất: vừa trưng bày sản phẩm, vừa hỗ trợ khách hàng đặt hàng trực tuyến và giúp cửa hàng quản trị tập trung.')
h2('1.1.2. Cấu trúc cơ bản của một website')
add_text('Một website hoàn chỉnh thường gồm các thành phần sau:')
for t in ['Giao diện người dùng (frontend): các trang HTML/CSS/JS hiển thị trên trình duyệt — gồm trang chủ, trang danh sách, trang chi tiết, trang giỏ hàng, trang quản trị...',
 'Điều hướng (navigation): menu ngang/dọc, liên kết giữa các trang, đường dẫn phân cấp giúp người dùng di chuyển mạch lạc trong site.',
 'Nội dung (content): văn bản, hình ảnh, video... được tổ chức theo chủ đề; với website bán hàng là thông tin sản phẩm (tên, giá, hình ảnh, mô tả...).',
 'Dữ liệu: thông tin sản phẩm, khách hàng, đơn hàng... được lưu trong cơ sở dữ liệu hoặc tập tin dữ liệu và được chương trình đọc/ghi khi cần.',
 'Phần xử lý (backend/logic): chương trình phía máy chủ hoặc phía trình duyệt xử lý tìm kiếm, tính tiền, đặt hàng, quản lý...',
 'Tên miền và máy chủ lưu trữ (hosting): nơi đặt toàn bộ mã nguồn và dữ liệu để website truy cập được qua Internet.']:
    add_bullet(t)
add_text('Trong đồ án này, website HZ được tổ chức thành 10 trang (9 trang khách hàng + 1 trang quản trị), điều hướng bằng thanh menu ngang dùng chung trên mọi trang, nội dung sản phẩm gồm 148 sản phẩm, 5 danh mục, 4 thương hiệu. Phần xử lý chạy phía trình duyệt bằng JavaScript, dữ liệu lưu bằng JSON và localStorage (phù hợp phạm vi đồ án tĩnh, không cần máy chủ cơ sở dữ liệu).')
add_img('diagram-sitemap.png','Hình 1.1. Sơ đồ cấu trúc và quan hệ giữa các trang của website HZ',15.5,CHART)
h2('1.1.3. Web tĩnh')
add_text('Website tĩnh (static website) là website mà nội dung các trang được xây dựng sẵn trong tập tin HTML và không thay đổi theo yêu cầu người dùng; máy chủ chỉ gửi nguyên tập tin đó về trình duyệt. Ưu điểm: tốc độ tải nhanh, đơn giản, chi phí thấp, bảo mật cao vì không có cơ sở dữ liệu phía máy chủ. Hạn chế: khó cập nhật nội dung hàng loạt, muốn thay đổi phải sửa từng trang.')
add_text('Website HZ thuộc loại web tĩnh phía trình duyệt: 10 trang HTML cố định, tuy nhiên nhờ JavaScript và localStorage mà trải nghiệm người dùng vẫn động (lọc sản phẩm tức thì, giỏ hàng lưu bền, Admin sửa sản phẩm phản ánh ngay sang phía khách mà không tải lại trang). Đây là hướng tiếp cận "tĩnh về lưu trữ, động về tương tác" rất phù hợp với yêu cầu đồ án.')
h2('1.1.4. Web động')
add_text('Website động (dynamic website) là website mà nội dung trang được sinh ra tại thời điểm truy cập bởi chương trình chạy trên máy chủ, kết hợp dữ liệu trong cơ sở dữ liệu (ví dụ PHP/Node.js + MySQL/MongoDB). Ưu điểm: dễ cập nhật dữ liệu tập trung, cá nhân hóa theo người dùng, quản lý nhiều người dùng đồng thời. Hạn chế: cần máy chủ mạnh, chi phí vận hành và bảo mật cao hơn.')
add_text('Bảng dưới đây so sánh hai loại hình và vị trí của đồ án HZ:')
add_table(['Tiêu chí','Web tĩnh','Web động','Đồ án HZ'],[
 ['Cách sinh trang','Có sẵn trong HTML','Máy chủ sinh theo yêu cầu','HTML có sẵn, JS sinh nội dung động'],
 ['Dữ liệu','Trong tập tin trang','CSDL máy chủ','JSON + localStorage trình duyệt'],
 ['Cập nhật','Sửa từng trang','Sửa CSDL tập trung','Sửa kho dùng chung (Admin)'],
 ['Chi phí/vận hành','Thấp','Cao hơn','Thấp, chạy offline được'],
 ['Phù hợp','Giới thiệu, đồ án tĩnh','Thương mại điện tử lớn','Đồ án học phần mức Tốt'],
],widths=[3.2,4.2,4.6,4.5])
add_text('Hướng phát triển sau đồ án: thay localStorage bằng API + cơ sở dữ liệu máy chủ để nhiều thiết bị đồng bộ dữ liệu, tích hợp cổng thanh toán thật và triển khai hosting — khi đó website chuyển dần từ tĩnh sang động mà không phải viết lại giao diện.')
h1('1.2. Phần mềm thiết kế và phát triển website Adobe Dreamweaver')
add_text('Adobe Dreamweaver là phần mềm thiết kế và phát triển website trực quan của hãng Adobe, hỗ trợ đồng thời hai chế độ: xem trực quan (WYSIWYG) và soạn mã HTML/CSS/JavaScript nâng cao. Dreamweaver đặc biệt mạnh ở các tính năng: quản lý site tập trung (Site Definition), template (.dwt) dùng chung cho nhiều trang, kiểm tra liên kết hỏng (Check Links), xem trước đa thiết bị (Live View/Device Preview) và đồng bộ file lên máy chủ.')
add_text('Trong đồ án, Dreamweaver được sử dụng đúng vai trò của bộ môn yêu cầu:')
for t in ['Định nghĩa Site "Nội thất HZ" (file hz-noithat.site.ste) trỏ tới thư mục gốc dự án c:\\code\\hz — toàn bộ 10 trang, CSS, JS, ảnh đều quản lý trong một site thống nhất.',
 'Hai template Templates/hz-client.dwt (9 trang khách) và Templates/hz-admin.dwt (trang quản trị): Header/Footer nằm ở vùng khóa dùng chung, mỗi trang chỉ sửa các vùng Editable Region (tiêu đề trang, meta description, nội dung chính, script riêng). Sửa khung một lần rồi Update Templates là đồng bộ cho mọi trang.',
 'Kiểm tra liên kết bằng Site → Check Links Sitewide và xem giao diện bằng Live View; đồng thời mã nguồn vẫn mở/thao tác bình thường trong VS Code/Cursor trên cùng thư mục gốc (đường dẫn tương đối), không xung đột.',
 'Kết hợp Adobe Photoshop để xử lý banner và ảnh sản phẩm (file gốc .psd trong assets/psd/), xuất sang WebP/JPG/SVG nhẹ cho web; Dreamweaver là nơi lắp ghép và kiểm tra cuối cùng trước khi chạy thử.']:
    add_bullet(t)
add_text('Nhờ tuân thủ đường dẫn tương đối và không dùng framework nặng, mã nguồn HZ vừa soạn được bằng Dreamweaver, vừa chạy trực tiếp bằng trình duyệt hoặc Live Server mà không cần bước biên dịch.')

# ============================================================
# CHƯƠNG II — CƠ SỞ LÝ THUYẾT
# ============================================================
h_chuong('CHƯƠNG II: CƠ SỞ LÝ THUYẾT')
h1('2.1. Tổng quan về HTML')
h2('2.1.1. Ngôn ngữ HTML')
add_text('HTML (HyperText Markup Language — ngôn ngữ đánh dấu siêu văn bản) là ngôn ngữ chuẩn dùng để cấu trúc nội dung của trang web. HTML không phải ngôn ngữ lập trình mà là ngôn ngữ đánh dấu: nội dung được bao bởi các thẻ (tag) để trình duyệt hiểu đâu là tiêu đề, đoạn văn, hình ảnh, liên kết, bảng, biểu mẫu... HTML5 là phiên bản hiện hành, bổ sung các thẻ ngữ nghĩa (semantic) như header, nav, main, section, article, aside, footer giúp cấu trúc trang rõ ràng cho cả người đọc, công cụ tìm kiếm và trình đọc màn hình.')
add_text('Trong dự án HZ, toàn bộ 10 trang đều dùng HTML5 ngữ nghĩa: mỗi trang đúng một thẻ h1, header/nav/main/footer dùng chung qua template Dreamweaver, mọi hình ảnh đều có thuộc tính alt mô tả cho người dùng khiếm thị và SEO.')
h2('2.1.2. Cấu trúc của HTML')
add_text('Một tài liệu HTML chuẩn gồm phần khai báo và hai phần chính head và body. Cấu trúc mẫu của một trang HZ:')
add_code('''<!DOCTYPE html>
<html lang="vi">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Nội thất HZ — Trang chủ</title>
  <link rel="stylesheet" href="css/tokens.css">
  <link rel="stylesheet" href="css/layout.css">
  <link rel="stylesheet" href="css/pages.css">
</head>
<body>
  <header> ... menu ngang, tìm kiếm, giỏ hàng ... </header>
  <main> ... nội dung riêng của từng trang ... </main>
  <footer> ... thông tin liên hệ ... </footer>
  <script src="assets/js/jquery.min.js"></script>
  <script src="js/data-store.js"></script>
</body>
</html>''')
for t in ['<!DOCTYPE html>: khai báo tài liệu theo chuẩn HTML5.',
 '<head>: chứa thông tin về trang (charset UTF-8 hỗ trợ tiếng Việt, viewport cho mobile, title, meta description) và liên kết CSS.',
 '<body>: chứa toàn bộ nội dung hiển thị gồm header (điều hướng), main (nội dung chính) và footer; cuối body thường đặt thẻ script để trang tải xong mới chạy JavaScript.']:
    add_bullet(t)
h2('2.1.3. Các thẻ của tập tin HTML')
add_text('Các thẻ HTML thông dụng trong đồ án được tổng hợp trong bảng sau:')
add_table(['Nhóm thẻ','Thẻ tiêu biểu','Vai trò / điểm dùng trong HZ'],[
 ['Kết cấu trang','header, nav, main, section, article, aside, footer','Khung dùng chung mọi trang; section cho từng khối sản phẩm'],
 ['Tiêu đề & văn bản','h1–h6, p, span, strong, small','Đúng 1 h1/trang; phân cấp tiêu đề rõ ràng'],
 ['Liên kết & điều hướng','a, ul/li (menu)','Menu ngang 6 mục; link tương đối tới 10 trang'],
 ['Hình ảnh','img (src, alt, width, height, loading)','Ảnh SP/banner, lazy-load, có alt'],
 ['Danh sách SP','article.hz-card, ul.hz-grid','Mỗi sản phẩm là một thẻ card'],
 ['Biểu mẫu','form, input, select, textarea, label, button','Tìm kiếm, lọc, giỏ hàng, checkout, liên hệ'],
 ['Bảng','table, tr, th, td','Bảng quản lý đơn/sản phẩm ở Admin'],
],widths=[3.4,5.0,8.1])
h2('2.1.4. Chèn hình ảnh và thiết lập liên kết')
add_text('Chèn hình ảnh: dùng thẻ img với thuộc tính src (đường dẫn tương đối), alt (mô tả thay thế), width/height (kích thước khai báo trước để tránh nhảy bố cục), loading="lazy" cho ảnh dưới màn hình đầu tiên và fetchpriority="high" cho banner đầu trang. Ví dụ banner trang chủ HZ sau khi được thiết kế lại để hiển thị nguyên vẹn tỉ lệ gốc 1672×941:')
add_code('''<img class="hz-hero__art" src="assets/images/banners/hero-1.webp"
     alt="Nội thất tân cổ điển HZ" width="1672" height="941" fetchpriority="high">''')
add_text('Thiết lập liên kết: dùng thẻ a với thuộc tính href bằng đường dẫn tương đối (ví dụ products.html?category=DM01, product-detail.html?id=SP001) để toàn bộ site mở được trong Dreamweaver, Live Server hay hosting mà không phụ thuộc tên miền. Trang sản phẩm nhận tham số trên URL (?q= từ khóa, ?category= danh mục, ?brand= thương hiệu, ?promotion=1 khuyến mãi) nhờ đó chia sẻ liên kết là giữ nguyên bộ lọc.')
add_text('Nguyên tắc đường dẫn tương đối cũng áp dụng cho CSS/JS/ảnh (../css/, ../js/, ../assets/ trong template .dwt trỏ từ thư mục Templates/).')

h1('2.2. Tổng quan về CSS')
h2('2.2.1. Ngôn ngữ CSS')
add_text('CSS (Cascading Style Sheets) là ngôn ngữ dùng để trình bày tài liệu HTML: màu sắc, phông chữ, khoảng cách, bố cục, hiệu ứng và đáp ứng theo thiết bị. CSS cho phép tách nội dung (HTML) khỏi hình thức (CSS) — đổi một định nghĩa là đổi toàn site, rất thuận tiện cho bảo trì và cho việc quản lý bằng Dreamweaver.')
add_text('Dự án HZ tổ chức CSS thành 5 tập tin theo vai trò: reset.css (xóa định dạng mặc định), tokens.css (biến thiết kế dùng chung), layout.css (header/footer/lưới trang), components.css (nút/thẻ/thông báo dùng lại) và pages.css (định dạng từng trang, gồm cả chat AI). Cách này giúp mỗi thành phần chỉ sửa đúng một nơi.')
h2('2.1.2. Các thuộc tính cơ bản trong CSS'.replace('2.1.2','2.2.2'))
add_text('Các thuộc tính CSS được dùng nhiều nhất trong đồ án:')
add_table(['Nhóm','Thuộc tính tiêu biểu','Ứng dụng tại HZ'],[
 ['Màu & chữ','color, background, font-family, font-size, line-height','Bảng màu gỗ óc chó/đồng/đất nung qua biến --color-*'],
 ['Kích thước & khoảng cách','width, height, max-width, margin, padding','Container 1280px; lưới khoảng cách 8px (--space-*)'],
 ['Bố cục','display (flex/grid/block), flex-direction, grid-template-columns, gap, position','Thanh điều hướng flex; lưới sản phẩm grid 4 cột desktop'],
 ['Viền & bóng','border, border-radius, box-shadow','Thẻ SP bo góc 12px, bóng mềm thống nhất'],
 ['Hiệu ứng & tương tác','transition, transform, opacity, :hover/:focus','Card nâng bóng khi hover; banner chuyển cảnh mờ'],
 ['Đáp ứng','@media (max-width: 991px / 640px)','Mobile-First: drawer, ô tìm kiếm mở rộng, lưới 2 cột'],
],widths=[3.4,5.2,7.9])
add_text('Hai kỹ thuật CSS hiện đại được áp dụng xuyên suốt:')
for t in ['CSS Variables (design tokens) trong css/tokens.css: toàn bộ màu, font, khoảng cách, bo góc, bóng đổ đều khai báo một lần (ví dụ --color-primary: #5C4033) rồi dùng var(--color-primary) khắp các tập tin khác — cấm màu hard-code rải rác, đổi token là đổi cả site.',
 'Quy ước đặt tên BEM (Block__Element--Modifier), ví dụ .hz-card, .hz-card__price, .hz-card__price--sale: tên lớp tự mô tả vị trí trong giao diện, tránh xung đột khi CSS lớn dần.',
 'Mobile-First: viết CSS cho màn hình nhỏ trước rồi mở rộng bằng media query cho tablet/desktop; breakpoint thống nhất 576px và 992px (chi tiết mobile ≤991px cho header/drawer).']:
    add_bullet(t)
add_code('''/* css/tokens.css (trích) */
:root{
  --color-primary:#5C4033;  --color-accent:#C87D55;
  --color-bg:#FAF8F5;       --color-border:#E8E0D8;
  --space-2:16px;           --space-3:24px;   /* lưới 8px */
  --radius:12px;            --shadow-sm:0 2px 8px rgba(43,30,23,.08);
}''')

h1('2.3. Tổng quan về JavaScript')
# (mẫu của bộ môn đánh số mục này là 2.2.1–2.2.3; báo cáo chuẩn hóa thành 2.3.1–2.3.3)
h2('2.3.1. Ngôn ngữ JavaScript')
add_text('JavaScript là ngôn ngữ lập trình kịch bản chạy phía trình duyệt, cho phép trang web tương tác với người dùng mà không tải lại trang: xử lý sự kiện, kiểm tra dữ liệu nhập (validate), thay đổi nội dung hiển thị (DOM) và lưu dữ liệu tạm (localStorage). JavaScript ES6+ (phiên bản 2015 trở đi) bổ sung nhiều cú pháp gọn như arrow function, template string, const/let, module...')
add_text('jQuery là thư viện JavaScript rút gọn các thao tác chọn phần tử và xử lý sự kiện (ví dụ $("#id"), $(".class").on("click", ...)). Dự án dùng jQuery cho các tác vụ giao diện quen thuộc (menu, modal, giỏ hàng) vì ngắn gọn và tương thích tốt với Dreamweaver; đồng thời phần logic thuần (tìm kiếm vector, thống kê) viết bằng JavaScript thuần để dễ kiểm thử.')
h2('2.3.2. Các lệnh cơ bản trong JavaScript')
add_text('Các lệnh/cú pháp nền tảng được dùng trong đồ án gồm: khai báo biến (const/let), hàm (function/arrow function), câu lệnh rẽ nhánh (if/else, switch), vòng lặp (for, forEach), mảng và đối tượng (mảng sản phẩm, đối tượng đơn hàng), template string để dựng HTML thẻ sản phẩm, và các hàm tiện ích xử lý chuỗi tiếng Việt (bỏ dấu, chuẩn hóa). Ví dụ trích từ bộ lọc sản phẩm (chuẩn hóa từ khóa bỏ dấu để tìm "ghe an" vẫn khớp "Ghế ăn"):')
add_code('''function normalizeText(s){
  return (s||'').toLowerCase()
    .normalize('NFD').replace(/[\\u0300-\\u036f]/g,'')
    .replace(/đ/g,'d').trim();
}
const ketQua = products.filter(p =>
  normalizeText(p.TenSP + p.TenDM).includes(normalizeText(q)));''')
h2('2.3.3. Đối tượng và sự kiện')
add_text('Đối tượng (object) là cấu trúc lưu nhiều thuộc tính liên quan — ví dụ một sản phẩm là đối tượng {MaSP, TenSP, GiaGoc, GiaKhuyenMai, ThanhPhan, CongDung, TonKho...} và một đơn hàng là đối tượng {MaDH, KhachHang, ChiTiet[], TongThanhToan, TrangThaiDonHang}. Chương trình thao tác với đối tượng/Array để thêm, sửa, xóa, tính tổng tiền.')
add_text('Sự kiện (event) là hành động của người dùng hoặc trình duyệt (click chuột, gõ phím, submit form, tải xong trang). JavaScript lắng nghe sự kiện bằng addEventListener hoặc jQuery .on(...) để phản ứng tức thì: bấm "Thêm vào giỏ" cập nhật badge giỏ và hiện thông báo; gõ vào ô tìm kiếm hiện gợi ý vector; chọn danh mục thì lưới sản phẩm lọc ngay không tải lại trang.')
add_code('''$('.hz-quick-add').on('click', function(){
  var id = $(this).data('id');
  HZStore.addToCart(id, 1);          // ghi giỏ hàng localStorage
  showToast('Đã thêm vào giỏ hàng'); // phản hồi tức thì
});''')

h1('2.4. Dữ liệu JSON và localStorage')
add_text('JSON (JavaScript Object Notation) là định dạng văn bản nhẹ để trao đổi dữ liệu, dùng cặp khóa–giá trị gần với cú pháp đối tượng JavaScript. Dự án lưu dữ liệu khởi tạo trong thư mục data/: products.json (148 sản phẩm), categories.json (5 danh mục), brands.json (4 thương hiệu), promotions.json (3 chương trình khuyến mãi), ai-corpus.json (kho câu hỏi/ý định cho AI) và vector-index.json (chỉ mục tìm kiếm).')
add_text('localStorage là kho lưu trữ phía trình duyệt (khoảng 5MB, tồn tại sau khi tắt trình duyệt) mà JavaScript đọc/ghi được. HZ dùng chung một kho cho cả khách và Admin nên thay đổi ở hai phía phản ánh tức thì: khóa hz_store_v5 (sản phẩm/đơn/liên hệ do Admin quản lý), hz_cart (giỏ hàng), hz_behavior_v1 (hành vi học gợi ý). Khi mở trang lần đầu, hệ thống nạp dữ liệu JSON mẫu vào localStorage; người dùng xóa dữ liệu trình duyệt thì lần mở sau tự nạp lại mẫu.')
h1('2.5. Tìm kiếm vector, gợi ý cá nhân hóa và AI siêu nhẹ')
add_text('Bên cạnh các công nghệ cơ bản của bộ môn, đồ án bổ sung ba kỹ thuật xử lý ngôn ngữ tự nhiên nhẹ chạy 100% trên trình duyệt (không máy chủ AI, không gọi API ngoài):')
for t in ['Tìm kiếm vector TF-IDF: mỗi sản phẩm được biểu diễn thành vector từ các trường tên/danh mục/thương hiệu/chất liệu/công dụng/mô tả. Truy vấn của người dùng cũng thành vector, độ liên quan tính bằng cosine similarity — tìm theo "ngữ nghĩa" thay vì khớp nguyên chuỗi, và bỏ dấu tiếng Việt nên "sofa go" vẫn ra "Sofa gỗ". Chỉ mục tự dựng lại khi Admin thêm/sửa/xóa sản phẩm (so sánh hàm băm danh mục).',
 'Gợi ý cá nhân hóa (content-based recommender): hệ thống ghi các hành vi xem (trọng số 1), bấm gợi ý (2), thêm giỏ (3), mua (5) kèm suy giảm theo thời gian; hồ sơ sở thích là tổng có trọng số các vector đã tương tác, từ đó xếp hạng sản phẩm gợi ý cho từng khách trên thiết bị hiện tại.',
 'HZ Light AI (chat AI): phân loại ý định (intent) bằng độ trùng khớp token trên kho câu mẫu tiếng Việt (29 intent, 223 câu mẫu, 16 FAQ trong lần huấn luyện gần nhất), trích xuất ngân sách/loại sản phẩm/phòng từ câu hỏi, rồi truy vấn vector để trả lời kèm thẻ sản phẩm bấm được. Admin AI suy luận trực tiếp từ dữ liệu thống kê thật (doanh thu, đơn chờ, tồn kho thấp, top bán chạy) nên không bịa số. Mô hình này là luật + thống kê nhẹ, chạy offline và không tốn chi phí API — phù hợp đồ án tĩnh; khi có backend thật có thể thay phần sinh câu trả lời bằng API LLM nhưng giữ nguyên tầng truy vấn sản phẩm làm căn cứ.']:
    add_bullet(t)
add_text('Thuật toán cosine được nhắc trong chương này: cos(a,b) = (a·b)/(|a|·|b|) — giá trị càng gần 1 thì hai vector càng giống nhau về nội dung từ khóa.')
h1('2.6. Công cụ hỗ trợ: Photoshop và môi trường lập trình')
add_text('Photoshop dùng để xử lý banner trang chủ/giới thiệu/khuyến mãi và ảnh sản phẩm (tách nền, chỉnh sáng, xuất WebP/JPG dung lượng nhỏ: banner < 250KB, ảnh sản phẩm < 120KB, tỉ lệ thống nhất) — file gốc lưu ở assets/psd/, ảnh web ở assets/images/. Môi trường lập trình là VS Code/Cursor kết hợp các "kỹ năng" (skill) đặc tả quy chuẩn cho từng loại việc (thiết kế, logic thương mại điện tử, tương thích Dreamweaver, chuẩn code, rà soát giao diện) nằm trong .cursor/skills/ và .github/skills/ của dự án.')

# ============================================================
# CHƯƠNG III — XÂY DỰNG WEBSITE THEO ĐỀ TÀI
# ============================================================
h_chuong('CHƯƠNG III: XÂY DỰNG WEBSITE THEO TÊN ĐỀ TÀI ĐƯỢC GIAO')
add_text('Tên đề tài: "Xây dựng website cho cửa hàng kinh doanh nội thất" — website Nội thất HZ (hz). Chương này trình bày nội dung đã xây dựng thực tế trong mã nguồn hiện hành: 10 trang HTML, 148 sản phẩm thật với ảnh, hệ thống giỏ hàng–đặt hàng–thanh toán mô phỏng, trang quản trị và trợ lý AI.', indent=False)
h1('3.1. Giới thiệu về website theo tên đề tài')
add_text('Website Nội thất HZ là hệ thống thương mại điện tử mô phỏng phục vụ cửa hàng nội thất HZ, giải quyết ba bài toán cốt lõi:')
for t in ['Trưng bày trực quan, chuẩn hóa thuộc tính nội thất: mỗi sản phẩm có đầy đủ mã SP, tên, danh mục, thương hiệu, giá gốc/giá khuyến mãi, ảnh đa góc, thành phần/chất liệu, công dụng, mô tả chi tiết, kích thước, tồn kho, lượt bán.',
 'Khám phá và tìm kiếm tối ưu: menu ngang mạch lạc; tìm nhanh ở header kèm gợi ý vector; lọc AND đa điều kiện (từ khóa/danh mục/thương hiệu/khoảng giá/khuyến mãi) cập nhật tức thì qua URL; nổi bật ba phân khu sản phẩm nổi bật, bán chạy và khuyến mãi ngay trang chủ.',
 'Chu trình thương mại điện tử hoàn chỉnh: giỏ hàng bền vững ở localStorage, áp mã khuyến mãi, đặt hàng, thanh toán trực tuyến mô phỏng (QR VietQR tự sinh/thẻ/ví/COD), tra cứu đơn theo mã, hủy đơn đúng quy tắc và quản trị tập trung ở Admin.']:
    add_bullet(t)
add_text('Mục đích của website: (1) với khách hàng — xem và so sánh sản phẩm nội thất nhanh, tìm đúng món theo ngân sách/phòng/chất liệu, nhận gợi ý cá nhân hóa và trợ lý AI tư vấn bằng tiếng Việt, mua hàng trực tuyến tiện lợi kể cả trên điện thoại; (2) với cửa hàng — quản lý sản phẩm/đơn hàng/liên hệ tập trung, theo dõi doanh thu và tồn kho bằng biểu đồ, có Admin AI phân tích và gợi ý nhập hàng; (3) với đồ án — chứng minh năng lực HTML/CSS/JavaScript/jQuery, Dreamweaver và Photoshop theo thang đánh giá của bộ môn (hướng tới mức Tốt).')
add_text('Đối tượng sử dụng gồm hai tác nhân chính: Khách hàng (khách vãng lai có thể mở rộng thành khách mua hàng khi thêm giỏ/đặt đơn) và Quản trị viên (Admin, đăng nhập mô phỏng admin/hz123). Ngoài ra hệ thống có trợ lý AI hai phía: chat tư vấn cho khách trên mọi trang và Admin AI trong trang thống kê.')
add_img('diagram-usecase.png','Hình 3.1. Sơ đồ use case hệ thống (khách hàng và quản trị viên)',15.5,CHART)
add_img('diagram-architecture.png','Hình 3.2. Kiến trúc 3 lớp Data/Storage — Business Logic — UI',15.5,CHART)
add_text('Phạm vi và giới hạn được nêu trung thực: đây là hệ thống mô phỏng phía trình duyệt — chưa có backend/cơ sở dữ liệu máy chủ, chưa có cổng thanh toán tiền thật (QR/thẻ/ví chỉ mô phỏng định dạng và luồng), chưa có đăng ký tài khoản khách thật. Mọi dữ liệu khách tự tạo (giỏ/đơn/liên hệ/hành vi) lưu trên thiết bị hiện tại.')
h2('3.1.1. Mô hình dữ liệu và quy tắc nghiệp vụ')
add_text('Kho dữ liệu gồm 6 thực thể: DANH_MUC (5 danh mục: Phòng khách 50 SP, Phòng ngủ 32, Phòng ăn 30, Làm việc 18, Trang trí 18), THUONG_HIEU (4 thương hiệu × 37 SP: HZ Signature, Nordic Craft, WoodLine, Atelier Home), SAN_PHAM (148 sản phẩm, 415 ảnh thật trong assets/images/products/real/), KHUYEN_MAI (3 voucher: HZMA10 giảm 10%, WELCOME500 giảm 500K, FREESHIP), DON_HANG và LIEN_HE. Giỏ hàng tách riêng trong localStorage.')
add_img('diagram-erd.png','Hình 3.3. Sơ đồ thực thể – quan hệ (ERD)',15.5,CHART)
add_table(['Thực thể','Trường chính','Quan hệ'],[
 ['DANH_MUC','MaDM, TenDM, Slug','1 danh mục có nhiều sản phẩm'],
 ['THUONG_HIEU','MaTH, TenTH, QuocGia','1 thương hiệu có nhiều sản phẩm'],
 ['SAN_PHAM','MaSP, TenSP, GiaGoc, GiaKhuyenMai, ThanhPhan, CongDung, TonKho, LuotBan','Nhiều SP thuộc 1 danh mục / 1 thương hiệu'],
 ['KHUYEN_MAI','CodeGiamGia, LoaiGiam, GiaTriGiam, DonToiThieu','Áp dụng cho giỏ/đơn khi đủ điều kiện'],
 ['DON_HANG','MaDH (HZ-YYYYMMDD-XXXX), ChiTiet[], TongThanhToan, TrangThaiDonHang','Chứa nhiều chi tiết sản phẩm'],
 ['LIEN_HE','HoTen, Email, NoiDung, TrangThaiXuLy','Khách gửi, Admin xử lý'],
],widths=[3.2,6.8,6.5])
for t in ['Mã đơn duy nhất dạng HZ-YYYYMMDD-XXXX (ví dụ HZ-20261214-0001).',
 'Máy trạng thái đơn: Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành; nhánh Đã hủy chỉ cho phép khi còn ở Chờ xác nhận và hoàn tồn kho về sản phẩm.',
 'Phí vận chuyển mặc định 30.000đ, miễn phí khi đơn đạt ngưỡng chương trình FREESHIP (quỹ miễn phí từ 5 triệu) theo khuyến mãi đang hiệu lực; chỉ xóa giỏ sau khi xác nhận đặt hàng thành công.',
 'Tìm kiếm/lọc hợp nhất về products.html bằng URL params (?q=, ?category=, ?brand=, ?promotion=1) và lọc AND — chọn đồng thời nhiều điều kiện thì kết quả phải thỏa tất cả.']:
    add_bullet(t)
add_img('diagram-order-state.png','Hình 3.4. Máy trạng thái đơn hàng',15.0,CHART)

h1('3.2. Cấu trúc giao diện Website')
add_text('Website HZ gồm 10 trang HTML dùng chung một khung giao diện (header thanh điều hướng ngang + tìm kiếm + badge giỏ, footer thông tin) quản lý bằng template Dreamweaver hz-client.dwt/hz-admin.dwt nên mọi trang nhất quán. Phong cách thiết kế Modern Warm Minimalist kết hợp Japandi: nền kem #FAF8F5, màu chủ đạo gỗ óc chó #5C4033, điểm nhấn đồng đất nung #C87D55, tiêu đề Playfair Display, thân Be Vietnam Pro hỗ trợ đầy đủ tiếng Việt, lưới khoảng cách 8px, container tối đa 1280px căn giữa.')
add_table(['STT','Trang (tập tin)','Chức năng chính'],[
 ['1','Trang chủ (index.html)','Banner carousel nguyên tỉ lệ, danh mục, nổi bật/bán chạy/khuyến mãi, gợi ý cá nhân'],
 ['2','Giới thiệu (about.html)','Giới thiệu HZ, giá trị cốt lõi, quy trình, cam kết, banner'],
 ['3','Sản phẩm (products.html)','Danh sách + tìm vector + lọc AND + sắp xếp + chips lọc'],
 ['4','Chi tiết SP (product-detail.html)','Gallery ảnh, giá, chất liệu/công dụng/bảo hành, tồn kho, thêm giỏ, liên quan'],
 ['5','Khuyến mãi (promotions.html)','Voucher sao chép mã, sản phẩm giảm giá'],
 ['6','Giỏ hàng (cart.html)','Đổi số lượng theo tồn kho, áp mã, freeship, tính tổng'],
 ['7','Đặt hàng (checkout.html)','Form giao hàng, voucher, thanh toán mô phỏng QR VietQR/thẻ/ví/COD'],
 ['8','Đơn hàng (orders.html)','Tra cứu theo mã/SĐT, timeline trạng thái, hủy đơn hợp lệ'],
 ['9','Liên hệ (contact.html)','Form tư vấn có validate, FAQ, thông tin showroom'],
 ['10','Quản trị (admin.html)','Đăng nhập mô phỏng, dashboard KPI, CRUD SP, đơn, liên hệ, thống kê + Admin AI'],
],widths=[1.2,5.3,10.0])
add_text('Cấu trúc mỗi trang tuân thủ Mobile-First: trên máy tính lưới sản phẩm 4 cột, menu ngang; trên điện thoại (≤991px) menu thu vào drawer trượt, ô tìm kiếm hiển thị dạng thanh mở rộng toàn chiều rộng khi bấm biểu tượng kính lúp (tự focus, đóng bằng nút/toggle), lưới sản phẩm 2 cột. Mọi thành phần tương tác có đủ 5 trạng thái (mặc định, hover, active/focus, loading, disabled/error), tương phản đạt WCAG AA và focus hiển thị rõ khi dùng bàn phím.')
add_text('Kiến trúc thư mục của dự án:')
add_code('''hz/
  *.html (10 trang)   Templates/*.dwt   hz-noithat.site.ste
  css/  tokens.css layout.css components.css pages.css reset.css
  js/   data-store.js  pages.js  ui-common.js  vector-search.js
        recommender.js smart-search.js  search-filter.js
        hz-brain.js hz-ai.js hz-chat.js  admin-stats*.js
  data/ products.json categories.json brands.json promotions.json
        ai-corpus.json vector-index.json seed.json
  assets/images/ (banners, products/real 415 ảnh, brands)  assets/psd/
  scripts/ (sinh dữ liệu, build trang, huấn luyện AI, kiểm tra)
  docs/00→12  .cursor/skills/  .github/skills/''')

h1('3.3. Giao diện và chức năng các trang')
h2('3.3.1. Trang chủ')
add_text('Trang chủ mở đầu bằng banner carousel hiển thị nguyên vẹn ảnh gốc tỉ lệ 1672×941 trong khung thẻ căn giữa tối đa 900px (bo góc 16px) — sau đợt kiểm tra lại bố cục, banner dùng height:auto, không cắt ảnh bằng object-fit:cover, nút chuyển slide và chấm chỉ báo nằm gọn trong khung banner; trên điện thoại ẩn nút mũi tên, chấm chỉ báo vẫn bấm được. Dưới banner lần lượt là: khối danh mục theo phòng, rồi ba phân khu sản phẩm — Nổi bật, Bán chạy (theo lượt bán), Khuyến mãi — và khối gợi ý dành cho bạn khi hệ thống đã học được hành vi (HZReco). Mỗi thẻ sản phẩm có ảnh, badge giảm giá/bán chạy, tên, thương hiệu, giá khuyến mãi cạnh giá gốc gạch ngang và nút thêm vào giỏ nhanh kèm thông báo tức thì.')
add_img('pc-01-home.png','Hình 3.5. Trang chủ trên máy tính (banner nguyên tỉ lệ, menu ngang, tìm kiếm vector)',16.0)
add_img('pc-02-home-sections.png','Hình 3.6. Các phân khu sản phẩm trên trang chủ (nổi bật/bán chạy/khuyến mãi)',16.0)
add_text('Thanh tìm kiếm ở header hoạt động như autocomplete vector trên mọi trang: gõ "sofa" hiện tối đa 6 gợi ý điểm cao nhất kèm ảnh nhỏ, giá và danh mục, cộng mục đang được tìm nhiều và gợi ý theo danh mục hay xem; nhấn Enter chuyển về products.html?q=... Biểu tượng giỏ hàng luôn hiển badge số lượng cập nhật trên mọi trang.')
h2('3.3.2. Các menu (trang chức năng)')
h2('3.3.2.1. Giới thiệu — about.html')
add_text('Trang Giới thiệu trình bày câu chuyện thương hiệu HZ, giá trị cốt lõi, quy trình tư vấn–đặt hàng–giao lắp và cam kết bảo hành, mở đầu bằng banner riêng của trang trong cùng khung thẻ căn giữa như trang chủ để đồng nhất hệ thống thị giác.')
add_img('pc-03-about.png','Hình 3.7. Trang Giới thiệu trên máy tính',16.0)
h2('3.3.2.2. Sản phẩm, tìm kiếm vector và bộ lọc — products.html')
add_text('Trang Sản phẩm là trung tâm khám phá: nhận tham số từ header/menu/danh mục/thương hiệu/khuyến mãi qua URL, hiển thị thanh tìm kiếm, bộ lọc danh mục–thương hiệu–khoảng giá–chỉ khuyến mãi và sắp xếp (mới nhất, giá tăng/giảm, bán chạy, liên quan nhất theo vector). Lọc AND cập nhật tức thì không tải lại trang, số kết quả và chip lọc đang áp hiển thị rõ, URL đồng bộ nên tải lại trang vẫn giữ kết quả. Khi có từ khóa, tập ứng viên do tìm kiếm vector TF-IDF xếp hạng (kể cả truy vấn không dấu "ghe an go") thay cho lọc chuỗi con cũ. Trạng thái trống có gợi ý xóa bộ lọc.')
add_img('pc-04-products.png','Hình 3.8. Danh sách sản phẩm với bộ lọc và kết quả vector trên máy tính',16.0)
h2('3.3.2.3. Chi tiết sản phẩm — product-detail.html')
add_text('Trang chi tiết hiển thị gallery ảnh đa góc phóng to được, tên/thương hiệu, giá khuyến mãi và giá gốc, ô chọn số lượng không vượt tồn kho, trạng thái còn/hết hàng, nút thêm giỏ/mua ngay và các tab: mô tả chi tiết, thành phần/chất liệu, công dụng, kích thước/bảo hành. Cuối trang là sản phẩm liên quan (cùng danh mục/vector tương tự) và gợi ý theo hành vi. Đây cũng là nơi trợ lý AI nhận diện "sản phẩm đang xem" để trả lời theo ngữ cảnh.')
add_img('pc-05-detail.png','Hình 3.9. Chi tiết sản phẩm SP001 trên máy tính',16.0)
h2('3.3.2.4. Khuyến mãi và voucher — promotions.html')
add_text('Trang Khuyến mãi liệt kê các chương trình đang hiệu lực với mã giảm giá một chạm sao chép (HZMA10, WELCOME500, FREESHIP kèm điều kiện đơn tối thiểu) và lưới sản phẩm đang giảm giá sâu.')
add_img('pc-06-promotions.png','Hình 3.10. Trang Khuyến mãi với voucher sao chép mã',16.0)
h2('3.3.2.5. Giỏ hàng — cart.html')
add_text('Giỏ hàng lưu bền trong localStorage: tăng/giảm số lượng bị chặn theo tồn kho, xóa từng dòng/toàn bộ có xác nhận, nhập mã khuyến mãi kiểm tra điều kiện đơn tối thiểu và hạn hiệu lực, thanh tiến trình freeship theo ngưỡng, tóm tắt tiền (tạm tính, giảm giá, phí ship, tổng). Giỏ rỗng có trạng thái trống kèm nút tiếp tục mua sắm.')
add_img('pc-07-cart.png','Hình 3.11. Giỏ hàng trên máy tính (với dữ liệu demo: 2 sản phẩm, đã áp mã HZMA10)',16.0)
h2('3.3.2.6. Đặt hàng và thanh toán trực tuyến mô phỏng — checkout.html')
add_text('Trang thanh toán gồm: form thông tin nhận hàng (họ tên, số điện thoại, địa chỉ — validate định dạng trước khi đặt), chọn voucher trong tóm tắt đơn, checkbox điều khoản, và chọn phương thức: COD hoặc thanh toán trực tuyến mô phỏng. Ở luồng online, cổng mô phỏng hiển thị QR VietQR tự sinh nội dung chuyển khoản theo tổng tiền, lối nhập thẻ kiểm tra định dạng (số thẻ/Luhn cơ bản, MM/YY, CVC) và ví điện tử chọn qua danh sách, kèm bộ đếm ngược phiên thanh toán; chỉ khi nhấn xác nhận thành công hệ thống mới tạo mã đơn HZ-YYYYMMDD-XXXX, trừ tồn kho, ghi sự kiện mua vào hồ sơ gợi ý và xóa giỏ. Không có giao dịch tiền thật — báo cáo nêu rõ tính mô phỏng.')
add_img('pc-08-checkout.png','Hình 3.12. Trang đặt hàng/thanh toán trên máy tính (đã điền thông tin khách hàng demo)',16.0)
add_img('pc-13b-qr-gateway.png','Hình 3.13. Cổng thanh toán QR VietQR mô phỏng với bộ đếm ngược phiên (chụp với dữ liệu demo)',13.5)
h2('3.3.2.7. Tra cứu đơn hàng — orders.html')
add_text('Khách tra cứu đơn bằng mã đơn hoặc số điện thoại không cần tài khoản (phù hợp mô phỏng), xem timeline trạng thái theo máy trạng thái, chi tiết từng dòng và hủy đơn khi còn ở trạng thái Chờ xác nhận (hệ thống hoàn tồn kho). Đơn vừa đặt từ checkout cũng hiện tại đây qua cùng kho localStorage — Admin thấy ngay để xử lý tiếp.')
add_img('pc-09-orders.png','Hình 3.14. Tra cứu và lịch sử đơn hàng',16.0)
h2('3.3.2.8. Liên hệ — contact.html')
add_text('Form liên hệ validate đầy đủ (họ tên, email đúng định dạng, số điện thoại, nội dung) rồi lưu vào kho dùng chung; sau khi gửi hiện xác nhận thành công và tin nhắn xuất hiện tức thì ở pane Liên hệ của Admin. Trang còn có FAQ và thông tin showroom.')
add_img('pc-10-contact.png','Hình 3.15. Trang Liên hệ trên máy tính',16.0)
h2('3.3.2.9. Trang quản trị — admin.html')
add_text('Khu quản trị tách riêng khỏi trang khách, đăng nhập mô phỏng (admin/hz123, phiên lưu sessionStorage hz_admin), bố cục sidebar + nội dung gồm 5 pane: Tổng quan, Sản phẩm, Đơn hàng, Liên hệ, Thống kê & Tìm kiếm. Mọi thay đổi (thêm/sửa/xóa sản phẩm, chuyển trạng thái đơn) ghi vào cùng kho HZStore nên phía khách phản ánh tức thì sau khi tải lại trang và chỉ mục vector tự nạp lại theo hàm băm danh mục.')
add_img('pc-12-admin-login.png','Hình 3.16. Màn hình đăng nhập quản trị (mô phỏng)',14.0)
add_img('pc-13-admin-dashboard.png','Hình 3.17. Tổng quan Admin với các thẻ KPI',16.0)
add_text('Quản lý sản phẩm: bảng danh sách có tìm kiếm/lọc, form thêm-sửa bắt buộc đủ trường đặc thù nội thất (giá gốc/giá khuyến mãi, ảnh, thành phần, công dụng, tồn kho...), xóa có xác nhận — sản phẩm ngừng bán biến mất khỏi phía khách nhưng dữ liệu cũ trong đơn vẫn đọc được.')
add_img('pc-14-admin-products.png','Hình 3.18. Quản lý sản phẩm tại Admin',16.0)
add_text('Quản lý đơn hàng: lọc theo trạng thái, xem chi tiết khách/dòng hàng, chuyển trạng thái đúng máy trạng thái (không nhảy cóc), hủy đơn hoàn tồn kho.')
add_img('pc-15-admin-orders.png','Hình 3.19. Quản lý đơn hàng tại Admin (với dữ liệu demo)',16.0)
add_text('Thống kê thời gian thực (tính từ dữ liệu thật, không bịa số): 4 thẻ KPI (doanh thu đơn chưa hủy, số đơn + chờ xử lý, sản phẩm đang bán + tổng tồn, giá trị đơn trung bình AOV) và 4 biểu đồ Chart.js (doanh thu 7 ngày, doughnut trạng thái đơn, doanh thu theo danh mục, tồn kho theo danh mục), danh sách top 6 bán chạy, sắp hết hàng (tồn ≤ 5), xu hướng tìm kiếm trên thiết bị và trạng thái chỉ mục vector kèm nút nạp lại index. Có nút Xuất báo cáo CSV (BOM UTF-8, mở đúng tiếng Việt bằng Excel).')
add_img('pc-16-admin-analytics.png','Hình 3.20. Thống kê Admin: KPI và biểu đồ doanh thu/tồn kho theo dữ liệu demo',16.0)
add_text('Quản lý liên hệ: danh sách tin nhắn khách đã gửi qua contact.html với trạng thái đã xử lý/chưa xử lý.')
add_img('pc-17-admin-contacts.png','Hình 3.21. Quản lý tin liên hệ tại Admin (với 3 tin nhắn demo)',16.0)
h2('3.3.2.10. Trợ lý AI siêu nhẹ (HZ Light AI) cho khách và Admin')
add_text('Nút chat nổi ở mọi trang mở panel trợ lý chạy hoàn toàn trên trình duyệt: hiểu câu hỏi tiếng Việt có dấu hoặc không dấu, trích ngân sách ("sofa dưới 20 triệu", "quà tân gia dưới 2 triệu"), phân biệt "tốt nhất" chung với "phù hợp với tôi" cá nhân hóa từ hồ sơ hành vi, trả lời FAQ (phí ship, bảo hành, đổi trả, voucher, giờ mở cửa...), so sánh hai sản phẩm bằng bảng đối chiếu từng tiêu chí (có đánh dấu ô tốt hơn) và biểu đồ/thẻ thông số trình bày giàu định dạng. Khi khách ở trang chi tiết, AI nhận diện sản phẩm đang xem và trả lời theo ngữ cảnh (giá/tồn kho/chất liệu/kích thước/bảo hành/tương tự); truy vấn cấu trúc lọc cứng theo loại sản phẩm → phòng → ngân sách giúp "sofa phòng khách dưới 20 triệu" không lẫn bàn hay đèn. Hệ thống còn chủ động (proactive): sau hơn 10 sự kiện xem/tìm/thêm giỏ, nút chat hiện badge "!" mời tư vấn cá nhân hóa. Admin AI trong pane Thống kê trả lời doanh thu, đơn chờ, sắp hết hàng, top bán và gợi ý nhập hàng suy từ HZStats.compute() — số liệu khớp trực tiếp với biểu đồ.')
add_img('pc-11-ai-chat.png','Hình 3.22. Chat AI khách hàng trả lời kèm thẻ sản phẩm (máy tính)',13.5)
add_img('mb-08-ai-chat.png','Hình 3.23. Chat AI trên điện thoại: so sánh hai sản phẩm dạng bảng',8.5)

h1('3.4. Giao diện trên thiết bị di động (PC và mobile)')
add_text('Toàn bộ website thiết kế Mobile-First: trên điện thoại menu ngang thu thành drawer trượt từ trái (logo, icon tìm kiếm/giỏ, hamburger), lưới sản phẩm 2 cột, nút bấm đủ lớn cho thao tác chạm. Lỗi thường gặp đã được kiểm tra và xử lý trong đợt rà soát này: bấm biểu tượng tìm kiếm trên mobile trước đây không hiện ô nhập vì khung chứa thu về 0px — nay thanh tìm kiếm mở dạng dropdown toàn chiều rộng ngay dưới header, tự focus vào ô nhập, gợi ý autocomplete hiển thị đúng và đóng sạch khi thu lại (kiểm chứng thực tế ở Hình 3.25). Ảnh chụp dưới đây thực hiện ở viewport 375×812 mô phỏng điện thoại cho trang chủ, tìm kiếm, drawer, sản phẩm, chi tiết, giỏ hàng, giới thiệu và chat AI.')
add_img('mb-01-home.png','Hình 3.24. Trang chủ mobile: banner nguyên tỉ lệ trong khung thẻ, lưới 2 cột',8.5)
add_img('mb-02-home-search.png','Hình 3.25. Mobile: bấm kính lúp mở ô tìm kiếm toàn chiều rộng kèm gợi ý vector "sofa"',8.5)
add_img('mb-03-home-drawer.png','Hình 3.26. Mobile: menu drawer trượt',8.5)
add_img('mb-04-products.png','Hình 3.27. Mobile: danh sách sản phẩm và bộ lọc thu gọn',8.5)
add_img('mb-05-detail.png','Hình 3.28. Mobile: chi tiết sản phẩm',8.5)
add_img('mb-06-cart.png','Hình 3.29. Mobile: giỏ hàng (với dữ liệu demo)',8.5)
add_img('mb-07-about.png','Hình 3.30. Mobile: trang Giới thiệu và banner',8.5)

h1('3.5. Thống kê dữ liệu thực của dự án')
add_text('Các biểu đồ dưới đây sinh trực tiếp từ data/products.json hiện hành (148 sản phẩm): Phòng khách chiếm tỉ trọng lớn nhất (50 SP — 34%), tiếp theo là Phòng ngủ (32), Phòng ăn (30), Làm việc và Trang trí (mỗi loại 18); bốn thương hiệu cân bằng đều 37 SP/thương hiệu giúp bộ lọc thương hiệu có ý nghĩa thống kê; 147/148 sản phẩm có giá khuyến mãi thấp hơn giá gốc.')
add_img('chart-category-v3.png','Hình 3.31. Phân bố sản phẩm theo danh mục (148 SP)',15.0,CHART)
add_img('chart-brand-v3.png','Hình 3.32. Phân bố sản phẩm theo thương hiệu (37 SP/thương hiệu)',15.0,CHART)
add_img('chart-price-v3.png','Hình 3.33. Phân bố giá khuyến mãi theo khoảng giá',15.0,CHART)
add_img('chart-best-v3.png','Hình 3.34. Top 8 sản phẩm bán chạy theo lượt bán',15.0,CHART)

h1('3.6. Kiểm thử và đánh giá')
add_text('Hệ thống đã được kiểm thử trên trình duyệt thật (Chromium qua Playwright/CDP) ở cả viewport máy tính 1280px và điện thoại 375px; ảnh trong chương này chính là ảnh chụp phiên kiểm thử mới nhất. Kết quả kiểm chứng tiêu biểu:')
add_table(['Nhóm kiểm thử','Nội dung đã kiểm','Kết quả'],[
 ['Banner & bố cục','Trang chủ + Giới thiệu ở PC/mobile: tỉ lệ banner, nút chuyển slide, tràn ngang','Banner 900×507px máy tính, 343×193px mobile (đúng tỉ lệ 1672/941), không tràn ngang'],
 ['Tìm kiếm mobile','Bấm kính lúp, gõ "sofa", đóng tìm kiếm','Ô nhập 343×48px hiện dưới header, 6 gợi ý có ảnh/giá, đóng sạch gợi ý'],
 ['Tìm/lọc vector','"ghe an go", lọc AND danh mục+thương hiệu+giá, đồng bộ URL','Đúng sản phẩm, không tải lại trang, giữ kết quả khi tải lại'],
 ['Giỏ & thanh toán','Thêm giỏ nhanh, mã HZMA10 giảm 10%, QR VietQR, đơn HZ-YYYYMMDD-XXXX','Badge cập nhật, mã giảm đúng điều kiện, giỏ xóa sau đặt thành công'],
 ['Admin','Đăng nhập sai/đúng, CRUD SP, chuyển trạng thái đơn, thống kê khớp tính tay, xuất CSV','Phản ánh tức thì sang khách, KPI/biểu đồ khớp dữ liệu, CSV đúng tiếng Việt'],
 ['AI chat','20 câu hỏi khách (giá/tồn kho/so sánh/FQA/ngân sách) + Admin AI','Đúng intent và đúng sản phẩm; Admin AI khớp doanh thu thật'],
 ['Chuẩn trang','Link checker, số h1, alt ảnh, lỗi console','Không link hỏng, 1 h1/trang, mọi ảnh có alt, sạch console'],
],widths=[3.4,6.8,6.3])
add_text('Đối chiếu thang đánh giá của bộ môn: (1) Mức Đạt — lý thuyết HTML/CSS/JS/jQuery/Dreamweaver/Photoshop và giao diện cơ bản, menu ngang, thông tin sản phẩm: đạt đầy đủ. (2) Mức Khá — tìm đa tiêu chí, nổi bật/bán chạy/khuyến mãi: đạt bằng lọc AND + tìm vector và ba phân khu trang chủ. (3) Mức Tốt — giao diện đẹp/sáng tạo, giỏ hàng, đặt hàng, quản lý đơn, thanh toán trực tuyến: đạt bằng Design System Japandi ấm, giỏ bền vững, voucher, cổng thanh toán mô phỏng hoàn chỉnh, tra cứu đơn và Admin CRUD/thống kê. Các phần vượt mức tốt: tìm kiếm vector TF-IDF tự nạp chỉ mục, gợi ý cá nhân hóa, chat AI khách + Admin AI, biểu đồ thời gian thực và xuất CSV.')
add_text('Hạn chế đã nêu trung thực trong báo cáo: dữ liệu chỉ lưu trên một thiết bị (localStorage), thanh toán là mô phỏng, AI là mô hình luật + thống kê nhẹ chứ không phải LLM sinh văn tự do. Đây là các giới hạn có chủ đích của phạm vi đồ án tĩnh — mã nguồn được tách lớp rõ ràng để khi có backend chỉ cần thay tầng lưu trữ.')

# ===== KẾT LUẬN =====
h_chuong('KẾT LUẬN')
add_text('Website Nội thất HZ đã được xây dựng hoàn chỉnh với 10 trang, đáp ứng đầy đủ các yêu cầu của đề tài ở mức Tốt theo thang đánh giá của bộ môn: giao diện đẹp mắt theo phong cách Modern Warm Minimalist/Japandi có hệ thống token dùng chung, menu ngang quản lý các trang, quản lý thông tin sản phẩm đầy đủ trường đặc thù nội thất (tên, thương hiệu, giá, hình ảnh, thành phần, công dụng, mô tả chi tiết), tìm kiếm theo tên/danh mục/thương hiệu/khoảng giá, hiển thị sản phẩm nổi bật/bán chạy/khuyến mãi, giỏ hàng, đặt hàng, thanh toán trực tuyến mô phỏng, quản lý đơn hàng theo máy trạng thái và thống kê cho quản trị.')
add_text('Toàn bộ mã nguồn dùng HTML5/CSS3/JavaScript ES6+/jQuery thuần, dữ liệu JSON + localStorage, tương thích Adobe Dreamweaver 2021 với template .dwt và đường dẫn tương đối, kết hợp Photoshop xử lý banner/ảnh. Đồ án bổ sung các chức năng nâng cao chạy trên trình duyệt: tìm kiếm vector TF-IDF tự nạp chỉ mục, gợi ý cá nhân hóa học từ hành vi, trợ lý AI siêu nhẹ cho khách và Admin, 4 biểu đồ thống kê thời gian thực kèm xuất CSV — tất cả đã kiểm chứng trên trình duyệt thật ở cả máy tính và điện thoại với ảnh chụp minh chứng trong Chương III.')
add_text('Hướng phát triển tiếp theo: thay localStorage bằng cơ sở dữ liệu và API thật để đồng bộ nhiều thiết bị, tích hợp cổng thanh toán thật, nâng cấp tầng sinh câu trả lời của AI bằng API LLM nhưng giữ tầng truy vấn sản phẩm hiện tại làm căn cứ chống sai lệch giá/tồn kho, và triển khai hosting để cửa hàng sử dụng thực tế.')

h_chuong('TÀI LIỆU THAM KHẢO')
for t in [
 '[1] W3Schools. HTML Tutorial. https://www.w3schools.com/html/',
 '[2] W3Schools. CSS Tutorial. https://www.w3schools.com/css/',
 '[3] W3Schools. JavaScript Tutorial. https://www.w3schools.com/js/',
 '[4] W3Schools. jQuery Tutorial. https://www.w3schools.com/jquery/',
 '[5] Adobe. Dreamweaver 2021 User Guide. https://helpx.adobe.com/dreamweaver.html',
 '[6] Adobe. Photoshop User Guide. https://helpx.adobe.com/photoshop.html',
 '[7] Chart.js Documentation. https://www.chartjs.org/docs/',
 '[8] MDN Web Docs — Web Storage (localStorage), CSS Grid/Flexbox, Fetch. https://developer.mozilla.org/',
 '[9] Tài liệu nội bộ dự án HZ: docs/00-tong-quan.md ÷ docs/12-review-toan-he-thong.md (thư mục docs/ của dự án).',
 '[10] VietQR — Tiêu chuẩn QR chuyển khoản liên ngân hàng (Napás). https://vietqr.io/',
]: add_text(t,indent=False)

h_chuong('DANH MỤC CÁC HÌNH ẢNH')
for f in [
 'Hình 1.1. Sơ đồ cấu trúc và quan hệ giữa các trang của website HZ',
 'Hình 3.1. Sơ đồ use case hệ thống',
 'Hình 3.2. Kiến trúc 3 lớp Data/Storage — Business Logic — UI',
 'Hình 3.3. Sơ đồ thực thể – quan hệ (ERD)',
 'Hình 3.4. Máy trạng thái đơn hàng',
 'Hình 3.5. Trang chủ trên máy tính',
 'Hình 3.6. Các phân khu sản phẩm trên trang chủ',
 'Hình 3.7. Trang Giới thiệu trên máy tính',
 'Hình 3.8. Danh sách sản phẩm với bộ lọc và vector',
 'Hình 3.9. Chi tiết sản phẩm SP001',
 'Hình 3.10. Trang Khuyến mãi với voucher',
 'Hình 3.11. Giỏ hàng trên máy tính',
 'Hình 3.12. Trang đặt hàng/thanh toán',
 'Hình 3.13. Cổng thanh toán QR VietQR mô phỏng',
 'Hình 3.14. Tra cứu đơn hàng',
 'Hình 3.15. Trang Liên hệ',
 'Hình 3.16. Đăng nhập Admin',
 'Hình 3.17. Tổng quan Admin',
 'Hình 3.18. Quản lý sản phẩm tại Admin',
 'Hình 3.19. Quản lý đơn hàng tại Admin',
 'Hình 3.20. Thống kê Admin (KPI + biểu đồ)',
 'Hình 3.21. Quản lý liên hệ tại Admin',
 'Hình 3.22. Chat AI khách hàng trên máy tính',
 'Hình 3.23. Chat AI trên điện thoại (so sánh sản phẩm)',
 'Hình 3.24. Trang chủ mobile',
 'Hình 3.25. Tìm kiếm mobile mở ô nhập và gợi ý vector',
 'Hình 3.26. Menu drawer mobile',
 'Hình 3.27. Danh sách sản phẩm mobile',
 'Hình 3.28. Chi tiết sản phẩm mobile',
 'Hình 3.29. Giỏ hàng mobile',
 'Hình 3.30. Giới thiệu mobile',
 'Hình 3.31. Phân bố sản phẩm theo danh mục',
 'Hình 3.32. Phân bố sản phẩm theo thương hiệu',
 'Hình 3.33. Phân bố giá khuyến mãi',
 'Hình 3.34. Top 8 sản phẩm bán chạy',
]:
    p=doc.add_paragraph(style='toc 1'); p.add_run(f)

h_chuong('PHỤ LỤC')
h1('Phụ lục A. Cách chạy và tài khoản dùng thử')
for t in ['Chạy trong thư mục dự án: python -m http.server 8000 rồi mở http://localhost:8000/ (hoặc Live Server / Dreamweaver Live View sau khi Import Site file hz-noithat.site.ste).',
 'Đăng nhập Admin mô phỏng: tài khoản admin / mật khẩu hz123.',
 'Mã khuyến mãi dùng thử: HZMA10 (giảm 10% đơn từ 10 triệu, tối đa 3 triệu); WELCOME500 (giảm 500.000đ đơn từ 5 triệu); FREESHIP (miễn phí vận chuyển đơn từ 5 triệu).',
 'Sinh lại dữ liệu/chỉ mục khi thay catalog: python scripts/train-final.py (corpus AI), python scripts/build-vector-index.py (vector-index.json); build-pages.py sinh lại 10 trang HTML từ template.']:
    add_bullet(t)
h1('Phụ lục B. Bảng đối chiếu yêu cầu đề tài — chức năng đã xây dựng')
add_table(['Yêu cầu của phiếu giao đề tài','Chức năng trong website HZ','Mục báo cáo'],[
 ['Lý thuyết HTML/CSS/JS/jQuery; Dreamweaver; Photoshop','Chương II + template .dwt, Site .ste, ảnh Photoshop assets/psd/','Chương I–II'],
 ['Quản lý thông tin SP: tên, thương hiệu, giá, ảnh, thành phần, công dụng, mô tả chi tiết','148 SP chuẩn hóa + Admin CRUD bắt buộc đủ trường','3.1.1, 3.3.2.3, 3.3.2.9'],
 ['Menu ngang: Trang chủ, Giới thiệu, Sản phẩm, Liên hệ (+ mở rộng)','Menu ngang 6 mục dùng chung qua .dwt; drawer mobile','3.2, 3.3.2.1'],
 ['Tìm kiếm theo tên/danh mục/thương hiệu','Autocomplete vector header + lọc AND qua URL params','3.3.2.2'],
 ['SP nổi bật, bán chạy, khuyến mãi','Ba phân khu trang chủ + trang Khuyến mãi/voucher','3.3.1, 3.3.2.4'],
 ['(Mức Tốt) Giỏ hàng, đặt hàng, quản lý đơn, thanh toán online','Giỏ localStorage, checkout QR VietQR mô phỏng, orders + Admin đơn/thống kê','3.3.2.5–3.3.2.9'],
],widths=[5.2,7.3,4.0])

settings=doc.settings.element
update=OxmlElement('w:updateFields'); update.set(qn('w:val'),'true'); settings.append(update)
doc.save(str(OUT))
print('Saved:',OUT,'paras:',len(doc.paragraphs),'tables:',len(doc.tables),'images:',len(doc.inline_shapes))
