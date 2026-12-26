# Ngũ Gian Âm Trạch • Sân Giếng và Gian Giữa 04

Mở trực tiếp [index.html](index.html) trên máy. Chọn một cảnh, chọn Concept gốc hoặc Bản 03 rồi kéo vạch dọc. Dùng phím mũi tên để chỉnh và Esc để đóng. Trang chạy ngoại tuyến và đọc các JPG từ cùng dự án, bao gồm lookdev03. [Xem nhanh hai cảnh](qa/preview0.jpg) · [Sáu góc khác](qa/preview1.jpg) · [Khi chơi](qa/gameplay.jpg) · [Số đo](qa/numbers.jpg).

Ảnh bàn giao ở `qa/shots` và `qa`. Ảnh ở `art` là tư liệu làm việc trước khi tích hợp. Khung nhà và lối đi của bản 02 vẫn được dùng. Bản 04 bổ sung chi tiết hình học và vật liệu trong lúc chạy. Shader lấy mẫu vân ở các vùng gỗ, vôi, giấy và sàn trên JPG Gian Giữa, gắn theo tọa độ bề mặt. Vùng sáng Cột Trấn được bật từ vòng thứ ba như một lựa chọn tạo hình cho bản thử, không thay đổi luật chơi.

## Chơi thử

Giữ thư mục lookdev04 tại gốc dự án. Cần Python 3.9 trở lên và trình duyệt hỗ trợ WebGL 2. Không cần Node hoặc Blender để chơi.

Nhấp đúp Choi-thu.cmd trên Windows. Giữ cửa sổ mở và vào http://127.0.0.1:8774/game02/ . Để chạy từ gốc dự án mà không mở trình duyệt, dùng `py -3 -B lookdev04/launch.py --no-browser`. Có thể thay py -3 bằng python3. Nếu cổng 8774 bận, máy chủ báo lỗi và thoát. Kiểm tra phiên đang chạy trước khi mở lại.

## Đối chiếu

Máy chủ chỉ đọc trên máy này. Với mỗi URL /game02/X, máy chủ tìm lookdev04/override/X trước rồi mới đọc game02/X. Ví dụ, environment/patina.js và textures/seal-base.png giữ nguyên đường dẫn tương đối. Khi chưa có lớp phủ, trang dùng bản 02. Giữ nguyên game02, exports, storyboard, .agents, renders_characters và renders_v2. Không chép riêng lookdev04 sang máy khác.

| Góc | JPG chuẩn trong .agents/skills/ngu-gian-am-trach-lookdev/assets | Ảnh cùng tên trong lookdev03/qa/shots và lookdev04/qa/shots |
|---|---|---|
| Sân Giếng | Lookdev_01_Exterior_SanGieng.jpg | exterior.jpg |
| Gian Giữa | Lookdev_02_FPS_GianGiua_CotTran.jpg | shrine.jpg |

Giữ khung và lối đi gốc. Đối chiếu vật liệu và ánh sáng theo Bible ở cùng góc nhìn. Tải lại trang với thẻ Network mở, kiểm tra lỗi 404 và so nội dung patina.js với file lớp phủ vì phản hồi 200 có thể đến từ bản gốc.

## Quay lại bản 02

Nhấn Ctrl+C ở cửa sổ chạy thử, đóng tab thử và mở Choi-Ngu-Gian-02.cmd ở gốc dự án. Không cần phục hồi file. Dữ liệu trình duyệt của cổng 8774 tách riêng với cổng 8766.

## Kiểm thử tự động

Khi máy chủ 8774 đã chạy, dùng Node 22, Chrome, playwright-core, Python 3, Pillow và NumPy. Đặt NODE_PATH tới thư mục node_modules chứa playwright-core nếu cần. Từ gốc dự án chạy lần lượt các lệnh sau. Dừng nếu có lệnh báo lỗi. Không cần máy chủ 03.

```powershell
node lookdev04/qa/capture.cjs
py -3 -B lookdev04/qa/measure.py
node lookdev04/verify.cjs
node lookdev04/report.cjs
```

Bài kiểm thử dùng chế độ dễ, tăng tốc di chuyển trong trang thử, kiểm tra 72 bước, 4 kết thúc, giải đố và tải lại bản lưu. Hai ảnh `qa/shrine-off.jpg` và `qa/shrine-on.jpg` dùng vị trí kiểm tra đặt tạm khi tới bước Lật gia phả. Game vẽ giao diện, tay và đèn ở góc nhìn 66° rồi bài kiểm tra phục hồi tư thế cũ. Ảnh đối chiếu dùng góc nhìn 64° ở Gian Giữa và đèn cố định như 03. Chưa đánh giá truy đuổi ở độ khó thường hoặc hiệu năng trên máy chơi thực tế.

Lệnh cuối đối chiếu mã kiểm tra của ảnh, 9 mô-đun JS, 4 PNG, GLB nhà và JPG lấy mẫu trước khi cập nhật `evidence.js`. Lệnh còn kiểm tra giao diện ở chiều rộng 1480 và 390 px và chụp lại bốn ảnh tóm tắt. Mỗi lần chạy thành công sẽ thay bộ ảnh cùng tên. Nếu lỗi giữa chừng, các ảnh cũ có thể vẫn còn. Xem [quy trình đo](qa/README.md) để đọc đúng số liệu.
