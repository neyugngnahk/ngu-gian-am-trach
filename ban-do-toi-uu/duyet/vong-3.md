# Duyệt vòng 3 (giám đốc studio, đọc mới; chấm trước, không đọc báo cáo cũ)

## Kết luận
**CHƯA ĐẠT.** Trung bình **8,55**. Qua 7 luật cứng, nhưng C, G, H dưới 8,5 và trung bình chưa tới 9.

| Mục | Điểm | Lý do chính |
|---|---|---|
| A. Sức hút cốt truyện | 8,7 | Móc câu và ba cú lật tốt. Còn lỗ logic năm 1996, lý do thắp vòng 5, hai chỗ đọc dễ hiểu sai |
| B. Khoảnh khắc "wow" | 9,0 | Năm cửa, chum đinh, rừng vải, đầu treo ngược, mộ thứ ba đều cụ thể và dùng kiến trúc |
| C. Lắt léo mà nhớ được | 8,3 | Mốc nhìn, mốc âm tốt. Nhưng lõi nhà là lưới ô vuông, ngõ thẳng dài, rào tre chỉ là mẩu 0,7 x 0,5 m |
| D. Không phòng thừa | 8,8 | Phòng nào cũng có việc; vài phòng chỉ là chỗ nhặt một món (Bờ Ao, Sân Bể Mưa, Gác Kho) |
| E. Câu đố | 8,6 | Đủ hai nguồn. Hàng cuối khung cửi suy luận yếu; Bốn chốt chỉ là đọc ngược thứ tự |
| F. Nhịp độ | 8,5 | Xen kẽ tốt trên giấy. Chương 5 dồn rất nhiều việc trong 40–55 phút |
| G. Khả thi đội nhỏ | 8,2 | 39 không gian, 3 tầng, 4 kẻ đuổi, 9 câu đố, 4 kết thúc. Có phương án rẻ nhưng chưa có phạm vi bản đầu |
| H. Người không chuyên đọc hiểu | 8,3 | Có bảng thuật ngữ, nhưng 650 dòng, đường đi là chuỗi tên phòng kèm mã rất dài, thiếu bản tóm cốt truyện liền mạch |

## Luật cứng
| Luật | Kết quả |
|---|---|
| 1. 34–42 không gian, hành lang tối đa 6 | Đạt: 39, 6 |
| 2. Phòng có tương tác bắt buộc và truyện; ngõ có vai trò | Đạt: 33/33, 6/6 |
| 3. Không phòng nằm ngoài lộ trình | Đạt: 39/39 |
| 4. Đường vòng, đường tắt, đổi tầng, không lặp quá 2 lần | Đạt. Các phòng vào 3 lần đều nhờ thay đổi trạng thái đã khai |
| 5. Không kẹt, đủ 4 kết thúc | Đạt: 10021 trạng thái, 0 kẹt, 4/4 |
| 6. Truyện khớp bản đồ | Đạt ở mã phòng, thứ tự, cửa, khóa (vong-2-kiem.py đọc đường từ kịch bản). Lệch nhỏ: xem sửa 8 |
| 7. Dập 5 → 1 tối đa 320 m | Đạt: 131 m (154 m tính rải thuốc); theo đường kịch bản 158 m |

Đã chạy `map/check_map.py` (ĐẠT) và `duyet/vong-2-kiem.py`. Đối chiếu tay thêm: năm cửa ở Mở đầu nằm đúng Hiên Tây/Hiên Đông; hai gác mái nhìn xuống đúng gian; thoại băng 5.

## Cần sửa (chỉ những chỗ làm đổi điểm)

1. **[story] (A) Cuộn cuối đọc nhầm thành ma nói.** Mục "CẢNH LỚN, Cuộn cuối" viết "Cửa sập dưới sàn mở, tiếng xích, 'Chào con, Minh.'" như việc đang xảy ra trong gian thờ. Theo tài liệu thoại, cả ba đều là âm thanh trong băng và câu chào là của bố (B5-10 đến B5-12). Sửa thành: "Trong băng: cửa sập mở, tiếng xích. Bố: 'Họ lên rồi... Bố không bỏ đi đâu cả... Chào con, Minh.' Băng chạy thêm mười giây rồi tách." Đồng thời thêm vào tóm tắt băng hai ý đang bị bỏ mất: "Chú Khải khóa cửa, vừa làm vừa khóc" và "ông nội biết hết mà không làm gì". Đây là đòn mạnh nhất của băng.
2. **[story] (A, H) Cảnh "Đúng câu trong băng" rối.** Tách thành ba dòng: MINH bật lại băng 2. Máy phát giọng Khải 24 tuổi: "Anh Hưng ơi. Anh thắp nến đi, thắp xong là em mở được." MINH: "Bố cháu cũng nghe đúng câu này."
3. **[story] (A) Năm 1996 chưa có động cơ.** Luật hiện tại: không nộp thì chỉ người có bớt chết dần. Khi đó chỉ Hưng có bớt, vậy Khải sợ gì mà khóa cửa? Thêm vào mục 2: "Quá rằm mà người có bớt không xuống, cột đòi lần lượt người khác trong nhà, bắt đầu từ người nhỏ tuổi nhất" (lúc đó là Khải). Thêm một câu: ai đưa Hưng lên chôn ở mộ thứ ba và vì sao hũ cốt 1996 trống (đề xuất: ông nội). Cũng nói rõ mộ 1936, 1966 ngoài vườn và hũ cốt cùng năm trong hầm khác nhau thế nào (mộ vọng hay cốt thật).
4. **[story] (A) Vì sao còn thắp vòng 5 khi biết nến là mở khóa.** Thêm vào sổ Từ Đường và mục 2: "Bốn vòng mở chốt cho nó thò lên. Vòng năm kéo nó ra hẳn. Nó phải ra hẳn mới nghe được tên mình; nghe đúng tên rồi thì dập ngược mới khóa được."
5. **[map] (C, B) Ngõ phải gấp khúc thật.** Ngõ Đông và Ngõ Tây: rộng 2 m thành 3 m (dịch các nhà bên cạnh), mỗi rào hoặc đống gạch rộng 2 m, xếp so le trái phải để che tầm nhìn, chỉ chừa 1 m. Ngõ Đông 3 rào, Ngõ Tây 2–3 đống. Ngõ Hậu Tây và Đông hiện thẳng 34 m không vật cản: thêm 3 vật so le (máng xối đổ, chum vỡ, giàn củi sập). Không làm thì cảnh "ông đi khúc này, Minh ở khúc kia" không dựng được.
6. **[map][story] (C) Cách nhớ đường.** Thêm một trang "bản đồ trong đầu": 5 khu (trước, lõi năm gian, sau, tây, đông), mỗi khu một hình vẽ nhỏ, một mốc cao nhìn từ xa, một âm thanh; vẽ trên nền `mat-bang-tang-0`. Trong game: sổ tay của Minh tự vẽ phòng đã đi.
7. **[story] (E) Khung cửi.** Manh mối 2 đổi thành: "Trên túi kim chỉ, mọi đường khâu đều kết mũi cuối từ bên trái." Như vậy mới suy được riêng hàng 5, thay vì suy từ việc người dạy thuận tay trái.
8. **[map] (luật 6) Đồng bộ chữ trong map.json.** Bước `cloth` (Gác Phơi Vải) thêm "kéo ba dây sào xa trước gần sau"; Ngõ Tây bỏ "dẫn đường về bếp" (truyện: dẫn ra Vườn Thuốc); danh sách kẻ đuổi ở `meta.build_priority` thêm chú Khải cho khớp mục 14.
9. **[story] (G) Phạm vi bản đầu.** Thêm mục ngắn: bản chơi được đầu tiên là Mở đầu và Chương 1 (liệt kê phòng, hệ thống cần có, tiêu chí giữ/cắt); bộ khối dùng lại (một kiểu buồng, một kiểu ngõ, một kiểu cửa then, một bộ sân); bảng 4 kẻ đuổi dùng chung một bộ hành vi; thứ cắt đầu tiên nếu thiếu người (Khế Ước và ba trang sổ để làm sau; vệt cào vẽ sẵn). Ghi rõ giả định số người; chưa biết thì để người đặt hàng quyết.
10. **[story] (H) Bản đọc nhanh.** Đầu tài liệu thêm "Chuyện kể trong 15 dòng" theo thứ tự chơi, gồm cả 1906, 1996, 2026. Mỗi khối "Đường đi" thêm một câu nói thường ("Lên gác kho lấy thừng, rơi xuống nhà xay, vòng qua sân về bếp"), chuỗi tên phòng kèm mã chuyển xuống phụ lục.
11. **[story] (F) Chương 5.** Đổi ước tính thành 50–65 phút hoặc rút Bốn chốt còn thao tác ngắn. Chỉ rõ khoảng nghỉ 1–2 phút giữa mộ thứ ba và hương án.

## Không giải quyết được trên giấy (cần chơi thử)
- Người chơi có thấy "mê cung" hay chỉ thấy bị khóa cửa, và có lạc đến mức bực không. Quãng ngắn nhất cả game chỉ 1231 m, khoảng 15 phút đi bộ; phần còn lại của 5–6 giờ phụ thuộc vào lạc, đố và bị bắt.
- Thời lượng từng chương.
- Độ khó chín câu đố, nhất là Năm bát gạo, Khung cửi, tờ chép năm câu trên mái.
- Độ sợ và độ công bằng của các cuộc đuổi, cảnh đi lùi, nhắm mắt nghe nhịp.
- Năm kiểu dập nến có còn hay khi làm theo bản rẻ.
- Chi phí thật của đội nhỏ: cần dựng khối thô và đo thời gian làm một phòng.

Sửa hết 1–11 có thể đưa mọi mục lên khoảng 8,5–9. Trung bình từ 9 khó chứng minh được trên giấy, nhất là C, F, G; không nên nâng điểm ba mục này trước khi có bản chơi thử.
