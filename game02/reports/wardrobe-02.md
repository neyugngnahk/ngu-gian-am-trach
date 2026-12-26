# Trang phục và đạo cụ bản 02

[wardrobe.py](../characters/wardrobe.py) dựng các chi tiết trong tư thế gốc, sau khi chỉnh tỷ lệ và trước khi gắn trọng số xương. Đã đối chiếu [năm JPG lookdev](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/), [Bible mục 1, 2 và 5](../../.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md), hai tài liệu nhân vật, các PNG 01, 08, 10 và [đánh giá mỹ thuật bản 01](../../game/reports/evaluator-art.md).

## Những điểm thay đổi

| Nhân vật | Hình khối và bề mặt |
|---|---|
| Minh | Viền áo gió rêu, khóa kéo, nếp ép ở khuỷu và gối, gấu quần và giày có bùn, dây giày đan chéo. Túi nằm ở hông phải với quai thổ cẩm nâu đất chạy qua ngực lên vai trái. Các ngón trái vòng dưới quai đèn. Hai đầu quai đèn gài vào khung bên, đèn cao khoảng 27,7 cm tính cả quai. |
| Quỷ Trùng | Áo huyết dụ trộn sắc đất ở gấu và tay, khe rách nhỏ cùng sợi vải rủ xuống. Bảy gốc lim có tiết diện lệch, nhánh con phân từ đốt. Mảng vỏ lim ở vai, ngực và cổ tay. Giữ nhẫn, móng út dài bên phải và xích bên trái. |
| Lụa | Áo tứ thân nâu có đường gấp và mũi chỉ nổi, yếm sen và dây buộc trên quần lĩnh đen. Đĩa gương đồng đường kính 11,2 cm có vành kép đồng tâm và ten xanh. Bàn tay trái nắm cán, ngón cái đối diện bốn ngón cuộn vào, giữ phần đầu ngón nhuộm phẩm. |
| 11 tạo hình còn lại | Chia nhỏ lưới áo và quần, đặt nếp theo khớp, nối gốc ngón với lòng bàn tay. Giữ đồ riêng, màu nhận diện, tư thế và đạo cụ gốc. |

## Tích hợp và kiểm tra

- Các lưới gốc giữ tên. Phần bổ sung gồm các đường viền `*_Turnback`, `*_Sleeve_L_Hem`, `*_Sleeve_R_Hem`, `AoTuThan_HemYarn`, `JacketZip`, `BagStrapF_Selvedge`, `BagStrapB_Selvedge`, `Foot_L_Laces`, `Foot_R_Laces`, `LanternGuards` và `ChestBark`. Dùng các vật liệu của nhân vật và bản đồ màu tạo trong Blender.
- Thử riêng bằng Blender 4.5.18 ở thư mục tạm. Cả 14 tạo hình qua bước gắn trọng số. Ba GLB 01, 08, 10 qua kiểm tra tên lưới gốc, 15 xương, hoạt ảnh Idle, Walk, Gesture và kết cấu nhúng. Các con số này mô tả bài thử riêng của trang phục trước khi ghép các thay đổi ở mặt và chuyển động phụ.
- Đã xem toàn thân ba nhân vật và hai góc cận của từng tay cầm gương, đèn. Lần thử đầu có khe ở hai đầu quai đèn. Đã nối quai vào ống kim loại và dựng lại hai góc để kiểm tra.
- Nếp gấp là hình học định sẵn. Phần nắm tay và đạo cụ theo cùng xương cổ tay. Ở cự ly rất gần vẫn thấy đường nối giữa ngón với lòng bàn tay và ranh giới màu phẩm. Kiểm tra này chưa bao quát va chạm áo với tay trong mọi nhịp chuyển động hoặc cách hiển thị quầng sáng ở góc chơi thứ nhất.

## Kiểm tra bổ sung ở cổ tay và chân

Sau khi xem ảnh đối chiếu toàn thân, tôi thu phần lồi ở đầu cẳng tay phải của Minh và Lụa. Hai lưới cẳng tay và lòng bàn tay nay dùng cùng một vòng đỉnh tại cổ tay. Tay phải Minh thả trên túi với độ gập từng ngón khác nhau. Tà quần lĩnh trước chân Lụa được nâng theo mu bàn chân, hai bên vẫn rủ sát đất. Các tên lưới, tay trái, quai đèn và cán gương được giữ nguyên.

Đã xuất thử lại 01 và 10, xem cận trong Blender ở tư thế đứng. Ở các góc đã thử, cổ tay không còn ụ tròn và mép quần nằm phía trên các ngón chân. Cận cảnh động ở khe cửa và khi bắt mạch dùng thêm các khối bàn tay riêng của trò chơi nên cần phân biệt với góc kiểm tra này.
