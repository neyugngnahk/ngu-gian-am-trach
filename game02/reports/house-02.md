# Sân Giếng và Gian Giữa · Bản 02

Ảnh dưới đây chụp từ WebGL ở 1.344 × 756. Hai bản được kiểm tra cùng công cụ đặt máy, vòng nến và đèn cầm tay. Riêng ảnh Gian Giữa của bản 02 sau duyệt đã dịch máy từ x = 9,79 m về x = 9,18 m và ngắm lại cột để lộ bát hương. Góc cao Sân Giếng ước lượng theo các điểm mốc của [JPG 01](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_01_Exterior_SanGieng.jpg) và [PNG 01](../../renders_v2/01_Exterior_SanGieng.png). Khi chơi, máy vẫn ở tầm mắt. Gian Giữa dùng mắt cao 1,65 m, đối chiếu [JPG 02](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/Lookdev_02_FPS_GianGiua_CotTran.jpg) và [PNG 09](../../renders_v2/09_FPS_GianGiua_CotTran.png).

| Góc | Bản 01 | Bản 02 | Nội dung kiểm tra |
|---|---|---|---|
| Sân Giếng từ cao | [01](house-01-exterior.jpg) | [02](house-02-exterior.jpg) | Ngói mũi hài chồng lớp, mẻ và trượt quanh chỗ lộ rui. Rêu đậm ở mép, mái rạ chuồng trâu, bờ vôi và tán xa. |
| Đứng gần cổng | [01](house-01-yard.jpg) | [02](house-02-yard.jpg) | Mặt gạch ướt, nếp vải và chân bàn cúng chạm sân, ánh nến trên nền ẩm. |
| Giếng đá ong | [01](house-01-well.jpg) | [02](house-02-well.jpg) | Bốn lớp đá vát mép, rêu trong khe, đai gầu và gợn nước. |
| Gian Giữa | [01](house-01-shrine.jpg) | [02](house-02-shrine.jpg) | Hắt sáng lạnh qua cửa phải, ánh nến và bóng chân cột, hai hạc đứng trên rùa. |
| Cột Trấn | [01](house-01-detail.jpg) | [02](house-02-detail.jpg) | Vân gỗ ôm thân trụ, chỉ đôi bảy vòng, nhựa tối bám vết nứt. |
| Sát hương án | [01](house-01-altar.jpg) | [02](house-02-altar.jpg) | Gờ chiêng và núm đồng, hai chân hạc, móng, cánh và đường chạm cuốn trên yếm bàn. |
| Bệ và mép cửa sập | [01](house-01-base.jpg) | [02](house-02-base.jpg) | Bóng tiếp xúc ở bệ, chân hạc và hai lớp chân bàn. |

[Ảnh rạng đông](house-02-dawn.jpg) kiểm tra trạng thái sau khi rải thuốc. Cường độ mưa và gợn nước giảm theo cùng hệ số chuyển sáng. Giữ tọa độ, va chạm, khóa cửa và thao tác của nhà. Sáu vệt nhựa đi theo đúng bốn nhóm nứt cũ. Đai gầu và dây quấn đi cùng trạng thái nhặt gầu.

## Kiểm thử

- `node game02/environment/paths.mjs` đã kiểm tra 303 lượt đi và quay lại tại 62 điểm. Không có đường bị chặn. Năm cửa vượt kiểm tra khóa, tầm nhìn và mở cửa.
- `node game02/environment/simulate.mjs` hoàn tất 72 bước và 8 lần đổi tầng ở cả sáu độ dài bước di chuyển từ 0,011 đến 0,31 m.
- `node game02/environment/review.cjs 02` dùng Chrome và playwright-core với máy chủ bản 02 tại cổng 8766. Chạy với đối số `01` và máy chủ bản 01 tại cổng 8765 để chụp lại bản cũ. Có thể chỉ định địa chỉ khác qua biến `HOUSE_SERVER`. Tất cả ảnh ghi vào thư mục báo cáo của bản 02.

## Phạm vi

Ảnh tách môi trường, không có tay, nhân vật hoặc giao diện. Vật liệu và hình học bổ sung được tạo lúc nạp từ mã trong [environment](../environment/), không sửa GLB gốc. Mặt nước ước lượng ánh trời và đèn trên nền gạch. Bóng tiếp xúc là các mảng tĩnh có biên mềm nên không đổi hướng theo tay cầm đèn. Cây xa vẫn dùng ảnh tán lá tạo bằng mã, một số nhịp ngói còn đều và vân tường còn lặp. Chưa đo tốc độ thực tế trên điện thoại.

Trước lần bổ sung bóng bưởi và hạc, tám góc ở bản 02 chạy trong Chrome không báo lỗi WebGL. Bộ đếm Three.js ghi nhận 30–60 lệnh vẽ và 121.591–192.741 tam giác mỗi góc. Các viên ngói được ghép thành một lưới và ẩn khi người chơi ở dưới mái, phía trong hiên.
