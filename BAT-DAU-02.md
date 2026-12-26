# Ngũ Gian Âm Trạch · Bản chơi 02

Một lá thư đưa Đặng Nhật Minh về nhà thờ họ vào rằm tháng Bảy. Mỗi vòng nến thắp lên mở một cánh cửa. Dưới chân Cột Trấn, một chốt khóa cũng vừa bật ra.

## Mở trò chơi

1. Nếu nhận tệp ZIP, giải nén toàn bộ vào một thư mục trước khi chơi.
2. Trên Windows, bấm đúp [Choi-Ngu-Gian-02.cmd](Choi-Ngu-Gian-02.cmd). Máy này đã có Python 3 và Chrome. Trên máy khác, cần Python 3 cùng một trình duyệt hỗ trợ WebGL 2. Không cần cài Blender hay Node để chơi.
3. Giữ cửa sổ máy chủ mở trong lúc chơi. Bản chạy dùng địa chỉ [127.0.0.1:8766/game02/](http://127.0.0.1:8766/game02/) khi cổng đó khả dụng. Nếu có ứng dụng khác giữ cổng, trình mở sẽ tìm cổng kế tiếp. Tắt bằng Ctrl+C trong cửa sổ máy chủ.

Chọn **Bắt đầu**, sau đó **Vào sân**. Di chuyển đến bàn cúng phủ vải đỏ. Nhấn **E** khi thấy lời nhắc. Muốn đi thẳng đến bàn, nhấn **H**. Trò chơi tự dừng trước vật. Nhấn **E** lần nữa khi cần dùng thang hoặc chuyển tầng.

Để xem ba nguyên mẫu cạnh mô hình thật trong game, chọn **Tư liệu → Phòng tạo hình 3D**. Có thể chọn cả 14 nhân vật, kéo xoay, chuyển giữa toàn thân và cận mặt, chọn tư thế đứng, bước hoặc cử chỉ. Bản 02 có ô lưu riêng, không ghi đè tiến trình bản 01.

## Điều khiển trên PC

| Phím | Thao tác |
|---|---|
| W A S D, Shift | Đi, giữ Shift để chạy |
| Kéo chuột, phím mũi tên | Nhìn quanh. Bấm vào cảnh để khóa chuột, Esc để nhả |
| E, H | Tương tác, tự đi tới dấu vàng. H lần nữa hoặc tự đi để dừng |
| M, J | Mở sơ đồ hoặc sổ tay. Xem túi đồ, nhật ký và năm băng |
| F, C, G | Châm hoặc tắt đèn, đi khom, dùng gương đồng quan sát phía sau |
| X, B | Nấp gần vật che, giữ then gần cửa hiên khi bị truy đuổi |
| R, I, V | Nhặt tiếp tế, cắm hương, đứng yên dùng ngải |
| Esc | Rời cảnh cận, tạm dừng, lưu và về màn hình chính |

**Tùy chỉnh** có chế độ cốt truyện giúp tránh bị bắt. Có thể tắt yêu cầu giữ phím, đổi giữa WASD và ZQSD, chỉnh độ sáng, âm lượng, nhịp máy và chỉ đường. Có nút cảm ứng, nhưng bản này ưu tiên PC.

**Bản lưu** nằm trong trình duyệt theo địa chỉ và cổng. Dùng lại đúng trình duyệt, hồ sơ và cổng để tiếp tục. Mở **Túi đồ** trước khi xuống Huyết Huyệt để quay lại tìm món đã bỏ qua. Sau một kết thúc, mục **Chọn chương** mở ra. Chọn chương mới bắt đầu với các vật của chương trước.

## Dựng hình và kiểm tra

- [Ba cảnh chân dung Cycles](game02/characters/DienAnh-02.blend) có camera toàn thân và cận mặt riêng. Chọn cảnh ở góc phải cửa sổ Blender. Tệp này được dựng từ ba GLB của bản chơi.

- [Kết quả thực hiện và đánh giá](game02/reports/ban-02.md) có tiết lộ nội dung truyện.
- [Nhân vật Blender](game02/characters/Cast.blend) gồm 14 bộ xương. [Mâm ngũ hành](game02/ritual/Mam-Ngu-Hanh.blend) là tệp riêng. [Hướng dẫn nhân vật](game02/reports/nhan-vat-02.md) có lệnh tái dựng.
- [Skill](.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md), [bộ ảnh tham chiếu](game02/reports/references.jpg) và [phòng duyệt](http://127.0.0.1:8766/storyboard/) cho phép đối chiếu thiết kế.
- Mã chạy nằm trong [game02](game02). Các tệp GLB mới nằm trong [game02/characters](game02/characters). Các GLB gốc được giữ nguyên tại [exports](exports).
- Thư viện Three.js r170, Cormorant Garamond và Be Vietnam Pro kèm giấy phép trong thư mục game02. Âm thanh môi trường tạo bằng Web Audio. Băng được trình bày bằng lời thoại gốc và phụ đề, có tùy chọn đọc nếu trình duyệt có giọng Việt cục bộ.

## Chạy lại kiểm thử

Từ gốc dự án với Node 22 trở lên, chạy lần lượt các lệnh sau.

```powershell
node storyboard/check.mjs
node game02/tools/verify.mjs
node game02/environment/paths.mjs
node game02/environment/simulate.mjs
py -3 game02/characters/verify.py
```

Kiểm thử giao diện cần Chrome, playwright-core 1.52 và máy chủ ở cổng 8766. Khi playwright-core có sẵn trong đường dẫn module của Node, chạy `node game02/tools/smoke.cjs`, `node game02/tools/playtest.cjs` và `node game02/tools/memory.cjs`. Kiểm thử chạy trên hồ sơ tạm. Lệnh `py -3 game02/tools/package.py` tạo lại ZIP ở thư mục cha.
