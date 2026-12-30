# Chấm B (bản 2): tiêu chí 8–10 và 14–17

Người chấm độc lập, góc nhìn giám đốc kỹ thuật và thiết kế màn chơi. Không xét quy mô đội, nhân lực hay chi phí làm game. Không đọc các bản chấm cũ. Tất cả là đánh giá trên giấy, chưa có bản chơi.

Đã chạy `map/check_map.py`: **ĐẠT** (39 không gian; 62 liên kết; duyệt 10277 trạng thái, 0 kẹt tiến trình; 4/4 kết thúc; dập nến 5→1 dài 131 m). Script không kiểm va chạm, kẻ đuổi hay hình ảnh.

| # | Tiêu chí | Điểm |
|---|---|---|
| 8 | Tính hợp lý câu đố | 9,0 |
| 9 | Đa dạng tương tác | 9,4 |
| 10 | Nhịp thử thách và điểm lưu | 8,9 |
| 14 | Chỉ đạo nghệ thuật | 9,0 |
| 15 | Hiệu năng và tối ưu | 8,9 |
| 16 | Phòng lỗi | 9,0 |
| 17 | Mê cung vừa đủ, không phòng thừa | 9,2 |
| | **Trung bình 7 mục** | **9,06** |

## 8. Câu đố: 9,0

**Được:** chín câu đố đều có phòng, hai nguồn manh mối, lời giải. Đã soát Thiên Can ("Lấy người anh" cộng bảng can), năm bát gạo (suy hai bước qua ngũ hành), khung cửi (lật gương cộng mũi kim), toa thuốc (1-2-4-3-5): đáp án khớp manh mối. Nắp chum (rãnh dây trên xà) và gõ trả lời gắn truyện rất tốt.

**Trừ:**
- Toa Ngũ Vị là bài cộng trừ rời khỏi truyện: chỉ cần toa và bảng tên lóng, không dùng gì từ cảnh Đồ Cẩn hay vụ đầu độc.
- Khung cửi chỉ có 32 tổ hợp, sai thì Lụa nhích một bước, nên bấm thử được.
- Bốn chốt: nguồn 2 là trí nhớ về bốn vòng nến đã thắp cách đó nhiều giờ.
- Gợi ý chỉ có một câu "kẹt 4 phút thì có gợi ý đầu tiên". Chỉ khung cửi có lời nhắc viết sẵn.

**Để lên 9,5:**
1. Thêm bảng gợi ý 3 nấc (4, 7, 10 phút) cho cả 9 câu, viết sẵn từng lời, nói rõ nấc 3 có đưa đáp án hay không.
2. Toa Ngũ Vị: thay một trong năm dòng liều bằng dữ kiện lấy từ truyện, ví dụ liều "Hạt Cay" là số tiếng gõ nhanh của Hào, hoặc một vị phải bớt vì mạch Lụa bắt ở Buồng Sách.
3. Khung cửi: sai thì bung cả hàng và đổi mẫu chỉ báo lỗi chậm (chỉ biết đúng sai sau khi kéo đủ năm thoi).
4. Bốn chốt: ghi rõ sổ tay tự vẽ hình vật phụ của từng vòng ngay lúc thắp.

## 9. Đa dạng tương tác: 9,4

**Được:** tời, gõ vách, soi gương đi lùi, nhắm mắt nghe, bóng bình phong, cân giã, đi xà, nhảy lỗ thóc, nấp nghe. Năm vòng Nghịch Trận, mỗi vòng một động từ khác.

**Trừ:** nhiều phòng ở đầu và giữa game chỉ có "đến, nhặt một món" (Sân Bể Mưa, Bờ Ao, Vườn Bưởi, Gác Kho, Hầm Thóc, Từ Đường). Nghi thức đặt và thắp nến lặp năm lần mà tài liệu không nói thao tác mỗi lần khác nhau ra sao.

**Để lên 9,5:** ghi cho mỗi lần thắp nến một thao tác tay riêng (che gió, mồi từ than, chuyền lửa nến sang nến, thắp qua gương, thắp mù), và đổi ít nhất hai phòng nhặt đồ thành thao tác có rủi ro, ví dụ mò kìm thì phải rút tay khi có tiếng gõ dưới cầu ao.

## 10. Nhịp và điểm lưu: 8,9

**Được:** quy tắc tự lưu rõ, có ô lưu riêng trước Huyệt, bảng "hồi sinh ở đâu, giữ gì, mất tối đa 3 phút", tự giảm độ khó sau 3 lần bị bắt, bảng tốc độ và tầm của kẻ đuổi.

**Trừ:**
- Bảng nhịp ghi Chương 3 (55–70 phút) chỉ có một đỉnh ở khoảng phút 50: gần một giờ không có đỉnh.
- Chương 2: đỉnh ở phút 25 và 60, khoảng giữa 35 phút chủ yếu là đi vòng và nhặt đồ.
- Chạy "khoảng 5 giây" nhưng không ghi thời gian hồi sức, nên chưa kiểm được có thoát nổi Quỷ Trùng 1,6 hay không.
- Không có mức khó cho người chơi chọn.
- "Mất tối đa 3 phút" chưa nói thoại và cảnh đã xem có bỏ qua được khi chơi lại không.

**Để lên 9,5:** thêm một đỉnh ở Chương 3 quanh phút 25 (ví dụ Gác Thuốc: giàn đổ kèm Thầy Bảy tụng dưới chân thang) và một ở Chương 2 quanh phút 42 (Hầm Thóc, đoạn đôi chân Lụa chắn thang nâng thành đỉnh có áp lực thật). Ghi số giây hồi sức; cho bỏ qua thoại đã nghe khi hồi sinh; thêm hai mức "Nghe chuyện" và "Thường", kèm bảng số của từng mức.

## 14. Chỉ đạo nghệ thuật: 9,0

**Được:** bảng màu có mã, huyết dụ độc quyền kèm phép thử 5 người, số ánh sáng (độ K, tầm chiếu), năm khung hình mẫu theo khu, bóng dáng và chiều cao nhân vật, khí chất và ánh sáng từng phòng.

**Trừ:** khung hình mẫu chỉ bằng chữ, không có ảnh hay phác thảo. Không có khung mẫu cho ký ức 1906, năm vòng Nghịch Trận, "nhà đổi trước mắt" sau vòng 5 và rạng đông, là những cảnh đẹp nhất. Không tả hình thức sổ tay, phụ đề, menu, hiệu ứng Lý trí ngoài "mép màn hình tối".

**Để lên 9,5:** thêm ít nhất 9 khung phác (5 khu, 1 cặp cùng góc 1906/2026, 1 Nghịch Trận, 1 sau vòng 5, 1 rạng đông) dạng ảnh trong docx, và một trang tạo hình sổ tay, phụ đề, menu.

## 15. Hiệu năng: 8,9

**Được:** máy đích, 60 khung/giây, ngân sách lệnh vẽ, tam giác, đèn, bộ nhớ, tải; nạp theo 5 vùng; 6 chỗ nặng; cách đo.

**Trừ:**
- **Mâu thuẫn:** docx mục 14 ghi tối đa **2** đèn đổ bóng; `kich-ban.md` (mục "Phạm vi bản chơi được đầu tiên") ghi tối đa **3**.
- Bảng chỗ nặng thiếu vòng 2 (cả buồng giăng sợi đỏ), vòng 3 (36 ngăn đóng mở, khói mù), sàn nghiêng và cột đổ ở vòng 5, là các chỗ dễ tụt khung nhất.
- Chỉ có ngân sách hình, chưa có ngân sách thời gian cho tìm đường, va chạm và âm thanh HRTF (tối đa 24 tiếng là nặng trên trình duyệt).

**Để lên 9,5:** thống nhất một con số (2); thêm 3 dòng chỗ nặng nói trên kèm cách làm; chia 16,7 ms thành phần cho vẽ, logic, âm thanh; giới hạn số tiếng dùng HRTF (ví dụ 8, còn lại định vị trái phải đơn giản); thêm mức đồ họa thấp cho máy yếu.

## 16. Phòng lỗi: 9,0

**Được:** bảng lỗi có cách chặn và cách thử (kẻ đuổi kẹt, chặn cửa độc đạo, rơi sàn, mất vật phẩm, cửa đè người, tải lại giữa cảnh), checklist theo chương, kiểm kẹt tiến trình bằng script.

**Trừ:**
- **Lệch dữ liệu:** vùng đuổi trong docx và `map.json` cho "dập 1" chỉ có Chái Tây và Buồng Thóc, trong khi kịch bản đi qua buồng cưới và ngõ hậu; "dập 2" không có mái và Gác Xép. Làm theo dữ liệu thì Quỷ Trùng dừng ở ranh vùng.
- Chưa có ca cho: Khải ôm giữ ở vòng 5 không tới được chỗ; bóng Tín, cụ Cẩn, Lụa (người dẫn) kẹt; cối, sào, ngăn tủ động kẹp người; câu đố làm dở khi bị bắt (gạo đã rải, bình phong đã xoay); tệp lưu cũ sau khi bản đồ đổi.

**Để lên 9,5:** sửa `chases` trong `map.json` và bảng mục 12 cho đủ phòng của đường vòng 1 và 2 (chạy lại check_map); thêm 5 ca trên vào bảng lỗi, mỗi ca một cách chặn và cách thử; thêm một bài thử tự động cho bot đi lộ trình từng chương.

## 17. Mê cung vừa đủ, không phòng thừa: 9,2

**Được:** 39 không gian, 100% nằm trên lộ trình bắt buộc, mọi phòng không phải hành lang đều có việc; 6 hành lang có vai trò; đường đổi theo chương (then, giàn đổ, lỗ thóc một chiều, mái, hầm) tạo cảm giác lắt léo tốt; 5 khu có mốc nhìn và mốc tiếng.

**Trừ:** nhìn `mat-bang-tang-0.png`, lõi là hai hàng phòng chữ nhật thẳng cùng hai ngõ thẳng 24 m và 35 m: khi cửa đã mở thì khá dễ đọc, độ mê cung phụ thuộc vào cửa đóng và đồ chắn. Một số sân lớn (Sân Bể Mưa, Bờ Ao, Sân Sau, Nhà Ngang) chỉ có một việc ngắn, dễ bị cảm thấy là đi ngang.

**Để lên 9,5:** bẻ Ngõ Đông 35 m thành hai khúc lệch (cổng cuốn so le) hoặc thêm một lối luồn giữa hai dãy nhà; cho mỗi sân ít việc thêm một chi tiết truyện đổi theo chương để lần đi qua sau có cái mới. Không cần thêm hay bớt phòng.

## Ba việc nên làm trước

1. Thống nhất số đèn đổ bóng và sửa vùng đuổi "dập 1", "dập 2".
2. Viết bảng gợi ý 3 nấc cho 9 câu đố.
3. Bổ sung đỉnh giữa Chương 2 và Chương 3, ghi số hồi sức.
