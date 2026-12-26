# Thay đổi bản đồ V2 (BẢN CHỐT, đã qua check_map.py)

39 phòng, mã giữ nguyên. Nguồn chuẩn: map.json. Kịch bản đi theo đúng lộ trình ở cuối file.

## Bước bỏ / đổi
- Bỏ: `fire`, `reflection` (soi lại giếng; đưa ý này vào cảnh rạng đông), `tally`. Bỏ vật "Dầu".
- `hide` (mới, g_servant): nấp dưới phản khi chú Khải vào, nghe điện thoại; chú đặt chìa Buồng Phạt xuống.
- `herbbook` (a_herb): đối chiếu sách vẽ rồi nhìn từ cửa gác xuống chỉ ra luống Sinh địa; `herb` chỉ còn hái.
- `flee` (1906, g_herb): xong là Minh TỈNH LẠI ở Gian Tả, không đi bộ về.
- `visitor` (chú Khải nói qua cửa): xuống CUỐI Chương 2, sau khi dệt chữ Oan, trước vòng 2.
- `powder` cần "Gói thuốc dư". Vòng 5 an toàn cần đủ: trâm, mật thư, toa, gói dư, mảnh khắc, bài vị, mực, 5 băng. Thiếu thì ra kết thúc khác (không kẹt).
- Bước bắt buộc nối chuỗi bằng `needs`: không thể làm nhảy cóc.

## Cửa đổi (truyện phải cho người chơi THẤY)
- L72 nắp gác Chái Đông: sập khi mở hộp trang điểm; mở lại khi thắp vòng 5.
- L89 ván đầu hồi (Gác Mái Gian Thờ - Gác Xép): sập sau khi dập vòng 2.
- L17 (Sân Bếp - Bếp Cỗ): bị chèn khi Minh đang dưới hầm (sau `red`) -> về bằng Sân Vại, Ngõ Tây.
- L49 (Ngõ Hậu Tây - Vườn Thuốc): giàn đổ khi Minh trên Gác Thuốc (sau `herbbook`).
- L23 (Ngõ Tây - Ngõ Hậu Tây): mở ở vòng 2.
- L45 (Buồng Cưới - Ngõ Đông): then sập sau khi thắp nhang ba mộ.
- L60b cửa hông Nhà Nhuộm: then cài phía Ngõ Đông (đường tắt Ch.3). Bỏ L60, L12, L106.
- L71 lỗ trút thóc: chỉ mở sau khi lấy thừng. L16 then Nhà Xay: phải hãm cối trước.
- Cửa sau Gian Hữu vẫn sập khi lấy băng 4.
- L39 (Chái Đông - Buồng Cưới): cửa SẬP ngay sau lời chú Khải (`visitor`), mở lại khi thắp vòng 2. Kịch bản PHẢI tả cửa đóng: lúc đó chỉ còn thắp nến.
- L28 (Gian Hữu - Hiên Đông): chốt ngoài sập khi ghép xong bóng chữ (`screens`), giữ nguyên tới sáng; muốn quay lại Gian Hữu đi thang gác mái hoặc từ Huyệt.
- Bỏ L88 (lỗ rơi từ Gác Mái Tây xuống Sân Bếp).

## Thay đổi trạng thái được tính (kịch bản BẮT BUỘC phải tả đủ 6 điều)
- sau `lantern`, g_yard: Giàn mướp đổ sập ngang sân, cổng tre lộ ra phía bờ ao.
- sau `box`, m_dong: Nắp gác xép sập xuống, khung cửi tự chạy, hồn Lụa đứng giữa buồng.
- sau `ring5`, m_giua: Năm ngọn nến đứng thẳng, mọi cửa gian đóng sập.
- sau `ring5`, u_tomb: Rễ cột đội thành bậc leo lên Gian Thờ.
- sau `ring5`, a_mai_tay: Rễ cột xuyên thủng sàn gác, ván gãy thành lối hẹp.
- sau `ring5`, a_mai_giua: Rễ cột xuyên thủng sàn gác, chuông gió đứt rơi.

## Màu, cảnh nhìn, vật cản
- Nhà Nhuộm "vải chàm treo", Ngõ Đông "dải vải tang trắng". Huyết dụ chỉ ở áo Quỷ Trùng.
- Nhìn xuống chỉ được: a_mai_giua thấy m_giua, m_huu; a_mai_tay thấy m_ta, m_w; a_loft thấy m_dong; a_herb thấy g_herb; a_dye thấy g_dye. Cảnh "Trên đầu cả nhà" trải qua hai gác mái; không tả khung cửi từ mái.
- 31 vật cản (khối nâu trên mặt bằng), ví dụ giàn nong, sào vải, cột trói, kệ tiểu.

## Ưu tiên dựng
- **Bắt buộc dựng trước:** Năm gian, buồng trong, ngõ hậu; Sân giếng, bếp, kho; Hầm bếp và Huyệt; Cửa/then/khóa; Năm vòng nến và bốn kết thúc.
- **Dựng sau:** Gác Phơi Vải (rừng vải); Vườn Thuốc và cuộc đuổi Thầy Bảy; Hầm cốt và Từ Đường; Khu gia nhân.
- **Cắt được nếu thiếu người:** Đuổi Quỷ Trùng trên xà mái (thay bằng tiếng móng); Nhìn từ gác xuống (thay bằng khe ván một góc); Bóng chữ động (thay bằng hai ảnh bóng đổi chỗ).

## Lộ trình thật (đường ngắn nhất; "~phòng" = tỉnh lại ở đó)
```
Mở đầu
  nay : g_yard -> g_tank -> g_pond -> g_yard -> g_pomelo -> g_yard -> g_hien
Ch.1
  nay : g_hien -> m_w -> g_kyard -> a_granary -> g_mill -> g_tank -> g_yard -> g_hien -> m_w -> b_w
  1906: b_w -> m_w -> g_kyard -> g_feast -> g_kyard -> m_w -> b_w
  nay : b_w -> m_w
Ch.2
  nay : m_w -> b_w -> g_back_w -> g_rear -> g_dye -> a_dye -> a_loft -> m_dong -> a_loft -> m_dong -> b_dong -> g_back_e -> g_back_w -> b_w -> m_w -> u_kcellar -> u_rice -> g_feast -> g_alleyW -> g_herb -> g_rear -> g_back_e -> b_dong -> m_dong
Ch.3
  nay : m_dong -> b_dong -> g_alleyE -> g_grave -> g_alleyE -> g_dye -> g_rear -> g_back_w -> b_ta -> m_ta
  1906: m_ta -> b_ta
  nay : b_ta -> g_back_w -> g_herb -> a_herb -> g_herb -> g_rear -> g_back_w -> b_ta -> m_ta
  1906: m_ta -> b_ta -> g_back_w -> g_rear -> g_herb -> ~m_ta
Ch.4
  nay : m_ta -> b_ta -> g_back_w -> g_back_e -> b_giua -> g_back_e -> m_huu
  nay : m_huu -> g_hien_e -> g_alleyE -> g_servant -> g_punish -> g_alleyE -> g_hien_e -> m_huu -> a_mai_giua -> a_mai_tay -> a_mai_giua
Ch.5
  nay : a_mai_giua -> a_mai_tay -> m_ta -> g_hien -> m_giua -> u_tomb -> u_crypt -> g_shrine -> g_grave -> g_rear -> g_back_e -> b_giua -> m_giua -> u_tomb -> m_huu -> a_mai_giua -> a_mai_tay -> m_ta -> a_mai_tay -> a_mai_giua -> a_loft -> m_dong -> b_dong -> g_back_e -> g_back_w -> b_w -> m_w -> u_kcellar -> u_tomb -> m_giua -> g_hien -> g_yard
```
