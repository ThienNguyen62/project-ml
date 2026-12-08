# Kế hoạch 4 ngày · Dự đoán kết quả Ngoại hạng Anh

**Đích bàn giao:** người dùng chọn đội nhà, đội khách và ngày đá. Web hiển thị xác suất H/D/A. Nhóm giải thích được dữ liệu đến từ đâu, đã làm sạch thế nào và mô hình được đánh giá trên những mùa nào.

Repo đã có bản demo một mùa. Bảng dưới là kế hoạch cho bộ dữ liệu chính thức 12 mùa. Điền tên thật tương ứng A–E vào [nhật ký nhóm](../05-tien-do.md).

| Thời điểm | Mốc | Người phụ trách | Bằng chứng hoàn thành |
|---|---|---|---|
| Ngày 1, đầu buổi | M1 · Chốt mục tiêu, chạy repo | E + cả nhóm | Mỗi người clone repo, biết file mình phụ trách và xem được luồng demo |
| Ngày 1, sáng | M2 · Thu thập | [A – Nguồn dữ liệu](A-thu-thap.md) | 12 CSV gốc và sổ nguồn. A giao mùa đầu ngay cho B |
| Ngày 1, chiều | M3 · Khảo sát | [B – EDA và làm sạch](B-lam-sach.md), A đối chiếu | Bảng kiểm tra từng mùa, ví dụ cho mỗi loại lỗi xuất hiện |
| Ngày 2, sáng | M4 · Làm sạch | B + A | CSV sạch, bảng trước/sau, giải thích được từng nhóm dòng bị loại |
| Ngày 2, chiều | M5 · Chia mùa và tạo đặc trưng | [C – Đặc trưng](C-dac-trung.md), D kiểm tra | Bảng đặc trưng trước trận và một phép tính tay khớp với code |
| Ngày 3 | M6 · Huấn luyện và đánh giá | [D – Mô hình](D-mo-hinh.md), C hỗ trợ | Bảng 4 mô hình, kết quả test và mô hình chuyển cho E |
| Ngày 4 | M7 · Triển khai và bàn giao | [E – Web và tích hợp](E-trien-khai.md) + cả nhóm | Link chạy được trên máy khác, README và trận demo kiểm chứng |

**Luồng bàn giao:** A → B → C → D → E. Trong lúc chờ dữ liệu thật, C và D dùng bản demo để chuẩn bị code, E kiểm tra triển khai ngay ngày 1.

**Làm ở local rồi push:** mỗi người dùng notebook hoặc file riêng, chạy kiểm tra trước khi commit. Giữ riêng commit khảo sát và commit làm sạch để cô xem được quá trình. Trước khi ghép, người nhận mở sản phẩm và thử lại tiêu chí trong file giao việc.

**Đối chiếu slide:** trang 2–3 cho M1 và M7, trang 4–7 cho M2–M5, trang 8–9 cho M6, trang 10 cho thứ tự tính đặc trưng. Với hạn 4 ngày, việc bảo trì gói gọn trong hướng dẫn cập nhật dữ liệu và chạy lại mô hình.
