# Thử vật liệu Gian Giữa và Sân Giếng

Mở trực tiếp [index.html](index.html) để kéo đối chiếu ảnh, xem phân công và nghiên cứu. Trang chạy ngoại tuyến tại thư mục này. Phiên bản thử áp dụng cho bề mặt nhà. Ba mục nhân vật trong trang là kế hoạch dùng ảnh bản 02.

Giữ thư mục lookdev03 tại gốc dự án. Cần Python 3.9 trở lên và trình duyệt hỗ trợ WebGL 2. Không cần Node hoặc Blender để chơi.

Nhấp đúp Choi-thu.cmd trên Windows. Giữ cửa sổ mở và vào http://127.0.0.1:8773/game02/ . Để chạy từ gốc dự án mà không mở trình duyệt, dùng `py -3 -B lookdev03/launch.py --no-browser`. Có thể thay py -3 bằng python3. Nếu cổng 8773 bận, máy chủ báo lỗi và thoát. Kiểm tra phiên đang chạy trước khi mở lại.

## Đối chiếu

Máy chủ chỉ đọc trên máy này. Với mỗi URL /game02/X, máy chủ tìm lookdev03/override/X trước rồi mới đọc game02/X. Ví dụ, environment/patina.js và textures/seal-base.png giữ nguyên đường dẫn tương đối. Khi chưa có lớp phủ, trang dùng bản 02. Giữ nguyên game02, exports, storyboard, .agents, renders_characters và renders_v2. Không chép riêng lookdev03 sang máy khác.

| Góc | JPG chuẩn trong .agents/skills/ngu-gian-am-trach-lookdev/assets | Ảnh bản 02 trong game02/reports |
|---|---|---|
| Sân Giếng | Lookdev_01_Exterior_SanGieng.jpg | house-02-exterior.jpg |
| Gian Giữa | Lookdev_02_FPS_GianGiua_CotTran.jpg | house-02-shrine.jpg |

Giữ khung và lối đi gốc. Đối chiếu vật liệu và ánh sáng theo Bible ở cùng góc nhìn. Tải lại trang với thẻ Network mở, kiểm tra lỗi 404 và so nội dung patina.js với file lớp phủ vì phản hồi 200 có thể đến từ bản gốc.

## Quay lại bản 02

Nhấn Ctrl+C ở cửa sổ chạy thử, đóng tab thử và mở Choi-Ngu-Gian-02.cmd ở gốc dự án. Không cần phục hồi file. Dữ liệu trình duyệt của cổng 8773 tách riêng với cổng 8766.
