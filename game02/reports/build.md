# Ngũ Gian Âm Trạch · Bản chơi 01

## Phạm vi gửi đội đánh giá

Đầu vào gồm [skill lookdev](../../.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md), [năm ảnh ZIP](references.jpg), tài liệu gốc DOCX ở thư mục gốc, [storyboard](../../storyboard/order.json), [báo cáo nội dung](story.md), [báo cáo bối cảnh](house.md), [kiểm kê nhân vật](../characters/audit.json), [bộ ba mẫu](../characters/anchors.jpg), [dàn nhân vật](../characters/lineup.jpg) và [tư thế](../characters/gestures.jpg). Mời kiểm tra bản chạy ở http://127.0.0.1:8765/game/ và đối chiếu cả với các ảnh Chrome bên dưới. Toàn bộ thay đổi là cục bộ.

## Bằng chứng

- [Menu](menu.jpg), [sân lúc vào](play.jpg), [sơ đồ](map.jpg), [lá thư](letter.jpg), [đèn và khóa](walk-lock.jpg), [giải sai](puzzle.jpg), [mâm nến](scene-ring1.jpg), [nhập hồn](scene-pulse.jpg), [Khải](scene-khai.jpg), [hương án](walk-offer.jpg), [kết thúc](ending.jpg).
- Chrome với WebGL 2 đã chạy qua màn hình chính, vào sân, đi theo dấu vàng, xem thư, cất thư và chuyển mục tiêu. Thử đầy đủ bằng tools/playtest.cjs với hồ sơ tách biệt, bật chế độ cốt truyện, tăng tốc thời gian di chuyển qua hàm đi bộ thật. Bấm E cho từng tương tác, giải đúng 15 câu đố, thử sai khóa Thiên Can, tải lại giữa sân và trước các nhánh. Kết quả 72 bước, 8 lần chuyển tầng, 4 kết thúc, 0 lỗi trình duyệt. Bài thử đã biết lời giải. Không dùng kết quả này để suy ra thời lượng người chơi, độ khó hay tỷ lệ người thật phá đảo.
- tools/verify.mjs kiểm tra nội dung và đi theo đường hợp lệ cho cả 72 bước, 64 tổ hợp có hoặc thiếu 6 vật tùy chọn. Hai kết đầu luôn mở. Nghịch Trận và Mượn Xác mỗi nhánh có 8 tổ hợp hợp lệ.
- Script tạo ngọn nến và mâm đồng tại [ritual](../ritual/create.py). Phiên Blender MCP xuất GLB 47 đối tượng, 6.878 mặt trước tam giác hóa. Tệp Blender riêng được lưu ở tiến trình nền. Các khớp và tương tác dựa vào [pose](../pose.js), [AI](../hunter.js) và [cảm biến](../../storyboard/guards.js).
- 111 mã trong tuyến truyện, 15 hành động lặp, 23 trạng thái AI ngoài tuyến và 12 đề xuất riêng. 307 cạnh nguồn được kiểm tra đích và điều kiện văn bản. Gameplay dùng điều kiện lập trình tương ứng theo ngữ cảnh, chưa chứng minh đã kích hoạt từng cạnh. Cận cảnh dùng cả minh họa vật, phụ đề và nhân vật 3D. Chuyển tầng là đổi vị trí có kiểm tra đầu thang. Ký ức và câu đố dùng lựa chọn theo nhịp, còn khác với thao tác vật lý liên tục.
- Hiện có tiếng mưa, bước chân, tiếng gõ và âm thanh định hướng tổng hợp. Băng có văn bản gốc và tùy chọn đọc khi trình duyệt có giọng Việt cục bộ. Chưa thu giọng diễn viên. Tỷ lệ, vật liệu và nét mặt còn ở mức nguyên mẫu 3D, nhất là bàn tay, tóc, vải và biểu cảm.
