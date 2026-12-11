# Trạng thái và bàn giao

## Hiện tại

- Có 12 CSV gốc, từ 2014/15 đến 2025/26. Kiểm tra ban đầu đếm được 4.561 dòng, trong đó một dòng thiếu nhãn. Xem [dữ liệu đầu vào](technical%20documentation/02_data_understanding.md).
- Web hiện dùng bảng 380 trận mùa 2023/24 và bundle mô hình demo. Logic phong độ nằm trong [src/features.py](../src/features.py), giao diện trong [app.py](../app.py).
- Năm notebook hiện là file trống. Pipeline làm sạch, tạo đặc trưng, huấn luyện và đánh giá bộ 12 mùa còn chờ triển khai. Xem [phân công](note/team_task.md).

## Bàn giao gần nhất

**2026-12-11** · Rà soát tài liệu và notebook, đếm dòng và nhãn trực tiếp từ CSV, cập nhật mục lục kỹ thuật cùng hướng dẫn bàn giao. Chưa chạy web hay huấn luyện lại. Việc tiếp theo là ghi nguồn CSV và triển khai khảo sát, làm sạch có kiểm đếm trước và sau.

**2026-12-09** · Thêm hướng dẫn Git và bản đồ điểm vào code, đối chiếu tài liệu với file hiện có.

## Khi nhận việc

Đối chiếu nhánh và thay đổi local bằng `git status --short --branch` và `git log -5 --oneline`. Mở chương tương ứng trong [tài liệu kỹ thuật](technical%20documentation/README.md). Khi bàn giao, thêm mục mới ở đầu với ngày, việc đã làm, kết quả kiểm tra và việc còn dở.
