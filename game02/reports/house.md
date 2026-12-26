# Ngũ Gian Âm Trạch · Không gian chơi

Bản PC chạy WebGL tại `game/house.js`. Giữ nguyên `exports/NguGianAmTrach_FullHouse.glb`. Mô hình chứa 1.028 nút. Mặt bằng có năm gian nối với hiên, hai vùng gác và hai hầm tách biệt. Tài sản, vật liệu sinh bằng mã và thư viện Three.js đều ở máy này.

## Đối chiếu và các quyết định

| Nguồn | Áp dụng | Kiểm tra trực quan |
|---|---|---|
| `thiet-ke-can-nha.docx` §2, §4 và §5, GLB nhà | Giữ thứ tự từ Tây sang Đông, các vị trí 1–45, a–i, cửa hiên, vách, lối tắt. Dùng tọa độ thực của GLB thay cho số đo phác thảo trong văn bản. | [Sân](house-yard.jpg) · [Giếng](house-well.jpg) |
| `.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md` §1, §2 và §4, mẫu ZIP `Lookdev_01_Exterior_SanGieng.jpg` và `renders_v2/01_Exterior_SanGieng.png` | Ngói ẩm, sân gạch Bát Tràng 30 cm, rêu, tường vôi, bể nước, thùng gỗ, lá bưởi, rặng tre, mưa, trăng và bàn cúng. | [Sân](house-yard.jpg) · [Giếng](house-well.jpg) |
| `Lookdev_02_FPS_GianGiua_CotTran.jpg`, `renders_v2/09_FPS_GianGiua_CotTran.png` | Cột Trấn lim sẫm buộc chỉ đỏ, vết nứt theo vòng nến, bệ đá, bàn thờ sơn son, hạc, chiêng, nến hổ phách. | [Gian giữa](house-shrine.jpg) |
| `renders_v2/05…08` và Bible §4 | Ánh than, dây thừng, vại có 3–5–2 nút lạt, gương đồng, khung cửi, tủ 36 ngăn, bình phong, chõng. | [Bếp](house-kitchen.jpg) · [Nút lạt](house-jars.jpg) · [Buồng thêu](house-loom.jpg) · [Tủ thuốc](house-medicine.jpg) · [Gian Hữu](house-screen.jpg) |
| `renders_v2/03…04b`, `renders_v2/10_Basements_Cutaway.png` | Gác mái xà hẹp, gác xép, rương hồi môn, hầm bếp, Huyết Huyệt. | [Xà](house-attic.jpg) · [Hòm](house-loft.jpg) · [Hầm bếp](house-cellar.jpg) · [Huyệt](house-coffin.jpg) |

Theo GLB, chiều ngang là 20 m, sân và nhà dài tổng cộng 19,5 m, gác từ 3,65 đến 3,76 m, nền hầm −2,79 m. Tài liệu phác thảo dùng 16 m, gác 3,5 m và hầm −2,5 m. Trục +Z hướng về cổng. Vị trí tương tác được chiếu gần bề mặt người chơi có thể tới. Mắt người chơi cao 1,65 m ở tầng trệt và hạ xuống khi qua gác thấp. Thêm ván vòng qua cột, nâng xà phụ tại chỗ khom, dịch chìa trên xà để người chơi có thể đến gần. Khoảng trống giữa hai vùng gác có vách ngăn. Chuyển tầng do `route.js` thực hiện ở đầu thang. Đồ đã nhặt biến mất theo dữ liệu hành động. Cửa tự mở theo chương, thang gác mái hạ sau vòng bốn. Trời hửng sau bước rải thuốc.

## Phép thử

Từ thư mục dự án, chạy `node game/environment/paths.mjs` và `node game/environment/simulate.mjs`. Bộ thứ nhất kiểm tra đường đến, đường về và khóa cửa. Bộ thứ hai dùng `progress.js` và `route.js` để chạy tuần tự toàn bộ lộ trình Nghịch Trận, chọn đủ vật tùy chọn và đi bằng từng bước nhỏ.

| Hạng mục | Kết quả |
|---|---|
| Đi từ vị trí đầu hoặc đầu thang tới 62 điểm và đi ngược bằng cùng đường | 303/303 đường đạt |
| Cửa trước khi đủ và chưa đủ điều kiện | 5/5 khóa và mở đúng, chặn tầm nhìn khi đóng |
| Từ thư Khải đến cổng lúc rạng đông | 72 bước truyện, 8 lần đổi tầng, cả 6 độ dài bước đi từ 0,011 đến 0,31 m đều đạt |
| Chrome WebGL ở 1.100 × 660, 12 góc riêng của nhà | 12–47 lệnh vẽ và 58.762–67.384 tam giác mỗi góc, không báo lỗi shader |

Khi máy chủ dự án ở `http://127.0.0.1:8765` đang chạy, `node game/environment/verify.cjs` dùng Chrome và playwright-core để chụp lại 12 góc. Có thể đặt biến môi trường `HOUSE_SERVER` nếu đổi địa chỉ. Đây là ảnh riêng của môi trường với đèn kiểm thử, không có HUD, bàn tay hay nhân vật. Các số liệu trên chưa tính nhân vật, màn hình giải đố, hiệu ứng hậu kỳ và tốc độ khung hình của trò chơi hoàn chỉnh.

## Sửa phần hở ở hai đầu hiên

Ảnh thử đường đến Khóa Thiên Can cho thấy chân cây bị treo trên khoảng xanh trống ở cạnh trái. Đã dựng một vành đất gồ ghề quanh móng, kéo tường vôi thấp từ mép rào tới cột hiên, bổ sung gạch cũ, cây bụi, tre và các lớp tán lá phía xa. Đất nằm ngoài mặt bằng nên hai hầm vẫn thông thoáng. Đây là phần nối cảnh do nhóm dựng thêm, giữ nguyên đường đi và mô hình gốc.

Lệnh `node game/environment/edges.cjs` chạy trong hồ sơ Chrome cách ly, đưa camera và HUD của bản tích hợp đến [Khóa Thiên Can](house-edge-lock.jpg), rồi kiểm tra [đầu hiên tây](house-edge-west.jpg), [đầu hiên đông](house-edge-east.jpg), [góc sân](house-edge-corner.jpg), [cổng](house-edge-gate.jpg) và [hồi gác](house-edge-gable.jpg). Các góc không còn lộ nền trống hay chân cây lơ lửng. Sáu ảnh 1.040 × 680 có 41–58 lệnh vẽ và 64.364–70.762 tam giác, không lỗi WebGL. Bài thử đặt lại góc máy để kiểm tra biên và đọc dữ liệu bằng mã, không kiểm tra nhịp săn đuổi.

## Giới hạn và phần cần đánh giá tiếp

Bản chơi dùng vật liệu tạo theo quy luật, ghép hình học theo nhóm vật liệu, bóng trăng tĩnh và ba nguồn sáng cục bộ gần người chơi. Gỗ, tường và vải còn lặp vân. Đồ nội thất, lá, mái ngói và cổ vật vẫn đơn giản hơn ảnh tả thực. Đèn không mô phỏng đầy đủ phản xạ gương, khúc xạ nước hay tán xạ khói. Va chạm là các khối đơn giản trên mặt phẳng, một số vật nhỏ ở chân không cản người chơi. Gác tự giữ chân trên phần ván đi được. Không có hoạt ảnh trèo thang hoặc rơi xuống. Cửa cùng loại đổi trạng thái đồng thời. Các cảnh ký ức do trình diễn truyện phụ trách, môi trường nhà hiện tại dùng bộ vật liệu năm 2026. Cần đánh giá tiếp bằng ảnh bản tích hợp UI, săn đuổi, giải đố và thử trên máy chơi thật.
