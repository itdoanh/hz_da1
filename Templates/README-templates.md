# Templates Dreamweaver — đã tạo

Hai file `.dwt` và file định nghĩa Site đã được tạo, dùng để mở/toàn bộ dự án trong Adobe Dreamweaver:

- `hz-client.dwt` — khung dùng chung cho toàn bộ 9 trang khách.
  Editable Regions: `doctitle`, `PageDescription`, `MainContent`, `PageScripts`.
- `hz-admin.dwt` — khung cho trang `admin.html`.
  Editable Regions: `doctitle`, `AdminContent`, `PageScripts`.
- `../hz-noithat.site.ste` (thư mục gốc) — Dreamweaver **Site → Import Site…**, Local Root trỏ `c:\code\hz`.
- `README-huong-dan-dreamweaver.md` — hướng dẫn import site, tạo trang từ template, Check Links.

Header/Footer là vùng khóa dùng chung, chỉ sửa trong `.dwt` rồi **Update Templates**. Mọi đường dẫn trong template dùng đường dẫn tương đối từ `Templates/` (`../css/`, `../js/`, `../assets/`, `../index.html`…). Không framework/build-step; tương thích Dreamweaver Live View và Site → Check Links.

Cách mở: Dreamweaver → Site → Import Site… → chọn `hz-noithat.site.ste` → mở `index.html` hoặc `admin.html` trong panel Files → Live View. Hướng dẫn đầy đủ xem `README-huong-dan-dreamweaver.md`. Quy ước cũ xem `.cursor/skills/hz-dreamweaver-compat/SKILL.md` và `docs/05` Phần D.
