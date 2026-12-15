# -*- coding: utf-8 -*-
"""Vẽ lại 5 sơ đồ báo cáo v2: mọi mũi tên TRỰC GIAO (ngang/đứng), đầu mũi tên
đúng mép hộp đích, nhãn đặt trên đoạn đường riêng — không còn mũi tên lệch."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Ellipse, Circle
from pathlib import Path

OUT = Path(r'C:\code\hz\bao-cao\assets-report')
plt.rcParams['font.family'] = 'Noto Sans'
PRIMARY='#5C4033'; ACCENT='#C87D55'; CREAM='#FAF8F5'; BORDER='#B99F8A'; LIGHT='#F2ECE5'; INK='#2B1E17'; GREY='#7A6A5F'

def canvas(w,h,ymax=10):
    fig,ax=plt.subplots(figsize=(w,h)); ax.set_xlim(0,16); ax.set_ylim(0,ymax); ax.axis('off'); return fig,ax

def box(ax,x,y,w,h,text,fc='white',ec=BORDER,fs=11,bold=False,tc=INK):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.03,rounding_size=0.16',fc=fc,ec=ec,lw=1.6,zorder=2))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fs,weight='bold' if bold else 'normal',color=tc,linespacing=1.4,zorder=3)

def poly(ax,pts,color=PRIMARY,lw=1.9,dashed=False,label=None,lx=None,ly=None):
    """Đường đa đoạn trực giao; mũi tên ở đoạn cuối."""
    for (x1,y1),(x2,y2) in zip(pts[:-1],pts[-2:-1]):
        ax.plot([x1,x2],[y1,y2],color=color,lw=lw,ls='--' if dashed else '-',zorder=1,solid_capstyle='butt')
    (sx,sy),(ex,ey)=pts[-2],pts[-1]
    ax.plot([pts[-2][0],pts[-1][0]],[pts[-2][1],pts[-1][1]],color=color,lw=lw,ls='--' if dashed else '-',zorder=1,solid_capstyle='butt')
    ax.add_patch(FancyArrowPatch((sx,sy),(ex,ey),arrowstyle='-|>',mutation_scale=21,color=color,lw=lw,
                                 linestyle=(0,(5,3)) if dashed else '-',shrinkA=0,shrinkB=0,zorder=2))
    if label: ax.text(lx,ly,label,ha='center',va='center',fontsize=9.5,color=color,weight='bold',zorder=6,
                      bbox=dict(fc='white',ec='none',pad=1.5))

def stick(ax,x,y,head=0.34):
    ax.add_patch(Circle((x,y+head),0.30,fc='white',ec=INK,lw=2.2,zorder=4))
    ax.plot([x,x],[y+head-0.30,y-0.55],color=INK,lw=2.2,solid_capstyle='round',zorder=4)
    ax.plot([x-0.48,x+0.48],[y-0.12,y-0.12],color=INK,lw=2.2,solid_capstyle='round',zorder=4)
    ax.plot([x-0.40,x+0.40],[y-1.12,y-1.12],color=INK,lw=2.2,solid_capstyle='round',zorder=4)
    ax.plot([x,x],[y-0.55,y-1.12],color=INK,lw=2.2,solid_capstyle='round',zorder=4)

# ============ 1. USE CASE ============
fig,ax=canvas(11.5,7.4)
box(ax,4.6,0.6,6.6,8.8,'',fc=CREAM,ec=PRIMARY)
ax.text(7.9,9.68,'HỆ THỐNG WEBSITE NỘI THẤT HZ',ha='center',fontsize=12.5,weight='bold',color=PRIMARY)
ucs=[('UC01  Xem trang chủ',8.6),('UC03  Xem danh sách & chi tiết SP',7.7),('UC04  Tìm kiếm / lọc (vector)',6.8),
     ('UC05  Gửi liên hệ',5.9),('UC06–07  Giỏ hàng & mã khuyến mãi',5.0),('UC08–09  Đặt hàng & thanh toán mô phỏng',4.1),
     ('UC10–11  Tra cứu / hủy đơn',3.2),('UC12–16  Quản trị (Admin)',2.3)]
for name,cy in ucs:
    ax.add_patch(Ellipse((7.9,cy),4.3,0.68,fc='white',ec=PRIMARY,lw=1.7,zorder=3))
    ax.text(7.9,cy,name,ha='center',va='center',fontsize=10.5,color=INK,zorder=4)
stick(ax,1.15,8.15); ax.text(1.15,6.65,'Khách mua hàng\n(Customer)',ha='center',va='top',fontsize=11,weight='bold')
stick(ax,1.15,3.0);  ax.text(1.15,1.5,'Khách vãng lai\n(Guest)',ha='center',va='top',fontsize=11,weight='bold')
# Customer (tay phải x=1.63,y=8.03): lane x=2.6 rẽ ngang vào từng UC03..UC11
for cy in (7.7,6.8,5.0,4.1,3.2):
    poly(ax,[(1.63,8.03),(2.6,8.03),(2.6,cy),(5.74,cy)])
# Guest (x=1.63,y=2.88): lane x=3.3 lên trên rồi rẽ vào UC01, UC03, UC04, UC05
for cy in (8.6,7.7,6.8,5.9):
    poly(ax,[(1.63,2.88),(3.3,2.88),(3.3,cy),(5.74,cy)],color=GREY)
ax.text(3.3,2.45,'Guest',ha='center',fontsize=9,color=GREY,weight='bold',bbox=dict(fc='white',ec='none',pad=1.2))
# <<include>> UC08-09 -> UC06-07 : đường đứng giữa hai ellipse, nhãn bên phải
poly(ax,[(7.9,4.44),(7.9,4.66)],dashed=True,label='<<include>>',lx=10.35,ly=4.55)
# Admin bên phải: lane x=12.3 từ tay trái (13.85,7.0) xuống ngang y=2.3 vào UC12-16
stick(ax,14.35,7.35); ax.text(14.35,5.85,'Quản trị viên\n(Admin)',ha='center',va='top',fontsize=11,weight='bold')
poly(ax,[(13.87,7.23),(12.35,7.23),(12.35,2.3),(10.06,2.3)],color=ACCENT)
fig.savefig(OUT/'diagram-usecase.png',dpi=200,bbox_inches='tight'); plt.close(fig)

# ============ 2. KIẾN TRÚC 3 LỚP ============
fig,ax=canvas(11.5,5.2)
cols=[('TẦNG GIAO DIỆN (UI) — trang khách hiện tại',PRIMARY),
      ('TẦNG NGHIỆP VỤ (BUSINESS LOGIC)',ACCENT),
      ('TẦNG DỮ LIỆU (DATA / STORAGE)',PRIMARY)]
rows=[['10 trang HTML\nheader/footer chung (.dwt)','js/pages.js — luồng từng trang\njs/ui-common.js — drawer, modal, toast','data/*.json (mẫu khởi tạo)\njs/seed-data.js — 148 SP'],
      ['hz-chat.js — panel chat AI\nFAB ở mọi trang','vector-search.js (TF-IDF) · recommender.js\nsearch-filter.js · smart-search.js','localStorage (khóa hz_*)\nhz_store_v5 · hz_cart · hz_orders'],
      ['Admin: bảng SP/đơn/liên hệ\nbiểu đồ Chart.js','hz-brain.js + hz-ai.js (Light AI)\nadmin-stats-core.js (HZStats)','data/vector-index.json\ndata/ai-corpus.json (intent/FAQ)']]
for c,(title,col) in enumerate(cols):
    x=0.5+c*5.25
    ax.text(x+2.35,9.2,title,ha='center',fontsize=11.5,weight='bold',color=col)
    for r in range(3):
        y=6.9-r*2.35
        box(ax,x,y,4.7,1.85,rows[r][c],fc='white' if r%2==0 else LIGHT,fs=10.5)
for c in range(2):
    x1=5.2+c*5.25; x2=x1+0.55; xm=x1+0.28
    for r in range(3):
        y=7.82-r*2.35
        poly(ax,[(x1,y),(xm,y),(xm,y),(x2,y)],lw=2.1)
        # mũi tên ngược (phản hồi dữ liệu) ngay dưới, song song
        poly(ax,[(x2,y-0.45),(xm,y-0.45),(xm,y-0.45),(x1,y-0.45)],color=GREY,lw=1.4)
ax.text(8.0,0.65,'Chiều ngang: trang gọi logic → logic đọc/ghi kho; chiều ngược (màu xám): dữ liệu trả về để hiển thị.',ha='center',fontsize=10,color=GREY)
fig.savefig(OUT/'diagram-architecture.png',dpi=200,bbox_inches='tight'); plt.close(fig)

# ============ 3. ERD ============
fig,ax=canvas(11.5,6.6)
# hàng trên: DANH_MUC | SAN_PHAM (giữa) | THUONG_HIEU ; hàng dưới: KHUYEN_MAI | DON_HANG | LIEN_HE
box(ax,0.5,7.3,3.6,1.7,'DANH_MUC\nMaDM · TenDM · Slug',fc=LIGHT,ec=PRIMARY,bold=True,fs=11)
BOX_SP=box(ax,6.2,7.3,3.6,1.7,'SAN_PHAM\nMaSP · TenSP · GiaGoc · GiaKM\nThanhPhan · CongDung · TonKho',fc='white',ec=ACCENT,bold=True,fs=10.5)
box(ax,11.9,7.3,3.6,1.7,'THUONG_HIEU\nMaTH · TenTH · QuocGia',fc=LIGHT,ec=PRIMARY,bold=True,fs=11)
box(ax,0.5,3.4,3.6,1.7,'KHUYEN_MAI\nCodeGiamGia · LoaiGiam\nGiaTriGiam · DonToiThieu',fc=LIGHT,ec=PRIMARY,bold=True,fs=10.5)
box(ax,6.2,3.4,3.6,1.7,'DON_HANG\nMaDH · TongThanhToan\nTrangThaiDonHang',fc='white',ec=ACCENT,bold=True,fs=10.5)
box(ax,11.9,3.4,3.6,1.7,'LIEN_HE\nHoTen · Email · NoiDung\nTrangThaiXuLy',fc=LIGHT,ec=PRIMARY,bold=True,fs=10.5)
box(ax,6.2,0.8,3.6,1.5,'CHI_TIET_DON_HANG\nMaSP · SoLuong · ThanhTien',fc=CREAM,ec=GREY,bold=True,fs=10.5)
# 1-N: DANH_MUC -> SAN_PHAM (mũi tên ngang y=8.15), THUONG_HIEU -> SAN_PHAM
poly(ax,[(4.1,8.15),(6.2,8.15)],label='1 — N',lx=5.15,ly=8.42)
poly(ax,[(11.9,8.15),(9.8,8.15)],label='1 — N',lx=10.85,ly=8.42)
# KHUYEN_MAI áp cho DON_HANG (ngang y=4.25)
poly(ax,[(4.1,4.25),(6.2,4.25)],label='áp dụng',lx=5.15,ly=4.52)
# SAN_PHAM chứa trong DON_HANG: xuống cột x=8.0 từ đáy SP (y=7.3) tới đỉnh DON (y=5.1) — đường đứng giữa, nhãn phải
poly(ax,[(8.0,7.3),(8.0,5.1)],label='N — 1',lx=9.55,ly=6.2)
# DON_HANG -> CHI_TIET (đứng x=8.0)
poly(ax,[(8.0,3.4),(8.0,2.3)],label='1 — N',lx=8.85,ly=2.85)
# LIEN_HE độc lập: nhãn dưới hộp
ax.text(13.7,3.05,'độc lập — Admin xử lý',ha='center',fontsize=10,color=GREY,style='italic')
fig.savefig(OUT/'diagram-erd.png',dpi=200,bbox_inches='tight'); plt.close(fig)

# ============ 4. MÁY TRẠNG THÁI ĐƠN ============
fig,ax=canvas(11.5,5.6)
states=[('Chờ xác nhận',0.4),('Đã xác nhận',4.35),('Đang giao',8.3),('Hoàn thành',12.25)]
for name,x in states:
    box(ax,x,6.8,3.35,1.6,name+'\n',fc=CREAM if 'Hoàn' not in name else LIGHT,ec=PRIMARY,bold=True,fs=12)
for i in range(3):
    x1=states[i][1]+3.35; x2=states[i+1][1]; y=7.6
    poly(ax,[(x1,y),(x2,y)],label='xác nhận' if i==0 else ('giao hàng' if i==1 else 'nhận hàng'),lx=(x1+x2)/2,ly=y+0.32)
# nhánh hủy: từ đáy Chờ xác nhận (x=2.07) xuống y=3.4, ngang sang x=6.0? tới hộp Đã hủy đặt dưới Đã xác nhận trái
box(ax,4.35,1.9,3.35,1.5,'Đã hủy\n(hoàn tồn kho)',fc='#FBE9E4',ec='#C62828',bold=True,fs=11.5,tc='#8E1B1B')
poly(ax,[(2.07,6.8),(2.07,2.65),(4.35,2.65)],color='#C62828',label='hủy (chỉ khi đang chờ)',lx=3.2,ly=3.05)
ax.text(8.0,0.9,'Không nhảy cóc trạng thái · Hủy chỉ hợp lệ ở “Chờ xác nhận”',ha='center',fontsize=10.5,color=GREY,style='italic')
fig.savefig(OUT/'diagram-order-state.png',dpi=200,bbox_inches='tight'); plt.close(fig)

# ============ 5. SITEMAP ============
fig,ax=canvas(11.5,6.8)
box(ax,6.1,8.3,3.8,1.35,'Trang chủ\nindex.html',fc=CREAM,ec=PRIMARY,bold=True,fs=12)
pages=[('Giới thiệu\nabout.html',0.4),('Sản phẩm\nproducts.html',3.9),('Chi tiết SP\nproduct-detail',7.4),('Khuyến mãi\npromotions',10.9)]
for name,x in pages: box(ax,x,5.3,2.7,1.35,name,fc='white',ec=BORDER,fs=11)
box(ax,0.4,2.3,2.7,1.35,'Giỏ hàng\ncart.html',fc='white',ec=BORDER,fs=11)
box(ax,3.9,2.3,2.7,1.35,'Đặt hàng\ncheckout.html',fc=LIGHT,ec=ACCENT,bold=True,fs=11)
box(ax,7.4,2.3,2.7,1.35,'Đơn hàng\norders.html',fc='white',ec=BORDER,fs=11)
box(ax,10.9,2.3,2.7,1.35,'Liên hệ\ncontact.html',fc='white',ec=BORDER,fs=11)
box(ax,6.1,0.35,3.8,1.3,'Quản trị (Admin)\nadmin.html',fc=LIGHT,ec=PRIMARY,bold=True,fs=12)
# index xuống bus y=7.55 rồi rẽ xuống từng trang hàng 2 (đầu mũi tên tại đỉnh hộp)
for name,x in pages:
    cx=x+1.35
    poly(ax,[(8.0,8.3),(8.0,7.55),(cx,7.55),(cx,6.65)],lw=1.7)
# hàng 3: từ Sản phẩm (đáy x=5.25,y=5.3) xuống y=4.55 ngang tới đỉnh từng hộp hàng 3
for x in (0.4,3.9,7.4,10.9):
    cx=x+1.35
    poly(ax,[(5.25,5.3),(5.25,4.55),(cx,4.55),(cx,3.65)],lw=1.7)
# Admin: từ Đơn hàng? đường riêng: đáy Trang chủ vòng phải x=14.6 xuống tới Admin phải — đi từ hộp Chi tiết phải mép? Dùng lane phải:
poly(ax,[(9.9,8.9),(14.7,8.9),(14.7,1.0),(9.9,1.0)],color=ACCENT,label='quản trị',lx=14.7,ly=4.6)
fig.savefig(OUT/'diagram-sitemap.png',dpi=200,bbox_inches='tight'); plt.close(fig)
print('done:', [p.name for p in sorted(OUT.glob('diagram*.png'))])
