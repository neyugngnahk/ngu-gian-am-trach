# Ngũ Gian Âm Trạch · Kết quả bản chơi 01

**Đã chơi được từ Sân Giếng tới cả bốn kết thúc trên Chrome.** Đây là bản đầu để duyệt cách chơi và hướng mỹ thuật. Nhân vật, chuyển động và đồ vật cận cảnh còn đơn giản hơn ảnh mẫu. Báo cáo này có tiết lộ cốt truyện.

[Chơi trên máy](http://127.0.0.1:8765/game/) · [Hướng dẫn](../../BAT-DAU.md) · [Ảnh sân](play.jpg) · [Mở khóa](puzzle.jpg) · [Cận cảnh sau chỉnh sửa](close-ups.jpg) · [Gương đồng](mirror.jpg)

## Trình tự và nguồn

- Ngày 26/12/2026, giờ Việt Nam, task nguồn `01a2aecd-1376-78d0-bfa2-a2a600f8ed88` hoàn thành lúc 03:36:28. Đã chờ tới mốc 03:40 và xác nhận lại trạng thái hoàn tất trước khi dựng. Không ghi đè GLB, Blender hoặc bộ storyboard nguồn. Lịch chỉ chạy một lần.
- [Skill](../../.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md) và [Bible](../../.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md) quy định tạo hình, vật liệu, ánh sáng và các trường hợp chỉ có tiếng hoặc vật chứng. Đã đối chiếu từng JPG [trong bộ năm ảnh](references.jpg) với ZIP người dùng gửi. Cả năm khớp từng byte. SHA-256 của Lookdev_05_Char_ThiLua_MoHai.zip là `56B7D3F945196149360B96B913DEFA73989149E562A9502BAABE769A100C97AC`.
- [Thứ tự chương](../../storyboard/order.json), [Minh](../../storyboard/minh.js), [nhân vật](../../storyboard/cast.json), [thực thể](../../storyboard/threats.json), [điều kiện phát hiện](../../storyboard/guards.js) và [thiết kế gameplay](../../toi-uu-gameplay.docx) là căn cứ cho tương tác. [Truyện v2](../../cot-truyen-v2.docx) và [thoại gốc](../../thoai-5-cuon-bang.docx) là căn cứ cho bí mật gia đình, thứ tự tiết lộ và kết thúc. Từng bước trong [story.js](../story.js) có mã địa điểm và mã cảnh tương ứng.
- Chọn WebGL 2 và Three.js để dùng chung định dạng tài sản với phòng duyệt. Blender MCP 4.5.18 đã dựng và xuất [mâm ngũ hành](../ritual/mam.glb). Blender chạy nền cho [bộ nhân vật](../characters/Cast.blend), [mâm nến](../ritual/Mam-Ngu-Hanh.blend) và các lượt kiểm tra. Bản chạy dùng dữ liệu nhân vật mới và nhà gốc.

## Phạm vi đã thử

| Hạng mục | Kết quả và giới hạn phép thử |
|---|---|
| Cốt truyện | Mở đầu và 5 chương, 62 bước, thêm 10 bước Nghịch Trận. [111 cảnh tuyến truyện](story.md) đúng thứ tự. Năm băng có lời thoại, phụ đề và tùy chọn giọng đọc máy nếu trình duyệt có giọng Việt cục bộ. |
| Diễn hoạt | [14 tạo hình](characters.md), 15 xương mỗi mẫu, 42 clip Blender, 3 vai qua tư liệu. 632 mẫu tư thế ở 4 mốc của 158 cảnh có mẫu đều lặp lại nhất quán. Đây là kiểm tra kỹ thuật, không chứng nhận chất lượng diễn xuất. |
| Bản đồ | [303 lượt thử](house.md) tại 62 điểm, các cửa khóa theo chương. Lộ trình Nghịch Trận qua 8 lần chuyển tầng đạt ở 6 độ dài bước mô phỏng. |
| Logic | 161 mã cảnh, 644 nhịp và 307 liên kết đã kiểm tra tính nhất quán. Ngoài tuyến chính có 15 hành động lặp, 23 trạng thái AI và 12 đề xuất giữ riêng để duyệt. Câu điều kiện bằng chữ được chuyển thành logic chơi theo ngữ cảnh. Chưa thử hết từng cạnh trong một lượt chơi. |
| Giao diện | [Thử ngắn](../tools/smoke.cjs) từ menu tới mở thư. [Thử toàn tuyến](../tools/playtest.cjs) trên Chrome bật chế độ cốt truyện, tăng tốc bước đi, giữ nguyên va chạm và tương tác. Hai vòng đều vượt 15 câu đố, quay lại sau tải trang và thấy 4 kết thúc, không ghi nhận lỗi trình duyệt. Đã kiểm tra 64 tổ hợp vật tùy chọn. |
| Sinh tồn | [Evaluator gameplay](evaluator-play.md) thử độc lập khi bật truy đuổi, kiểm tra bị bắt, truy đuổi, điểm lưu, gương, hương, việc quay lại lấy vật đã bỏ qua. Chưa đo độ khó với nhóm người chơi thật. |

## Vòng đánh giá và sửa

Nhóm độc lập nhận [hồ sơ bản dựng](build.md), báo cáo từng phần, ảnh, mã và bản chạy. Phản hồi gốc giữ lại trong [đánh giá gameplay](evaluator-play.md) và [đánh giá mỹ thuật](evaluator-art.md).

| Phát hiện | Kết quả sau chỉnh |
|---|---|
| Lụa có thể bị giữ đứng yên khi đang đuổi. Cô cũng vắng mặt ở hiên chương 4 | Đã kiểm tra lại chuỗi 10H → 10G → 10I và cảnh ở hiên. Gương soi phía sau là một góc máy trực tiếp, không cộng giờ nhìn thẳng. |
| Chỉ nghe tiếng cũng làm tích lũy thời gian nhìn thấy | Đồng hồ nhìn rõ tách riêng. Đã kiểm tra Quỷ còn nghi ngờ ở 1,0 giây và gõ móng ở 1,1 giây. Lục soát nay đủ 20 giây, chỉ tính chỗ đã tới. |
| Chết rồi đổi tùy chỉnh có thể tăng bộ đếm hai lần. Tải lại trả nhầm dầu và diêm | Đã lưu ngay trước truy đuổi. Kiểm tra lại giữ đúng số diêm, số lần bị bắt và các vòng vừa dập. |
| Chân cây lơ lửng ngoài rìa, bàn tay hở, ảnh và khóa sai vị trí | Đã khép [rìa sân](house-edge-lock.jpg), chỉnh [khe ván](scene-slit.jpg), [bắt mạch](scene-pulse.jpg), [gõ nắp](close-ups.jpg), [Khải đưa ảnh](check-02E.jpg) và [bớt gáy Tín](check-09D.jpg). |
| Khó theo dõi thao tác và gương che nút | Đã thêm 15 tranh câu đố thay đổi theo lựa chọn, ngọn lửa theo từng bấc, màu chú giải và nút cảm ứng. Sau vòng cuối, đã dời thêm gương và lời nhắc ở màn hình ngang thấp. |

## Khoảng cách với nguyên mẫu

- Hình khối, tóc, da, cơ mặt, nếp vải, xích và tiếp xúc bàn tay chưa đạt độ tả thực của ảnh lookdev. Nhiều nhịp là cận cảnh minh họa hoặc nhân vật trên nền tối. Ký ức chưa có đầy đủ bối cảnh 1906 và 1996 dựng lại riêng.
- Chọn chuỗi, xem tranh và giải đố thay cho một số thao tác vật lý tự do. Chuyển tầng tại đầu thang, chưa diễn trọn động tác leo. Va chạm dùng khối gần đúng. Chỉ dẫn H và tốc độ truy đuổi cần thử với người chơi mới.
- Bản chạy ưu tiên PC. Đã xem giao diện cảm ứng giả lập, chưa kiểm tra toàn tuyến trên thiết bị di động thật. Không có bản thu thoại diễn viên. Không suy ra thời lượng 5,5–6 giờ từ bài thử tự động. Không đưa lên máy chủ công cộng.
