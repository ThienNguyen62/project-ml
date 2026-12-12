# Tài liệu kỹ thuật

Đọc theo thứ tự từ bài toán đến kiểm thử, hoặc mở đúng chương khi nhận việc. Các chương là nguồn nội dung cho báo cáo và slide của nhóm.

| Chương | Nội dung |
|---|---|
| [`00_system_architecture.md`](00_system_architecture.md) | Luồng dự kiến từ CSV gốc qua notebook khảo sát, làm sạch và tạo đặc trưng. Giải thích vai trò của `src/features.py` và cách web hiện đọc bảng demo cùng mô hình đã lưu. |
| [`01_business_definition.md`](01_business_definition.md) | Dàn ý xác định bài toán dự đoán trước trận, gồm bối cảnh, mục tiêu, đầu vào và đầu ra, kịch bản sử dụng, phạm vi, định hướng thực nghiệm, tiêu chí thành công và các giả định cần xác minh. |
| [`02_data_understanding.md`](02_data_understanding.md) | Phạm vi 12 mùa CSV gốc, số dòng đọc được, ý nghĩa sáu cột dùng trong demo và ví dụ khác biệt về tên đội giữa CSV gốc và bảng demo. |
| [`03_eda.md`](03_eda.md) | Phân bố thắng sân nhà, hòa và thắng sân khách trong dữ liệu gốc và bảng demo. Ghi các kiểm tra cần làm thêm về dữ liệu thiếu, trận trùng, ngày thi đấu và tên đội. |
| [`04_data_preprocessing.md`](04_data_preprocessing.md) | Nhật ký làm sạch theo mùa, gồm lỗi phát hiện, cách xử lý, số dòng trước và sau và kiểm tra đầu ra. Mô tả cách tính điểm, bàn ghi và bàn thua trung bình từ tối đa 5 trận trước ngày dự đoán. |
| [`05_model_training.md`](05_model_training.md) | Cách chia theo thời gian của demo một mùa và mốc chia dự kiến cho 12 mùa. Liệt kê bốn mô hình ứng viên và thông tin cần ghi cho mỗi lần huấn luyện để chạy lại được. |
| [`06_model_evaluation.md`](06_model_evaluation.md) | Các chỉ số accuracy, macro-F1 và log loss từng dùng trong demo. Nêu cách ghi kết quả theo tập đánh giá, mùa và số trận, kèm ma trận nhầm lẫn và phân tích lỗi theo H/D/A. |
| [`07_model_persistence.md`](07_model_persistence.md) | Đồng bộ 19 đặc trưng, huấn luyện lại Champion Logistic Regression trên Train+Val, đóng gói mô hình riêng trong `models/champion_logistic_regression.joblib`, lưu lịch sử/Elo và kiểm tra tái tạo 760 trận Test. |
| [`08_web_application.md`](08_web_application.md) | Hướng dẫn người dùng chọn hai đội và ngày thi đấu. Mô tả cách web hiện ba xác suất, kết quả dự đoán và thông báo khi chọn trùng đội hoặc thiếu lịch sử. |
| [`09_testing.md`](09_testing.md) | Các tình huống cần kiểm tra ở bước làm sạch, tạo đặc trưng, huấn luyện và chạy web. Ghi những kiểm tra đã thực hiện và cách lưu đầu vào cùng kết quả thực tế. |
| [`10_project_summary.md`](10_project_summary.md) | Tổng hợp những gì repo đã có và việc còn lại. Nêu các kết quả cần đưa vào báo cáo cuối kỳ, gồm số trận sau làm sạch, mốc chia tập, bảng so sánh mô hình, kiểm thử web và hạn chế. |

## Cập nhật sau mỗi phần việc

- Cập nhật chương liên quan ngay khi có kết quả có thể kiểm tra. Ví dụ, sau khi làm sạch CSV, bổ sung vào [chương 04](04_data_preprocessing.md) nguồn dữ liệu, vấn đề phát hiện, cách xử lý, số dòng trước và sau, đường dẫn đầu ra và kết quả kiểm tra.
- Ghi rõ ngày, phạm vi, quyết định, bằng chứng và phần còn chờ. Nếu phát hiện mới thay đổi kết quả đã ghi, sửa phần mô tả hiện hành và giữ dấu vết của quyết định quan trọng.
- Dùng [trạng thái bàn giao](../status.md) để ghi ngắn gọn việc đã làm và việc tiếp theo. Xem [sổ tay nhóm](../README.md) để chạy demo hoặc tìm hướng dẫn Git.
