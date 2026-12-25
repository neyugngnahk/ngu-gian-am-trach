# Ngũ Gian Âm Trạch — Thiết Kế Cốt Truyện & Kiến Trúc 3D

Kho lưu trữ tài liệu thiết kế cốt truyện bản 2, hệ thống nhân vật, gameplay và gói kiến trúc 3D chuẩn góc nhìn thứ nhất (FPS Greybox+) cho dự án game kinh dị tâm linh dân gian **Ngũ Gian Âm Trạch**.

## 1. Cấu Trúc Thư Mục

```text
.
├── NguGianAmTrach_Architecture.blend     # File gốc Blender 5.3 (1.056 meshes, 8 Collections, 26 PBR)
├── exports/
│   ├── NguGianAmTrach_FullHouse.glb      # Mô hình 3D tổng thể nhà 5 gian + sân + 2 hầm + gác mái (glTF 2.0)
│   └── NguGianAmTrach_ModularKit.glb     # Bộ mẫu kiến trúc modular tách rời (cột, cửa bức bàn, vách, ngói)
├── renders_v2/                           # 12 góc render 3D (Ngoại thất, Mặt bằng sạch, Gác Mái, FPS 5 gian, 2 Hầm, Modular Kit)
├── thiet-ke-ngugian-3d.html              # Giao diện HTML tương tác xem kiến trúc 3D & góc nhìn FPS từng gian
├── cot-truyen-v2.docx                    # Cốt truyện bản 2 (3 dòng thời gian 1906–1996–2026, 4 kết thúc)
├── cot-truyen-v2-xem-nhanh.html          # Sơ đồ trực quan cốt truyện, twist và quan hệ nhân vật
├── cot-truyen-v2.drawio                  # File sơ đồ gốc Draw.io
├── thiet-ke-can-nha.docx                 # Tài liệu thiết kế mặt bằng 3 cao độ & danh sách 45 đạo cụ
├── thoai-5-cuon-bang.docx                # Kịch bản thoại 5 cuộn băng của Đặng Quốc Hưng (1996)
├── toi-uu-gameplay.docx                  # Tài liệu tối ưu gameplay & giải đố
├── thiet-ke-nhan-vat.docx                # Hồ sơ thiết kế nhân vật
├── ho-so-concept-nhan-vat.docx           # Hồ sơ concept art nhân vật
└── danh-gia-GDD-Ngu-Gian-Am-Trach.html   # Đánh giá và rà soát GDD gốc
```

## 2. Thông Số Kiến Trúc 3D (Tỷ Lệ FPS Greybox+)

- **Tổng khuôn viên:** `20,0 m` (ngang Tây → Đông) × `19,5 m` (lòng nhà `7,5 m` + hiên `2,0 m` + Sân Giếng `10,0 m`)
- **5 Gian (Tây → Đông):** Chái Tây `3,8 m` · Gian Tả `4,0 m` · Gian Giữa `4,4 m` · Gian Hữu `4,0 m` · Chái Đông `3,8 m`
- **3 Cao độ:**
  - **Tầng Mái (`+3,60 m`, đỉnh nóc `+5,85 m`):** Gác Xép (trên Chái Đông) + Gác Mái Gỗ Lim (2 xà dọc rộng 34 cm, đầy đủ mốc `a`–`i` và dấu vết năm 1996)
  - **Tầng Mặt Sàn (`0,00 m`):** 5 gian nối tiếp qua trục cửa giữa (1,25 × 2,05 m, ngưỡng gỗ 25 cm) và Hiên chung phía Nam; Cột Trấn (Ø 48 cm) đứng lệch ở Gian Giữa
  - **Tầng Ngầm (`-2,80 m`):** Hai hầm tách biệt hoàn toàn — **Hầm Bếp** (`3,8 × 5,0 m`) và **Huyết Huyệt** (`4,4 × 5,8 m`, chân Cột Trấn, quan tài lim, 5 chốt đinh sắt)

## 3. Xem Giao Diện Kiến Trúc HTML

Mở trực tiếp file `thiet-ke-ngugian-3d.html` bằng trình duyệt hoặc chạy server tĩnh tại thư mục gốc:

```bash
python -m http.server 8765
# Mở: http://localhost:8765/thiet-ke-ngugian-3d.html
```
