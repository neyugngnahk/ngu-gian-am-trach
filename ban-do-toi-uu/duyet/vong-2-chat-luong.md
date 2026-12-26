# Duyệt vòng 2: chất lượng kịch bản và bản đồ

**Kết luận: CHƯA ĐẠT. Trung bình 8,0/10 (vòng 1: 6,9).** Hai mục đạt 8,5 (B, D). Tiến bộ rõ, nhưng bản sửa sinh ra hai lỗi truyện nặng.

`check_map.py`: ĐẠT (39 không gian, 6 hành lang, 4/4 kết thúc, 0 kẹt cứng, dập nến 131 m).

## Điểm

| Mục | Vòng 1 | Vòng 2 | Còn thiếu gì |
|---|---|---|---|
| A. Sức hút cốt truyện | 7,5 | 8,0 | Mảnh gỗ làm lộ cú lật 1; Tín có con trong lúc đang bị xích |
| B. "Wow" | 8,0 | 8,6 | Mộ bố rất hay nhưng không bắt buộc trên bản đồ |
| C. Lắt léo mà nhớ được | 7,0 | 8,0 | Vật cản là các thanh thẳng, không tên |
| D. Không phòng thừa | 7,5 | 8,5 | Đạt |
| E. Câu đố | 5,5 | 7,8 | Năm bát gạo vẫn là chép thứ tự; khung cửi mơ hồ |
| F. Nhịp độ | 6,5 | 7,5 | Tổng 3,5 đến 5 giờ, đề bài đòi 5 đến 6 |
| G. Khả thi đội nhỏ | 6,5 | 7,8 | Danh sách cắt giảm chưa dùng được |
| H. Dễ đọc | 6,5 | 8,0 | Vẫn nhiều mã phòng trần, lộ trình dài thành khối |

## Kiểm lỗi vòng 1

| # | Lỗi cũ | Tình trạng |
|---|---|---|
| 1 | Minh không có bớt | Đã sửa, gieo tốt |
| 2 | Người chết đóng đinh | Đã sửa (đầu lọc thuốc, dép ướt) |
| 3 | Luật trả nợ, kết thúc thủng | Đã sửa; xem mục 4 về thư ông |
| 4 | Nhìn từ mái không thể thấy | Đã sửa |
| 5 | "Lối ra duy nhất" | Đã sửa ở buồng cưới; cảnh chú Khải sinh lỗi mới (mục 3) |
| 6 | Đi vòng mâu thuẫn | Đã sửa |
| 7 | Thừng làm tay đòn | Đã sửa (tời) |
| 8 | Đáp án viết sẵn | Sửa phần lớn; toa thuốc và bốn chốt nay tốt |
| 9 | Bình phong | Đã sửa |
| 10 | Đi nhặt đồ | Sửa phần lớn; gầm phản là cảnh tốt |
| 11 | Chương 5 đi lặp | Đã sửa đáng kể |
| 12 | Thời lượng | Đã ghi trung thực nhưng lệch đề bài (mục 9) |
| 13 | Cú lật 3 quá lộ, số phận Khải | Đã sửa |
| 14 | Không có cảnh trả công về bố | Đã sửa, rất hay; thiếu bước trên bản đồ (mục 5) |
| 15 | Ép thắp vòng 4 | Đã sửa; chốt cửa trước không khớp bản đồ (mục 3) |
| 16 | Vật cản, ưu tiên dựng | Mới được một nửa (mục 10, 11) |
| 17, 19 | Họ tộc, đêm 1906, tiếng gõ thứ năm | Đã sửa |
| 18 | Mã phòng | Sửa một phần (mục 12) |

## Lỗi còn lại, theo ưu tiên

### P1
1. **[story] Mảnh gỗ phá cú lật 1.** `m_huu`: cuối mảnh ghi "Tín, năm Bính Tý, đêm trước khi xuống". Gia phả nói Tín chết 1906, nên người nhặt biết ngay Tín còn sống, trước cảnh Hai cái bóng. **Sửa:** bỏ chữ "Tín"; chỉ ghi "Bính Tý, đêm trước khi xuống" kèm một nét phẩy tay trái (khớp băng 4, vốn chỉ nhắc năm). Sau cú lật, Minh đọc lại mới nhận ra chữ ký; câu "Ngôi mộ thứ nhất là của ông" cũng chuyển xuống sau cú lật.
2. **[story] Phúc (con Tín) sinh 1908, khi Tín đang bị xích từ 1906 và Lụa đã chết.** Cả dòng Minh đứng trên chỗ này. **Sửa:** cho Tín có con trước đêm 1906, ví dụ Phúc sinh đầu 1906, mẹ là Mận hoặc một người vợ được nêu tên trong họ tộc; gieo một câu ở gác xép (đôi áo sơ sinh đã có sẵn) và sửa "Sinh 1908". Nếu chọn Lụa làm mẹ thì đôi áo may dở và túi "Tín" khớp luôn, nhưng phải viết rõ.

### P2
3. **[story][map] Hai cảnh bị nhốt không nhốt được ai.** (a) Chương 2: chốt Hiên Đông sập nhưng Minh vẫn đi ra qua buồng cưới và ngõ hậu (L44 đã mở). Câu "chỉ còn một việc làm được" sai. (b) Chương 4: "cửa trước bị chốt từ ngoài", nhưng then L28 nằm phía trong `m_huu`. (c) Khải đứng ở Hiên Đông trước vòng 3, trong khi hiên đã bị chặn và cổng L61 chưa mở. **Sửa:** (a) trong bước `visitor`, cho then buồng cưới sang ngõ sập (khai `sealed_by` trên L44 và cả L45, mở lại khi thắp vòng 2) và tả tiếng sập; (b) đổi thành thanh ngang hạ từ ngoài, thêm khóa vào L28 ở bước `screens`, mở lại khi thắp vòng 4; (c) một câu: chú giữ chìa cổng Ngõ Đông.
4. **[story] Thư ông nội kể năm thứ: có lộ quá.** Không lộ cú lật (thư đến sau cú lật 1), nhưng đoạn thư xúc động nhất game kết thúc bằng danh sách đồ cần nhặt, làm cú lật 2 nguội đi và biến kết thật thành phiếu kiểm đồ. **Sửa:** thư dừng ở "Cháu nghe hộ bố." Lật mặt sau là tờ chép riêng, chữ cũ hơn, ông chép lại từ mảnh khắc: "Muốn trả cho trọn: mắt người đã thấy, lời người đổi bát, tay người bốc thuốc, một thang để dành, gỗ cạnh xích." Không ghi tên đồ vật; sổ tay của Minh đánh dấu dần khi người chơi có món tương ứng. Sửa luôn §10 đang giải nghĩa thẳng.
5. **[map] "Ngôi mộ thứ ba" chỉ là cảnh đi ngang.** `map.json` không có bước nào ở `g_grave` trong Chương 5, nên người chơi có thể bỏ qua câu trả lời lớn nhất game. **Sửa:** thêm bước bắt buộc `grave3` (phòng `g_grave`, cần trâm của Mận, sau `chusa`), cho `choice` phụ thuộc vào nó, thêm vào `check_map.py`. **[story]** Đổi "khắc vội bằng móng tay" thành "bằng mũi dao" cho khớp đèn; ghi "Bính Tý 1996" hoặc có ngày rằm để khỏi nhầm với mộ Tín 1936 cũng Bính Tý. Ở `a_mai_tay` đổi "Bố nằm đây" thành "Bố đã nằm đây ba đêm", vì câu hiện tại chọi với "Thế bố nằm đâu?".

### P3: câu đố
6. **[story] Năm bát gạo.** Than, tro, đinh đồng, gáo nước, lá trầu trùng từng chữ với năm việc sáng, nên chỉ cần đặt theo câu nghe được. **Sửa:** đổi vật cạnh bát thành thứ phải suy ra hành (mảnh ngói nung, vại muối, then cửa gỗ, lưỡi liềm, nắm đất sét theo đúng sơ đồ) và để lão quản gia đọc việc bằng cử chỉ sinh hoạt không nêu vật.
7. **[story] Khung cửi.** Không nói người chơi thao tác gì để "dệt", "theo tay trái". Manh mối túi "Tín" ở gác xép, mà thang gần đã sập trước khi giải. **Sửa:** tả cụ thể, ví dụ năm con thoi, mỗi con chọn kéo từ trái hay phải; lỗi thì sợi bung. Cho Minh mang theo túi kim chỉ khi rời gác (thêm vật **[map]**).

### P4
8. **[story] Quỷ Trùng gõ ngoài vách ở khu gia nhân trước vòng 4**, trong khi bảng §3 nói vòng 4 nó mới thoát. Thêm một câu: trước vòng 4 nó chỉ thò được tay qua rễ.
9. **[story][map] Thời lượng 3,5 đến 5 giờ, đề bài đòi 5 đến 6.** (Vòng 1 tôi đề nghị hạ con số cho trung thực; vẫn cần khép khoảng cách.) **Sửa:** thêm khoảng 45 phút đỉnh có chất, không thêm phòng: một cuộc săn của Lụa trong rừng vải (Chương 2) và một đoạn trốn Khải ở Ngõ Đông (Chương 4), cùng chơi thử trên giấy. Hoặc hỏi chủ dự án có chấp nhận 4 đến 5 giờ và ghi vào đề bài.
10. **[map] Vật cản.** 31 khối nâu phần lớn là thanh thẳng song song, không chú thích. **Sửa:** ghi tên lên mặt bằng (giàn nong, sào vải, đống rơm), xếp thành hình chữ L hoặc ngõ cụt ở Sân Giếng, Vườn Thuốc, Buồng Phạt, Gác Phơi Vải; vẽ biểu tượng mốc nhìn đúng vị trí.
11. **[story][map] Danh sách cắt giảm (§14).** "Dựng sau" gồm Gác Phơi Vải, Vườn Thuốc, khu gia nhân, Từ Đường: đều nằm trên đường bắt buộc, không thể bỏ. **Sửa:** thay bằng ba cột: hệ thống cần lập trình (đuổi, bóng chữ, tời, khung cửi, năm kiểu dập nến), phương án rẻ cho từng cái, và thứ tự làm bản chơi thử (Mở đầu với Chương 1 trước).
12. **[story] Dễ đọc.** §10, §12, bảng §11 và đầu mục "g_herb, g_rear, g_back_e, b_dong" còn dùng mã trần; thay bằng tên tiếng Việt. Mỗi "Đường đi" tách thành 3 đến 5 dòng theo mục tiêu, ví dụ "Xuống hầm lấy chỉ: bếp, hầm, sân vại".

Làm xong 1 đến 7 thì A, C, E có thể đạt 8,5; F, G, H cần thêm 9 đến 12.
