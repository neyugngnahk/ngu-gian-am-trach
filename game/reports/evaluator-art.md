# Đánh giá độc lập · Mỹ thuật, diễn hoạt và giao diện bản 01

**Đủ để thử trên PC. Chưa đạt mức tả thực của năm ảnh mẫu.** Sân mưa, Cột Trấn, màu ánh đèn và giao diện đã tạo được nhận diện riêng. Điểm cần chỉnh trước lần duyệt tiếp là mối liên hệ giữa lời kể và vật người chơi nhìn thấy trong tay nhân vật.

## Đối chiếu năm mẫu

Tôi đã xem [năm mẫu ghép](references.jpg), từng JPG gốc trong [thư mục mẫu](../../.agents/skills/ngu-gian-am-trach-lookdev/assets/), hai PNG kiến trúc 01, 09 và ba PNG nhân vật 01, 08, 10. Áp dụng [quy tắc tạo hình](../../.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md) và [Bible mục 1, 2, 4, 5](../../.agents/skills/ngu-gian-am-trach-lookdev/references/master-prompt-bible.md). Xem thêm [tổng quan](build.md), [truyện](story.md), [nhà](house.md) và [nhân vật](characters.md).

| Mẫu | Bằng chứng trong bản chơi | Điểm cần chỉnh |
|---|---|---|
| Sân Giếng | [Sân](house-yard.jpg) có tương phản trăng lạnh, nến ấm và phản chiếu trên gạch. [Sát khóa](house-edge-lock.jpg) đã có tường và tre che rìa cảnh. | Mái ngói có đường chia đều, lỗ thủng vuông. Cho vài viên ngói xô lệch, làm sẫm rêu ở mép vỡ. Góc chơi đứng dưới sân khác góc cao của JPG. |
| Gian Giữa | [Cảnh 3D](house-shrine.jpg) giữ cột lệch trục, chỉ đỏ, chiêng trái, đôi hạc và bàn thờ hai tầng. [Menu](menu.jpg) dùng trực tiếp ảnh mẫu 02. | Gỗ và chỉ còn phẳng, hạc và viền bàn thiếu chạm trổ. Ưu tiên vệt nhựa và bóng tiếp xúc ở chân cột ngay tầm nhìn. |
| Minh | [Hình đèn mới](../characters/lamp-1280-true.jpg) có lồng kim loại, bấc và hắt sáng lên tay áo trái. [Ba nhân vật](../characters/anchors.jpg) giữ túi hông phải, áo rêu. | Ngón tay còn duỗi ở quai đèn. Dây túi đỏ tươi hơn nâu đất trong mẫu. |
| Quỷ Trùng | [Tư thế](../characters/gestures.jpg) phân biệt nhẫn tay phải, xích bên trái, áo đỏ mục, ngực mọc rễ. Không thấy sừng hoặc cánh. | Rễ đều như nan, tay áo ít nếp, vai còn lộ khối ghép. Thử bóng xiên ở vai và làm rễ lệch kích thước. |
| Lụa | Áo nâu, yếm sen, quần đen, da chân lạnh và gương trái nhận ra được trong [ảnh bộ ba](../characters/anchors.jpg). | Các ngón quanh cán còn mở, tóc có mảng lớn bóng cứng. Cần xem cận hai bên bàn tay khi đưa gương. |

[Dàn 14 tạo hình](../characters/lineup.jpg) phân biệt áo mỡ gà của Hào người và áo huyết dụ của dạng quỷ. Thảo và Mận an toàn trong các khung đã xem. Chưa thể kết luận hai cặp Hào–Tín và Hưng–Minh có cùng xương mặt chỉ từ ảnh toàn thân. Số lượng dấu bớt dựa vào kiểm kê của đội dựng. Tôi kiểm tra hình gáy Tín riêng ở cảnh 09D.

## Các nhịp cần xem lại

Đã dùng Chrome với hồ sơ riêng, mở sân và sơ đồ, rồi gọi hàm trình diễn của game ở từng mốc để so với [cảnh nhân vật](../../storyboard/cast.json) và [cảnh thực thể](../../storyboard/threats.json). Cách này kiểm tra hình tại thời điểm chọn. Chưa kiểm tra toàn bộ chuyển trạng thái, va chạm hoặc đồng bộ âm thanh. Những chỉnh sửa gợi ý dưới đây là đề xuất diễn xuất.

- **11D, 10A, 14H và 07D, 07E.** Lần đầu thấy người toàn thân. Sau khi đội dựng bổ sung [cận cảnh](../memories.js), tôi kiểm tra lại ở 55%, 54%, 74%, 60%, 79% thời lượng tương ứng. Khe ván chỉ để lộ tay dính phẩm và vạt áo, rồi khép. Nắp quan hiện vân gỗ, bàn tay đeo nhẫn và vệt sáng hẹp. Ở 07D, góc nhìn nghiêng làm ngón cái trông rời lòng bàn tay. Cần kiểm tra lại chỗ nối gốc ngón. Ở 14H, phụ đề nhắc khóe miệng lão nhưng chỉ thấy khe khép. Có thể chuyển sang phụ đề tiếng cười ngoài khung.
- **12C · Bắt mạch.** Lần đầu thấy toàn thân Cẩn cầm hòm. Kiểm tra lại ở 72% sau cập nhật thấy bàn tay phải Cẩn đặt trên cổ tay Lụa, mặt bàn gỗ ấm và đầu ngón nhuộm rõ. Lòng bàn tay Cẩn khi nhìn nghiêng chỉ rộng bằng một ngón, khiến các ngón rời nhau. Cần chỉnh góc và chỗ nối như ở 07D. Có thể đặt bát ở mép khung khi ánh mắt chuyển hướng.
- **09D · Gáy trái.** Ở 92% thấy vệt đỏ bên trái gáy khi nhìn từ sau. Dáng giọt kéo đuôi khó đọc, tóc hở mảng phía sau. Nên giữ cận đủ lâu và kiểm tra chiều phản chiếu riêng. Gương quan sát phía sau khi di chuyển là cơ chế khác với ký ức của Tín.
- **02E · Khải quỳ.** Ở 89% Khải đã hạ người, tay phải còn chùm chìa, tay trái chìa ra trống dù lời tả giữ ảnh. Cho chìa rời tay khi gối chạm sàn và gắn ảnh vào tay trái trước khi ngước lên.
- **Mâm nến.** Đã kiểm tra riêng hiệu ứng mới ở 76% nhịp thắp, thấy năm ngọn lửa. Cần đối chiếu thêm thời điểm dập và trạng thái sau khi quay lại gian.

## Giao diện

[Mục tiêu ngoài sân](play.jpg), [lá thư](letter.jpg) và [phản hồi khi giải sai](puzzle.jpg) dễ phân biệt nhờ vị trí, màu chữ và nút thao tác. Ở 960 × 605, [sơ đồ](map.jpg) hiển thị mục tiêu và nút dẫn đường, nút đóng cuối sổ nằm dưới vùng cuộn nhưng vẫn dùng được dấu ×. Nên tô rõ thẻ đang chọn và dùng cùng màu cho ký hiệu người chơi, mục tiêu cùng chú giải.

Ở màn hình cảm ứng giả lập 360 × 740, menu và sân không tràn ngang. Cần cuộn sổ để thấy nút dẫn đường. Giữa màn vẫn nhắc bấm H dù có nút Dẫn đường. Cụm điều khiển chưa có đủ thao tác trốn, chốt cửa và tiếp tế như bàn phím. Chỉ nên công bố phạm vi đã thử trên PC. Chưa thử hoàn thành trò chơi trên điện thoại.

## Kiểm tra lại sau chỉnh sửa

**Kết quả mới thay cho nhận xét ở lần duyệt đầu đối với các mục dưới đây.** Đã xem [bảng cận cảnh trước khi chỉnh Khải lần cuối](close-ups.jpg) và hai ảnh kiểm tra riêng, sau đó mở lại bản chạy bằng Chrome. Tôi xem từng mốc bằng hàm trình diễn của trò chơi, cấp sẵn gương trong phiên thử riêng và mở trực tiếp câu đố. Các phép thử này kiểm tra hình ảnh và bố cục.

| Cảnh | Kết quả vòng cuối |
|---|---|
| [Khe ván](scene-slit.jpg) · 11D, 14H | Gốc ngón cái đã nối với lòng bàn tay. Khe chỉ mở tới bàn tay nhuộm phẩm và vạt áo, giữ kín người nhận áo. Khi khe khép, phụ đề chuyển sang tiếng cười và ánh đèn, phù hợp khung hình. |
| [Bắt mạch](scene-pulse.jpg) · 12C | Thấy rõ ba ngón của Cẩn trên cổ tay Lụa. Bàn tay đã liền khối ở góc thử. Các ngón còn thẳng, bát thuốc ngoài khung. |
| [Gõ nắp](scene-knock.jpg) · 07D | Sau lần chỉnh lòng bàn tay, nhẫn từng bị che. Khi kiểm tra lại ở 36% và 55% thời lượng, nhẫn xanh và móng út đều rõ. Có nút Gõ vào nắp. |
| [Tín](check-09D.jpg) · 09D | Dấu giọt có đuôi đã rõ trên gáy trái, tóc che kín vùng hở cũ. Bề mặt dấu còn phẳng và tóc chia thành mảng cứng. Máy quay tiến sát gáy, chưa tái hiện đầy đủ chuyển động của mảnh gương. |
| [Khải](check-02E.jpg) · 02E | Ở 89%, chìa đã rời tay phải và nằm thấp, tay trái đưa ảnh Thảo, đầu ngước lên. Tà áo che gối, thiếu bóng tiếp xúc sàn nên khó thấy chính xác khoảnh khắc chạm gối. |
| [Mâm nến](scene-ring4.jpg) · 01T, 01ZE | Ở 79% nhịp thắp, năm bấc đều sáng. Khi dập mâm 5, còn ba lửa ở 45% và tắt hết ở 91%. Phụ đề đã nói đúng mâm đang dập. Vẫn có ánh vàng hắt trên đồng khi bấc tắt. |

**Giao diện và tranh giải đố.** Ở 1280 × 780, sổ tay có thẻ được tô rõ, chú giải vàng và xanh khớp ký hiệu trên bản đồ. [Gương đồng](mirror.jpg) cho thấy cảnh sau lưng. Đã xem cả 15 [tranh giải đố](../puzzle-art.js) với chuỗi chọn hoàn chỉnh. Trên [khóa Thiên Can](puzzle.jpg), chọn hai đáp án đầu làm hai vòng tương ứng sáng lên và hiện chữ, hai vòng sau còn trống. Cơ chế vẫn là bấm lựa chọn.

**Cảm ứng giả lập.** Ở 360 × 740, nút dẫn đường hiện ngay trong sơ đồ, chỉ dẫn dùng tên nút và đã có Nấp, Chốt, Gương, Nhặt. Sau lần sửa vị trí, đĩa gương nằm trên cụm điều khiển, lời nhắc hạ gương đọc được. Ở 740 × 360, viền gương sát dãy nến và cuối lời nhắc chạm nút Nấp. Nhãn tên gian trên bản đồ dọc còn nhỏ. Chưa đánh giá tốc độ hoặc khả năng chơi hết trên điện thoại thật.
