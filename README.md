# Lá Việt — Nón, mũ, quạt lá thủ công

Trang bán hàng tĩnh (HTML/CSS/JS thuần, không thư viện). Khách đặt hàng qua Zalo / điện thoại.

Chạy thử: `python3 -m http.server 8000` rồi mở http://localhost:8000

## Chỉnh sửa
- `index.html` được SINH ra từ `tools/template.html` và `tools/build.py`. Sửa hai file đó rồi chạy `python3 tools/build.py` (cần Pillow).
- Sản phẩm, giá, kích thước: danh sách `P` trong `tools/build.py`.
- Số điện thoại / Zalo: biến `PHONE` trong `tools/build.py`.
- Địa chỉ trang (cho SEO): biến `SITE` trong `tools/build.py`.

## Nội dung MẪU cần thay bằng số liệu thật
Các mục sau do người làm trang tự điền để trang hoàn chỉnh, **chưa phải số liệu thật**:
- Giá, kích thước, chất liệu từng sản phẩm.
- Chính sách giao hàng, thanh toán, đổi trả, giá sỉ "từ 10 cái", giờ trả lời Zalo 7:30–21:00.
- Tên thương hiệu "Lá Việt".
Phần đánh giá khách hàng cố ý chưa có: chỉ thêm khi có lời khen thật.

## Ảnh
- Ảnh gốc: `img/source/*.webp` (ảnh ghép đã đóng chữ). `python3 tools/make_images.py` cắt lại thành ảnh vuông đồng nhất `img/<id>.webp` (+ `-2` là ảnh phụ trong xem nhanh).
- Có ảnh gốc rõ nét, chưa đóng chữ thì thay vào `img/source/` (hoặc sửa vùng cắt trong `tools/make_images.py`) rồi chạy lại hai lệnh `make_images.py` và `build.py`.
