# Chụp WebGL lookdev03

Chạy `py -3 -B lookdev03/qa/measure.py` với NumPy và Pillow để kiểm tra lại chín vùng trên JPG. Các giá trị hiển thị trong index.html là số đo tại thời điểm lập báo cáo. Cập nhật bảng nếu chụp lại sau khi sửa bề mặt. Ảnh in-game.jpg là ảnh từ bài chơi nhanh, tách biệt với năm góc do capture.cjs chụp.

Từ gốc dự án, dùng Node 22, Chrome và playwright-core có sẵn. Nếu chuyển máy, có thể đặt NODE_PATH trỏ tới node_modules chứa playwright-core.

```powershell
node lookdev03/qa/capture.cjs --check
node lookdev03/qa/capture.cjs
```

Lệnh đầu chỉ thử Chrome headless và WebGL2. Lệnh sau cần máy chủ tích hợp tại http://127.0.0.1:8773/game02/ và texture đã gắn vào vật liệu. Script không mở server.

Mỗi lần thành công thay bộ JPEG 1344×756 chất lượng 97 trong `lookdev03/qa/shots/` cùng `loads.json`. Giữ camera, chương, vòng nến, đèn và thứ tự cập nhật của `game02/environment/review.cjs` đến detail, kể cả bước well không xuất ảnh. Lateral dịch máy và đích của shrine thêm 0,60 theo X. Đây là ảnh Chrome WebGL, không phải Blender.

Kiểm tra thời điểm và SHA-256 ảnh trong log để tránh dùng lại ảnh cũ sau lần chạy lỗi. Log ghi URL, HTTP, số byte và SHA-256 của ảnh tải trùng từng byte với override. Mỗi góc xuất phải có ít nhất một URL mới hoặc khác bản 02 trong thuộc tính texture của vật liệu được gọi vẽ. Nếu dùng ImageBitmap không có src hoặc shader chỉ truyền uniform, phép kiểm này có thể từ chối và cần bổ sung truy vết. Log chưa chứng minh mức phủ hay chất lượng thị giác.

Đặt exterior và shrine cạnh `game02/reports/house-02-{exterior,shrine}.jpg`. Theo Bible, kiểm tra khung với PNG 01 và 09 trong renders_v2, ánh trăng lạnh, đèn ấm, gỗ, ngói và độ ẩm với Lookdev_01_Exterior_SanGieng.jpg và Lookdev_02_FPS_GianGiua_CotTran.jpg trong .agents/skills/ngu-gian-am-trach-lookdev/assets. So shrine với lateral để phát hiện vân trượt và hình chiếu phẳng. Yard và detail kiểm tra khi đến gần. Chưa có ảnh mới thì chưa kết luận đạt.
