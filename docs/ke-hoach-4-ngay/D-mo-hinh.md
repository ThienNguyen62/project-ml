# D · Huấn luyện và chấm mô hình (ngày 2–3)

**Trong lúc chờ C:** lấy notebook 03 của bản demo làm mẫu cho bộ đọc dữ liệu và bảng chỉ số. Khi nhận bảng chính thức, dùng cách chia theo mùa ở [kế hoạch dữ liệu](A-thu-thap.md).

1. Kiểm tra các mốc ngày, số trận và phân bố H/D/A mỗi tập. Fit các bước tiền xử lý chỉ trên train.
2. Chạy DummyClassifier theo tần suất trên train làm mốc, sau đó Logistic Regression, Random Forest và XGBoost trên cùng tập trận. Bổ sung phụ thuộc XGBoost vào cấu hình dự án khi triển khai.
3. Dùng mùa 2023/24 để chọn cấu hình. Đặt trước chỉ số ưu tiên, gợi ý Macro-F1; đối chiếu thêm Log Loss. Với cùng một mô hình, so phong độ cơ bản với phong độ + Elo/ngày nghỉ để đo tác dụng của nhóm đặc trưng.
4. Chốt cấu hình rồi mới mở kết quả test hai mùa cuối. Báo cáo Accuracy, Macro-F1, ma trận nhầm lẫn, Log Loss; ghi Brier Score nếu dùng thêm thước đo xác suất này. Chỉ rõ hàng thực tế hòa thường rơi vào cột nào.
5. Lưu pipeline đã huấn luyện, ngày cuối train, thứ tự đặc trưng và ánh xạ các lớp. Bàn giao cho E một trận mẫu cùng ba xác suất để kiểm tra tích hợp.

**Đầu ra:** mô hình trong `models/`, bảng validation và test có số trận trong `reports/`, nhận xét và commit tương ứng trong [sổ thí nghiệm](../04-thi-nghiem.md).
