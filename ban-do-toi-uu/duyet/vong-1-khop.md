# Vòng duyệt 1: khớp bản đồ và kịch bản

Cách kiểm: script riêng `vong-1-kiem.py` (không dùng `check_map.py`), đọc đối chiếu `kich-ban.md`, `map.json`, `cot-truyen-v2.docx`, `thoai-5-cuon-bang.docx`. Chưa đối chiếu `kich-ban.docx` và các ảnh PNG.

## Luật cứng

| Luật | Kết quả | Ghi chú |
|---|---|---|
| 1. 34–42 không gian, tối đa 6 hành lang | Đạt | 39 không gian, 6 hành lang/ngõ |
| 2. Phòng nào cũng có việc bắt buộc và truyện riêng | Đạt | 33/33 phòng, 6/6 hành lang |
| 3. Không phòng ngoài lộ trình bắt buộc | Đạt | 39/39; đường đi ghi trong kịch bản đi được hết trên bản đồ, đúng thứ tự |
| 4. Vòng, đường tắt, đổi tầng, không đi quá 2 lần | **Trượt** | Vòng, đường tắt, đổi tầng đạt. Số lần đi lại trượt ở Ch.2 và Ch.5 (lỗi 4) |
| 5. Không kẹt, đủ 4 kết thúc | Đạt có điều kiện | Không thấy kẹt; nhưng bằng chứng dựa trên thứ tự cố định (lỗi 6) |
| 6. Truyện và bản đồ khớp tuyệt đối | **Trượt** | Lỗi 2, 3, 5, 7 |
| 7. Dập nến tối đa 320 m | Đạt | 146 m đi ngắn nhất, khoảng 154 m theo đường kịch bản |
| Màu huyết dụ để riêng cho Quỷ Trùng | **Trượt** | Lỗi 8 |

## Lỗi, xếp theo mức nặng

### Nặng

**1. [story] Ông nội đã mất mà vẫn đóng lại chum.** Mục “b_w và m_w — Trên đường về bếp” (Ch.2): chum Minh vừa cạy đã bị đóng lại năm đinh mới, “Có người đang dọn hiện trường”. Cuối Ch.4 Minh kết luận “Ông đóng đinh lại chum”, bảng Gieo và trả cũng gán “chum bị đóng lại” cho ông. Nhưng ông đã mất 49 ngày. Cú lật 2 vì thế vô lý.
Sửa: cho Khải đóng lại chum (để giấu chứng cứ) và bỏ chi tiết này khỏi hàng “Ông nội đặt băng”; đổi câu của Minh thành “Ông đóng năm cây đinh mới để cháu phải tự cạy ra nghe”. Hoặc bỏ cảnh chum bị đóng lại.

**2. [map] Bước rải thuốc đòi sai đồ.** `steps.powder` (m_giua) có `needs: ["Đèn bão"]`. Kịch bản rải “gói thuốc Ngũ Hành”, tức `Gói thuốc dư`.
Sửa: `needs: ["Gói thuốc dư"]`, thêm cả `did:out1` hoặc cờ tương đương.

**3. [story][map] “Lối ra duy nhất” sau lời chú Khải là sai.** Mục b_dong viết vậy, nhưng từ m_dong vẫn leo thang L72 lên a_loft, sang a_dye, xuống g_dye được.
Sửa: [map] thêm `sealed_by` cho L72 sau bước `visitor` (mở lại ở Ch.5, vì đường dập vòng 2 đi qua đó); [story] tả thang đổ hoặc nắp gác sập. Hoặc [story] bỏ chữ “duy nhất”.

**4. [story][map] Luật 4 chỉ đạt nhờ khai “phòng đổi trạng thái” không có trong truyện.** `check_map.py` xóa bộ đếm mỗi khi một bước liệt phòng vào `changes`, và tính trên đường ngắn nhất chứ không trên đường kịch bản ghi. Tính trên đường kịch bản, chỉ nhận thay đổi có tả:

| Chương | Phòng đi quá 2 lần |
|---|---|
| Ch.2 | g_back_w 3 |
| Ch.5 | a_mai_giua 4, u_tomb 4, a_mai_tay 3, g_hien 3 |

Khai báo không thấy trong kịch bản, ví dụ: `chusa` (g_grave, g_rear, g_back_e, b_giua, m_giua), `visitor` (b_dong, g_back_e, g_back_w), `graves` (g_back_e), `ring3` (b_ta, g_back_w, g_back_e, g_rear), `draft` (g_back_e), `key` (m_ta, g_hien), `stands` (g_hien_e), `out2` (m_huu, u_tomb, a_mai_giua), `out1` (u_tomb). Danh sách “có tả” là phán đoán của người duyệt, nằm trong biến `SUP` của script.
Sửa: [story] tả một thay đổi nhìn thấy được cho đúng 5 phòng trong bảng (ví dụ sau mỗi vòng tắt, rễ rút làm Huyệt đổi dạng, ván mái gãy thêm; guốc sau lưng ở g_back_w đổi thành dấu chân ướt sau lời Khải); [map] xóa các khai báo còn lại.

### Vừa

**5. [story][map] Đoạn dập nến không bị ép đi đường huyệt, mái, rễ.** Kịch bản: “Cửa đã sập nên phải đi bằng huyệt, xà mái và đường rễ”. `ring5` chỉ niêm các cửa phía hiên và L30. Các cửa sau (L36, L39, L35, L40, L41, L44) vẫn mở, nên đường ngắn nhất m_dong → m_w đi b_dong → g_back_e → g_back_w → b_w, không qua huyệt.
Sửa: [map] niêm thêm các cửa buồng sau khi thắp vòng 5; hoặc [story] viết lại câu trên và bảng dập nến cho phép đi ngõ hậu.

**6. [map] map.json không ghi điều kiện của bước.** `ring1` chỉ cần Băng 1 (không cần `rice`), `ring2` chỉ cần Băng 2 (không cần `weave`), `ring3` không cần `flee`, `ring4` không cần `screens`, `out4` đến `out1` không cần bước trước, `dawn` không cần gì. Cho người chơi làm tự do theo đúng map.json, cả 250/250 lượt chạy thử tới được rạng đông mà bỏ qua gần hết Ch.2 trở đi. `check_map.py` luôn làm bước theo đúng thứ tự trong danh sách nên không bao giờ thấy điều này.
Sửa: thêm `needs` nối chuỗi (mỗi vòng nến cần câu đố của chương và vòng trước; dập 4 cần dập 5, cứ thế; `dawn` cần `powder_done`).
Khi bắt làm đúng thứ tự bắt buộc và đi lang thang ngẫu nhiên: 250 lượt không kẹt. Đây là chạy thử ngẫu nhiên, không phải duyệt hết mọi trạng thái.

**7. [story][map] Cửa và đường có trên bản đồ mà truyện không nói, hoặc nói khác.**
- L106 u_tomb ↔ g_yard (lưới sắt đáy giếng): kịch bản không nhắc. Sửa: tả trong u_tomb, hoặc xóa.
- L88 a_mai_tay → g_kyard (rơi một chiều): không nhắc. Sửa: tả hoặc xóa.
- L45 b_dong ↔ g_alleyE (mở ở vòng 2): không có trong bảng “Nhà mở ra”. Sửa: thêm hoặc xóa.
- L12 g_hien ↔ g_hien_e: bản đồ cho Chìa Trung Đường mở đống ngói sập; kịch bản chỉ nói hiên bị cắt. Sửa: đổi thành cổng gỗ có ổ khóa, hoặc xóa liên kết.
- L16 (g_mill): truyện nói phải hãm cối mới nhấc được then, map không có `requires`. Sửa: thêm cờ từ bước `brake`.
- g_alleyE: truyện là “Dải vải tang vắt tường”, map là “Dải vải đỏ”. Sửa [map] theo truyện.

**8. [story][map] Màu huyết dụ và đỏ thẫm lọt ra ngoài áo Quỷ Trùng.**
- [map] g_dye `landmark`: “Vải đỏ thẫm treo”; đỏ thẫm chính là huyết dụ theo định nghĩa ở mục 2. Đổi thành “Vải chàm treo”.
- [map] g_alleyE: “Dải vải đỏ” đổi thành “Dải vải tang trắng”.
- [story] g_dye: “vệt huyết dụ khô hình vạt áo” trên đáy chum vi phạm câu “chỉ xuất hiện trên áo”. Đổi thành vệt thuốc nhuộm đã đen, hoặc nới luật màu thành “áo ấy và dấu nó để lại”.

### Nhẹ

**9. [story] Lệch băng 3.** Băng 3: vòng 1 “tưởng gỗ co”, vòng 3 mới có người gõ trong cột. Kịch bản cho gõ ba tiếng ngay vòng 1 (bảng “Nhà mở ra” và ban Táo).
Sửa: vòng 1 chỉ là tiếng gỗ co răng rắc, để tiếng gõ cho vòng 3.

**10. [story] Mất mắt xích năm 1936.** Cốt truyện gốc: Tín tự xuống huyệt năm 1936 và khắc cách giải lên mảnh gỗ. Bản 4 không nói ai khắc mảnh gỗ, ai nằm ở mộ 1936.
Sửa: thêm một câu ở m_huu hoặc g_grave.

**11. [story] Gói thuốc dư bị bỏ qua thì lấy lại thế nào.** Truyện nói vật tùy chọn còn nhặt lại được, nhưng Sinh địa đã dùng để sắc.
Sửa: tả phần thuốc thừa còn trên cân ở m_ta.

## Đã kiểm, không thấy lỗi
- Mã phòng trong truyện và bản đồ trùng nhau đủ 39.
- Đường đi của cả sáu chương đi được trên bản đồ, khóa mở đúng lúc.
- Thứ tự ba cú lật, năm vòng nến, điều kiện bốn kết thúc, chỗ nhặt năm băng khớp cốt truyện gốc.
- Lời Khải qua cửa phát sau băng 2.

Chạy lại: `python vong-1-kiem.py` (thêm `--theo-map` để so cách tính của map: khi đó luật 4 lại đạt).
