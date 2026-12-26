# Ngũ Gian Âm Trạch

Khi thiết kế hoặc duyệt nhân vật, storyboard, hoạt ảnh và bề mặt kiến trúc của dự án, áp dụng [skill lookdev](.agents/skills/ngu-gian-am-trach-lookdev/SKILL.md) (`$ngu-gian-am-trach-lookdev`). Dùng Bible cho nhận diện và phong cách, đối chiếu tài liệu truyện và gameplay cho hành động. Ghi rõ các nhịp diễn hoặc chuyển trạng thái do người thiết kế đề xuất.

When interacting with Cloudflare, use the cf CLI unless the project has a Wrangler configuration file.

## Điều phối các phiên của dự án

Khi bắt đầu lại, Planner kiểm tra danh sách phiên trong đúng thư mục dự án bằng `orca agent list --json`. Tìm theo tên và công việc hiện có để giao việc tiếp cho đúng phiên. CEO Studio hiện mang tên Dev Core. Giữ các phiên khác khi làm mới Planner.

| Phiên | Công việc |
| --- | --- |
| planner | Đọc yêu cầu, chia việc cho các phiên sẵn có, giao phạm vi tệp riêng, tích hợp và báo cáo. |
| Dev Core | Xử lý mã game, cảnh 3D, ánh sáng, vật liệu và hiệu ứng trong lúc chạy. |
| blender mcp dev | Dựng hình, đạo cụ, UV và bản đồ vật liệu trong Blender. |
| evaluation implementer | Đối chiếu concept bằng ảnh WebGL cùng góc, kiểm tra các góc phụ và ghi nhận sai lệch. |
| Check | Kiểm tra cách khởi chạy, tệp phụ thuộc, lượt chơi và trạng thái Git. |

Với mỗi nhiệm vụ, nêu đầu ra, tệp được sửa, phần cần giữ nguyên và cách kiểm tra. Phân biệt yêu cầu chỉ lập kế hoạch với yêu cầu triển khai. Khi bàn giao, hiển thị ảnh từ kết quả thật trong chat, kèm liên kết đến đầu ra gốc nếu cần.

Mốc bàn giao Sân Giếng và Gian Giữa có trong [hướng dẫn bản 04](lookdev04/README.md) và [trang so sánh](lookdev04/index.html). Bản 04 dùng khung `game02` và đối chiếu thêm ảnh bản 03. Hai cảnh còn khác concept ở gạch sân, nước đọng, dáng hạc và khung cửa.
