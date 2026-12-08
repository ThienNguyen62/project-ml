# Công nghệ

| Công cụ | Nhiệm vụ | Nơi chỉnh |
|---|---|---|
| Python, pandas | Đọc CSV, chuẩn hóa ngày, lọc lịch sử trước trận | Notebook 01 và src/features.py |
| Jupyter | Chạy từng bước và xem bảng trung gian | notebooks/01, 02, 03 theo thứ tự |
| scikit-learn | DummyClassifier làm mốc, LogisticRegression ước lượng ba xác suất | Notebook 03 |
| joblib | Lưu pipeline gồm chuẩn hóa và mô hình | models/model.joblib |
| Streamlit | Form chọn hai đội và ngày, hiển thị kết quả | app.py |

Phiên bản thư viện nằm trong [requirements.txt](../requirements.txt). Chạy lại notebook 03 sau khi đổi công thức đặc trưng, sau đó khởi động lại web. Chạy từ thư mục gốc bằng `python -m streamlit run app.py`.

## Ghi chú môi trường

| Người thử | Hệ điều hành / Python | Cách chạy hoặc lỗi gặp |
|---|---|---|
| | | |
