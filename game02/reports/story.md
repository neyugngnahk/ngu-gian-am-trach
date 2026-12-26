# Đối chiếu nội dung bản chơi đầu tiên

Đã kiểm tra dữ liệu trong [story.js](../story.js) với [thứ tự dựng](../../storyboard/order.json) và [vị trí trong nhà](../house.js). Phạm vi kiểm tra ở đây gồm dữ liệu, lời thoại và logic điều kiện theo kịch bản. Kiểm thử di chuyển, chiến đấu, phát hoạt ảnh và lưu trò chơi thuộc bản chạy tích hợp.

## Tuyến chính và nhánh kết

| Phần | Số bước | Bằng chứng cần thấy |
| --- | ---: | --- |
| Sân Giếng | 7 | Ảnh 1996, đèn bão, thanh tre, bảng can, khóa Chái Tây |
| Chái Tây | 10 | Năm đinh mới, trâm, băng 1, ký ức Mận chỉ thấy vạt áo, năm bát gạo |
| Chái Đông | 12 | Gương, chìa bướm, ngày 09–09, băng 2 trước giọng Khải, chỉ, chữ Oan |
| Gian Tả | 11 | Cẩn giấu toa trước khi Minh tìm được. Nến vòng ba cháy trước băng 3 |
| Gian Hữu | 12 | Băng 4 trước khi soi gáy trái. Xác nhận Tín còn sống. Thư ông nội ở gác mái |
| Gian Giữa | 10 | Băng 5 kết thúc trước khi Khải vào. Cửa sập là điểm chốt. Quan tài và tên gọi nhầm |
| Nghịch Trận | 10 | Ghi đúng tên, đặt bài vị, thắp, dập 5 → 1, rải thuốc, ra cổng |

Có 15 câu đố dạng chuỗi lựa chọn. Đã kiểm tra từng đáp án đều có trong bộ lựa chọn và mỗi câu có hai gợi ý. Tất cả 72 bước có mã riêng. Cả 48 điểm tương tác đều có tọa độ trong nhà.

## Đối chiếu nguồn

- [Cốt truyện v2](../../cot-truyen-v2.docx), mục 3, 4, 6–8, quy định nợ mang tên Tín, năm vòng nến, năm lời ru, vật phẩm tùy chọn và bốn kết thúc. Lời ru dùng dưới dạng văn bản.
- [Thoại 5 cuộn băng](../../thoai-5-cuon-bang.docx), B1-01 đến B5-12, cung cấp 47 câu và 16 phụ đề âm thanh. Cả năm bản chép giữ tiếng gõ, tiếng ho, tiếng xích và các khoảng im rõ trong tài liệu. Không có tệp giọng nói trong gói nội dung này.
- [Tối ưu gameplay](../../toi-uu-gameplay.docx), mục 1, 4 và 6, quy định thứ tự các câu đố, giải pháp, bốn lần nhập hồn và đường dập nến. [Thiết kế căn nhà](../../thiet-ke-can-nha.docx), mục 4–5, quy định vị trí mâm nến, thang và lối đi.
- [Hồ sơ concept](../../ho-so-concept-nhan-vat.docx), [thiết kế nhân vật](../../thiet-ke-nhan-vat.docx) và [skill lookdev](../../.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md) quyết định nhận dạng và mức độ xuất hiện. Mận nhìn qua khe vách, Thảo xuất hiện qua ảnh và tranh. Cảnh liên quan trẻ em dùng tiếng động hoặc dấu vết khi cần.
- [Hành động của Minh](../../storyboard/minh.js), [nhân vật](../../storyboard/cast.json), [thực thể](../../storyboard/threats.json) và [thứ tự chương](../../storyboard/order.json) cho kết quả 161 mã khác nhau. Có 111 mã theo đúng thứ tự của sáu chương và bốn kết thúc, 15 tương tác lặp, 23 trạng thái AI bổ sung và 12 đề xuất chưa duyệt. Ba nhóm ngoài tuyến chính nằm riêng trong `actionShots`, `enemyShots` và `proposals`. Bảng mã giúp truy nguồn. Việc có mã chưa chứng minh 307 nhánh chuyển trạng thái đều chạy trên trình duyệt.

## Điều kiện và kiểm thử

Đã duyệt đủ 64 tổ hợp chọn hoặc bỏ qua sáu mục tùy chọn trong dữ liệu. Với đường chính đầy đủ, Mệnh Nối Mệnh và Hỏa Thiêu Âm Trạch luôn có. Nghịch Trận cần năm băng, trâm gỗ, toa thuốc và cả ba vật tùy chọn gồm mật thư, gói thuốc dư, mảnh khắc. Mượn Xác cần trang 1 ở Hầm Bếp, trang 2 trên Gác Mái và trang 3 ở Huyết Huyệt. Có 49 tổ hợp chỉ có hai kết thúc mặc định, 7 tổ hợp mở thêm riêng Nghịch Trận, 7 tổ hợp mở thêm riêng Mượn Xác và 1 tổ hợp mở đủ bốn.

Đội đánh giá nên thử quay lại lấy đồ trước bước `hatch`, kiểm tra nhánh thiếu vật và thử bị bắt giữa hai lượt dập nến. Trình tự dập là Gian Giữa, Gian Hữu, Gian Tả, Chái Đông rồi Chái Tây. Kiểm tra mâm đã dập vẫn tắt khi tải lại.

## Những điểm do người dựng bản chơi đề xuất

Văn bản ngôi thứ nhất, lời trong thư, lời Khải nói ở hiện tại và câu khắc trên gỗ là lời chuyển thể theo cốt truyện. Bản này đặt kìm cạnh chai dầu, quy ước lược dệt trái–giữa–phải–giữa, năm vệt sáp cao–vừa–thấp–vừa–cao và hướng ba bóng phải–thẳng–trái. Đây là các quy ước để chuyển thao tác không gian thành chuỗi chọn trong bản đầu. Kích thước, hướng bóng chính xác và mẫu luồn chỉ chưa có đáp án chi tiết trong tài liệu. Thứ tự cân thuốc được đảo để người chơi đối chiếu lượng với toa, giữ nguyên định lượng từng vị.

