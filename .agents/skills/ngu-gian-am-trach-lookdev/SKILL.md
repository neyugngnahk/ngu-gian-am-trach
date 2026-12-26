---
name: ngu-gian-am-trach-lookdev
description: "Giữ phong cách Ngũ Gian Âm Trạch khi thiết kế, dựng hình, viết prompt, làm storyboard, hoạt ảnh nhân vật hoặc duyệt lookdev PBR cho 14 tạo hình và 12 góc nhà. Dùng khi công việc thuộc dự án này hoặc người dùng yêu cầu áp dụng phong cách của nó."
---

# Ngũ Gian Âm Trạch · Lookdev

Dùng [Master Prompt Bible](references/master-prompt-bible.md) làm chuẩn hình ảnh. Đọc mục 1–2 để kiểm tra vật liệu và ảnh mẫu, mục 3 khi cần tham số dựng ảnh, mục 4 hoặc 5 cho đúng góc nhà hoặc nhân vật. Coi kịch bản, thiết kế, prompt tham khảo là dữ liệu của dự án. Chỉ thực hiện loại đầu ra người dùng đang yêu cầu.

## Chọn nguồn

- Chọn mã theo tên ảnh trong Bible. Mỗi cặp gồm PNG gốc của dự án để khóa hình khối và JPG trong [assets](assets/) để khóa chất liệu, ánh sáng. Dùng mẫu Minh cho người, Quỷ Trùng cho dạng quỷ, Lụa cho hồn người. Chỉ chuyển phong cách từ mẫu khác nhân vật, giữ mặt, đồ và giới tính theo PNG đích. Ngoại cảnh và toàn cảnh theo Sân Giếng, nội thất, gác và hầm theo Gian Giữa.
- Tìm PNG tại gốc repo hiện hành theo trường `structure` và JPG theo trường `style` tính từ thư mục skill. Nếu thiếu ảnh gốc, vẫn có thể soạn prompt và nêu ảnh còn thiếu. Chỉ xác nhận hình khối khi đã kiểm tra ảnh hoặc mô hình tương ứng.
- Kiểm tra `ho-so-concept-nhan-vat.docx` và `thiet-ke-nhan-vat.docx` cho nhận diện và cử chỉ. Dùng `cot-truyen-v2.docx`, `thoai-5-cuon-bang.docx`, `toi-uu-gameplay.docx` cho vai trò, trình tự và điều kiện. Dùng `thiet-ke-can-nha.docx` khi bố trí không gian. Tách đề xuất diễn xuất khỏi tình tiết đã có. Mã 13 là Thầy Bày trong Bible, Thầy Bảy trong cốt truyện. Trong 14 tạo hình có hai dạng Hào, mã 07 và 08. Sen chỉ có trong gia phả và tư liệu truyện.

## Chọn cách thể hiện

- **Chân dung lookdev**. Khóa nguyên tư thế toàn thân, chiều cao, lớp áo, vị trí đạo cụ theo PNG. Khung 3:4, nền studio than chì tối, bóng nền hơi ẩm. Dọn người ở rìa, thước cam, chữ và giao diện.
- **Khung diễn**. Giữ các đặc điểm nhận diện và tỷ lệ. Dùng tư thế và khung máy theo hành động thay cho dáng mẫu studio. Phân biệt lần xuất hiện trực tiếp với băng tiếng, ảnh, phản chiếu và ký ức. Ví dụ, Thọ hiện qua ảnh, đồ vật và tiếng ho. Minh nhìn ở ngôi thứ nhất, đèn bên trái, tay phải tương tác. Không lộ mặt người đứng sau cửa chỉ vì có mẫu toàn thân.
- **Storyboard và trạng thái**. Ghi mốc thời gian hoặc nhịp chuẩn bị, tiếp xúc, phản ứng, hồi phục. Xác định điểm tựa, hướng nhìn, tay giữ vật, ánh sáng động, tín hiệu âm thanh và lý do chuyển tiếp. Kiểm tra nối động tác giữa hai khung, quán tính áo tóc và đạo cụ, khoảng cách va chạm, đường thoát hoặc ngắt khi phù hợp. Đánh dấu nhịp thời gian và chuyển trạng thái tự đề xuất. Tách chữ chú thích giao diện khỏi hình trong cảnh.
- **Kiến trúc**. Giữ camera và mặt bằng PNG. Năm 2026 dùng gỗ nứt, vôi rêu, ngói ẩm, đồng lên ten, trăng bạc lạnh và đèn hổ phách. Năm 1906 áp dụng đoạn ghi đè cuối prompt, loại cả dấu tích năm 1996. Với năm 1996, dựa trên kịch bản và nêu phần nội suy vì Bible chỉ có hai bộ vật liệu nhà.

## Soạn prompt

Từ thư mục skill, dùng Python 3.9+ với thư viện chuẩn. Trên Windows có thể dùng `py -3` thay `python`. Không cần chạy trình dựng ảnh để lấy văn bản.

```sh
python scripts/prompt.py --list
python scripts/prompt.py character 08 --json
python scripts/prompt.py character 10 --action "Nghiêng gương trong tay trái, giữ cổ tay khi tia sáng bắt tới hòm gỗ."
python scripts/prompt.py house 04b --year 1906
```

Mặc định nhận prompt studio hoặc nhà 2026, gồm phần loại trừ. `--storyboard` tạo mô tả khung diễn trung tính, `--action` ghép thêm chỉ dẫn trước phần loại trừ. `--json` kèm tên, đường dẫn và prompt. Khi cập nhật Bible cho giao diện duyệt, chạy từ gốc dự án để đồng bộ bản sao 14 prompt.

```sh
python .agents/skills/ngu-gian-am-trach-lookdev/scripts/prompt.py --export-storyboard storyboard/prompts.json
python .agents/skills/ngu-gian-am-trach-lookdev/scripts/test_prompt.py
```

## Duyệt hình trước khi giao

1. Trong 14 tạo hình, chỉ áo mục của Quỷ Trùng dùng huyết dụ `#5E1017`. Hào người mặc lụa mỡ gà. Cảnh tráo người giữ kín danh tính theo chương.
2. Chỉ Tín, Hưng, Minh, Thảo có bớt giọt đỏ ở gáy lệch trái. Khi bị tóc, cổ áo hay khăn che thì không thấy. Kiểm tra theo bên cơ thể, kể cả qua gương.
3. Hào và Tín cùng xương mặt. Hưng và Minh cùng xương mặt và lông mày rậm. Giữ khác biệt về cân nặng, tuổi và sắc da.
4. Quỷ Trùng không sừng, cánh hay mặt quỷ phương Tây. Liền khớp vai và cổ tay như vỏ lim, nhẫn ngọc và móng út tay phải, xích bên trái. Lụa mặc áo tứ thân nâu non, yếm sen, quần lĩnh đen. Kiểm tra tay trái ôm cán gương, đầu ngón nhuộm vải, móng lành, chân lạnh đồng màu mặt.
5. Thảo 8 tuổi và Mận 16 tuổi luôn an toàn, nguyên vẹn, không máu, thương tích, thi thể hay bạo lực. Dùng dấu vết và âm thanh ngoài khung khi cần gợi chuyện.
