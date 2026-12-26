# Bản 02 · Đánh giá độc lập nhịp truy đuổi

**Quỷ Trùng đã lục soát đủ 20 giây và chỉ tính hai chỗ nấp khi đến gần.** Lụa di chuyển đúng 2 m khi khuất mắt trên đoạn nền trống đã thử. Khi Minh nhìn lại, cô đứng yên đến hết giây thứ hai. Với chế độ cốt truyện tắt, cả hai đều có thể bắt Minh.

## Kiểm tra lại các vấn đề bản 01

| Phép thử | Quan sát trong bản 02 |
|---|---|
| 08C · Nghịch Trận, bước `out3`, Minh khom ở (10 · 10,4), cách Quỷ 1,8 m, tắt đèn 5,6 giây rồi bật | Quỷ còn nghe ở 0,1 và 1,0 giây sau khi bật đèn. Đến 1,1 giây mới gõ móng (08D). Sau 1 giây báo đòn, Quỷ chuyển sang 08E, đi 0,28 m mỗi 0,1 giây ở hai bước đầu. |
| 08G · Cùng mốc, bật đèn từ đầu. Khi Quỷ đuổi, đặt Minh ở sân (10 · 15), tắt đèn | Sau 2,9 giây vẫn là 08E. Đúng 3,0 giây vào 08G. Tính từ lúc đó, Quỷ đến sập gụ (24) ở giây 11,3 và hương án (38) ở giây 17,3. Khoảng cách tới tâm điểm lần lượt 1,535 và 1,538 m, đều trong bán kính 1,54 m của trò chơi. Đúng giây 20 mới rút (08H). |
| 10H → 10G → 10I · Chương 2, `mirror`, (17,04 · 6,5), đèn sáng, hướng π trong 4,2 giây rồi nhìn về hướng 0 | Lụa từ z = 2,98 đến 4,98 m, giữ nguyên vị trí suốt 2 giây nhìn thẳng. Cô lao ở giây 2,1, bắt ở giây 2,4. Thời gian bắt phụ thuộc vị trí. |
| 10L · `secret`, cùng vị trí, quay lưng lại Lụa, bấm G | Sau 6,5 giây, gương vẫn mở, Lụa giữ vị trí, bộ đếm nhìn thẳng bằng 0. Ảnh WebGL cho thấy Lụa hiện trọn người giữa gương, cạnh cột giường. Ánh đèn vàng trên ván trước mặt sáng hơn phần phản chiếu phía sau. Lời nhắc và các phím nằm ngoài vành gương. |
| Hiên chương 4 · `tape4`, (17,7 · 8,8), đèn sáng | Lụa xuất hiện tại (17,8 · 8,7), Minh bị bắt ở giây thứ 4 tính từ khi dựng mốc. |
| Bị bắt khi `out3`, (10 · 9,1), tắt rồi bật đèn. Từ màn hình bị bắt, chọn Tùy chỉnh, Xong, Thử lại | Đúng một lần bị bắt, còn 3 que diêm, 3 vòng cháy, dầu 59,33%. Về đúng tọa độ trước truy đuổi và có 180 giây yên. |
| Bảo vệ ở cận cảnh và hương | Duy trì cờ giải đố 200 bước 0,1 giây khi Quỷ ở gần, thấy 08I và Minh vẫn sống. Ở lượt khác, bấm I trong lúc gõ móng, mất đúng một nén và an toàn qua 10 giây. |

## Nhịp diễn và âm báo

Lần kiểm tra đầu cho thấy lỗi ở 08D. Cổ tay phải của Quỷ có hai nhịp gõ đặt tại 39% và 63% động tác trong [performance.js](../performance.js). Khi dùng đồng hồ chung của cảnh, 7/15 lần vào 08D đi qua đủ hai mốc, 7 lần chỉ qua một mốc và 1 lần bỏ cả hai. Ở lượt bật đèn sau 4,5 giây, hoạt ảnh bắt đầu tại 69,84%, vòng lại rồi kết thúc tại 34,16%. Cú lao 10I của Lụa cũng bắt đầu giữa động tác, tại 56,8%. Các tỷ lệ này là pha hoạt ảnh trong mã, không phải tỷ lệ người chơi nhận ra động tác.

**Sau khi sửa [hunter.js](../hunter.js), 15/15 lượt 08D bắt đầu từ đầu và đi qua đủ hai nhịp.** Với bước 20 ms, bộ đếm lệnh phát âm báo tăng ở 40,82% và 63,27%, tức sau 0,40 và 0,62 giây. Cú lao 10I bắt đầu ở 0%. Các phép thử trong bảng giữ nguyên kết quả. Chrome không ghi nhận lỗi trang hoặc lỗi console.

**Lụa đã vươn tay trước khi bắt ở hai cự ly thử.** Sau lần sửa đầu, với cự ly 1,52 m và bước 0,1 giây, mẫu cuối chỉ đạt 26,32% hoạt ảnh. Theo [pose.js](../pose.js), tay bắt đầu vươn ở 38% và vươn hết ở 74%. Nhóm dựng đã chỉnh thời lượng động tác theo khoảng cách lúc bắt đầu lao. Đo lại cùng điều kiện, mẫu cuối đạt 86,96% và thời điểm bắt vẫn ở giây 2,4. Ba lần thử dưới đây đều giữ 10G đến đúng 2 giây rồi vào 10I từ đầu, khớp vai phải xoay thêm khoảng 71° so với lúc đứng yên.

| Cự ly khi lao | Bước mô phỏng | Pha hoạt ảnh cuối trước khi bắt | Thời gian nhìn thẳng đến khi bị bắt |
|---|---|---|---|
| 1,52 m sau khi Lụa đổi chỗ | 100 ms | 86,96% | 2,40 giây |
| 1,52 m sau khi Lụa đổi chỗ | 20 ms | 95,65% | 2,26 giây |
| 3,52 m khi nhìn ngay từ đầu | 20 ms | 100% | 2,92 giây |

Các mốc phát hiện và bắt được xét theo từng bước mô phỏng nên số đo thay đổi theo độ dài bước. Chưa thử mọi cự ly hoặc trường hợp Minh di chuyển trong cú lao.

## Cách tái hiện và giới hạn

Chạy [threat-check.cjs](../tools/threat-check.cjs) trên Chrome headless, WebGL 2 qua SwiftShader, khung 1.040 × 680, tại `http://127.0.0.1:8766/game02/`. Từ thư mục gốc dự án, trong PowerShell có thể chạy hai lệnh sau khi máy chủ đã mở.

```powershell
$env:NODE_PATH = (Resolve-Path '../research/node_modules').Path
node game02/tools/threat-check.cjs
```

Trình thử nạp các GLB bản 02, dựng tiến trình bằng `fresh` và `advance`, đặt tọa độ, rồi gọi `travel` theo bước 0,1 giây. Mỗi phép thử dùng một bộ điều khiển đối thủ mới. Riêng 08D thay đổi lúc bật đèn từ 3,5 đến 4,9 giây, cách nhau 0,1 giây. Sau khi bật, lấy mẫu mỗi 0,02 giây và tính là qua đỉnh khi cách mốc dưới 2,5% chu kỳ. Mã quan sát chỉ được chèn trong phản hồi cho hồ sơ trình duyệt thử. Tất cả thời gian trên là thời gian mô phỏng.

Đối chiếu [nhận xét gameplay](../../game/reports/evaluator-play.md), [tổng kết 01](../../game/reports/ban-01.md), [thiết kế gameplay §5](../../toi-uu-gameplay.docx), [trạng thái đối thủ](../../storyboard/threats.json), [ngưỡng phát hiện](../../storyboard/guards.js), [thiết kế nhân vật](../../thiet-ke-nhan-vat.docx), [thoại](../../thoai-5-cuon-bang.docx) và [Bible](../../.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md). Các báo cáo riêng mô tả [ánh sáng căn nhà](house-02.md), [trang phục và đạo cụ](wardrobe-02.md), [chân dung](portrait-02.md).

Đợt này kiểm tra trạng thái và thời điểm gọi hoạt ảnh. Chưa đo khả năng đọc động tác dưới mọi góc sáng, va chạm móng với gỗ, mức nghe rõ trên loa thật hoặc tốc độ khung hình. Lượt lục soát dùng một vị trí mất dấu, chưa chứng minh mọi cặp chỗ nấp đều đến kịp. Việc lấy lại năm vật đã bỏ qua và bốn kết thúc thuộc bài kiểm tra tuyến truyện riêng. Vẫn cần người chơi mới để đo độ khó, tác động của H tự dẫn đường, số lần bị bắt và mức hiểu cái giá của thắp nến.
