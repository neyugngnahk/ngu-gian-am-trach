# Đề bài: bản đồ và kịch bản tối ưu

## Người đặt hàng muốn gì
- 64 không gian là quá rộng, nhiều phòng không dùng tới. Hãy tối ưu lại.
- Vẫn là ngôi nhà cổ đó, rộng rãi, đường đi lắt léo như mê cung (tầm vóc và cảm giác tìm đường như Devour, Tai Ương; bố cục phải tự thiết kế).
- Kịch bản và bản đồ phải khiến người đọc thấy "wow".
- Người đọc không phải lập trình viên game: viết tiếng Việt dễ hiểu, thuật ngữ nào dùng thì giải thích.

## Nguồn
`ban-do-moi/` (bản 64 không gian: map.json, check_map.py, draw_map.py, story/, thiet-ke-nha/), `cot-truyen-v2.docx`, `thoai-5-cuon-bang.docx`, `toi-uu-gameplay.docx`, `thiet-ke-nhan-vat.docx`.

## Giữ nguyên
Nhân vật và quan hệ; ba dòng thời gian; thứ tự ba cú lật; năm gian là nhà chính; năm vòng nến; True Ending (đặt bài vị, thắp vòng 5, dập 5 → 1, rải thuốc); bốn kết thúc; năm cuộn băng và lời thoại băng; hai cuộc đuổi của Lão Quản Gia và Thầy Bảy nằm trong ký ức 1906; màu huyết dụ chỉ dành cho áo Quỷ Trùng.

## Luật cứng (trượt một điều là chưa đạt)
1. Tổng cộng 34–42 không gian, trong đó hành lang, ngõ tối đa 6.
2. Mỗi phòng có ít nhất một tương tác BẮT BUỘC và một nội dung truyện riêng (manh mối, cảnh, sự kiện). Mỗi hành lang, ngõ có một sự kiện hoặc vai trò chơi rõ ràng.
3. Không có không gian nào nằm ngoài mọi lộ trình bắt buộc.
4. Mỗi chương là đường lắt léo: có ít nhất một đường vòng, một đường tắt mở ra, một lần đổi tầng (Mở đầu được miễn đổi tầng). Không đi lại cùng một phòng quá 2 lần trong một chương nếu phòng không đổi trạng thái.
5. Không kẹt tiến trình; cả bốn kết thúc đạt được; script kiểm tra chứng minh điều này.
6. Cốt truyện và bản đồ khớp tuyệt đối: mã phòng, thứ tự, cửa, khóa, đồ vật.
7. Đoạn dập nến 5 → 1 đi bộ tối đa 320 m.

## Tiêu chí chấm (mỗi mục 10 điểm)
A. Sức hút cốt truyện: móc câu, cao trào, cú lật được gieo và trả công bằng.
B. Khoảnh khắc "wow": mỗi chương có một cảnh lớn đáng nhớ, tả cụ thể, dùng chính kiến trúc nhà, dựng được thật.
C. Bản đồ lắt léo mà vẫn nhớ được: mỗi khu có mốc nhìn, mốc âm thanh.
D. Không phòng thừa: mỗi phòng có lý do tồn tại.
E. Câu đố hợp lý, gắn với truyện, đủ hai nguồn manh mối, có lời giải.
F. Nhịp độ: xen kẽ yên, căng, đỉnh, nghỉ; tổng 5–6 giờ.
G. (Đã bỏ theo yêu cầu người đặt hàng: không chấm theo quy mô đội, không giảm độ phức tạp vì nhân lực.)
H. Người không chuyên đọc hiểu được.

**Đạt khi:** qua hết luật cứng, không mục nào dưới 8,5 và trung bình từ 9. Tối đa 4 vòng duyệt; nếu chưa đạt thì báo đúng điểm thật.

## Phân chia thư mục
- Đội bản đồ: `ban-do-toi-uu/map/`
- Đội kịch bản: `ban-do-toi-uu/story/`
- Đội duyệt: chỉ ghi `ban-do-toi-uu/duyet/`
Không sửa file ngoài thư mục của mình, không đụng mã game, không commit hay push.
