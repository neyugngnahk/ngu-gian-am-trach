# Vòng duyệt 2: khớp bản đồ và kịch bản

Cách kiểm: script riêng `vong-2-kiem.py`, không dùng `check_map.py`; duyệt hết trạng thái (phòng, bước đã làm, then đã mở). Chưa đối chiếu `kich-ban.docx` và ảnh PNG.

## Luật cứng

| Luật | Kết quả | Ghi chú |
|---|---|---|
| 1. 34–42 không gian, tối đa 6 hành lang | Đạt | 39 và 6 |
| 2. Phòng nào cũng có việc bắt buộc và truyện riêng | Đạt | |
| 3. Không phòng ngoài lộ trình bắt buộc | Đạt | Theo đường đi ghi trong kịch bản |
| 4. Vòng, đường tắt, đổi tầng, không đi quá 2 lần | Đạt | Đo trên đường kịch bản; 6 thay đổi trạng thái đều được tả trong truyện |
| 5. Không kẹt, đủ 4 kết thúc | Đạt | 10.009 trạng thái, không kẹt |
| 6. Truyện và bản đồ khớp tuyệt đối | **Chưa đạt** | Lỗi 1–3 |
| 7. Dập nến tối đa 320 m | Đạt | Khoảng 158 m (chưa tính vòng tránh vật cản; check_map tính có vật cản: 154 m theo đường ngắn nhất) |
| Màu huyết dụ để riêng | Đạt | Chỉ còn áo liệm và Quỷ Trùng. Các vật “đỏ” còn lại phải dựng đỏ tươi, không đỏ thẫm |

Lỗi vòng 1 đã sửa, trừ cửa L88 (lỗi 2).

## Lỗi còn lại

### Vừa

**1. [map] Vòng nến 4: truyện nói cửa trước bị chốt ngoài, bản đồ không niêm L28.** Trên bản đồ, người chơi mở L28 từ trong ra Hiên Đông bất cứ lúc nào, nên lý do “buộc phải châm” mất.
Sửa: L28 đổi `sealed_by` thành `"did:screens"`, giữ `unsealed_by: "powder_done"` (vẫn niêm qua vòng 5); đổi chữ `lock` thành “chốt ngoài sập”. Đã thử trên bản sao: không kẹt, `check_map.py` vẫn ĐẠT.
**[story]** thêm một câu: chốt ngoài giữ nguyên tới sáng, muốn quay lại Gian Hữu phải đi thang gác mái hoặc từ Huyệt.

### Nhẹ

**2. [map] L88 (rơi từ Gác Mái Tây xuống Sân Bếp) không có trong truyện.** Xóa liên kết; đã thử, vẫn ĐẠT.

**3. [map] Chữ cũ còn sót trong map.json.**
- `g_back_w.story`: “Chum gạo cạy rồi bị đóng lại…” (truyện đã bỏ). Đổi thành “Tiếng guốc đi sau lưng rồi dừng”.
- `u_tomb.purpose`: “ngách cống giếng” (L106 đã bỏ). Xóa cụm này.
- `steps.out1.action` và `m_w.required`: “Xuống Huyệt, qua hầm rễ, lên bếp dập vòng 1”. Truyện và đường đi là “qua buồng cưới, ngõ hậu, Buồng Thóc”.
- `m_dong.story`: “áo trẻ sơ sinh may dở” nằm ở a_loft trong truyện. Bỏ khỏi m_dong.

**4. [story] hoặc [map] Vòng nến 2: “chỉ còn một việc làm được: thắp” chưa đúng.** Sau lời Khải, người chơi vẫn đi ra được qua buồng cưới (L39, L44).
Sửa một trong hai: [map] thêm cho L39 `sealed_by: "did:visitor"`, `unsealed_by: "ring2"` và [story] tả cửa buồng cưới sập (đã thử, không kẹt); hoặc [story] bỏ câu “chỉ còn một việc làm được”.

Chạy lại: `python vong-2-kiem.py`
