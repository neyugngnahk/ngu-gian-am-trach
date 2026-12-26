# Tạo hình và chuyển động · bản 02

## Tệp để duyệt

- [DienAnh-02.blend](../characters/DienAnh-02.blend) có ba cảnh Cycles riêng cho Minh, Quỷ Trùng và Thị Lụa. Chọn cảnh ở góc phải, chọn camera **Toàn thân** hoặc **Cận mặt** rồi nhấn Ctrl + 0 trên bàn phím số để gán máy. F12 kết xuất ảnh, phím cách phát chuyển động chờ. Thay đổi này chỉ cần lưu nếu muốn giữ góc máy mới.
- [Cast.blend](../characters/Cast.blend) giữ đủ 14 bộ xương, mỗi bộ 15 xương. Trong NLA Editor, tắt tiếng rãnh Idle trước khi bật Walk hoặc Gesture. Các rãnh trong tệp là động tác mẫu. Phần diễn theo tình huống trong trò chơi dùng [đường chuyển động gốc](../pose.js), [lớp diễn bổ sung](../performance.js) và [chuyển trạng thái](../hunter.js).
- Trong [trò chơi](../), **Tư liệu → Phòng tạo hình 3D** nạp từng GLB để xem ở thời gian thực. Ba nhân vật chính có ảnh tham chiếu bên trái. Kéo phần bên phải để xoay. Có thể chuyển camera và cử chỉ. Thứ tự danh sách ưu tiên ba nhân vật có ảnh gốc.
- [Bảng so sánh](doi-chieu-02.html) đặt ảnh mẫu cạnh bản dựng ở năm góc. [Kiểm kê](../characters/audit.json) liệt kê tên tệp, số lưới, đỉnh, ảnh vật liệu, xương, clip và các điều khiển biến dạng.

## Cách dựng

Blender MCP tạo bộ đèn [Lighting.blend](../characters/Lighting.blend), nạp GLB của ba nhân vật vào từng cảnh, dựng phông cong liền sàn, thiết lập máy toàn thân 81 mm và cận mặt 95 mm, chỉnh vật liệu và tạo chuyển động phụ. Các thao tác được ghi lại trong hai tập lệnh dựng ánh sáng và cảnh chân dung. Blender nền chạy lại trên các GLB đã sửa cuối cùng để đồng bộ hóa đầu ra.

Tệp [portrait.py](../characters/portrait.py) dựng sọ, hàm, mí, lòng mắt, môi, chân tóc và các lọn. Tệp [wardrobe.py](../characters/wardrobe.py) xử lý vải, đường gấp, rễ, gấu quần và điểm nắm. [performance.py](../characters/performance.py) giữ chân tóc và phần áo gắn vào thân, tăng độ dịch chuyển ở phần tự do. Đây là các biến dạng có chủ đích. Chưa có mô phỏng từng sợi tóc, mô mềm hoặc va chạm vải toàn thân. Blink đóng mí. Speak điều chỉnh độ mở hàm và môi theo hành động, chưa khớp từng âm tiếng Việt.

Ở tư thế chờ dùng để so hình, khuỷu trái của Lụa được thả thêm 0,417 radian và cổ tay xoay ngược để giữ mặt gương. Hiệu chỉnh chỉ áp dụng cho cảnh chụp và phòng tạo hình. Các cảnh giơ gương và tấn công trong truyện vẫn theo động tác riêng.

## Tái dựng bằng Blender 4.5

Chạy từ gốc dự án với Blender trên PATH, trong phiên nền. Các lệnh tạo lại GLB, BLEND, ảnh và thống kê của bản 02. Sao lưu nếu đã tự chỉnh sửa đầu ra.

```powershell
blender -b --factory-startup --python-exit-code 1 -P game02/characters/build-lighting.py
blender -b --factory-startup --python-exit-code 1 -P game02/characters/build.py
blender -b --factory-startup --python-exit-code 1 -P game02/characters/build-cine.py
blender -b game02/characters/DienAnh-02.blend --python-exit-code 1 -P game02/characters/project.py
blender -b game02/characters/DienAnh-02.blend --python-exit-code 1 -P game02/characters/render-cine.py
py -3 game02/characters/verify.py
```

Ảnh chân dung phát hành được kết xuất ở 864 × 1.152 px, tối đa 20 mẫu mỗi điểm ảnh và khử nhiễu. Thiết lập trong tệp dành cho F12 là 48 mẫu. Phông, da, tóc và ánh sáng có khác biệt giữa Cycles và WebGL. Nên xem cả hai đầu ra khi duyệt.

## Kiểm tra trong trình duyệt

Mở máy chủ bản 02 tại cổng 8766. Các tập lệnh sau dùng Chrome, Node và playwright-core. Bộ thử dùng hồ sơ trình duyệt riêng.

```powershell
node game02/characters/check-runtime.cjs
node game02/characters/check-lamp.cjs
node game02/tools/cast.cjs
node game02/tools/memory.cjs
node game02/characters/check-detail.cjs
node game02/tools/threat-check.cjs
```

[Kiểm tra tạo hình](portrait-02.md) · [Trang phục](wardrobe-02.md) · [Ký ức](memories-02.md) · [Nhận xét mỹ thuật](eval-art-02.md) · [Kiểm tra đối thủ](eval-play-02.md)
