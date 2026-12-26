# Ngũ Gian Âm Trạch - bản đồ mở rộng

Nguồn chuẩn: `map.json`. Kiểm tra: `python check_map.py`. Vẽ lại: `python draw_map.py`.
Đây là thiết kế greybox, chưa đưa vào game và chưa chơi thử.

## Logic thiết kế

- Vẫn là căn nhà cũ: năm gian xếp Tây sang Đông (Chái Tây, Tả, Giữa, Hữu, Chái Đông), Cột Trấn, Huyết Huyệt, giếng, cổng.
- Bao quanh là khuôn viên một họ lớn: khu bếp và kho phía tây, buồng sau mỗi gian, sân sau, từ đường và mộ tổ phía bắc, nhà ngang và lũy tre phía đông, ao và sân giếng phía nam.
- 64 không gian, 3 tầng. Sàn 4156 m2, đi được ước tính 3446 m2 (trừ đồ đạc, nước theo tỷ lệ giả định). Nhà hiện tại đi được 339 m2.
- Hiên bị mái sập chia ba đoạn, nên không còn đi thẳng một mạch dọc năm gian. Hiên Đông chỉ thông sang Hiên Giữa khi có chìa Trung Đường.
- Không đi thẳng giữa các gian: cửa vách và cửa hiên phần lớn cài then một phía. Tìm được đường vòng vào trong thì mở then, thành đường tắt.
- Mỗi vòng nến mở thêm một cụm: vòng 1 (ngõ tây, ngõ hậu), vòng 2 (buồng sách, ngõ đông), vòng 3 (khu gia nhân, mộ tổ), vòng 4 (gác mái).
- Lối một chiều (nhảy xuống) ở gác rơm, gác kho, gác thuốc, gác mái trên bếp. Hầm vại và cống giếng là lối thoát thứ hai dưới đất.
- Đóng sau lưng: giàn mướp đổ (Sân Giếng - Bể Mưa, thông lại khi có kìm), sàn Gác Rơm sụt và thang Gác Kho Thóc đổ (không lên lại), thang Huyệt gãy (chỉ xuống được cho tới khi thắp vòng 5).
- Cửa hiên Chái Đông bị chú Khải cài chốt ngoài, chỉ tháo từ Hiên Đông sau vòng 3. Then giữa ngõ hậu (Cổng Hậu - Ngõ Hậu Tây) gỡ từ phía Cổng Hậu.
- Hai cuộc đuổi của Lão Quản Gia và Thầy Bảy diễn ra trong ký ức 1906.
- Vòng 5: cửa hiên và cửa vách gian đóng sập. Dập 5 về 1 phải dùng cửa sập, hầm rễ và xà mái.
- Mốc nhận đường: tây có khói bếp, chum, cối giã; bắc có giàn thuốc, cây đa cụt, hạc đá; đông có vải đỏ, tiếng mõ trong tre; trên mái có chuông gió; dưới hầm có rễ và ánh trăng đáy giếng.

## Lộ trình từng chương

Số mét là đường ngắn nhất qua các cửa theo đúng thứ tự mục tiêu. Người chơi mới sẽ đi dài hơn.

| Chương | Đường đi chính | Tầng | Mét |
|---|---|---|---|
| Mở đầu | Sân giếng, sân bể mưa, gác rơm, lũy tre, vườn bưởi, khóa Thiên Can ở Hiên Tây | 0, +1 | 128 |
| 1 - Mận | Gian bếp, sân bếp, gác kho thóc, nhảy xuống nhà xay, vòng ao về Buồng Thóc Nếp; ký ức lách sang Bếp Cỗ; vòng nến 1 | 0, +1 | 131 |
| 2 - Lụa | Ngõ hậu, sân sau, nhà nhuộm, gác phơi, gác xép, Chái Đông, Buồng Cưới; vòng về tây xuống hầm, ngoi lên sân vại; vòng nến 2 | -1, 0, +1 | 223 |
| 3 - Cẩn | Buồng sách, Gian Tả, gác thuốc, vườn thuốc, về Gian Tả; vòng nến 3 | 0, +1 | 120 |
| 4 - Tín | Buồng phạt, buồng xích, Gian Hữu, vòng nến 4, gác mái, thả thang dây, lấy chìa | 0, +1 | 125 (108 nếu bỏ tùy chọn) |
| 5 | Soi giếng, Gian Thờ, Huyết Huyệt, đường hầm bắc, từ đường, về hương án, thắp vòng 5, dập 5 về 1, rải thuốc, ra cổng | -1, 0, +1 | 316 |

Tổng khoảng 1 km, tức khoảng 12 phút đi bộ thuần ở 1,4 m/giây.

## Thay đổi so với nhà hiện tại

- Chum gạo (trâm, băng 1) chuyển sang Buồng Thóc Nếp; cuộn thừng lên Gác Kho Thóc.
- Hộp trang điểm (chìa hầm, băng 2) sang Buồng Cưới Trong. Chỉ chu sa sang Hầm Thóc.
- Án thư, toa thuốc và cảnh bắt mạch sang Buồng Sách Thuốc.
- Năm chân nến phải lấy từ Buồng Phạt trước khi giải bóng bình phong.
- Mục tiêu mới đề xuất: sách vẽ vị thuốc (Gác Thuốc), Sinh địa (Vườn Thuốc), mực chu sa (Từ Đường, khóa tới khi mở Huyệt).
- Lão Quản Gia rượt ở Chương 1 nằm trong ký ức Mận 1906.
- Thầy Bảy rượt ở Chương 3 nằm trong ký ức Đồ Cẩn 1906, do tiếng chày giã kéo Minh về.

## Việc còn phải làm khi dựng và chơi thử

- Chỉnh lại kẻ thù cho không gian lớn (tuyến tuần, tầm phát hiện, tốc độ); số trong tài liệu gameplay tính cho nhà dài 16 m.
- Ngõ Tây (24 m), Ngõ Đông (35 m), Lũy Tre (28 m) còn thẳng. Khi greybox nên thêm vật chắn so le, vẫn chừa lối rộng 1,4 m.
- Sân và phòng lớn cần vách ngăn, đồ đạc bên trong để che tầm nhìn; bản đồ mới quy định ranh phòng và cửa.
