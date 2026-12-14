# Dự đoán kết quả trận đấu Ngoại hạng Anh bằng học máy

**Nhóm 5 · Học phần Nhập môn Học máy**

Ứng dụng dự đoán kết quả trận Premier League trước giờ đá. Người dùng chọn đội chủ nhà, đội khách và ngày thi đấu. Hệ thống hiển thị xác suất **chủ nhà thắng (H)**, **hòa (D)**, **đội khách thắng (A)** và chọn nhãn có xác suất cao nhất.

## Thành viên nhóm

| MSSV | Họ và tên |
|---|---|
| 202416381 | Dương Phương Tú |
| 202416212 | Nguyễn Huy Hoàng |
| 202416268 | Hồ Vương Long |
| 202416248 | Nguyễn Đăng Khoa |
| 202416356 | Nguyễn Đức Thiện |

## Dự án hiện có gì?

| Thành phần | Nội dung |
|---|---|
| Dữ liệu | **4.560 trận sạch** trong 12 mùa từ 2014/15 đến 2025/26. CSV gốc ở `data/raw/`, CSV sạch theo mùa và bảng đặc trưng ở `data/processed/`. |
| Đặc trưng | **19 đặc trưng trước trận**, gồm phong độ 5 trận gần nhất, phong độ sân nhà và sân khách, Elo và số ngày nghỉ. Kết quả của trận đang dự đoán chỉ dùng làm nhãn. |
| Thực nghiệm | So sánh Dummy, Logistic Regression, Random Forest và HistGradientBoosting trong lần chạy đã ghi nhận. Mùa 2014/15 khởi tạo lịch sử, 2015/16–2022/23 dùng để huấn luyện, 2023/24 để chọn cấu hình và 2024/25–2025/26 để kiểm tra cuối. |
| Mô hình được chọn | **Logistic Regression (`C=0.05`)**, huấn luyện lại trên Train + Validation. Web ưu tiên nạp `models/champion_logistic_regression.joblib` cùng lịch sử trận và thứ tự đặc trưng đã lưu. |

Trên **760 trận test** của hai mùa 2024/25–2025/26, mô hình đạt **Accuracy 49,87%**, **Macro-F1 0,3715**, **Log Loss 1,0081** và **Brier Score 0,6054**. Dummy đạt Accuracy 41,71%. Recall của lớp hòa là 0% khi chọn nhãn có xác suất cao nhất trên tập test. Web vẫn hiển thị xác suất hòa. [Chi tiết đánh giá mô hình](docs/technical%20documentation/06_model_evaluation.md).

## Chạy và sử dụng web

Từ thư mục `project-ml`, dùng Python 3.12 trên Windows:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Nếu đã có môi trường Python 3.12, dùng Python của môi trường đó cho hai lệnh cuối. Repo có sẵn bundle để chạy web. Bản hiện tại vẫn kiểm tra sự tồn tại của `models/model.joblib` khi khởi động, nên giữ cả hai file mô hình trong thư mục `models/`.

1. Mở địa chỉ Streamlit hiển thị trong terminal.
2. Chọn hai đội khác nhau và ngày thi đấu sau mốc huấn luyện hiển thị trên trang.
3. Bấm **Dự đoán** để xem ba xác suất H/D/A và nhãn dự đoán. Nếu một đội thiếu lịch sử trước ngày đã chọn, web sẽ hiển thị thông báo.

## Đọc dự án theo thứ tự nào?

| Khi cần | Đọc ở đâu |
|---|---|
| Hiểu bài toán, đầu vào và tiêu chí đánh giá | [Định nghĩa bài toán](docs/technical%20documentation/01_business_definition.md) |
| Hiểu nguồn dữ liệu và các quyết định làm sạch | [Hiểu dữ liệu](docs/technical%20documentation/02_data_understanding.md) → [Notebook làm sạch](notebooks/02_data_cleaning.ipynb) |
| Xem phân bố kết quả và các biểu đồ | [Khảo sát dữ liệu (EDA)](docs/technical%20documentation/03_eda.md) → [Biểu đồ](docs/figures/) |
| Theo dõi cách tạo đặc trưng và chia tập | [Tiền xử lý dữ liệu](docs/technical%20documentation/04_data_preprocessing.md) → [Notebook tiền xử lý](notebooks/03_data_preprocessing.ipynb) |
| Xem vì sao nhóm chọn Logistic Regression | [Notebook thí nghiệm](notebooks/04_model_experiments.ipynb) → [Notebook đánh giá](notebooks/05_model_evaluation.ipynb) |
| Theo dõi từ dữ liệu đến dự đoán trên web | [Đóng gói mô hình](docs/technical%20documentation/07_model_persistence.md) → [Mã tạo đặc trưng](src/features.py) → [Mã Streamlit](app.py) |

[Mục lục tài liệu kỹ thuật](docs/technical%20documentation/README.md) · [Tiến độ và bàn giao](docs/status.md) · [Sổ tay nhóm](docs/README.md)

![Ảnh minh họa giao diện demo Streamlit](src/assets/EPL_Predictor.png)
