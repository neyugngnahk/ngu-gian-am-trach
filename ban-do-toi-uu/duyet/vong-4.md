# Chấm điểm vòng 4 (vòng cuối)

## Kết luận: CHƯA ĐẠT

Bản đồ và kịch bản đã qua cả 7 luật cứng, truyện hay. Nhưng điểm trung bình là **8,4** (cần từ 9) và ba mục E, F, G còn dưới 8,5.

## Điểm (9 = xuất sắc)

| Mục | Điểm | Lý do ngắn |
|---|---|---|
| A. Sức hút cốt truyện | 9 | Ba cú lật được gài trước và trả công rõ. Câu hỏi "bố đâu" có lời đáp xúc động. |
| B. Cảnh "wow" | 9 | Năm cửa đáp, trong chum, rừng vải, bóng đổi chỗ, mộ bố: tả cụ thể, dùng đúng kiến trúc nhà. |
| C. Lắt léo mà nhớ được | 8,5 | Năm khu dễ nhớ, có đường tắt. Nhưng mặt bằng vẫn khá vuông vức, sân rộng và hiên thẳng ít cảm giác mê cung. |
| D. Không phòng thừa | 8,5 | Phòng nào cũng có việc. Vài phòng chỉ có việc nhặt một món. |
| E. Câu đố | 8 | Đa số tốt. Manh mối khung cửi tự mâu thuẫn. Bốn chốt và gõ trả lời gần như không phải nghĩ. |
| F. Nhịp độ | 8 | Xen kẽ yên và căng tốt. Con số 5-6 giờ chưa đáng tin. |
| G. Khả thi cho đội nhỏ | 7,5 | Quá nhiều hệ thống và cảnh dàn dựng riêng cho khoảng 3 người. |
| H. Người không chuyên đọc hiểu | 8,5 | Tóm tắt 15 dòng và bảng thuật ngữ rất tốt. Thân bài dài, dày chi tiết và mã phòng. |

## 7 luật cứng

| Luật | Kết quả | Ghi chú |
|---|---|---|
| 1. 34-42 không gian, tối đa 6 hành lang | Đạt | 39 không gian, 6 hành lang/ngõ |
| 2. Phòng nào cũng có việc bắt buộc và truyện riêng | Đạt | 33/33 phòng, 6/6 hành lang |
| 3. Không có chỗ nằm ngoài đường bắt buộc | Đạt | 39/39 |
| 4. Đường lắt léo, không đi lại quá 2 lần | Đạt | Có phòng vào 3 lần (Sân Giếng, Gian Thờ, hai gác mái...), đều là phòng đã đổi trạng thái |
| 5. Không kẹt, đủ bốn kết thúc | Đạt | Máy duyệt 10.021 trạng thái, không kẹt, 4/4 kết thúc |
| 6. Truyện khớp bản đồ | Đạt, còn lỗi nhỏ | Danh sách cuộc đuổi trong map.json thiếu cuộc chú Khải đuổi ở Ngõ Đông, nên máy chưa kiểm cảnh đó. Xem thêm điểm 4 bên dưới |
| 7. Dập nến đi tối đa 320 m | Đạt | 131 m (cách đo khác ra 158 m) |

Đã chạy `map/check_map.py` và `duyet/vong-2-kiem.py`, cả hai đều qua.

## 5 điểm yếu lớn nhất còn lại

1. **Manh mối khung cửi sai lý.** Kịch bản viết mũi khâu "đi từ trái sang phải" nhưng lại "kết mũi cuối từ bên trái". Đi từ trái sang phải thì phải kết ở bên phải. Người chơi suy luận đúng sẽ ra đáp án sai. Sửa một câu là xong: cho mũi khâu đi từ phải sang trái, và kiểm lại câu nói về tay thuận.
2. **Thời lượng 5-6 giờ có vẻ bị thổi phồng.** Tổng đường đi ngắn nhất chỉ 1.240 m, tức khoảng 15-20 phút đi bộ. Phần còn lại trông vào giải đố, lạc đường và bị bắt chơi lại. Nên coi 3-4 giờ là khả năng thật cho tới khi bấm giờ.
3. **Quá tải cho đội nhỏ.** 39 không gian, 3 tầng, 4 kẻ đuổi, một hồn ma chỉ đi khi không bị nhìn, 9 câu đố, 5 kiểu dập nến, 4 kết thúc. Phương án rẻ có ghi nhưng danh sách cắt chỉ có hai món nhỏ. Cần thêm nấc cắt lớn hơn (ví dụ gộp năm lần dập nến còn hai, bỏ cuộc đuổi trên mái).
4. **Lỗi xưng hô và mốc nhớ đường.** Thư ông nội gửi cháu nhưng tự xưng "Bố" ("Bố đã đứng dưới đó... Cháu nghe hộ bố"); lỗi có từ bản trước, nên đổi thành "Ông" hoặc nói rõ thư chép lời cho ai. Ngoài ra bảng 5 khu ghi "mõ vọng từ lũy tre" là âm thanh của khu Đông, trong khi Lũy Tre nằm ở khu Trước (Vườn Bưởi).
5. **Chất mê cung còn nhẹ.** Phần lớn là phòng chữ nhật xếp lưới, vật cản là vài thanh chắn thẳng. Độ lắt léo đến từ cửa khóa nhiều hơn từ hình không gian. Đoạn cuối dài và nhiều chặng (dập năm vòng rồi quay lại rải thuốc) dễ mệt sau cảnh mộ bố.

## Chỉ chơi thử mới trả lời được

- Người mới có tự tìm được đường bằng mốc nhìn, mốc nghe và sổ tay tự vẽ không?
- Mỗi chương thật sự mất bao nhiêu phút?
- Câu đố năm bát gạo (suy hai bước) và khung cửi (vừa dệt vừa canh hồn ma) có làm người chơi bỏ cuộc không?
- Rừng vải, gầm phản, đầu treo ngược có đáng sợ thật khi dựng bằng cách rẻ không?
- Năm lần dập nến là cao trào hay là chạy việc?
- Có bao nhiêu người nhặt đủ đồ cho kết thật ngay lần đầu?

## Chi tiết mới làm đổi nền truyện, bạn cần xác nhận

1. **Luật mới:** quá rằm mà người có bớt không xuống thì cột đòi người **nhỏ tuổi nhất**. Bản cũ chỉ nói người có bớt trong nhà lần lượt chết. Luật này đổi động cơ của Khải năm 1996 (vừa cứu con sau này, vừa từng tự cứu mình).
2. **Phúc sinh tháng Giêng 1906**, Tín đã cưới "xung hỉ" và có vợ đầu mất khi sinh. Bản cũ: Tín bị ép cưới năm 1908 rồi mới sinh Phúc.
3. **Tiếng cào trong chum là của chính Minh**, vọng về 120 năm trước. Đây là quy luật du hành thời gian mà nền truyện cũ không có.
4. **Mộ ngoài vườn của 1936 và 1966 là mộ rỗng** (cốt ở hầm), còn cốt bố nằm thật ở mộ thứ ba do ông nội chôn.
5. **Vai trò chú Khải ở Chương 4:** ông tự đưa chìa Buồng Phạt, rồi quay lại đuổi để lấy băng và cài then nhốt cháu.
