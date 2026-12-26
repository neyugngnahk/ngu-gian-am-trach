# Ngũ Gian Âm Trạch — Thiết Kế Cốt Truyện, Kiến Trúc & Nhân Vật 3D

Kho lưu trữ tài liệu thiết kế cốt truyện bản 2, hệ thống 14 mô hình nhân vật 3D, gameplay và gói kiến trúc 3D chuẩn góc nhìn thứ nhất (FPS Greybox+) cho dự án game kinh dị tâm linh dân gian **Ngũ Gian Âm Trạch**.

## 1. Cấu Trúc Thư Mục

```text
.
├── NguGianAmTrach_Architecture.blend                 # Kiến trúc Blender 5.3 (1.056 meshes, 8 Collections, 26 PBR)
├── NguGianAmTrach_Characters.blend                   # Hệ thống 14 nhân vật Blender 5.3 (15 Collections, thước 0,5–2,3 m)
├── exports/
│   ├── NguGianAmTrach_FullHouse.glb                  # Mô hình 3D tổng thể nhà 5 gian + sân + 2 hầm + gác mái (glTF 2.0)
│   ├── NguGianAmTrach_ModularKit.glb                 # Bộ mẫu kiến trúc modular tách rời (cột, cửa bức bàn, vách, ngói)
│   ├── NguGianAmTrach_Characters_3D_Pack.zip         # Gói đóng gói trọn bộ 14 nhân vật (.blend + 15 .glb + renders + HTML + scripts)
│   └── characters/
│       ├── 00_NguGianAmTrach_All14Characters_Lineup.glb  # Đội hình tổng thể 14 nhân vật 3D
│       └── 01_DangNhatMinh.glb ... 14_LaoQuanGia.glb     # 14 file glTF 2.0 tách riêng từng nhân vật (pivot tại gốc 0,0,0)
├── renders_v2/                                       # 12 góc render kiến trúc 3D (Ngoại thất, Mặt bằng, Gác Mái, FPS 5 gian, 2 Hầm)
├── renders_characters/                               # 35 ảnh render kiểm duyệt nhân vật (Đội hình, Bóng đen, Song sinh, 14 Solo & Cận mặt)
├── scripts/characters/                               # Mã nguồn Python dựng & xuất 14 nhân vật 3D trên Blender 5.3
├── thiet-ke-ngugian-3d.html                          # Giao diện HTML xem kiến trúc 3D & góc nhìn FPS từng gian
├── thiet-ke-nhan-vat-3d.html                         # Giao diện HTML xoay 3D tương tác 360° kiểm duyệt 14 nhân vật
├── cot-truyen-v2.docx                                # Cốt truyện bản 2 (3 dòng thời gian 1906–1996–2026, 4 kết thúc)
├── cot-truyen-v2-xem-nhanh.html                      # Sơ đồ trực quan cốt truyện, twist và quan hệ nhân vật
├── cot-truyen-v2.drawio                              # File sơ đồ gốc Draw.io
├── thiet-ke-can-nha.docx                             # Tài liệu thiết kế mặt bằng 3 cao độ & danh sách 45 đạo cụ
├── thoai-5-cuon-bang.docx                            # Kịch bản thoại 5 cuộn băng của Đặng Quốc Hưng (1996)
├── toi-uu-gameplay.docx                              # Tài liệu tối ưu gameplay & giải đố
├── thiet-ke-nhan-vat.docx                            # Hồ sơ thiết kế nhân vật (bản chốt)
├── ho-so-concept-nhan-vat.docx                       # Hồ sơ concept art nhân vật (bảng màu HEX, chiều cao, silhouette)
└── danh-gia-GDD-Ngu-Gian-Am-Trach.html               # Đánh giá và rà soát GDD gốc
```

## 2. Thông Số Kiến Trúc 3D (Tỷ Lệ FPS Greybox+)

- **Tổng khuôn viên:** `20,0 m` (ngang Tây → Đông) × `19,5 m` (lòng nhà `7,5 m` + hiên `2,0 m` + Sân Giếng `10,0 m`)
- **5 Gian (Tây → Đông):** Chái Tây `3,8 m` · Gian Tả `4,0 m` · Gian Giữa `4,4 m` · Gian Hữu `4,0 m` · Chái Đông `3,8 m`
- **3 Cao độ:**
  - **Tầng Mái (`+3,60 m`, đỉnh nóc `+5,85 m`):** Gác Xép (trên Chái Đông) + Gác Mái Gỗ Lim (2 xà dọc rộng 34 cm, đầy đủ mốc `a`–`i` và dấu vết năm 1996)
  - **Tầng Mặt Sàn (`0,00 m`):** 5 gian nối tiếp qua trục cửa giữa (1,25 × 2,05 m, ngưỡng gỗ 25 cm) và Hiên chung phía Nam; Cột Trấn (Ø 48 cm) đứng lệch ở Gian Giữa
  - **Tầng Ngầm (`-2,80 m`):** Hai hầm tách biệt hoàn toàn — **Hầm Bếp** (`3,8 × 5,0 m`) và **Huyết Huyệt** (`4,4 × 5,8 m`, chân Cột Trấn, quan tài lim, 5 chốt đinh sắt)

## 3. Hệ Thống 14 Mô Hình Nhân Vật 3D

- **Tỉ lệ chiều cao chuẩn (`1,22 m` → `2,30 m`):** Đặng Nhật Minh (`1,72 m`), Đặng Văn Khải (`1,70 m`), Đặng Văn Thọ (`1,55 m`), Đặng Quốc Hưng (`1,73 m`), Đặng Thu Thảo (`1,22 m`), Đặng Công Tước (`1,68 m`), Đặng Công Hào — người (`1,71 m`), Quỷ Trùng — Hào (`2,30 m`), Đặng Công Tín (`1,70 m`), Thị Lụa (`1,58 m`), Mận (`1,50 m`), Ông Đồ Cẩn (`1,65 m`), Thầy Bày (`1,78 m`), Lão Quản Gia (`1,62 m`).
- **Kiểm toán quy tắc thiết kế đạt 100%:**
  - **Bớt giọt nước đỏ sau gáy lệch trái:** Chỉ có trên 4 nhân vật (`Tín`, `Hưng`, `Minh`, `Thảo`).
  - **Áo huyết dụ (`#5E1017`):** Chỉ xuất hiện duy nhất trên `Quỷ Trùng (Hào)`.
  - **Cặp song sinh & cha con:** `Hào` – `Tín` dùng chung cấu trúc xương mặt; `Hưng` – `Minh` dùng chung khung xương mặt & lông mày rậm.
  - **An toàn hình ảnh trẻ em:** `Thu Thảo` (8 tuổi) và `Mận` (16 tuổi) không có máu me hay thương tích.

## 4. Xem Giao Diện Kiến Trúc & Nhân Vật 3D HTML

Chạy server tĩnh tại thư mục gốc để mở cả 2 giao diện (khuyến nghị dùng server cục bộ để tải mượt toàn bộ `.glb` trong trình duyệt 3D):

```bash
python -m http.server 8765
# Kiến trúc 3D:  http://localhost:8765/thiet-ke-ngugian-3d.html
# Nhân vật 3D:   http://localhost:8765/thiet-ke-nhan-vat-3d.html
```

## 5. Phòng duyệt diễn xuất

Trên Windows, mở [Mo-Storyboard.cmd](Mo-Storyboard.cmd) từ thư mục dự án. Có thể dùng `py -3 storyboard/open.py` hoặc `python3 storyboard/open.py`. Máy chủ chỉ lắng nghe trên máy đang dùng. Giữ cửa sổ máy chủ mở khi duyệt.

[Mở phòng duyệt](http://127.0.0.1:8765/storyboard/) trong trình duyệt có WebGL 2. Không cần Blender, cài npm hay dịch vụ mạng. Thư mục `.agents` chứa cả ảnh mẫu nên cần giữ nó khi sao chép repo.

- **Diễn hoạt** — Chọn một trong 14 tạo hình hoặc 3 vai qua tư liệu. Thử [Minh ở sân](http://127.0.0.1:8765/storyboard/#01A), [Lụa qua gương](http://127.0.0.1:8765/storyboard/#10L), [Quỷ báo đòn](http://127.0.0.1:8765/storyboard/#08D) và [Khải quỳ](http://127.0.0.1:8765/storyboard/#02E). Bấm vào bốn khung để tua. Kéo ngang ở chế độ dáng để xoay. Nút FPS của Minh đổi giữa góc nhìn bàn tay và toàn thân. Nút ◐ kiểm tra bóng đen, ⊕ đổi cỡ cảnh. Phím mũi tên trái/phải bước 1/24 giây khi không nhập liệu.
- **Trạng thái** — Cột giữa là hành động đang chọn. Bên trái là điểm vào, bên phải là các nhánh ra. Bấm một nhánh để đi tiếp. Bốn nhân vật truy đuổi có bộ thử phát hiện trên đường trống. Bộ thử xét một tín hiệu tại một thời điểm. Mốc lục soát, rút lui và hồi phục được duyệt qua các nhánh. Mục nối cảnh hiển thị quan hệ giữa các vai trong bản dựng.
- **Theo chương** — Phát liên tiếp 111 cảnh đã chọn trong 10 tuyến. Sáu tuyến đi từ mở đầu qua năm chương và bốn tuyến kết thúc. Tắt lặp cảnh nếu muốn phát tiếp. Mục thử điều kiện tại hương án thay đổi theo các vật đã nhặt. Các cảnh tùy chọn được đưa vào tuyến để duyệt. Thời lượng là nhịp minh họa, không thay cho thời gian giải đố, âm thanh hoặc bản thu hoàn chỉnh.
- **Lookdev** — Chọn một nhịp để sao chép prompt, đối chiếu hình khối, 5 ảnh mẫu và các nguồn. Skill [ngu-gian-am-trach-lookdev](.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md) cùng bộ ghép prompt nằm trong repo.
- **Phiếu duyệt** — Chọn Chờ duyệt, Đã duyệt hoặc Cần sửa và ghi chú từng mã. Dữ liệu lưu trong trình duyệt ở đúng địa chỉ trên. Bấm Xuất JSON để lưu hoặc chuyển phản hồi cho người dựng. Dữ liệu không tự đồng bộ. Mỗi cảnh có mã cố định, nguồn, bốn nhịp, chỉ dẫn máy quay, hiệu ứng hình và tiếng, điều kiện vào, nhánh ra, trạng thái và ghi chú.

### Phạm vi và nguồn

Bản duyệt dựa trên tài liệu tại `0edbb60`. Cốt truyện v2, sơ đồ và năm băng chi phối thứ tự hé lộ. Gameplay điều chỉnh các vòng nến, tìm đường, QTE và quy tắc truy đuổi. Thiết kế nhà định vị vật. Thiết kế nhân vật và hồ sơ concept chi phối cử chỉ. Bản đánh giá GDD cũ dùng để soát rủi ro. Giữ Thầy Bảy trong truyện và mã 13 Thầy Bày trong Bible. Hào người và Quỷ Trùng là hai mẫu của một người. Phúc, Sen và mẹ Minh không có mẫu GLB.

161 cảnh gồm 644 mốc diễn và 307 nhánh mô tả. Đây là bản dựng sơ bộ để duyệt diễn xuất. GLB gốc tĩnh, không có clip hoặc skin. Bản xem dùng xương tạm theo `compute_skeleton` và cấu hình batch của dự án, khôi phục màu gốc từ script vật liệu, dùng chung nhóm chuyển động và chỉnh riêng một số cử chỉ. Đạo cụ minh họa bằng tranh khắc. Vị trí tiếp xúc tay, xuyên vải, nét mặt, tóc, va chạm, bối cảnh ký ức và góc máy cần hoàn thiện khi sản xuất. Các cảnh chỉ có tiếng dùng hình vật chứng. Chỉ dẫn âm thanh ở dạng chữ. Thời lượng, tư thế, các cut và việc cho Thảo trực tiếp lên hình đều đang chờ duyệt.

Nguồn dữ liệu nằm trong [storyboard](storyboard/). `minh.js`, `cast.json`, `threats.json` mô tả hành động. `order.json` xếp tuyến. `guards.js` mô phỏng phát hiện. `rig.json` lưu khớp theo trục glTF (x, z, −y từ Blender). Thư viện Three.js r170 và GLTFLoader được đóng gói tại `vendor` kèm giấy phép. Kiểm tra bằng `node storyboard/check.mjs` trên Node 22. Nếu sửa Bible, đồng bộ prompt theo hướng dẫn trong skill rồi chạy lại kiểm thử.
