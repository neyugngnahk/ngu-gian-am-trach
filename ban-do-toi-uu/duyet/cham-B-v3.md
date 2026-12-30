# Chấm B, bản 3: tiêu chí 8–10 và 14–17

Đã đọc: thang chấm, thiết kế nhà (docx, kèm ảnh thu nhỏ), các phần câu đố, nhịp độ, điểm lưu, Nghịch Trận, trí khôn kẻ đuổi của kịch bản, `map.json`. Không đọc toàn văn kịch bản. `check_map.py`: ĐẠT (39 không gian, 62 liên kết, 0 softlock, 4/4 kết thúc, đường chính 1237 m). Công cụ này không kiểm va chạm, AI hay hình ảnh. Không tính quy mô đội và chi phí. Chưa có bản chơi được, nên đây là điểm cho bản kế hoạch.

| Tiêu chí | Điểm |
|---|---|
| 8. Câu đố | 9,1 |
| 9. Đa dạng tương tác | 9,4 |
| 10. Nhịp thử thách và điểm lưu | 9,0 |
| 14. Chỉ đạo nghệ thuật | 8,6 |
| 15. Hiệu năng | 9,0 |
| 16. Phòng lỗi | 8,9 |
| 17. Rộng, lắt léo, không thừa | 9,1 |
| **Trung bình 7 mục** | **9,01** |

## 8. Câu đố: 9,1
Bằng chứng: chín câu đố đều gắn đồ trong nhà, có hai nguồn manh mối và gợi ý ba nấc. Năm bát gạo (suy hai bước), Toa Ngũ Vị, bóng bình phong rất tốt. Điểm yếu:
- "Gõ trả lời" gần như không phải suy: nhịp ba nhanh một chậm xuất hiện suốt game, lại là tiếng gõ trước khi Quỷ Trùng vồ.
- "Bốn chốt" chỉ là đảo ngược thứ tự mà băng 5 đã nói; nấc 1 gợi ý gần như đọc thẳng đáp án.
- Sinh địa là câu nhận hình: chỉ sai thì tê tay rồi chỉ lại.

Sửa để lên 9,5:
- Gõ trả lời: cho bốn cụm vết móng trên nắp quan ứng với bốn lần Hào gõ có ngữ cảnh khác nhau, chỉ một nhịp là nhịp "gọi người"; người chơi phải chọn đúng theo chữ cậu Tín khắc.
- Bốn chốt: hai chốt không chạm vật phụ mà chạm thứ liên quan (ví dụ giọt nến, hạt muối đã tan), buộc đối chiếu sổ tay.
- Sinh địa: thêm luống giả thứ hai cũng xếp hoa thị nhưng khác một dấu ghi trong trang lá ngón.

## 9. Đa dạng tương tác: 9,4
Bằng chứng: năm cách thắp nến khác nhau; năm vòng Nghịch Trận dùng năm động từ (dụ, dựng bóng, trèo, nhìn gương đi lùi, nhắm mắt nghe); có tời, cối, sào, cân thuốc. Còn thiếu: đoạn đi lại dài ở Chương 3 và 5 (227 m, 317 m); Ngõ Tây và hai hiên chủ yếu để đi qua.

Sửa để lên 9,5: gắn cho Ngõ Tây và Hiên Đông mỗi nơi một thao tác hoặc sự kiện dùng tay ở lần đi qua thứ hai (chèn then, hạ giàn củi để chặn đường).

## 10. Nhịp thử thách và điểm lưu: 9,0
Bằng chứng: tự lưu trước mỗi đuổi và sau mỗi câu đố, mất tối đa 3 phút, ô lưu riêng trước Huyệt, hai mức chơi, tự nới độ khó. Điểm yếu:
- Mở đầu: đỉnh đầu tiên ở phút 18 trên 20–25 phút.
- Chương 3: bảng nhịp ghi hai đỉnh ở phút 23 và 50, không nói cuộc đuổi Thầy Bảy rơi vào phút nào.
- Chương 5 dồn năm vòng liên tiếp; chỉ một khoảng lặng giữa vòng 3 và 2. Người chơi yếu có thể bị bào mòn.
- Tự lưu "trước đuổi" không nói dầu đèn và Lý trí được lưu ở mức nào.

Sửa để lên 9,5: thêm một cú giật nhỏ ở phút 7–9 của Mở đầu; ghi phút của từng cuộc đuổi vào bảng nhịp (gồm Thầy Bảy); khi hồi sinh đặt dầu và Lý trí tối thiểu 60%; bị bắt hai lần ở một vòng Nghịch Trận thì cho bắt đầu từ nhịp 2 hoặc 3.

## 14. Chỉ đạo nghệ thuật: 8,6
Bằng chứng tốt: bảng màu có mã, huyết dụ độc quyền kèm cách kiểm, số dựng đèn, bảng tạo hình có chiều cao và dáng bóng, mỗi phòng có khí chất, ánh sáng, mốc nhận diện. Điểm yếu lớn:
- Chín "khung hình" là khối phẳng kiểu sơ đồ: không vật liệu, không chi tiết kiến trúc Việt, nhân vật là hình nộm; Quỷ Trùng ở khung 7 trông như người mặc áo choàng tím. Người đặt hàng không thể thấy "wow" từ các hình này.
- Không có tờ tạo hình nhân vật nào (chỉ bảng chữ).
- #4E0F2E rất tối, dễ mất trong bóng; luật tự sáng chưa có trị số.

Sửa để lên 9,5: thay chín khung bằng tranh concept có vật liệu và ánh sáng thật (ưu tiên ảnh đã có trong kho dự án nếu khớp), cộng một tờ tạo hình Quỷ Trùng (trước, bên, tô đen) và bốn nhân vật chính; ghi cường độ tự sáng của huyết dụ và ảnh thử ở 2 m, 6 m.

## 15. Hiệu năng: 9,0
Bằng chứng: máy đích, ngân sách draw call, tam giác, đèn, bộ nhớ, chia 16,7 ms, chín chỗ nặng kèm cách xử lý, cách đo và thứ tự cắt giảm. Điểm yếu:
- Vùng "Lõi năm gian" gồm 16 phòng (cả hầm và gác) luôn nằm trong bộ nhớ, cộng vùng kề, chưa có ngân sách riêng cho từng vùng.
- Dung lượng âm thanh và lồng tiếng không được tính trong 60 MB.
- Chưa nói kích thước ô chia cảnh ở chỗ nhìn xuyên tầng sau vòng 5 (thấy cả năm gian một lúc), đây là khung nặng nhất và không có trong chín chỗ nặng.

Sửa để lên 9,5: thêm bảng MB (lưới, ảnh, tiếng) và draw call cho từng vùng; thêm "nhịp 2 vòng 5" thành chỗ nặng thứ mười với bản dựng đơn giản riêng.

## 16. Phòng lỗi: 8,9
Bằng chứng: phụ lục C có 14 lỗi kèm cách chặn và thử, bot chạy đêm, danh sách thử tay, kiểm softlock tự động. Điểm yếu:
- Bảng "Kẻ săn" (mục 12) và phần kiểm lối thoát thiếu **Rừng vải** và **Ngõ Đông (chú Khải)**, dù cả hai có trong bảng điểm lưu. Hai cuộc săn này chưa được kiểm số lối thoát.
- Quỷ Trùng "bò cả sàn, vách, trần", Thầy Bảy trèo xà: không có cách chặn cho lỗi tìm đường trên vách, trần (rơi, kẹt ở dầm).
- Chưa có lỗi: rình ngay chỗ nấp đến vô tận, tệp lưu trình duyệt bị xóa hoặc hỏng, mất phím "nhắm mắt" khi đổi cửa sổ.

Sửa để lên 9,5: thêm hai vùng đuổi vào `map.json` và bảng mục 12; ghi cách dựng đường trên vách, trần (đường vẽ sẵn, không tự tìm); thêm ba dòng lỗi trên vào phụ lục C (kẻ săn rời chỗ nấp sau N giây; hai bản lưu luân phiên; nhả phím khi mất tập trung).

## 17. Rộng, lắt léo, không thừa: 9,1
Bằng chứng: 39/39 không gian nằm trên đường bắt buộc, 33/33 phòng có tương tác, có vòng và đường tắt, 5 khu có mốc nhìn và nghe. Số phòng hợp lý, không cần thêm hay bớt. Điểm yếu:
- `map.json` cho thấy 24/39 không gian không có vật cản nào, gồm cả Gian Giữa, Huyết Huyệt, Hầm Thóc (224 m²). Văn bản nói đến cột, vại, bình phong để vòng sau nhưng bản đồ không có, nên trong phòng đi thẳng và khó trốn.
- Mặt bằng là lưới chữ nhật khá đều; cảm giác mê cung dựa chủ yếu vào cửa đóng.

Sửa để lên 9,5: thêm vật cản thật (cột, vại, tủ, bình phong) vào `map.json` cho các phòng có đuổi hoặc trên 60 m², trước hết Gian Giữa, Huyết Huyệt, Hầm Thóc, Gác Mái, Nhà Nhuộm; chạy lại `check_map.py` và vẽ lại mặt bằng.

## Việc nên làm trước
1. Tranh concept và tờ tạo hình (mục 14).
2. Vật cản trong `map.json` và hai vùng đuổi còn thiếu (mục 16, 17).
3. Siết hai câu đố cuối (mục 8).
