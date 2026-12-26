# Đánh giá độc lập · Gameplay và độ tin cậy

**Bản 01 đi được hết tuyến kiểm thử.** Chưa thấy kẹt đường ở các lộ trình đã thử. Cần phân biệt khả năng đi hết với độ khó, nhịp săn và mức độ bám sát từng chuyển trạng thái. Bài thử chính của đội dựng bật chế độ cốt truyện. Đợt đánh giá này kiểm tra riêng tình huống bị bắt với chế độ ấy tắt.

## Bằng chứng và cách tái hiện

Đã đọc [báo cáo tổng](build.md), [nội dung](story.md), [nhà](house.md), [nhân vật](characters.md), [kiểm kê](../characters/audit.json), [skill dự án](../../.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md), [thứ tự cảnh](../../storyboard/order.json) và [trạng thái đối thủ](../../storyboard/threats.json). Dùng [Tối ưu gameplay](../../toi-uu-gameplay.docx) §1–6, 8–9 và [Cốt truyện v2](../../cot-truyen-v2.docx) §3, 6–8 làm chuẩn kiểm tra. Các ảnh [vào sân](play.jpg), [khóa sai](puzzle.jpg), [hương án](walk-offer.jpg) cho thấy giao diện từng thời điểm.

Chạy Chrome WebGL tại `http://127.0.0.1:8765/game/` trong hồ sơ thử riêng. Playwright nạp thêm hàm quan sát vào bản trả về trên trình duyệt. Dựng mốc bằng `fresh` và `advance`, đặt tọa độ thử, nạp trước mẫu địch, gọi `travel` theo bước 0,1 giây. Mốc thời gian dưới đây là thời gian mô phỏng. Không chỉnh mã trò chơi trên đĩa.

| Tình huống | Bản đầu khi nhận | Kiểm tra lại sau sửa |
| --- | --- | --- |
| Ch.2, bước `mirror`, bật đèn tại (17,04 m · 6,50 m). Hướng π trong 4,2 giây rồi nhìn về hướng 0 | Lụa đã đi 2 m, kẹt ở 10G dù nhìn 5 giây, `lunge=false` | Có 10H → 10G → 10I. Lụa bắt được Minh sau 2,4 giây nhìn ở khoảng cách này |
| Ch.4, bước `tape4`, đứng ở hiên (17,70 · 8,80), đèn sáng, `quiet=0` | Không có đối thủ sau 10 giây | Có Lụa ở (17,80 · 8,70) và có thể bị bắt |
| Nghịch Trận, bước `out3`, (10 · 9,1), tắt rồi bật đèn trước khi Quỷ phát hiện. Bị bắt, mở Tùy chỉnh, chọn Xong rồi Thử lại | Số lần chết tăng 1 → 2, diêm tăng 3 → 4, về vị trí lần tương tác cũ | Giữ đúng 1 lần chết, 3 que diêm và 3 vòng còn cháy. Trở về vị trí trước truy đuổi, dầu khoảng 59,3%, có 180 giây yên |

### Các phép thử khác

- Tại `hatch`, dựng trạng thái đã bỏ qua năm vật trước cửa sập. Bật chế độ cốt truyện để tách kiểm tra lối đi. Qua Túi đồ, H và E lấy lại lần lượt mảnh khắc, gói thuốc, mật thư, trang 2, trang 1. Cả năm lần đều trở về đúng mục tiêu `hatch`. Danh sách thiếu giảm 5 → 0, đủ vật cho Nghịch Trận. Trang 3 nằm sau cửa sập.
- Ở `out3`, để Quỷ áp sát, giữ cờ bảo vệ giải đố trong 200 bước 0,1 giây. Ghi nhận 08I, không bị bắt. Thử riêng dùng hương khi Quỷ gõ móng, mất đúng một nén và sống qua 10 giây che chở.
- Chạy lại `node game/tools/verify.mjs`, `node game/environment/paths.mjs`, `node game/environment/simulate.mjs` từ gốc kho. Đạt 303/303 đường, 72 bước và 8 lần đổi tầng ở sáu độ dài bước. Trên 64 tổ hợp, số tổ hợp mở từng kết theo thứ tự là 64, 64, 8, 8. Kiểm tra 307 cạnh là kiểm tra dữ liệu, chưa bao phủ mọi chuyển trạng thái lúc chơi.

## Những chỗ cần theo dõi

1. **Đã xác nhận sửa thời gian phát hiện.** Ở `out3`, Minh khom, tắt đèn tại (10 · 10,4), cách Quỷ 1,8 m. Sau 5,6 giây, bật đèn 0,1 giây từng khiến 08C → 08D. Khi kiểm tra lại, Quỷ vẫn ở pha nghi ngờ tại 0,1 và 1,0 giây, gõ móng ở 1,1 giây. Đạt ngưỡng của 08C. Thử thêm bước `secret` tại (17,04 · 6,5), quay lưng về Lụa rồi giữ gương bằng G. Sau 6,5 giây, trò chơi vẫn chạy, gương bật, 10L hoạt động và thời gian nhìn trực tiếp vẫn bằng 0.
2. **Lục soát.** Trong [hunter.js](../hunter.js), điều kiện `a.checks>=2 && a.time>9` có thể rút sớm so với mốc 20 giây của 08G. Số lần kiểm tra tăng ngay khi chọn đích, kể cả khi đường đi chưa hoàn thành. Nên chỉ ghi nhận sau khi tới chỗ nấp và thử lại với hai điểm xa nhau.
3. **Nhịp chơi.** Mục tiêu hiện sáng và H tự tìm đường, các thao tác ký ức và cân thuốc dùng chuỗi chọn. Chưa đo tỷ lệ người mới hoàn thành, thời gian mắc kẹt, số lần chết trung vị hay việc người chơi hiểu cái giá của thắp nến theo §9. Không dùng thời lượng mô phỏng để ước tính số giờ chơi.

