# Tài liệu kỹ thuật

Đọc theo thứ tự từ bài toán đến kiểm thử, hoặc mở đúng chương khi nhận việc. Các chương là nguồn nội dung cho báo cáo và slide của nhóm.

| Chương | Nội dung |
|---|---|
| [00 · Kiến trúc hệ thống](00_system_architecture.md) | Luồng dữ liệu và mối liên hệ giữa notebook, mô hình và web |
| [01 · Bài toán và mục tiêu](01_business_understanding.md) | Đầu vào, đầu ra và phạm vi đồ án |
| [02 · Dữ liệu đầu vào](02_data_understanding.md) | Tệp theo mùa, số dòng và ý nghĩa các cột |
| [03 · Khảo sát dữ liệu (EDA)](03_eda.md) | Phân bố kết quả và vấn đề phát hiện trong dữ liệu gốc |
| [04 · Làm sạch và tạo đặc trưng](04_data_preprocessing.md) | Nhật ký xử lý dữ liệu và công thức phong độ |
| [05 · Huấn luyện mô hình](05_model_training.md) | Mô hình ứng viên và cách chia tập dự kiến |
| [06 · Đánh giá mô hình](06_model_evaluation.md) | Chỉ số, kết quả thực nghiệm và phân tích lỗi |
| [07 · Lưu và nạp mô hình](07_model_persistence.md) | Tệp joblib và dữ liệu web cần để dự đoán |
| [08 · Ứng dụng web](08_web_application.md) | Thao tác dự đoán và cách xử lý đầu vào |
| [09 · Kiểm thử](09_testing.md) | Các tình huống cần kiểm tra và bằng chứng đã có |
| [10 · Tổng kết đồ án](10_project_summary.md) | Kết quả có thể dùng trong báo cáo và việc còn lại |

## Cập nhật sau mỗi phần việc

- Cập nhật chương liên quan ngay khi có kết quả có thể kiểm tra. Ví dụ, sau khi làm sạch CSV, bổ sung vào [chương 04](04_data_preprocessing.md) nguồn dữ liệu, vấn đề phát hiện, cách xử lý, số dòng trước và sau, đường dẫn đầu ra và kết quả kiểm tra.
- Ghi rõ ngày, phạm vi, quyết định, bằng chứng và phần còn chờ. Nếu phát hiện mới thay đổi kết quả đã ghi, sửa phần mô tả hiện hành và giữ dấu vết của quyết định quan trọng.
- Dùng [trạng thái bàn giao](../status.md) để ghi ngắn gọn việc đã làm và việc tiếp theo. Xem [sổ tay nhóm](../README.md) để chạy demo hoặc tìm hướng dẫn Git.
