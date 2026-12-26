# Thay đổi bản đồ V3 (đã qua check_map.py)

Đọc cùng THAY-DOI-V2.md. Chỗ nào khác nhau thì theo file này. Chữ trong ngoặc là mã phòng.

## Bước mới
- `grave3`, BẮT BUỘC, Chương 5, ở Vườn Mộ Tổ (g_grave): sau khi lấy mực chu sa (`chusa`), trước khi về hương án (`choice`). Cần Trâm của Mận. Việc làm: cạo rêu mộ thứ ba bằng trâm, đọc năm và chữ khắc của bố. Không làm thì không chọn được kết thúc. Trên đường đi, từ Từ Đường ra là gặp luôn, không phải đi thêm.

## Hai cảnh nhốt (truyện phải tả cho đúng)
- Chương 2, ngay sau lời chú Khải (`visitor`) ở Gian Chái Đông (m_dong): ba lối cùng đóng. Cửa sang Buồng Cưới Trong sập (L39); then từ Buồng Cưới Trong ra Ngõ Hậu Đông sập cứng (L44, mới); nắp gác đã sập từ trước (L72). Hiên thì bị cài ngoài. Tất cả mở lại khi thắp vòng 2 (riêng nắp gác mở khi thắp vòng 5). Lúc này đúng là chỉ còn thắp nến.
- Chương 4, sau khi ghép xong bóng chữ (`screens`) ở Gian Hữu (m_huu): một thanh ngang hạ xuống từ phía ngoài cửa hiên (L28). Cửa sau đã sập từ lúc lấy băng 4; thang gác chỉ hạ khi thắp vòng 4. Thanh ngang giữ nguyên tới sáng, không mở lại ở vòng 4: muốn quay lại Gian Hữu thì đi thang gác mái hoặc từ Huyệt. (Đề xuất của người duyệt "mở lại khi thắp vòng 4" không được dùng, để khớp bản vá trước.)

## Vật cản có tên (xếp so le, có khúc chữ L)
- Sân Giếng và Cổng (g_yard): giếng đá ong, chậu cảnh đổ, bình phong gạch đổ, đống ngói cổng.
- Vườn Bưởi, Chuồng Trâu và Lũy Tre (g_pomelo): rặng tre đổ, máng trâu và rơm.
- Gian Hữu - Buồng Giam (m_huu): bình phong.
- Sân Sau (g_rear): gốc đa cụt.
- Vườn Thuốc và Sân Phơi (g_herb): giàn nong ngải, giàn nong lá ngón, giàn nong sinh địa.
- Ngõ Đông (g_alleyE): rào tre.
- Nhà Ngang Gia Nhân (g_servant): phản xếp tầng, hòm quần áo.
- Buồng Phạt (g_punish): hàng cột trói, giá gông, đống cùm gãy.
- Ngõ Tây (g_alleyW): gạch đổ.
- Sân Bếp và Kho Thóc (g_kyard): giàn củi, dãy bồ thóc.
- Gác Phơi Vải (a_dye): sào vải chàm, sào vải mộc, sào vải tang, sào áo cũ.
- Đường Hầm và Hầm Cốt (u_crypt): kệ tiểu sành.

Mặt bằng nay ghi tên vật cản và đánh sao vàng ở vị trí mốc nhìn của từng phòng.

## Bảng cắt giảm (thay cho bảng cũ; phòng nào cũng nằm trên đường bắt buộc nên không cắt phòng)
| Hệ thống phải lập trình | Bản đầy đủ | Phương án rẻ |
|---|---|---|
| Kẻ đuổi (Lão Quản Gia, Thầy Bảy, Quỷ Trùng) | AI tuần tra, nghe tiếng, rượt | Đi theo đường vẽ sẵn; thấy người chơi trong tầm thì tải lại |
| Oán hồn Lụa (chỉ đi khi không bị nhìn) | Kiểm tra hướng nhìn liên tục | Đổi chỗ đứng mỗi khi người chơi quay đi, ở vài điểm đặt sẵn |
| Bóng chữ trên bình phong | Bóng đổ thật ghép nét | Ba ảnh nét chữ hiện trên bình phong, xoay đúng thì ghép |
| Tời kéo nắp chum | Dây vật lý | Hoạt cảnh dựng sẵn khi buộc đủ hai quai |
| Khung cửi | Dệt từng sợi | Năm nút chọn trái hoặc phải, sai thì làm lại |
| Năm kiểu dập nến | Mỗi vòng một cách chơi riêng | Cùng thao tác dập, khác nhau ở một âm thanh và một bóng người giúp |
| Nhìn từ gác xuống | Thấy cả gian bên dưới | Khe ván hẹp chỉ thấy một góc dựng sẵn |

**Thứ tự làm bản chơi thử** (bản chơi thử: dựng bằng khối đơn giản để đi thử trước khi làm đẹp):
- 1. Khối thô Mở đầu và Chương 1, thử cửa, then, đường đi
- 2. Chương 2 với cách đuổi rẻ
- 3. Chương 3 và 4
- 4. Chương 5 và bốn kết thúc
- 5. Nâng từng hệ thống từ bản rẻ lên bản đầy đủ nếu còn sức

## Lộ trình thật theo tên phòng

### Mở đầu
- Hiện tại:
  - Sân Giếng và Cổng (g_yard) → Sân Bể Mưa và Vườn Cau (g_tank) → Bờ Ao Sen (g_pond) → Sân Giếng và Cổng (g_yard) → Vườn Bưởi, Chuồng Trâu và Lũy Tre (g_pomelo) → Sân Giếng và Cổng (g_yard)
  - Sân Giếng và Cổng (g_yard) → Hiên Tây (g_hien)

### Ch.1
- Hiện tại:
  - Hiên Tây (g_hien) → Gian Chái Tây - Bếp (m_w) → Sân Bếp và Kho Thóc (g_kyard) → Gác Kho Thóc (a_granary) → Nhà Xay và Chuồng Lợn (g_mill) → Sân Bể Mưa và Vườn Cau (g_tank)
  - Sân Bể Mưa và Vườn Cau (g_tank) → Sân Giếng và Cổng (g_yard) → Hiên Tây (g_hien) → Gian Chái Tây - Bếp (m_w) → Buồng Thóc Nếp (b_w)
- Ký ức 1906:
  - Buồng Thóc Nếp (b_w) → Gian Chái Tây - Bếp (m_w) → Sân Bếp và Kho Thóc (g_kyard) → Bếp Cỗ và Sân Vại Tương (g_feast) → Sân Bếp và Kho Thóc (g_kyard) → Gian Chái Tây - Bếp (m_w)
  - Gian Chái Tây - Bếp (m_w) → Buồng Thóc Nếp (b_w)
- Hiện tại:
  - Buồng Thóc Nếp (b_w) → Gian Chái Tây - Bếp (m_w)

### Ch.2
- Hiện tại:
  - Gian Chái Tây - Bếp (m_w) → Buồng Thóc Nếp (b_w) → Ngõ Hậu Tây (g_back_w) → Sân Sau (g_rear) → Nhà Nhuộm (g_dye) → Gác Phơi Vải (a_dye)
  - Gác Phơi Vải (a_dye) → Gác Xép Hồi Môn (a_loft) → Gian Chái Đông - Buồng Thêu (m_dong) → Gác Xép Hồi Môn (a_loft) → Gian Chái Đông - Buồng Thêu (m_dong) → Buồng Cưới Trong (b_dong)
  - Buồng Cưới Trong (b_dong) → Ngõ Hậu Đông (g_back_e) → Ngõ Hậu Tây (g_back_w) → Buồng Thóc Nếp (b_w) → Gian Chái Tây - Bếp (m_w) → Hầm Bếp và Hầm Rễ (u_kcellar)
  - Hầm Bếp và Hầm Rễ (u_kcellar) → Hầm Thóc và Hầm Vại (u_rice) → Bếp Cỗ và Sân Vại Tương (g_feast) → Ngõ Tây (g_alleyW) → Vườn Thuốc và Sân Phơi (g_herb) → Sân Sau (g_rear)
  - Sân Sau (g_rear) → Ngõ Hậu Đông (g_back_e) → Buồng Cưới Trong (b_dong) → Gian Chái Đông - Buồng Thêu (m_dong)

### Ch.3
- Hiện tại:
  - Gian Chái Đông - Buồng Thêu (m_dong) → Buồng Cưới Trong (b_dong) → Ngõ Đông (g_alleyE) → Vườn Mộ Tổ (g_grave) → Ngõ Đông (g_alleyE) → Nhà Nhuộm (g_dye)
  - Nhà Nhuộm (g_dye) → Sân Sau (g_rear) → Ngõ Hậu Tây (g_back_w) → Buồng Sách Thuốc (b_ta) → Gian Tả - Sắc Thuốc (m_ta)
- Ký ức 1906:
  - Gian Tả - Sắc Thuốc (m_ta) → Buồng Sách Thuốc (b_ta)
- Hiện tại:
  - Buồng Sách Thuốc (b_ta) → Ngõ Hậu Tây (g_back_w) → Vườn Thuốc và Sân Phơi (g_herb) → Gác Thuốc (a_herb) → Vườn Thuốc và Sân Phơi (g_herb) → Ngõ Tây (g_alleyW)
  - Ngõ Tây (g_alleyW) → Ngõ Hậu Tây (g_back_w) → Buồng Sách Thuốc (b_ta) → Gian Tả - Sắc Thuốc (m_ta)
- Ký ức 1906:
  - Gian Tả - Sắc Thuốc (m_ta) → Buồng Sách Thuốc (b_ta) → Ngõ Hậu Tây (g_back_w) → Ngõ Tây (g_alleyW) → Vườn Thuốc và Sân Phơi (g_herb) → tỉnh lại ở Gian Tả - Sắc Thuốc (m_ta)

### Ch.4
- Hiện tại:
  - Gian Tả - Sắc Thuốc (m_ta) → Buồng Sách Thuốc (b_ta) → Ngõ Hậu Tây (g_back_w) → Ngõ Hậu Đông (g_back_e) → Hậu Tẩm (b_giua) → Ngõ Hậu Đông (g_back_e)
  - Ngõ Hậu Đông (g_back_e) → Gian Hữu - Buồng Giam (m_huu)
- Hiện tại:
  - Gian Hữu - Buồng Giam (m_huu) → Hiên Đông (g_hien_e) → Ngõ Đông (g_alleyE) → Nhà Ngang Gia Nhân (g_servant) → Buồng Phạt (g_punish) → Ngõ Đông (g_alleyE)
  - Ngõ Đông (g_alleyE) → Hiên Đông (g_hien_e) → Gian Hữu - Buồng Giam (m_huu) → Gác Mái Gian Thờ (a_mai_giua) → Gác Mái Tây (a_mai_tay) → Gác Mái Gian Thờ (a_mai_giua)

### Ch.5
- Hiện tại:
  - Gác Mái Gian Thờ (a_mai_giua) → Gác Mái Tây (a_mai_tay) → Gian Tả - Sắc Thuốc (m_ta) → Hiên Tây (g_hien) → Gian Giữa - Gian Thờ (m_giua) → Huyết Huyệt (u_tomb)
  - Huyết Huyệt (u_tomb) → Đường Hầm và Hầm Cốt (u_crypt) → Từ Đường (g_shrine) → Vườn Mộ Tổ (g_grave) → Sân Sau (g_rear) → Ngõ Hậu Đông (g_back_e)
  - Ngõ Hậu Đông (g_back_e) → Hậu Tẩm (b_giua) → Gian Giữa - Gian Thờ (m_giua) → Huyết Huyệt (u_tomb) → Gian Hữu - Buồng Giam (m_huu) → Gác Mái Gian Thờ (a_mai_giua)
  - Gác Mái Gian Thờ (a_mai_giua) → Gác Mái Tây (a_mai_tay) → Gian Tả - Sắc Thuốc (m_ta) → Gác Mái Tây (a_mai_tay) → Gác Mái Gian Thờ (a_mai_giua) → Gác Xép Hồi Môn (a_loft)
  - Gác Xép Hồi Môn (a_loft) → Gian Chái Đông - Buồng Thêu (m_dong) → Buồng Cưới Trong (b_dong) → Ngõ Hậu Đông (g_back_e) → Ngõ Hậu Tây (g_back_w) → Buồng Thóc Nếp (b_w)
  - Buồng Thóc Nếp (b_w) → Gian Chái Tây - Bếp (m_w) → Hầm Bếp và Hầm Rễ (u_kcellar) → Huyết Huyệt (u_tomb) → Gian Giữa - Gian Thờ (m_giua) → Hiên Tây (g_hien)
  - Hiên Tây (g_hien) → Sân Giếng và Cổng (g_yard)
