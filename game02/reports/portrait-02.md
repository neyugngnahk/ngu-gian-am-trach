# Chân dung 14 tạo hình · Bản 02

[Phần dựng chân dung](../characters/portrait.py) dùng tỷ lệ đầu và tư thế của từng nhân vật trong [bộ xương gốc](../../storyboard/rig.json). Tên các lưới gốc được giữ lại để cảnh hồi ức vẫn nhận diện được tóc, vết cổ và chỉ đỏ. Các ảnh mẫu chỉ dùng để đối chiếu. Màu, vân và độ nổi trên mặt, tròng mắt và tóc đều được tạo trong Blender.

## Ba mẫu chính

| Ảnh mẫu | Thay đổi trong mô hình |
|---|---|
| [Minh](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_03_Char_DangNhatMinh.jpg) | Cằm gọn, gò má nổi, hốc mắt có quầng, lông mày rậm với sợi ngắn đổi hướng ở đuôi. Mái ướt rủ thành từng cụm nhỏ trên trán. Cánh mũi và rãnh nhân trung được đắp nổi, màu môi chuyển dần sang màu da ở viền. |
| [Quỷ Trùng](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_04_Char_QuyTrung_Hao.jpg) | Thái dương và má hóp, hốc mắt tối bao quanh hai chấm than đỏ. Vân lim chạy dọc mặt, độ sâu khe nứt thay đổi theo vùng. Miệng mở, răng sẫm mẻ không đều. |
| [Lụa](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_05_Char_ThiLua_MoHai.jpg) | Hàm trái xoan, da lạnh, màu hồng tím ở khóe mắt, môi hé thấy răng nhuộm đen. Vùng cổ và ngực nối thành một bề mặt từ hàm xuống dưới yếm, có gờ xương đòn. Vết dây quanh cổ có viền bầm loang và rãnh tì nông. Khi cảnh hồi ức ẩn vết dây, phần da bên dưới vẫn liền. Hai lọn tóc trước vai có sợi con. Phần tóc sau vẫn buông sát sàn. |

Hai mẫu [Sân Giếng](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_01_Exterior_SanGieng.jpg) và [Gian Giữa](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_02_FPS_GianGiua_CotTran.jpg) định hướng ánh viền lạnh và ánh hắt ấm khi kiểm tra. Đã đối chiếu thêm [quy chuẩn](../../.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md), [hồ sơ nhận diện](../../ho-so-concept-nhan-vat.docx), [thiết kế nhân vật](../../thiet-ke-nhan-vat.docx) và [nhận xét mỹ thuật bản 01](../../game/reports/evaluator-art.md).

## Nhận diện trong cận cảnh

- Hưng và Minh dùng cùng thông số xương mặt `HungMinh`. Hưng có ria mỏng và tóc rẽ ngôi. Hào người và Tín dùng chung `HaoTin`, khác độ đầy của má, sắc da, hướng nhìn và biểu cảm.
- Khải có mắt mệt và tia đỏ ở khóe. Thọ giữ mắt phải đục và kính có chỉ buộc. Tước có râu ba chòm. Cẩn giữ chỉ đỏ trên môi. Thầy Bảy để đầu cạo. Quản gia sụp mí trái.
- Thảo giữ kẹp quả cam. Mận giữ trâm hoa mận. Hai gương mặt đều nguyên vẹn. Quy trình chân dung giữ các dấu bớt ở gáy trái của Minh, Hưng, Thảo và Tín.

## Kiểm tra

Đã chạy riêng bước chân dung bằng Blender 4.5.18 trên cả 14 tạo hình. Kiểm tra tự động trước khi gắn xương cho thấy đủ tên lưới nguồn, mọi tọa độ của các tư thế mặt đều hữu hạn. Mỗi nhân vật có tám lưới tham gia chớp mắt (`Blink`) và bốn lưới tham gia mở miệng (`Speak`). Cẩn có thêm năm đoạn chỉ đi theo môi.

Đã xem ảnh dựng cận cả dàn trong lúc chỉnh. Với Minh, Quỷ Trùng và Lụa, đã thử cùng lúc hai điều khiển ở mức tối đa từ góc đối diện để kiểm tra khe mí, viền môi và cằm. Đây là phép thử hình học. Thời điểm chớp mắt và nhịp nói do cảnh diễn điều khiển. `Speak` chỉ thay đổi độ mở hàm, chưa tạo khẩu hình theo từng âm tiết.

Sau khi đối chiếu hai ảnh cận trong bản chơi, đã dựng lại Minh, Hưng và Lụa trong Cycles để kiểm tra tóc mai, lông mày, cánh mũi và cổ.

**Giới hạn.** Ở cận cảnh, màu da và viền môi vẫn đều hơn ảnh mẫu. Một số góc nghiêng còn thấy mép cụm tóc sau và nét lông mày khá sắc. Bóng phản chiếu, độ tán xạ dưới da và độ sáng mắt có thể thay đổi giữa Cycles và trình chơi WebGL.
