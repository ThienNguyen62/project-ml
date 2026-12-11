# Kiến trúc hệ thống

- Dữ liệu gốc nằm trong `data/raw/`, mỗi mùa một CSV. Luồng chuẩn bị dữ liệu 12 mùa sẽ đi qua khảo sát, làm sạch và tạo đặc trưng trong các notebook 01–03.
- [src/features.py](../../src/features.py) chứa logic tính phong độ dùng chung. Hàm `training_table` tạo bảng đặc trưng từ lịch sử và gắn nhãn kết quả cho từng trận đủ dữ liệu.
- Luồng web hiện tại đọc trực tiếp [bảng demo](../../data/processed/matches.csv) và [mô hình đã lưu](../../models/model.joblib). [app.py](../../app.py) tính đặc trưng theo đội và ngày chọn rồi hiển thị xác suất.

Xem [dữ liệu](02_data_understanding.md), [tiền xử lý](04_data_preprocessing.md) và [ứng dụng web](08_web_application.md) để theo dõi từng phần.
