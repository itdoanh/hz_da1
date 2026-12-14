# Giới thiệu toàn bộ hệ thống Website Nội thất HZ

Website **Nội thất HZ** là hệ thống bán hàng nội thất trực tuyến gồm 10 trang, phục vụ đồng thời khách hàng mua sắm và chủ cửa hàng quản trị. Hệ thống thể hiện đầy đủ một quy trình thương mại điện tử: khách khám phá danh mục, tìm kiếm và lọc sản phẩm, xem chi tiết, nhận khuyến mãi, cho vào giỏ, đặt hàng, thanh toán trực tuyến mô phỏng, tra cứu tiến trình đơn; phía quản trị quản lý sản phẩm, xử lý đơn hàng, theo dõi liên hệ và xem thống kê doanh thu.

Bên cạnh các chức năng thương mại cơ bản, HZ còn có các tính năng nâng cao chạy ngay trên trình duyệt: **tìm kiếm vector TF-IDF**, **gợi ý sản phẩm theo hành vi**, **trợ lý chat AI** cho khách và **Admin AI** phân tích số liệu quản trị. Toàn bộ ảnh minh họa dưới đây là ảnh chụp giao diện thật của hệ thống tại thư mục `docs/review-images/`.

---

## 1. Tổng quan hệ thống

### 1.1. Đối tượng sử dụng

- **Khách hàng:** xem danh mục và khuyến mãi, tìm sản phẩm theo từ khóa/danh mục/thương hiệu/ngân sách, xem chi tiết từng mẫu, thêm vào giỏ, đặt hàng, thanh toán, tra cứu trạng thái đơn, gửi liên hệ tư vấn và trò chuyện với trợ lý AI.
- **Quản trị viên:** đăng nhập trang quản trị để quản lý sản phẩm (thêm/sửa/xóa), xử lý đơn hàng theo trạng thái, xem thống kê doanh thu và tồn kho, đọc liên hệ của khách, tra cứu xu hướng tìm kiếm và hỏi Admin AI.

### 1.2. Quy mô dữ liệu

| Hạng mục | Nội dung |
| --- | --- |
| Số trang | 10 trang HTML |
| Số sản phẩm mẫu | 153 sản phẩm |
| Danh mục không gian | 5: Phòng khách, Phòng ngủ, Phòng ăn, Làm việc, Trang trí |
| Thương hiệu | 4: HZ Signature, Nordic Craft, WoodLine, Atelier Home |
| Ngôn ngữ giao diện | Tiếng Việt, hiển thị tốt trên điện thoại/máy tính bảng/máy tính để bàn |

Phân bố sản phẩm theo không gian: Phòng khách 32, Phòng ngủ 30, Phòng ăn 31, Làm việc 30, Trang trí 30 — cân bằng giữa các nhóm để trải nghiệm khám phá nhất quán.

### 1.3. Công nghệ sử dụng

- **HTML5** ngữ nghĩa (`header`, `nav`, `main`, `section`, `article`, `footer`), mỗi trang đúng một thẻ `<h1>`, mọi ảnh đều có `alt`.
- **CSS3** hiện đại: Flexbox, Grid, biến CSS (design token), BEM, Mobile-First, container 1280px.
- **JavaScript ES6+ và jQuery** cho tương tác: tìm/lọc tức thì, giỏ hàng, validate form, đếm ngược, chat AI.
- **JSON + localStorage** (`hz_store_v3`) mô phỏng cơ sở dữ liệu phía trình duyệt: sản phẩm, giỏ hàng, đơn hàng, liên hệ, hành vi gợi ý.
- **Chart.js** hiển thị biểu đồ thống kê trong Admin.
- Tương thích **Adobe Dreamweaver** (`.dwt` Template, vùng Editable Regions, đường dẫn tương đối) và xử lý ảnh/banner bằng **Photoshop**.

### 1.4. Kiến trúc hệ thống

```text
Giao diện khách (10 trang HTML/CSS/jQuery)
        ↕
Tầng logic: data-store • vector-search • recommender • hz-ai • admin-stats
        ↕
Dữ liệu: JSON + localStorage (hz_store_v3)
        ↕
Trang quản trị Admin (CRUD sản phẩm • đơn hàng • thống kê Chart.js)
```

Kiến trúc tách ba lớp **Dữ liệu ↔ Logic ↔ Giao diện**: lớp dữ liệu quản lý kho `hz_store_v3`; lớp logic xử lý tìm kiếm, giỏ, đơn, gợi ý và AI; lớp giao diện hiển thị và bắt tương tác. Nhờ dùng chung một kho dữ liệu, mọi thay đổi của Admin — thêm sản phẩm, sửa giá, cập nhật tồn kho, đổi trạng thái đơn — phản ánh tức thì sang phía khách không cần tải lại trang quản trị riêng.

Hệ thị giác thống nhất theo phong cách *Modern Warm Minimalist + Japandi*: nền ấm `#FAF8F5`, nâu gỗ chủ đạo `#5C4033`, điểm nhấn cam đất `#C87D55`, chữ tiêu đề Playfair Display, thân Be Vietnam Pro, lưới khoảng cách 8px, bo góc 8–12px và một mức đổ bóng duy nhất.

---

## 2. Điều hướng dùng chung trên mọi trang khách

Mọi trang khách dùng chung header và footer, giữ trải nghiệm liền mạch khi di chuyển:

- **Header:** logo HZ, menu ngang 6 mục (Trang chủ, Giới thiệu, Sản phẩm, Khuyến mãi, Tra cứu đơn, Liên hệ), ô tìm kiếm toàn cục, biểu tượng giỏ hàng kèm badge số lượng luôn đồng bộ và lối tắt sang Quản trị.
- **Mega menu Sản phẩm:** liệt kê 5 danh mục theo không gian và 4 thương hiệu, liên kết trực tiếp tới trang danh sách với bộ lọc đã chọn sẵn.
- **Trên điện thoại:** menu chuyển thành drawer trượt bên, nút tìm kiếm mở rộng; badge giỏ và các thao tác chính vẫn trong tầm tay.
- **Footer:** thông tin cửa hàng (123 Nguyễn Trãi, Thanh Xuân, Hà Nội; hotline 1900 1234; email hello@hznoithat.vn), các cột Khám phá/Danh mục/Hỗ trợ và dòng bản quyền.

![Trang chủ](review-images/01-index-hero.png)

*Header dùng chung: điều hướng ngang, tìm kiếm, giỏ hàng với badge và lối tắt quản trị.*

---

## 3. Trang chủ — `index.html`

Trang chủ là mặt tiền của cửa hàng, mở đầu bằng banner slider hai slide (nút trước/sau và dấu chấm chuyển slide) với thông điệp ưu đãi theo mùa. Dưới banner là hàng giá trị cốt lõi giao–lắp–bảo hành–đổi trả–tư vấn, tiếp theo là các khối nội dung được sắp xếp từ khám phá đến mua hàng:

- **Danh mục không gian nổi bật:** 5 thẻ ảnh Phòng khách/Phòng ngủ/Phòng ăn/Làm việc/Trang trí, nhấp vào mở danh sách đã lọc theo danh mục.
- **Sản phẩm nổi bật & Bán chạy:** các mẫu được chọn lọc và mẫu có lượt bán cao; mỗi thẻ gồm ảnh, tên, thương hiệu, giá gốc/giá khuyến mãi, badge giảm và nút thêm giỏ nhanh.
- **Ưu đãi cuối năm:** dải khuyến mãi với **đếm ngược thời gian thực** tới vài/giây, thông tin giảm tới 30% và mã `HZMA10` giảm thêm 10% cho đơn từ 10 triệu.
- **Đang giảm giá mạnh:** tập hợp sản phẩm có giá khuyến mãi thấp hơn giá gốc.
- **Thương hiệu đối tác, Đánh giá khách hàng:** tạo độ tin cậy trước khi khách đi sâu vào danh sách.
- **Gợi ý dành riêng cho bạn:** khối cá nhân hóa chỉ xuất hiện khi hệ thống đã ghi nhận hành vi xem/thêm giỏ của khách trên thiết bị.

![Trang chủ](review-images/01-index-hero.png)

*Banner slider trang chủ với nút chuyển slide và dấu chấm điều hướng.*

![Hero slide 2](review-images/01b-index-hero2.png)

*Slide banner thứ hai giới thiệu dòng gỗ óc chó và chính sách bảo hành 5 năm.*

![Trang chủ trên điện thoại](review-images/13-index-mobile.png)

*Cùng trang chủ ở khổ 375px — bố cục co theo chiều dọc, thao tác chạm thuận tiện.*

---

## 4. Danh sách sản phẩm — `products.html`

Trang Sản phẩm là trung tâm tìm kiếm và lọc của toàn hệ thống. Mọi đường dẫn từ trang chủ, mega menu, banner hay chat AI đều hội tụ về đây bằng tham số URL: `?q=` (từ khóa), `?category=` (danh mục), `?brand=` (thương hiệu), `?promotion=1` (chỉ hàng khuyến mãi).

Trải nghiệm tại trang gồm:

- **Ô tìm kiếm thông minh** với gợi ý tự động hiển thị ngay giá và tồn kho của sản phẩm tương ứng khi gõ.
- **Bộ lọc đa điều kiện theo logic AND:** danh mục, thương hiệu, khoảng giá, tình trạng còn hàng — chọn nhiều điều kiện cùng lúc, kết quả là giao của tất cả điều kiện và cập nhật tức thì không tải lại trang.
- **Sắp xếp** theo mới nhất, giá tăng/giá giảm và bán chạy.
- **Đếm kết quả** hiển thị rõ ràng; khi không có sản phẩm phù hợp, giao diện gợi ý nới lỏng bộ lọc thay vì để trang trống.

Đặc biệt, tìm kiếm hiểu tiếng Việt không dấu: gõ `ghe an` hệ thống vẫn trả đúng nhóm ghế ăn trong danh mục Phòng ăn, nhờ lớp tìm kiếm vector ở mục 10.

![Danh sách sản phẩm đã lọc](review-images/02-products-filtered.png)

*Lọc kết hợp từ khóa không dấu và danh mục Phòng ăn trên trang danh sách.*

---

## 5. Chi tiết sản phẩm — `product-detail.html`

Mỗi sản phẩm có trang chi tiết riêng truy cập bằng `?id=SPxxx`, trình bày đầy đủ thông tin để khách ra quyết định mua:

- Thư viện ảnh (gallery) của sản phẩm.
- Tên sản phẩm, thương hiệu, giá gốc và giá khuyến mãi kèm phần trăm giảm, badge tồn kho.
- **Thành phần/chất liệu** và **công dụng** — hai trường bắt buộc trong dữ liệu mẫu của mọi sản phẩm.
- Mô tả chi tiết, kích thước và bảo hành.
- Chọn số lượng (có kiểm tra tồn kho), nút **Thêm vào giỏ** và **Mua ngay**.
- Khối sản phẩm cùng danh mục liên quan và khối *Gợi ý cho bạn* theo hành vi xem hàng.

Mọi lượt xem và thêm giỏ tại trang chi tiết đều được ghi lại làm dữ liệu cho bộ máy gợi ý ở mục 11.

![Chi tiết sản phẩm SP001](review-images/03-product-detail.png)

*Trang chi tiết Sofa vải Heron 3 chỗ: giá khuyến mãi, chất liệu, công dụng và cụm mua hàng.*

---

## 6. Khuyến mãi — `promotions.html`

Trang Khuyến mãi tập trung toàn bộ chương trình ưu đãi:

- Banner *Siêu ưu đãi cuối năm* với lớp phủ chữ trên nền ảnh minh họa.
- Lưới sản phẩm đang giảm giá (chỉ gồm các mẫu có giá khuyến mãi nhỏ hơn giá gốc), sắp xếp theo phần trăm giảm dần.
- Khối lấy mã **`HZMA10`** giảm 10% cho đơn từ 10 triệu, dùng được ở giỏ hàng và thanh toán.
- Đồng hồ đếm ngược thời gian còn lại của chương trình.

![Trang khuyến mãi](review-images/04-promotions.png)

---

## 7. Giỏ hàng — `cart.html`

Giỏ hàng được lưu ở localStorage nên không mất khi chuyển trang hay tải lại trình duyệt. Tại trang giỏ, khách có thể:

- Tăng/giảm số lượng từng dòng hàng — số lượng không vượt quá tồn kho, giảm xuống 0 thì xóa dòng.
- Xóa từng sản phẩm hoặc xóa toàn bộ giỏ.
- Nhập và áp mã giảm giá `HZMA10`; hệ thống kiểm tra điều kiện đơn tối thiểu và hiện thông báo tại chỗ.
- Theo dõi tạm tính, mức giảm, phí vận chuyển — **miễn phí vận chuyển khi đạt ngưỡng freeship** — và tổng thanh toán.

Badge giỏ trên header mọi trang tự động cập nhật qua sự kiện `hz:cart-changed` ngay khi thêm/bớt sản phẩm. Khối gợi ý sản phẩm bán chạy dưới giỏ giúp khách bổ sung món còn thiếu trước khi thanh toán.

![Giỏ hàng](review-images/05-cart.png)

---

## 8. Đặt hàng và thanh toán trực tuyến — `checkout.html`

Trang Thanh toán là bước cuối của hành trình mua hàng, gồm form *Thông tin nhận hàng* và cột tóm tắt đơn:

- **Form thông tin nhận hàng:** họ tên, số điện thoại, email, tỉnh/thành phố, quận/huyện, địa chỉ chi tiết, ghi chú và ô đồng ý điều khoản. Mọi trường được kiểm tra hợp lệ ngay tại ô nhập; lỗi hiển thị inline màu đỏ kèm thông điệp dễ hiểu, chỉ khi hợp lệ mới cho đặt hàng.
- **Phương thức thanh toán trực tuyến mô phỏng** gồm 4 lựa chọn: COD (thanh toán khi nhận hàng), **QR VietQR** tự sinh nội dung chuyển khoản kèm mã đơn và số tiền qua thư viện `qrcode.min.js`, thẻ (kiểm tra định dạng/Luhn) và ví điện tử.
- **Đếm ngược phiên thanh toán 5 phút** trong cổng thanh toán; giỏ hàng chỉ bị xóa sau khi xác nhận thành công.
- Hệ thống sinh **mã đơn duy nhất** dạng `HZ-YYYYMMDD-XXXX`, trừ tồn kho tương ứng và đưa khách tới trang tra cứu với thông báo đặt hàng thành công.

![Form đặt hàng](review-images/06-checkout.png)

*Form thông tin nhận hàng và tóm tắt đơn hàng.*

![Cổng thanh toán QR](review-images/06b-checkout-after-place.png)

*Cổng QR mô phỏng: mã VietQR, nội dung chuyển khoản theo mã đơn, số tiền và bộ đếm phiên.*

![Đặt hàng thành công](review-images/06c-order-success.png)

*Thông báo đặt hàng thành công với mã đơn và phương thức đã chọn.*

---

## 9. Tra cứu đơn hàng — `orders.html`

Khách nhập **mã đơn** hoặc **số điện thoại đã dùng khi đặt** để xem đơn của mình. Mỗi đơn hiển thị danh sách sản phẩm, tổng tiền, phương thức/trạng thái thanh toán và **máy trạng thái đơn hàng**:

```text
Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành
                   └── Đã hủy (chỉ từ Chờ xác nhận, hủy thì hoàn tồn kho)
```

Kèm nút *Xem chi tiết* mở thông tin giao nhận và nút *Hủy đơn hàng* với hộp xác nhận hai bước trước khi hủy.

![Tra cứu đơn hàng](review-images/07-orders.png)

---

## 10. Tìm kiếm vector TF-IDF

Tìm kiếm của HZ vượt ra ngoài so khớp chuỗi ký tự thuần túy nhờ lớp **vector-search** chạy trên trình duyệt:

- Mỗi sản phẩm được lập chỉ mục thành vector **TF-IDF** từ toàn bộ văn bản mô tả: tên, danh mục, thương hiệu, màu sắc (trường `MauSac`), thành phần/chất liệu, công dụng, từ khóa và mô tả chi tiết.
- Truy vấn của người dùng được chuẩn hóa tiếng Việt (bỏ dấu, mở rộng từ đồng nghĩa qua bảng SYN) rồi chuyển thành vector, tính **độ tương đồng cosine** với từng sản phẩm để xếp hạng kết quả.
- Chỉ mục tự nạp lại khi dữ liệu sản phẩm thay đổi (nhận diện bằng mã băm dữ liệu), nên Admin sửa một sản phẩm là gợi ý tìm kiếm cập nhật theo.
- Ô tìm có **autocomplete** theo vector: gợi ý hiện khi gõ, kèm giá và tồn kho, chọn gợi ý điều hướng thẳng tới chi tiết sản phẩm.

Nhờ cơ chế này, các truy vấn mơ hồ như *“sofa dưới 20 triệu”*, *“quà tân gia”* hay *“màu nâu gỗ óc chó”* vẫn cho kết quả đúng nhóm nhu cầu thay vì phụ thuộc vào việc gõ đúng tên sản phẩm.

---

## 11. Gợi ý sản phẩm theo hành vi — `HZReco`

Hệ thống học thói quen của khách ngay trên thiết bị (không gửi dữ liệu ra máy chủ):

- Ghi nhận các hành vi **xem sản phẩm**, **thêm vào giỏ nhanh**, **tìm kiếm** theo thời gian.
- Tính điểm ưa thích theo danh mục/thương hiệu với cơ chế *recency decay* — hành vi gần đây nặng cân hơn hành vi cũ.
- Hiển thị khối **“Gợi ý dành riêng cho bạn”** ở trang chủ và trang chi tiết khi đã có đủ hành vi; chưa có hành vi thì khối này ẩn đi, trang chủ vẫn đầy đủ các khối mặc định.
- Cung cấp `insights()` cho Admin AI và mục *Tìm kiếm & AI* trong quản trị: danh mục hay xem nhất, xu hướng từ khóa đang được quan tâm.

Cách tiếp cận content-based này chạy gọn nhẹ, riêng tư theo thiết bị và đủ sức cá nhân hóa trải nghiệm trong phạm vi website tĩnh.

---

## 12. Trợ lý AI cho khách hàng

Nút chat nổi (FAB) ở góc dưới mọi trang mở panel trợ lý AI siêu nhẹ (`js/hz-ai.js` + corpus `ai-corpus.js` phiên bản 3). AI phân loại ý định bằng so khớp từ khóa có trọng số và ngưỡng tin cậy phân tầng, hiểu cả tiếng Việt có dấu lẫn không dấu và từ viết tắt quen thuộc (bn, dc…). Các năng lực nổi bật:

- **Cá nhân hóa:** *“Tìm sản phẩm phù hợp với tôi”* học từ `HZReco`, hoặc gợi ý nhóm bán chạy khi khách chưa có hành vi.
- **Tìm theo ngân sách và không gian:** *“sofa phòng khách dưới 20 triệu”*, *“phòng ngủ nhỏ”* (chỉ kích hoạt nhánh phòng nhỏ khi câu có từ *nhỏ/hẹp/mini/gọn*).
- **Hỏi tồn kho và giá theo mã:** *“còn SP001 không”* trả đúng tồn kho và giá của mẫu đó.
- **So sánh hai sản phẩm:** *“so sánh SP001 và SP009”* trình bày bảng giá, chất liệu, tồn kho, lượt bán.
- **Lọc theo màu/chất liệu:** *“màu nâu gỗ óc chó”*, *“gỗ tự nhiên hay công nghiệp”* dựa trên trường màu sắc và thành phần trong vector text.
- **Câu hỏi mơ hồ:** *“cái này bn tiền”* được hướng dẫn xem giá trên thẻ sản phẩm và được mời nêu ngân sách, thay vì trả một danh sách rẻ nhất gây nhiễu.
- **FAQ cửa hàng:** phí vận chuyển, bảo hành 5 năm, giao lắp, thanh toán COD/QR, đổi trả 7 ngày, giờ mở cửa, vệ sinh nội thất, kích thước sản phẩm; kể cả câu *“bạn là ai”*.
- **Phản hồi kèm thẻ sản phẩm thật** và đường dẫn về trang danh sách đã áp sẵn bộ lọc tương ứng.

Panel có các chips gợi ý đặt dưới tin nhắn của bot (thay vì hàng chips cố định phía trên ô nhập gây vướng), và cơ chế *proactive*: sau khi ghi nhận đủ hành vi, nút chat chỉ hiện badge nhẹ để mời mở — không tự bật panel. Trên trang chi tiết, AI còn có chips ngữ cảnh theo sản phẩm đang xem (giá, mô tả, chất liệu, còn hàng, tương tự).

![Chat AI với khách](review-images/10-ai-chat.png)

*Trợ lý AI trả lời truy vấn ngân sách/không gian và gợi ý sản phẩm liên quan.*

---

## 13. Giới thiệu và Liên hệ

### 13.1. Giới thiệu — `about.html`

Trang Giới thiệu kể câu chuyện thương hiệu HZ: xuất phát từ xưởng chế tác, các giá trị cốt lõi (gỗ tự nhiên, chế tác tận tâm, bảo hành dài hạn) và quy trình phục vụ từ tư vấn – thiết kế phối cảnh tới giao lắp tận nhà, đặt trong banner nền đồng bộ với trang chủ.

![Trang giới thiệu](review-images/08-about.png)

### 13.2. Liên hệ — `contact.html`

Trang Liên hệ gồm thông tin cửa hàng (địa chỉ, hotline, email, giờ mở cửa), mục FAQ tóm tắt và **form liên hệ** (họ tên, email, số điện thoại, nội dung) được validate tại chỗ trước khi gửi. Thư liên hệ lưu vào kho `hz_contacts` và xuất hiện ngay trong mục Liên hệ của trang quản trị để đội ngũ phản hồi.

![Trang liên hệ](review-images/09-contact.png)

![Form liên hệ sau khi gửi](review-images/09b-contact-sent.png)

---

## 14. Trang quản trị — `admin.html`

Trang quản trị phục vụ chủ cửa hàng với đăng nhập mô phỏng (tài khoản demo `admin` / `hz123`). Chưa đăng nhập chỉ thấy form đăng nhập; đăng nhập thành công mở ra không gian quản lý gồm các mục:

![Đăng nhập quản trị](review-images/11-admin-login.png)

### 14.1. Tổng quan

Thẻ KPI đầu trang cho bức tranh nhanh: doanh thu, tổng đơn, đơn chờ xử lý, giá trị đơn trung bình (AOV), số sản phẩm đang bán và tổng tồn kho. Các thẻ này tính từ chính kho đơn/sản phẩm thật bằng `HZStats.compute()`.

![Admin — Tổng quan](review-images/12-admin-dashboard.png)

### 14.2. Quản lý sản phẩm (CRUD)

Danh sách sản phẩm với tìm kiếm và phân trang; thêm/sửa sản phẩm bằng biểu mẫu kiểm tra đủ các trường bắt buộc (tên, thương hiệu, giá gốc/giá khuyến mãi, ảnh, thành phần, công dụng) trước khi lưu; xóa sản phẩm có xác nhận. Mọi thay đổi ghi vào cùng kho `hz_store_v3` nên **phản ánh tức thì** sang trang khách, đồng thời kích hoạt nạp lại chỉ mục vector.

![Admin — Quản lý sản phẩm](review-images/13-admin-products.png)

### 14.3. Quản lý đơn hàng

Danh sách đơn hàng từ mọi khách đặt trên website, lọc theo trạng thái; xem chi tiết từng đơn (khách nhận, địa chỉ, sản phẩm, thanh toán); chuyển trạng thái đúng máy trạng thái *Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành*, hủy đơn chỉ áp dụng ở *Chờ xác nhận* và tự hoàn tồn kho về sản phẩm.

![Admin — Đơn hàng](review-images/14-admin-orders.png)

### 14.4. Thống kê và biểu đồ

Mục Thống kê & Tìm kiếm hiển thị bộ biểu đồ **Chart.js** bốn góc nhìn:

- Doanh thu theo 7 ngày gần nhất.
- Doanh thu/đơn theo danh mục không gian.
- Cơ cấu đơn theo trạng thái.
- Tồn kho theo danh mục.

Kèm bảng **top sản phẩm bán chạy**, danh sách **sắp hết hàng (≤5)** và **hết hàng (=0)** để chủ cửa hàng chủ động nhập bổ sung. Mục này cũng cho thấy trạng thái chỉ mục tìm kiếm (số sản phẩm, dung lượng từ vựng, mã băm hiện tại) và xu hướng từ khóa từ `HZReco.insights()`.

![Admin — Thống kê biểu đồ](review-images/15-admin-stats.png)

### 14.5. Liên hệ và Admin AI

Thư khách gửi từ trang Liên hệ tập trung tại mục Liên hệ của Admin. Trong pane Thống kê và qua nút *AI Quản trị*, chủ cửa hàng hỏi tự nhiên bằng tiếng Việt — *“doanh thu hôm nay”*, *“mấy đơn đang chờ”*, *“nên nhập hàng gì”*, *“danh mục nào dẫn đầu”* — Admin AI trả lời **chỉ bằng số liệu thật** từ `HZStats` và `HZReco` (doanh thu hôm nay, tổng doanh thu và AOV, đơn chờ/chưa giao, sắp hết/hết hàng, top bán chạy, xu hướng tìm kiếm), kèm gợi ý nhập hàng theo tốc độ bán và tồn kho.

![Admin — Liên hệ](review-images/16-admin-contacts.png)

---

## 15. Luồng nghiệp vụ xuyên suốt hệ thống

Một vòng đời mua hàng điển hình trên HZ:

1. Khách vào **trang chủ**, xem banner ưu đãi và các khối nổi bật/bán chạy, hoặc mở **mega menu** theo không gian/thương hiệu.
2. Tìm kiếm bằng ô tìm header hoặc trang Sản phẩm — autocomplete vector gợi ý ngay; lọc AND theo danh mục/thương hiệu/giá/còn hàng tới khi thu hẹp đúng nhóm mẫu.
3. Mở **chi tiết sản phẩm**, đọc chất liệu/công dụng/bảo hành, xem gợi ý tương tự; cần thêm thông tin thì hỏi **chat AI** ngay tại chỗ.
4. Thêm vào giỏ (badge tăng trên mọi trang), vào **giỏ hàng** áp mã `HZMA10` nếu đủ điều kiện đơn từ 10 triệu.
5. Sang **thanh toán**, điền thông tin nhận hàng, chọn COD hoặc quét QR VietQR trong cổng mô phỏng kèm đếm ngược phiên; nhận **mã đơn `HZ-YYYYMMDD-XXXX`** và chuyển tới tra cứu.
6. Theo dõi đơn ở *Chờ xác nhận → Đã xác nhận → Đang giao → Hoàn thành* tại trang **Tra cứu đơn**, hoặc hỏi AI về tiến độ bằng mã đơn.
7. Phía cửa hàng: đơn mới xuất hiện trong **Admin**, quản trị viên xác nhận và cập nhật trạng thái giao hàng; tồn kho tự trừ. Dữ liệu bán hàng nuôi tiếp các biểu đồ thống kê, gợi ý nhập hàng của Admin AI và khối gợi ý cá nhân hoá cho những lần mua sau.

Vòng khép kín *Admin thay đổi → khách thấy ngay → khách đặt → Admin xử lý → số liệu nuôi AI* là điểm nhấn vận hành của toàn hệ thống, được xây dựng trên một kho dữ liệu dùng chung duy nhất.

---

## 16. Cấu trúc thư mục và cách vận hành

```text
/                     10 trang HTML ở thư mục gốc
/css/                 tokens, reset, layout, components, pages
/js/                  data-store, pages, ui-common, vector-search,
                      recommender, smart-search, hz-ai, hz-chat, admin-*
/data/                products.json, seed.json, vector-index.json, ai-corpus.json
/assets/images/       banners, products, brands, icons, about
/assets/psd/          file gốc Photoshop
/Templates/           Template Dreamweaver (.dwt)
/docs/                bộ tài liệu dự án (00–12)
/bao-cao/             báo cáo đồ án DOCX và script sinh báo cáo
/scripts/             sinh dữ liệu, xây chỉ mục, huấn luyện AI
```

Chạy thử bằng máy chủ tĩnh ngay tại thư mục dự án:

```powershell
python -m http.server 8000
# mở http://localhost:8000/ — đăng nhập Admin demo: admin / hz123
```

Khi dữ liệu sản phẩm hoặc corpus AI thay đổi, các script trong `scripts/` tái tạo dữ liệu mẫu, huấn luyện lại corpus và xây lại chỉ mục vector để hệ thống luôn khớp nhau giữa phía khách và phía quản trị.

---

*Tài liệu này giới thiệu toàn bộ hệ thống Website Nội thất HZ: 10 trang, giỏ hàng và thanh toán, quản lý đơn hàng, tìm kiếm vector TF-IDF, gợi ý theo hành vi, chat AI/Admin AI và trang quản trị thống kê — các ảnh minh họa là giao diện thật của hệ thống, đặt trong thư mục `docs/review-images/`.*
