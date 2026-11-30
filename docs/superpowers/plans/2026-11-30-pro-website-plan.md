# Kế hoạch nâng cấp web "Nón & Quạt Lá Việt" lên mức chuyên nghiệp

Mục tiêu kinh doanh: khách vào bằng điện thoại, tin tưởng, chọn mẫu và nhắn Zalo / gọi. Không có giỏ hàng, mọi đơn chốt qua Zalo hoặc điện thoại (0916064725).

## 1. Review hiện trạng (tự đánh giá)

| # | Vấn đề | Mức | Chi tiết |
|---|--------|-----|----------|
| 1 | Nút "Gọi ngay" ở thanh đáy mobile gần như vô hình | Lỗi | Chữ đen trên nền xanh đậm, tương phản thấp. **Đã sửa.** |
| 2 | Ảnh sản phẩm mờ, nhỏ, nền lộn xộn | Cao | Ảnh gốc là ảnh ghép đã đóng chữ (260–590px) bị phóng to. Ảnh hero là một ô cắt, không giống ảnh sản phẩm chuyên nghiệp. |
| 3 | Thiếu bằng chứng tin cậy | Cao | Không có ảnh xưởng/người làm, đánh giá khách thật, địa chỉ, giờ làm việc, chính sách giao hàng, đổi trả. Dải "Làm thủ công / Vật liệu tự nhiên" là câu chữ chung chung. |
| 4 | Thẻ sản phẩm thiếu thông tin để quyết định mua | Cao | Chưa có giá, kích thước, chất liệu, màu. Mỗi thẻ lặp 2 nút giống nhau nên rối. Không xem được ảnh lớn / nhiều góc. |
| 5 | Chưa có bản sắc thương hiệu | Trung bình | Chưa có logo, tên thương hiệu thật; dùng font hệ thống, thẻ kem bo góc như mọi template. Hero chưa tạo cảm xúc. |
| 6 | Hero trên mobile | Trung bình | Hai nút chồng nhau, ảnh bị đẩy xuống dưới màn hình đầu tiên. |
| 7 | Hướng dẫn mua chưa đủ rõ | Trung bình | Chưa nói phí ship, thời gian, cách thanh toán, mua sỉ. |
| 8 | Thiếu SEO và chia sẻ | Trung bình | Chưa có ảnh xem trước khi gửi Zalo/Facebook, dữ liệu cấu trúc sản phẩm, sitemap, favicon đầy đủ, theo dõi lượt bấm Zalo/Gọi. |
| 9 | Chế độ tối tự động | Thấp | Với thương hiệu thủ công, nền kem ấm là bản sắc chính. Chế độ tối cần chỉnh riêng cho đẹp, nếu không thì bỏ. |

Điểm đang tốt (giữ lại): nhẹ (~250KB), bố cục mobile-first, tab/bộ lọc dùng được bằng bàn phím, đủ tương phản, có giảm chuyển động, thanh liên hệ cố định.

## 2. Hướng thiết kế (theo UI UX Pro Max)

- **Phong cách:** "Nature Distilled" (đất nung, cát, kem ấm, olive; kết cấu hạt nhẹ, bóng đổ mềm, chuyển động ease-out). Hợp đồ thủ công, bền vững.
- **Màu:** kem `#F5F0E1`, cát `#D4C4A8`, đất nung `#C67B5C`, olive `#6B7B3C`, xanh lục đậm `#1F3D2B` làm màu chữ/nền chốt. Giữ xanh Zalo cho nút Zalo để khách nhận ra ngay.
- **Chữ:** Be Vietnam Pro (hỗ trợ tiếng Việt tốt) cho nội dung, kết hợp một font serif có dấu tiếng Việt cho tiêu đề. Tự lưu font (woff2, chỉ ký tự Latin + Việt) để giữ trang nhẹ.
- **Ảnh:** nền đồng nhất (vải/gỗ trơn, ánh sáng cửa sổ), tỷ lệ 4:5, có ảnh cận chất liệu và ảnh đang dùng.
- **Chuyển động:** nhẹ, 200–300ms, tôn trọng giảm chuyển động.

## 3. Cấu trúc trang mới

1. Thanh đầu: logo, menu, Zalo/Gọi.
2. Hero: ảnh lớn một sản phẩm đẹp nhất, 1 nút chính (Nhắn Zalo), nút phụ dạng liên kết.
3. Danh mục nhanh: Nón / Mũ / Quạt đan / Quạt lá (ảnh tròn, bấm nhảy tới lưới).
4. Lưới sản phẩm: lọc, giá hoặc "từ …", nhãn (bán chạy, mới), bấm vào mở xem nhanh (ảnh lớn, kích thước, chất liệu, màu, nút Zalo). Một nút chính mỗi thẻ.
5. Người làm ra sản phẩm: ảnh xưởng/thợ, câu chuyện ngắn, quy trình 6 bước kèm ảnh thật.
6. Mua lẻ, mua sỉ, đặt làm quà (3 thẻ, mỗi thẻ một nút Zalo kèm nội dung hỏi sẵn).
7. Đánh giá khách thật (ảnh chụp tin nhắn Zalo hoặc lời khách đã đồng ý cho đăng).
8. Chính sách và câu hỏi thường gặp: giao hàng, phí ship, thanh toán, đổi trả, bảo quản.
9. Liên hệ: số điện thoại, Zalo, địa chỉ/khu vực giao, giờ trả lời, bản đồ nếu có cửa hàng.
10. Chân trang.

## 4. Các giai đoạn triển khai

**Giai đoạn 0, xong:** sửa nút Gọi ở thanh đáy mobile.

**Giai đoạn 1, nền tảng (không cần dữ liệu mới):**
- Đổi hệ thống thiết kế: màu, font tự lưu, khoảng cách, bo góc, hạt nhiễu, token trong `:root`.
- Làm lại hero và thanh đầu, tối ưu màn hình đầu tiên trên mobile.
- Viết lại thẻ sản phẩm: một nút chính, nhãn, bố cục thống nhất.
- Chỉnh hoặc bỏ chế độ tối.

**Giai đoạn 2, nội dung chuyển đổi (cần dữ liệu từ chủ shop):**
- Xem nhanh sản phẩm (hộp thoại truy cập được: Esc đóng, giữ focus).
- Mục mua lẻ/sỉ/quà, chính sách, FAQ, đánh giá thật, giới thiệu xưởng.
- Nội dung Zalo hỏi sẵn (sao chép vào clipboard như hiện tại).

**Giai đoạn 3, chất lượng và tăng trưởng:**
- SEO: ảnh xem trước (Open Graph), dữ liệu cấu trúc Product/LocalBusiness, sitemap, robots, favicon đầy đủ.
- Theo dõi lượt bấm Zalo/Gọi theo từng sản phẩm (không cookie, nhẹ).
- Kiểm tra: Lighthouse ≥ 95 trên mobile, tương phản ≥ 4,5:1, thử trên 375/768/1024/1440px, kiểm tra bằng bàn phím.
- Gắn tên miền riêng khi có.

## 5. Cần từ chủ shop (quyết định chất lượng cuối cùng)

1. Ảnh gốc chưa đóng chữ, rõ nét (điện thoại chụp ngang cửa sổ là đủ), 3 ảnh mỗi mẫu nếu được.
2. Giá hoặc khoảng giá, kích thước, màu, số lượng mua sỉ tối thiểu.
3. Tên thương hiệu thật và logo (nếu có).
4. Ảnh xưởng/người làm; vài lời khách khen có thể đăng.
5. Chính sách giao hàng, phí ship, thanh toán, đổi trả; địa chỉ/khu vực.

## 6. Tiêu chí hoàn thành

- Khách mới hiểu bán gì và liên hệ thế nào trong 5 giây ở màn hình đầu tiên (mobile).
- Mọi thẻ sản phẩm có ảnh rõ, giá hoặc "từ …", một nút chính.
- Không còn nội dung bịa: đánh giá, chính sách và giá đều do chủ shop cung cấp.
- Lighthouse mobile ≥ 95 (Hiệu năng, Truy cập, SEO), tổng dung lượng trang đầu < 500KB.
