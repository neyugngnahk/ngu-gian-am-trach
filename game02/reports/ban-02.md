# Ngũ Gian Âm Trạch · Bản 02

[Mở trò chơi](../) · [Đối chiếu năm góc](doi-chieu-02.html) · [Hướng dẫn](../../BAT-DAU-02.md) · [Ba cảnh Blender](../characters/DienAnh-02.blend) · [Dàn nhân vật](../characters/Cast.blend)

Bản 02 giữ tuyến truyện và bốn kết thúc của bản 01. Trọng tâm lần này là khuôn mặt, tóc, quần áo, bàn tay, chuyển động và ánh sáng. Mục **Tư liệu → Phòng tạo hình 3D** cho phép chọn cả 14 nhân vật, xoay, đổi động tác và chuyển từ toàn thân sang cận mặt. Bản lưu 02 tách khỏi bản 01.

**Kết luận sau hai lượt duyệt.** Quỷ Trùng là nhân vật bám mẫu tốt nhất. Hai hình người đã gần tỷ lệ gốc hơn, nhất là phần hàm, mí, cổ và bàn tay. Ở cự ly đối thoại, da, môi, đường chân tóc và nhịp nhìn vẫn để lộ mô hình 3D. Độ tự nhiên chưa đạt mức phim điện ảnh tả thực.

## Đối chiếu năm ảnh gốc

| Mẫu | Điều đã dựng và sửa sau khi duyệt | Điểm còn lệch |
|---|---|---|
| [Sân Giếng](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_01_Exterior_SanGieng.jpg) · [Bản 02](house-02-exterior.jpg) | Mái ngói có lớp chồng và khoảng thủng, giếng xây, gạch sân ướt bắt ánh nến. Thêm bóng tiếp xúc quanh quả bưởi và thùng. | Lá xa còn thành lớp, độ bẩn mái khá đều. Vệt phản chiếu nước là mô phỏng. |
| [Gian Giữa](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_02_FPS_GianGiua_CotTran.jpg) · [Bản 02](house-02-shrine.jpg) | Chỉ quấn cột, vân gỗ, đôi hạc trên mai rùa, diềm sơn son. Máy đối chiếu lệch trái thêm 61 cm để bát hương và bài vị hiện ở bên trái cột. | Vách và bình phong chưa giữ chi tiết vùng sáng như ảnh mẫu. Trong game người chơi tự chọn điểm đứng. |
| [Đặng Nhật Minh](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_03_Char_DangNhatMinh.jpg) · [Toàn thân](../characters/cine-01-full.jpg) · [Cận mặt](../characters/cine-01-face.jpg) | Tạo gờ mũi và nhân trung, tách chân mày và tóc ướt, thêm nếp áo mưa, đổi dây đeo sang nâu đất, uốn tay quanh quai, tách lõi lửa và kính. | Môi và mắt còn ít chuyển sắc, chất kính hơi đục. Tay phải và nếp áo chưa có độ chùng như ảnh. |
| [Quỷ Trùng](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_04_Char_QuyTrung_Hao.jpg) · [Toàn thân](../characters/cine-08-full.jpg) · [Cận mặt](../characters/cine-08-face.jpg) | Gò má lõm, vân gỗ nứt dọc, viền hốc mắt, răng và chân tóc, áo huyết dụ sờn rách, rễ thô và rễ tơ. | Lọn tóc và lồng ngực còn đều. Đoạn xích gần hông có thể lẫn vào vạt áo khi xoay. |
| [Thị Lụa](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_05_Char_ThiLua_MoHai.jpg) · [Toàn thân](../characters/cine-10-full.jpg) · [Cận mặt](../characters/cine-10-face.jpg) | Nối cổ xuống ngực, tạo vệt hằn loang, môi hé và viền mắt, yếm hồng và áo tứ thân, gấu quần chừa mu bàn chân. Chỉnh độ cao gương bằng khuỷu và cổ tay. | Làn da còn đều, hai bên mái tóc có đoạn thẳng và dày, ngón nắm gương khác thế tay trong ảnh. |

## Đo trên khung toàn thân

Với mỗi ảnh 864 × 1.152 px, lấy đỉnh tóc làm 0 và điểm chạm đất của chân làm 100. Vị trí nêu dưới đây là tỷ lệ phần trăm đo xuống theo chiều cao đó. Mỗi ô ghi **ảnh gốc → cảnh Blender**. Đọc mốc ảnh gốc bằng mắt, sau đó [chiếu các đỉnh lưới qua máy thật của cảnh](../characters/project.py) ở khung 1. Các số trong [bảng đo](../characters/landmarks.json) được làm tròn để có thể kiểm tra lại. Sai số đọc ảnh bằng mắt có thể lên tới vài pixel.

| Nhân vật | Đường mắt | Cằm | Tâm đạo cụ |
|---|---:|---:|---:|
| Minh | 6,93 → 6,60 | 13,96 → 13,14 | Bầu đèn 47,19 → 46,58 |
| Quỷ Trùng | 5,54 → 5,38 | 11,77 → 11,78 | Nhẫn 72,30 → 71,84 |
| Lụa | 5,97 → 6,23 | 12,94 → 12,88 | Gương 48,53 → 48,40 |

Lần đầu, gương nằm ở 45,55. Sau khi hạ cẳng tay và bù góc cổ tay trong tư thế chờ, gương về 48,40. Mốc lệch lớn nhất còn lại trong bảng là cằm Minh, khoảng 0,82 điểm phần trăm. Các phép đo chỉ kiểm tra độ cao trong một góc máy. Mỗi nhân vật có một ảnh toàn thân gốc nên hình phía sau, chiều sâu khuôn mặt, bề mặt ở cự ly gần và cách chuyển động đều cần diễn giải từ hồ sơ và mẫu 3D nguồn.

## Dựng và đánh giá lại

- Blender MCP dựng đèn, máy, phông, vật liệu và cảnh chân dung. Blender 4.5 chạy lại các tập lệnh trên GLB cuối. [Kiểm kê](../characters/audit.json) gồm 14 mô hình, 1.020 đối tượng lưới và 942.853 đỉnh trước khi tách đường UV. Mỗi mô hình có 15 xương và ba clip. [Hướng dẫn dựng](nhan-vat-02.md).
- Đánh giá lần đầu phát hiện cổ tay tròn như khớp rời, mép cổ Lụa, gấu xuyên chân, bóng chân sắc và góc máy che bát hương. Sau sửa, nhóm độc lập xem lại [ảnh trong game](eval-art-02.md). Xem thêm [nhà](house-02.md), [chân dung](portrait-02.md), [vải và đạo cụ](wardrobe-02.md) và [cảnh ký ức](memories-02.md).
- Hào từng bỏ nhịp gõ vì hành động dùng thời gian chung. Kết quả đủ hai lần gõ tăng từ 7/15 lên 15/15 sau khi gắn âm thanh và cổ tay vào thời gian phát hiện. Cú lao của Lụa được điều chỉnh theo cự ly. Ở 1,52 m và bước 100 ms, hoạt ảnh đạt 86,96% trước khi bắt thay vì 26,32%. Thời điểm bắt trong ca thử vẫn là 2,4 giây. [Kiểm tra AI khi có thể bị bắt](eval-play-02.md).
- Kiểm tra 14 GLB đạt tên lưới nguồn, trọng số, xương, clip và biến dạng. Trong trình duyệt, lấy bốn mẫu trên mỗi hành động có nhân vật, tổng cộng 632 mẫu của 158 hành động. Không phát hiện khớp dưới sàn, độ trôi khi lặp cùng thời điểm hoặc giá trị biến dạng không hợp lệ. Phép thử xương không kiểm tra giao cắt của từng tam giác.
- Kiểm tra kịch bản phủ 161 mã, 307 chuyển trạng thái và 64 tổ hợp lựa chọn. 303 lượt kiểm tra đường đi đều thông. Mô phỏng đi đủ 72 bước ở sáu cỡ bước thời gian. Lần thử mở đầu từng phát hiện lỗi truy cập camera khi chỉ có thư 2D. Đã sửa và chạy lại từ menu, bản đồ, lá thư, lưu và tải. Lượt đi nhanh trong Chrome hoàn thành 72 bước, 8 lần chuyển tầng, 15 câu đố và 4 kết thúc với chế độ cốt truyện bật.
- Chưa có người chơi mới đánh giá độ khó, chưa đo tốc độ trên thiết bị di động thật. Gương trong ký ức Tín dùng góc nhìn lật ngang. Các động tác môi chưa đồng bộ từng âm. [Ảnh kiểm tra sáu cảnh](close-ups.jpg) và [giao diện điện thoại mô phỏng](cast-mobile.jpg).

## Kiểm tra trực tiếp

[Bản so sánh](doi-chieu-02.html) có thể mở từ thư mục đã giải nén. Để chạy game trên Windows, bấm đúp [Choi-Ngu-Gian-02.cmd](../../Choi-Ngu-Gian-02.cmd). Để kiểm tra bản dựng 3D, mở [DienAnh-02.blend](../characters/DienAnh-02.blend). Phím F12 kết xuất góc máy hiện tại. Xem [hướng dẫn](../../BAT-DAU-02.md) để chạy lại các kiểm thử.
