# Trạng thái và bàn giao

## Tóm tắt hiện tại

Repo có demo dự đoán kết quả Ngoại hạng Anh cho ba lớp H (chủ nhà thắng), D (hòa) và A (khách thắng). Theo README, demo dùng 380 trận mùa 2023/24 và Logistic Regression. Bộ 12 mùa và phần so sánh bốn mô hình là mục tiêu đồ án được ghi trong tài liệu.

## Mở đúng điểm vào

| Việc cần làm | Điểm vào |
|---|---|
| Giao diện và dự đoán | [app.py](../app.py) nạp dữ liệu và model, nhận đội và ngày, hiển thị xác suất theo lớp. Đọc [luồng nghiệp vụ](02-luong-nghiep-vu.md). |
| Tính phong độ và đặc trưng | [src/features.py](../src/features.py) chứa `recent`, `features` và `training_table`. Kiểm tra cả đường huấn luyện và dự đoán khi đổi công thức. |
| Chuẩn bị dữ liệu | [Notebook 01](../notebooks/01_du_lieu.ipynb) và [tài liệu dữ liệu](03-du-lieu.md). CSV nằm trong `data/raw/` và `data/processed/`. |
| Kiểm tra đặc trưng, huấn luyện | [Notebook 02](../notebooks/02_phong_do.ipynb), [notebook 03](../notebooks/03_mo_hinh.ipynb) và [sổ thí nghiệm](04-thi-nghiem.md). Demo dùng `models/model.joblib`. |
| Chạy demo, nhận việc | [Hướng dẫn demo](chay-demo.md) và [phân công A–E](ke-hoach-4-ngay/README.md). |

## Bàn giao gần nhất

- **Ngày** 2026-12-09
- **Đã làm** Thêm hướng dẫn Git và bản đồ điểm vào của code. Liên kết trạng thái vào quy tắc làm việc.
- **Đã kiểm tra** Đối chiếu tên file, điểm vào code và tài liệu hiện hành. Phiên này chỉ sửa tài liệu, chưa chạy demo hay huấn luyện lại.
- **Việc đang dở** Xem [tiến độ nhóm](05-tien-do.md) và đầu việc A–E liên quan khi nhận task mới.

## Dùng khi bắt đầu và kết thúc phiên

Đầu phiên, đọc mục bàn giao rồi chạy `git status --short --branch` và `git log -5 --oneline` để đối chiếu nhánh, thay đổi local và commit mới. Mở các file liên quan đến đầu việc trong bảng. Nếu trạng thái đã cũ, kiểm tra lại hành vi trong code trước khi sửa.

Cuối phiên có thay đổi đáng bàn giao, cập nhật mục **Bàn giao gần nhất** với ngày, việc đã làm, file hoặc commit liên quan, kết quả kiểm tra và việc còn dở. Cập nhật bảng điểm vào khi đường dẫn hoặc trách nhiệm của file thay đổi.
