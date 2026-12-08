# Theo dõi thí nghiệm

Bản mẫu dùng 80% ngày thi đấu đầu để học, phần cuối để chấm. Sáu đặc trưng gồm điểm, bàn ghi và bàn thua trung bình của từng đội trong tối đa năm trận trước. Các điểm dưới đây từ lần chạy bản mẫu một mùa.

| Mô hình | Accuracy ↑ | Macro-F1 ↑ | Log Loss ↓ |
|---|---:|---:|---:|
| Dummy theo tần suất lớp | 0.456 | 0.209 | 1.042 |
| Logistic Regression | 0.620 | 0.451 | 0.916 |

Accuracy đo tỷ lệ đoán đúng. Macro-F1 cho mỗi lớp trọng số bằng nhau. Log Loss phạt nặng dự đoán sai với độ tự tin cao.

## Thí nghiệm theo đề xuất

Dùng 2014/15 để khởi tạo lịch sử, học trên 2015/16–2022/23, chọn cấu hình trên 2023/24 rồi chấm cuối trên 2024/25–2025/26. So bốn mô hình trên cùng tập trận. Để đo tác dụng của Elo và ngày nghỉ, giữ mô hình cố định rồi lần lượt thêm đặc trưng. Ghi cả ma trận nhầm lẫn để xem lớp hòa.

| Ngày / commit | Tập chấm | Đặc trưng | Mô hình | Kết quả và nhận xét |
|---|---|---|---|---|
| | | | | |
