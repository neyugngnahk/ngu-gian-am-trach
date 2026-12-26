# Kiểm định WebGL 04

Chạy từ gốc dự án với Chrome, Node 22, Python 3, Pillow và NumPy. Script tìm playwright-core hoặc playwright qua Node, thư mục research và cache npx. Có thể đặt NODE_PATH tới node_modules.

## Kiểm tra ngoại tuyến

```powershell
node lookdev04/qa/capture.cjs --check
py -3 lookdev04/qa/measure.py --check
```

Hai lệnh thử WebGL2 và đo JPG chuẩn cùng 03. Không chụp, không ghi số đo.

Tùy chọn `capture.cjs --check` cũng đọc các JS trong override, GLB nhà và JPG Lookdev_02, in 12 ký tự đầu của SHA-256 và cảnh báo nếu thiếu phép gán userData.grainSheet. Đây chỉ là kiểm tra cục bộ. Chỉ lượt chụp chính thức mới kiểm tra phản hồi HTTP và vật liệu khi vẽ.

Trong lượt chính thức, `shots/loads.json` giữ các trường cũ và thêm `sources` theo đường dẫn URL từ gốc máy chủ. Mỗi mục ghi url, status, bytes và sha256 đầy đủ sau khi đối chiếu từng byte phản hồi với tệp trên đĩa. Thiếu JS override, GLB nhà hoặc JPG chuẩn, hay sai byte sẽ chặn xuất bộ ảnh. Các PNG vẫn nằm trong textures.

Script chờ `material.userData.grainSheet.value` chứa texture JPG Lookdev_02 đã giải mã và đúng đường dẫn cùng máy chủ. `frames[tên góc].grainSheet` liệt kê URL bắt gặp trên vật liệu trong renderBufferDirect. Exterior và shrine phải có URL khớp phản hồi JPG. Góc phụ có thể có danh sách rỗng. Dấu vết này xác nhận vật liệu được gửi vẽ, không đo ảnh hưởng của shader trên từng pixel.

## Sau khi có bàn giao

Chỉ chạy khi Planner đã mở http://127.0.0.1:8774/game02/ với override 04. Script không mở máy chủ.

```powershell
node lookdev04/qa/capture.cjs
if ($LASTEXITCODE -eq 0) { py -3 lookdev04/qa/measure.py }
```

Chrome xuất JPEG chất lượng 97, 1344×756 vào `shots/`. Giữ thứ tự, camera, đèn và bước thời gian 03 cho exterior, shrine, yard, well, detail, lateral. Well nay được lưu. Lateral dịch ngang 0,60 theo X so với shrine. Cuối lượt thêm altar theo game02/environment/review.cjs và roof nhìn chéo mái từ phía sân. Chỉ dùng exterior và shrine để đo. Đây là cảnh WebGL dựng qua createHouse, chưa kiểm chứng điều khiển và va chạm khi chơi.

Kiểm tra ngày trong `shots/loads.json` và mã thoát để tránh đọc bộ cũ khi lỗi. Log ghi camera, số lần vẽ, tam giác, URL texture và SHA-256. Script chờ hai cặp seal và plaster, so byte tải với override, ghi changed so với game02 và changedFrom03 so với override 03. verified ghi texture khác game02 trên vật liệu gọi vẽ, không đảm bảo mọi điểm ảnh nhìn thấy texture. Camera exterior dùng góc Euler cố định trong mã thay cho đích nhìn.

## Đọc metrics.json

Đối chiếu riêng từng cột concept (JPG Lookdev_01 và Lookdev_02 trong assets của skill), 03 và 04. Kiểm SHA-256 ảnh 04 với log trước khi ghi. Mỗi cảnh có full toàn khung và regions theo đúng boxes của lookdev03/qa/measure.py, năm vùng Gian Giữa và bốn vùng Sân Giếng. Tọa độ pixel từ trái trên, loại biên phải và dưới. Không dịch, cắt lại hay đổi tỷ lệ để khớp mẫu.

- mean_rgb là trung bình từng kênh màu. mean_y và median_y đo độ sáng theo mã hiển thị 0–255 với Y = 0,2126 R + 0,7152 G + 0,0722 B.
- std_y là độ lệch chuẩn toàn bộ pixel. p90_minus_p10 đo khoảng tương phản sau khi loại hai đuôi phân bố.
- edge_mean và edge_p95 là trung bình và phân vị 95 của chênh lệch Y tuyệt đối giữa các pixel kề ngang và dọc. Dùng để tìm vùng có thể bị nhòe hoặc gắt rồi soi lại vân gỗ, dây, ngói và rìa vũng nước ở tỷ lệ 1:1.

Đây là số đo trên JPEG, không đo ánh sáng vật lý. Nhiễu, mưa, nén ảnh và cạnh vật thể có thể tăng chỉ số biên. Vùng cố định có thể chứa vật thể khác nhau giữa concept và WebGL. Trung bình toàn khung có thể che sai lệch cục bộ. Không quy đổi thành phần trăm giống hay kết luận đạt tự động.
