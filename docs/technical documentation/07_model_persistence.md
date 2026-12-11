# Lưu và nạp mô hình

[app.py](../../app.py) đọc `models/model.joblib` bằng joblib. Web dùng khóa `model` để gọi `predict_proba` và khóa `train_end` để xác định ngày thấp nhất có thể chọn. Thứ tự xác suất được ghép với `model.classes_`.

Khi xuất mô hình mới, ghi cấu hình, phiên bản thư viện, dữ liệu và mốc huấn luyện. Kiểm tra tệp có thể nạp trên web và đặc trưng truyền vào đúng với lúc huấn luyện.
