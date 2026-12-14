---
name: hz-ui-review
description: Rà soát chất lượng UI/code dự án HZ trước khi báo xong — broken links, alt/H1, tokens/BEM, 5 trạng thái tương tác, responsive, console errors, accessibility. Dùng ở cuối mỗi đợt sửa và trước nghiệm thu.
---

# hz-ui-review — Checklist rà soát trước bàn giao đợt việc

Kết hợp tinh thần `fixing-broken-links` (spencerpauly/awesome-cursor-skills) + `premium-frontend-ui` (github/awesome-copilot) + chuẩn HZ (docs/02, 07). Chạy đủ mới được báo "xong".

## Checklist (đánh dấu từng mục, báo cáo kèm kết quả)

### Liên kết & cấu trúc
- [ ] Mọi href/src nội bộ tồn tại (không broken link); đường dẫn tương đối đúng Dreamweaver
- [ ] Đúng 1 H1/trang; heading theo thứ tự; img nội dung có alt; label gắn input

### Design System
- [ ] Không hard-code màu/font ngoài tokens; BEM đúng; khoảng cách thuộc 8px grid
- [ ] Component đủ 5 trạng thái (Default/Hover/Active-Focus/Loading/Disabled-Error) ở vùng vừa sửa

### Logic & dữ liệu (nếu đụng nghiệp vụ)
- [ ] Áp hz-ecommerce-logic: lọc/tổng tiền/mã KM/trạng thái đúng doc 01/04/06; validate form có lỗi hiển thị

### Responsive & vận hành
- [ ] Không vỡ layout ở 375px / 768px / 1280px cho phần vừa sửa
- [ ] Mở trang bằng Live Server (và Dreamweaver Live View nếu có): console không lỗi mới; ảnh < chuẩn KB (banner 250/SP 120)

## Cách báo cáo
Liệt kê: đã kiểm gì (phạm vi file/trang), đạt mục nào, lỗi còn lại (nếu có) kèm vị trí file:line. Không kết luận "hoàn thành 100%" khi chưa chạy kiểm chứng thật.
