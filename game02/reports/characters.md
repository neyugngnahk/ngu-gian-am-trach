# Nhân vật bản chơi đầu tiên

## Bàn giao

[Cast.blend](../characters/Cast.blend) mở bằng Blender 4.5.18 LTS. Máy ảnh mặc định nhìn toàn bộ dàn nhân vật. Chọn một bộ xương và vào NLA Editor để chuyển giữa ba rãnh. Chỉ bật một rãnh của nhân vật đó mỗi lần. Thời gian của cảnh là 30 khung hình mỗi giây. [Ảnh cả đoàn](../characters/lineup.jpg) · [Minh, Hào và Lụa](../characters/anchors.jpg) · [Cử chỉ](../characters/gestures.jpg)

Dữ liệu đầu vào nằm trong [14 GLB gốc](../../exports/characters), [mốc khớp](../../storyboard/rig.json), [bảng màu](../../storyboard/colors.js), [Bible mục 1, 2 và 5](../../.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md) và [hồ sơ tạo hình](../../ho-so-concept-nhan-vat.docx). Mỗi GLB của bản chơi vẫn mang tên cũ, đặt dưới [game/characters](../characters). Bộ dựng giữ nguyên file nguồn và lấy tỷ lệ mét từ dự án.

| Mẫu trong gói lookdev | Chi tiết dùng đối chiếu | Kết quả ở bản chơi |
|---|---|---|
| [03 · Minh](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_03_Char_DangNhatMinh.jpg) | Áo mưa rêu, túi bên phải, đèn tay trái và lông mày rậm | Thêm sợi tóc, vân áo khoác, túi dệt, đế giày, cổ tay và ngọn đèn riêng ở góc nhìn thứ nhất |
| [04 · Quỷ Trùng](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_04_Char_QuyTrung_Hao.jpg) | Vai và cổ tay vỏ lim, rễ ở ngực, áo huyết dụ, móng út và nhẫn bên phải, xích trái | Nối các đoạn vai, thêm vân gỗ, rễ đan, mắt sáng và vạt mục. Thu móng trái. Rễ vươn từ thân và vai |
| [05 · Mợ Hai](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_05_Char_ThiLua_MoHai.jpg) | Gương đồng tay trái, tóc dài, yếm sen, áo tứ thân, quần lĩnh, đầu ngón nhuộm vải | Đưa cán gương vào lòng bàn tay, uốn ngón, thêm vành đồng và sợi tóc, dùng cùng màu da lạnh cho chân |
| [01 · Sân Giếng](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_01_Exterior_SanGieng.jpg) và [02 · Gian Giữa](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_02_FPS_GianGiua_CotTran.jpg) | Ánh trăng lạnh và lửa ấm, độ cao mắt | Thử tay trái và ánh đèn trong camera của game. Bố trí nhà được báo cáo [riêng](house.md) |

## Chuyển động

Mỗi mẫu có 15 xương và 3 clip. `Idle` diễn nhịp thở và quan sát, `Walk` bước tại chỗ hoặc lướt khi Lụa khuất tầm mắt, `Gesture` là cử chỉ riêng. Đây là các clip tác giả đề xuất để thử rig. Bản chơi dùng [actors.js](../actors.js) và [pose.js](../pose.js) để áp động tác từng cảnh lên hệ trục của bộ xương. Thời điểm xuất hiện vẫn do dữ liệu cảnh và trạng thái quyết định. Ví dụ, cảnh 08D báo đòn bằng tay phải, 09C với gương tay trái và 14B nghiêng tai nghe. Ba vai qua tư liệu được giữ ngoài dàn mẫu 3D.

## Kiểm tra và sửa

- Mở lại Cast.blend bằng một tiến trình Blender nền. Có 14 bộ xương, 42 hành động trên 42 rãnh NLA, 912 mesh nhân vật và 2 mesh nền, 207 ảnh vật liệu đóng gói. Không thiếu liên kết ảnh.
- Kiểm tra nhãn bớt gáy đúng 01, 04, 05, 09. Chỉ 08 dùng áo huyết dụ. Thảo và Mận nguyên vẹn, an toàn.
- [Kiểm tra GLB](../characters/verify.py) đọc trực tiếp mảng trọng số, chỉ số khớp, tên các bộ phận, chiều cao và đường biến đổi. 14 tệp đạt. Tổng dung lượng 39.701.252 byte. [Chi tiết từng mẫu](../characters/audit.json).
- Kiểm thử Chrome trước khi sửa phát hiện sai lệch đến 235,23 mm trên 08 khi lặp đúng một tư thế. Đã đặt lại hướng xương chậu trước mỗi lần áp chuyển động và neo hai chân theo mắt cá thấp hơn. Chỉnh gập khuỷu 08F vì cổ tay từng xuyên sàn 85 mm khi luồn xà. [Kiểm tra lại](../characters/check-runtime.cjs) ở 4 mốc cho 158 hành động có mẫu, tổng 632 mẫu lặp. Không phát hiện sai lệch ở độ chính xác 0,01 mm, không còn khớp xương dưới sàn ở các mốc đã thử.
- Đã sửa bầu đèn còn phát sáng khi tắt. [Bộ thử đèn](../characters/check-lamp.cjs) kiểm tra 5 tổ hợp kích thước, góc nhìn và trạng thái. [Bật đèn](../characters/lamp-1280-true.jpg) · [Tắt đèn](../characters/lamp-1280-false.jpg) · [Khung dọc](../characters/lamp-360-true.jpg). Đây là ảnh thử trên phông trơn.

## Giới hạn hình ảnh

Mẫu vẫn có nét tạo hình khối, rõ nhất ở mặt, bàn tay và nếp áo. Tóc và vải chuyển theo xương, xích chưa có mô phỏng từng mắt độc lập. Gò má, mi mắt và môi chưa có rig biểu cảm riêng. Vật liệu thủ tục cùng ảnh studio giúp đối chiếu tông màu và dáng. Độ chi tiết da, sợi tóc và vải còn thấp hơn các ảnh lookdev. Bài thử khớp không đánh giá mọi giao cắt giữa da, tóc, vạt áo và đạo cụ ở từng khung.

## Tái tạo và kiểm thử

Chạy từ gốc kho mã. Lệnh dựng sẽ thay lại các đầu ra trong game/characters. Giữ bản riêng nếu bạn đã sửa Cast.blend bằng tay. Hai lệnh Node cần Chrome, playwright-core và máy chủ đang phục vụ gốc dự án. Có thể truyền URL máy chủ làm đối số đầu tiên.

```powershell
blender -b --factory-startup --python-exit-code 1 -P game/characters/build.py
py -3 game/characters/verify.py
node game/characters/check-runtime.cjs
node game/characters/check-lamp.cjs
```

## Sau đánh giá độc lập

Trong [02E](check-02E.jpg), chùm chìa rời tay phải và rơi xuống trước vạt áo. Khải ngước lên, đưa tay trái giữ ảnh lấy từ [chân dung Thảo](../../renders_characters/Face_ThuThao.png). Máy quay hạ theo người và giữ cả chùm chìa trong khung. Vạt áo dài vẫn phủ đầu gối. Trong [09D](check-09D.jpg), góc máy đi theo xương cổ Tín, bớt có đuôi thuôn ở gáy trái và tóc được bổ sung phía sau. Đây là phần bổ sung khi chạy trong game. Các GLB không đổi. Ảnh kiểm tra lấy từ trình duyệt ở nhịp cuối từng cảnh bằng [check-detail.cjs](../characters/check-detail.cjs).
