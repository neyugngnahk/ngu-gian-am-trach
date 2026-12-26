# Duyệt vòng 1: chất lượng kịch bản và bản đồ

**Kết luận: CHƯA ĐẠT. Trung bình 6,9/10. Không mục nào đạt ngưỡng 8,5.**

Khung truyện tốt, mấy cảnh lớn đầu có sức hút. Nhưng còn lỗ hổng logic chí mạng, câu đố phần lớn chỉ là chép đáp án, nhiều việc là đi nhặt đồ, và vài chỗ kịch bản nói một đằng, bản đồ một nẻo. Script `check_map.py` báo ĐẠT, nhưng nó chỉ kiểm khung khóa và cửa, không kiểm được những lỗi dưới đây.

## Điểm

| Mục | Điểm | Lý do chính |
|---|---|---|
| A. Sức hút cốt truyện | 7,5 | Móc câu và cú lật 1 hay. Không rõ vì sao Minh thế được Thảo; ông đã mất mà vẫn "đóng lại chum"; số phận bố và Khải bỏ lửng. |
| B. Khoảnh khắc "wow" | 8,0 | Năm tiếng gõ và năm cây đinh rất tốt. Cảnh nhìn từ mái không dựng được như tả. Đầu treo ngược khá quen. Chương 5 lặp một động tác năm lần. |
| C. Bản đồ lắt léo mà nhớ được | 7,0 | Lõi là dãy hình chữ nhật và ngõ vuông góc; độ lắt léo chủ yếu do khóa. Chương 5 đi tới đi lui. Sân, phòng lớn trống trơn trên mặt bằng. |
| D. Không phòng thừa | 7,5 | Phòng nào cũng được ghé, nhưng nhiều phòng chỉ để lấy một món. |
| E. Câu đố | 5,5 | Nhiều câu cho sẵn đáp án; chum gạo phi lý về vật lý; vài bước then chốt không có manh mối trong game. |
| F. Nhịp độ | 6,5 | Chuỗi nhặt đồ ở Mở đầu, Chương 3, Chương 4. Con số 5 giờ 40 khó tin. |
| G. Khả thi cho đội nhỏ | 6,5 | 39 không gian, rộng gấp 10,5 lần hiện tại, 3 tầng, nhiều hệ thống riêng, không có thứ tự ưu tiên hay phương án cắt. |
| H. Người không chuyên đọc hiểu | 6,5 | Dòng "Đường đi" toàn mã phòng; không có sơ đồ họ tộc, không có diễn biến đêm 1906 kể liền một mạch. |

**Luật cứng:** số không gian, hành lang, quãng dập nến (127 m) đạt. **Luật 6 (khớp tuyệt đối) chưa đạt** (mục 4, 5, 6 bên dưới). Luật 4 đạt trên giấy nhưng nhờ đánh dấu "phòng đổi trạng thái" rất rộng tay (mục 11).

## Việc phải sửa, theo mức ưu tiên

### P1: lỗi chí mạng

1. **[story] §2, §4, Chương 4, Chương 5: Minh có bớt đỏ không?** Luật nói Quỷ Trùng đòi người có bớt sau gáy. Cả tài liệu chỉ nói Thảo có. Vậy Khải gọi Minh về để thế mạng bằng cách nào? Cho Minh thấy bớt của mình (gieo ở giếng Mở đầu, trả ở `m_huu` khi nghiêng gương), hoặc viết rõ luật khác (đúng dòng máu Tín là đủ) và gieo nó.
2. **[story] `b_w`/`m_w` Chương 2 và thư ông trên `a_mai_giua`: người chết không đóng đinh được.** Ông mất 49 ngày, nhưng chum Minh vừa cạy bị đóng lại trong đêm, và Minh kết luận "ông đóng đinh lại". Chọn một: Khải đóng (và để lại dấu), hồn ông làm (và gieo từ trước), hoặc bỏ cảnh đóng lại. Rà luôn dầu khóa còn mới, chai dầu, bát cơm: ai làm.
3. **[story] §2, §10: luật trả nợ và kết thúc còn thủng.** (a) "Nợ mang tên Tín chưa trả" mà lời giải là viết tên Hào: giải thích bằng một câu người chơi nghe được trong game. (b) Người chơi đặt bài vị sai tên, hoặc đúng tên nhưng thiếu trâm, mật thư, gói thuốc dư, mảnh khắc: ra kết thúc nào? Hiện không có. (c) Không có manh mối nào báo phải "cân dư một gói" hay cách "Khế Ước" được kích hoạt. (d) Cần một nguồn trong game (băng 5 hoặc sổ Từ Đường) dạy trình tự: viết tên, đặt, thắp 5, dập 5 đến 1, rải thuốc.

### P2: kịch bản lệch bản đồ

4. **[map][story] `a_mai_giua`, cảnh "Trên đầu cả nhà".** Gác này chỉ nằm trên Gian Thờ và một phần Gian Hữu (x 27 đến 42). Khung cửi ở `m_dong` (x 42 đến 48, trên là `a_loft`), tủ thuốc ở `m_ta` (x 20 đến 27, trên là `a_mai_tay`), nên không thể thấy. Hoặc trải cảnh ra cả ba gác mái nối liền (đi một lượt từ tây sang đông, thấy lần lượt từng gian), hoặc đổi vật nhìn thấy thành đồ của Gian Thờ và Gian Hữu. Nên chọn cách đầu.
5. **[map][story] `b_dong`, sau lời chú Khải.** Truyện viết "đây là lối ra duy nhất", nhưng thang `m_dong` lên `a_loft` (L72) vẫn mở, đi về được qua Gác Phơi Vải và Nhà Nhuộm. Cho thang đổ hoặc nắp sập trong bước `visitor`, hoặc bỏ câu đó.
6. **[story] Chương 3 (`m_ta`, `m_w`) và Chương 4 (`g_hien_e`).** `m_ta` đã gỡ then vách sang bếp, lát sau lại bắt vòng qua Ngõ Hậu và Buồng Thóc để vào bếp: thừa, mâu thuẫn. Chương 4 từ Hiên Đông cắt qua Buồng Thêu, buồng cưới, Ngõ Hậu để sang khu gia nhân, trong khi cổng Hiên Đông ra Ngõ Đông (L61) đã mở từ vòng 3. Sửa lộ trình, hoặc khóa L61 có lý do nhìn thấy được.

### P3: câu đố

7. **[story][map] `b_w` Chum gạo: dây thừng không làm dài tay đòn được.** Đổi thành: đoạn tre hoặc ống sắt lồng vào đầu xà beng; hoặc buộc thừng vào xà nhà làm ròng rọc nhấc nắp. Sửa đồ vật ở `a_granary` cho khớp.
8. **[story] Bỏ kiểu "đáp án viết sẵn".** `m_w` năm bát gạo: câu trên ban Táo đọc thẳng ra Hỏa, Thổ, Kim, Thủy, Mộc, lại trùng cơ chế ngũ hành của khóa Thiên Can; đổi sang suy luận khác (ví dụ xếp theo việc Mận làm trong bếp mà người chơi đã thấy ở ký ức). `m_ta` toa thuốc 1-2-3-4-5: cho liều lộn xộn, ghi bằng cách gọi phải đối chiếu. `m_giua` bốn chốt: bỏ vạch số trên chốt, chỉ để hình, người chơi phải nhớ mỗi vòng nến mở hướng nào. `m_w` rương mây (hai nguồn giống hệt), `b_dong` 09-09, `g_servant` nấc 14, `u_crypt` ngăn 2026: gộp, cắt hoặc thêm một bước suy luận. Mục tiêu 8 đến 9 câu đố hay thay vì 16 câu.
9. **[story] `m_huu` Bình phong.** Tả rõ bóng tạo chữ thế nào (mỗi bình phong mang một phần nét, ghép lại mới ra chữ Quốc ngữ) và người chơi biết phải ghép chữ gì. Chuông ngân "mỗi khi đúng góc" khiến người chơi xoay mò; bỏ hoặc chỉ ngân khi đúng cả bộ.

### P4: việc vặt, nhịp độ, đi lại

10. **[story] Cắt chuỗi đi nhặt đồ.** Mở đầu: đèn, kìm, dầu, thanh tre, khóa; bỏ bước dầu, gắn một biến cố vào mỗi lần nhặt. `a_herb` + `g_herb`: gộp nhận cây vào một lần, sách vẽ có thể nằm ở `b_ta`. `g_servant` + `g_punish`: cho `g_servant` một sự kiện thật (ví dụ trốn dưới phản khi Quỷ Trùng đi qua) thay cho đếm vạch lấy chìa. `g_shrine` và `u_crypt` (hầm dài 28 m) ở Chương 5 đang chỉ để lấy mực và kéo lẫy: cần một cảnh lớn hoặc rút ngắn.
11. **[map][story] Chương 5 đi lặp.** `a_mai_giua` bị qua khoảng 4 lần, `u_tomb` khoảng 5 lần, `a_loft` và `u_kcellar` đi vào rồi quay ra. Mở thêm một đường thẳng từ `m_dong` về `m_w` (đường rễ hoặc hiên sập thông) để dập 5 đến 1 là một vòng không quay lại. Bỏ các khai báo đổi trạng thái không có thay đổi nhìn thấy (ví dụ `a_mai_giua` ở bước `out4`) rồi chạy lại kiểm tra. Mỗi lần dập phải chơi khác nhau (trốn, giải, chạy, nhờ người giúp).
12. **[story] §13.** Đường ngắn nhất chỉ khoảng 1,2 km và đa số câu đố rất nhanh; ghi thành 3,5 đến 5 giờ, chờ chơi thử.

### P5: truyện và trả công

13. **[story] Cú lật 3 quá lộ.** Biên lai ở `g_back_e` ghi đủ tên, tuổi, bệnh. Làm nhòe tên hoặc họ. Sau đó trả lời: Khải ra sao ở cảnh Rạng đông.
14. **[story] Cú lật "bố không bỏ đi".** Đây là câu hỏi mở đầu game nhưng tài liệu không tả bố nằm ở đâu, Minh "đi ngang qua" chỗ nào. Viết hẳn một cảnh lớn ở `m_giua` (tóm tắt băng 5 trong kịch bản), gieo vị trí đó từ Chương 1.
15. **[story] Chương 4, vòng nến 4.** Minh biết nến đang mở khóa cho quỷ mà vẫn châm: cần lý do ép buộc ngay tại chỗ (Thảo nguy kịch qua điện thoại, hoặc bị nhốt).
16. **[map] Lắt léo và khả thi.** Vẽ vật cản bên trong các không gian lớn (Sân Giếng 22 × 24, Buồng Phạt 7 × 17, Vườn Thuốc, Gác Phơi Vải) để thấy đường ngoằn ngoèo, ghi mốc nhìn lên mặt bằng. Thêm bảng ưu tiên dựng: phần bắt buộc, phần cắt được (đuổi trên mái, nhìn xuống từ xà, bóng chữ là ba phần tốn công nhất).

### P6: dễ đọc

17. **[story] §1, §2:** thêm sơ đồ họ tộc (Tước, Hào, Tín, Lụa, Thọ, Hưng, Khải, Minh, Thảo) và diễn biến đêm 1906 trong 8 đến 10 dòng theo thứ tự.
18. **[story] "Đường đi":** ghi tên phòng tiếng Việt, mã để trong ngoặc hoặc chuyển xuống phụ lục. Bỏ thuật ngữ "QTE" nếu không dùng; giải thích "Lý trí" tại chỗ.
19. **[story] §4 cảnh năm tiếng gõ:** Minh đang đứng quay mặt vào cửa Chái Tây mà tiếng thứ năm "ở sau lưng" tại chính cửa đó. Thêm động tác Minh quay ra hiên nhìn theo tiếng thứ tư.
