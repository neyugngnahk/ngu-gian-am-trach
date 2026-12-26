# Chấm B, vòng v1: tiêu chí 8-10 và 14-17

Đã đọc: `story/kich-ban.md`, `thiet-ke-nha/thiet-ke-can-nha-v3.docx` (phần chữ), `map/mat-bang-tang-0.png`, `map/ban-do-trong-dau.png`. Đã chạy `map/check_map.py`: ĐẠT (39 không gian, 62 liên kết, 1240 m, 10021 trạng thái, 0 softlock, 4/4 kết thúc). Không đọc các file chấm cũ.

| # | Tiêu chí | Điểm |
|---|---|---|
| 8 | Câu đố hợp lý | 8,3 |
| 9 | Đa dạng tương tác | 8,7 |
| 10 | Nhịp thử thách, điểm lưu | 6,5 |
| 14 | Chỉ đạo nghệ thuật | 8,3 |
| 15 | Hiệu năng, tối ưu hóa | 2,5 |
| 16 | Phòng lỗi | 4,5 |
| 17 | Rộng, lắt léo vừa đủ, không phòng thừa | 8,8 |

Trung bình 7 mục này: **6,8**. Kéo xuống chủ yếu là 15, 16, 10: tài liệu gần như chưa viết.

Các file `.docx` sinh từ `thiet-ke-nha/build.py`, `noi_dung_khong_gian.py` và `story/build_docx.py`: sửa nguồn rồi dựng lại.

## 8. Câu đố: 8,3

Được: 9 câu đều có bảng hai nguồn (mục “Chín câu đố”), gắn bối cảnh; Thiên Can, Toa Ngũ Vị (giải ra đúng 1-2-4-3-5), Sinh địa chặt chẽ.

Trừ:
- Năm bát gạo không nói người chơi thao tác gì. “Phải làm: rải gạo vào năm bát” (kịch bản, m_w vòng 1) không nói thứ tự rải là đáp án; bản thiết kế lại ghi “theo thứ tự ngũ hành” (dễ hiểu thành vòng tương sinh, sai).
- Khung cửi: hàng 5 suy từ mũi khâu của Tín sang mẫu dệt của Lụa mà không có gì nối hai thứ.
- Bình phong: “xoay đến khi đọc được”, giải được bằng xoay mò.
- Bốn chốt và Gõ trả lời gần như đọc thẳng đáp án.

Sửa để lên 9,5:
1. Kịch bản, “Câu đố: Năm bát gạo”: thêm “Thao tác: rải gạo lần lượt vào năm bát theo đúng thứ tự năm việc buổi sáng; sai thì gạo đen, làm lại từ đầu”. `noi_dung_khong_gian.py`/`map.json`, việc của m_w: đổi “theo thứ tự ngũ hành” thành “theo thứ tự năm việc của lão quản gia”.
2. Kịch bản, a_loft và “Khung cửi”: thêm vào mảnh giấy kèm túi một câu của Lụa, ví dụ “Hàng cuối chị dệt theo tay chú Tín”. Không nói trái hay phải.
3. “Bóng bình phong”: mỗi bình phong 4 nấc (64 tổ hợp), có nhiều tổ hợp ra chữ gần đúng (HÀO thiếu dấu, TÍN sai dấu) để buộc đối chiếu nét chữ gia phả.
4. “Bốn chốt”: bỏ hình gợi trực tiếp thứ tự trên chốt, thay bằng vật phụ của mỗi vòng nến (bát muối, ống chỉ, quả cân, vệt sáp).

## 9. Đa dạng tương tác: 8,7

Được: tời, cối, gương, dệt, chỉ cây từ trên cao, giã theo nhịp, vác chân nến không chạy được; 33/33 phòng có việc.

Trừ: năm vòng dập nến là năm chuyến đi dài cùng một đích thao tác, và “Phương án rẻ” cho chúng thành giống hệt nhau (“cùng thao tác dập, khác một âm thanh”). Chương 2 và 3 có nhiều đoạn chỉ đi qua (Ngõ Hậu, Sân Sau, Buồng Thóc lặp lại) không có việc mới. Hiên Đông không có việc người chơi làm.

Sửa:
1. Kịch bản, “Phần khó làm”, dòng “Năm kiểu dập nến”: phương án rẻ vẫn giữ ít nhất 3 động từ khác nhau (nín thở canh nhịp; đi lùi; nhắm mắt nghe), không chỉ đổi âm thanh.
2. Kịch bản, mục “Vòng về” của Ch.2 và Ch.3: mỗi lần đi lại thêm một thay đổi phải xử lý (chui, trèo, đẩy), ghi vào bảng.
3. `noi_dung_khong_gian.py`, Hiên Đông: thay “Sự kiện chú Khải cài chốt (Ch.2)” bằng việc của Ch.4 (gỡ lọn chỉ chuông, xem vết tay, thử then).

## 10. Nhịp thử thách và điểm lưu: 6,5

Được: bảng “Nhịp độ” có Yên/Căng/Đỉnh/Nghỉ; luật Quỷ Trùng trước vòng 5; khoảng nghỉ sau mộ bố; gợi ý sau 4 phút.

Trừ: **không có hệ thống điểm lưu**. Chỉ có hai câu lẻ (“tải lại từ cửa Buồng Phạt”, “giữ các vòng đã dập”) và một từ “lưu và tải lại”. Không biết lưu ở đâu, bị bắt trên mái hay trong chum thì về đâu, có lưu tay không. Không có đường cong độ khó của kẻ đuổi.

Sửa:
1. Kịch bản, thêm mục “Điểm lưu” sau “Nhịp độ”: tự lưu khi (a) vào chương, (b) mỗi vòng nến, (c) giải xong mỗi câu đố, (d) ngay trước mỗi đoạn đuổi, (e) trước điểm không quay lại (một ô lưu riêng, không bị ghi đè, để xem đủ 4 kết thúc). Kèm bảng: từng đoạn đuổi (9 đoạn ở mục 11 bản thiết kế), phòng hồi sinh, thứ được giữ, số phút mất tối đa (không quá 3).
2. Cùng mục: bảng độ khó kẻ đuổi (tốc độ so với người chơi, tầm nghe, tầm nhìn) theo chương; bị bắt 3 lần liên tiếp thì giảm một nấc.
3. `build.py`, mục 9: thêm dòng “Điểm lưu” cho phòng có lưu.

## 14. Chỉ đạo nghệ thuật: 8,3

Được: bảng 14 mã màu, màu huyết dụ độc quyền, bảng ánh sáng theo vùng, phân biệt 2026 và 1906, khí chất từng phòng.

Trừ:
- Không có bảng tạo hình cho Quỷ Trùng, Lụa, Lão Quản Gia, Thầy Bảy, Khải, Mận, bóng bố. Quỷ Trùng chỉ được biết qua áo và móng.
- Huyết dụ #5E1017 là đỏ rượu, không “ngả tím” như mô tả, và rất dễ lẫn với sơn son #7C251C, gạch #6A3528 trong tối.
- Âm mốc Khu Đông lệch: bản thiết kế và `ban-do-trong-dau.png` ghi “mõ vọng từ lũy tre” (lũy tre nằm ở Khu Trước), kịch bản ghi “sào tre va nhau lách cách”.

Sửa:
1. `build.py`, thêm mục “Tạo hình nhân vật”: mỗi nhân vật có dáng bóng, chiều cao, trang phục, mã màu, cách chuyển động, khoảng cách được thấy rõ.
2. Mục 7: đổi huyết dụ sang tông ngả tím thật (đề xuất #4E0F2E), thêm luật “không nguồn sáng ấm nào làm sơn son trông giống huyết dụ”.
3. `draw_map.py` và `noi_dung_khong_gian.py`: đổi âm Khu Đông thành “sào tre va nhau”, dựng lại PNG và docx.
4. Mục 8: thêm số cho ánh sáng (nhiệt màu, bán kính đèn bão, độ sáng tối thiểu) và 5 khung hình mẫu, mỗi khu một khung.

## 15. Hiệu năng: 2,5

Được: có bộ mảnh dùng lại, phạm vi bản đầu 11 phòng, bảng phương án rẻ (giảm công lập trình, không phải kế hoạch hiệu năng).

Trừ: không có máy đích, công cụ làm game, FPS, ngân sách đèn đổ bóng, chia vùng nạp, che khuất, giới hạn hình khối/bộ nhớ, cách đo. Chỗ nặng rõ ràng (rừng vải, nhìn từ gác xuống, bóng bình phong, sân 22 × 24 m) chưa được xét.

Sửa: `build.py`, thêm mục “Hiệu năng” (và đưa vào kịch bản, “Phạm vi bản chơi được đầu tiên”):
1. Máy đích và công cụ (ghi là đề xuất, chờ người đặt hàng quyết), ví dụ PC tầm trung, 1080p, 60 FPS, không khung nào quá 33 ms.
2. Ngân sách mỗi khung hình: số đèn động đổ bóng (tối đa 2-3, gồm đèn bão), lệnh vẽ, tam giác, bộ nhớ ảnh.
3. Chia 5 khu thành vùng nạp, nêu cửa nào là ranh giới; che khuất theo phòng; mức chi tiết theo khoảng cách cho cây, cau, giàn.
4. Bảng “chỗ nặng và cách xử lý”: vải dùng chuyển động đỉnh thay vì mô phỏng vải; nhìn qua khe sàn dùng cảnh dựng sẵn; bóng chữ dùng ảnh chiếu.
5. Cách đo: chạy lộ trình từng chương trên máy đích, ghi FPS thấp nhất; không đạt thì chưa qua mốc.

## 16. Phòng lỗi: 4,5

Được: `check_map.py` chứng minh không softlock theo thứ tự làm; vật tùy chọn nhặt lại được; game cảnh báo trước khi mở cửa sập. Đây là điểm mạnh thật nhưng người đọc tài liệu không thấy.

Trừ: không nói gì về AI đứng im hay kẹt, người chơi kẹt góc hay rơi khỏi xà, vật nhiệm vụ rơi mất, tải lại giữa cảnh dàn dựng, đóng cửa đè lên người chơi hoặc kẻ đuổi. Bộ kiểm chỉ kiểm logic cửa, không kiểm va chạm.

Sửa: `build.py`, thêm mục “Phòng lỗi” dạng bảng (lỗi, cách chặn, cách thử):
1. AI: không tiến được 3 giây thì tính lại đường; 8 giây thì dịch về điểm tuần gần nhất ngoài tầm nhìn; không qua cửa đã sập; không đứng chặn lối duy nhất quá 10 giây.
2. Kẹt góc: khe đi được tối thiểu 1,0 m (nhất là ngõ 2 m có máng, chum); rơi khỏi xà hoặc lọt sàn thì đưa về chỗ đứng cuối; menu có “Gỡ kẹt”.
3. Vật nhiệm vụ: không vứt được, không rơi xuống giếng hay ao; tải lại thì kiểm túi đồ, thiếu thì đặt lại ở chỗ cũ. Chân nến đặt xuống phải có dấu và không xuyên tường.
4. Cửa sập: không đóng khi người chơi đứng trong ngưỡng.
5. Danh sách thử tay theo chương, và ghi rằng `check_map.py` phải ĐẠT sau mỗi lần đổi bản đồ (kèm câu giải thích bằng lời thường nó đã kiểm gì).

## 17. Rộng, lắt léo, không phòng thừa: 8,8

Được: 39 không gian đều trên đường bắt buộc; 5 khu dễ nhớ; đường tắt và thay đổi trạng thái tạo cảm giác mê cung.

Trừ: một số chỗ to so với việc làm (Sân Giếng 528 m² là chỗ lớn nhất, Đường Hầm 280 m², Buồng Phạt 119 m² chỉ để lấy chân nến). Lõi mặt đất là lưới ô chữ nhật đều, lắt léo chủ yếu nhờ then và cổng hơn là hình nhà.

Sửa:
1. `map.json`: thu Sân Giếng về khoảng 18 × 18 m, Đường Hầm còn khoảng 8 × 22 m; chạy lại `check_map.py` và `draw_map.py`.
2. Hoặc nếu giữ kích thước: thêm ở mục 9 của mỗi chỗ lớn một điều chỉ thấy khi quay lại.
3. Thêm một đoạn khuất gấp khúc trong lõi (vách lửng ở Hậu Tẩm hoặc Gian Hữu) để trong nhà cũng phải vòng.
