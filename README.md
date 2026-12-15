# Dự đoán kết quả trận đấu Ngoại hạng Anh bằng Học máy

**Nhóm 5 · Học phần Nhập môn Học máy và Khai phá dữ liệu (IT3190) · SoICT – ĐHBK Hà Nội**

Ứng dụng web **EPL Predictor** dự đoán phân phối xác suất kết quả trận Ngoại hạng Anh trước giờ bóng lăn. Người dùng chọn đội chủ nhà, đội khách và ngày thi đấu `T`; hệ thống chỉ sử dụng lịch sử thi đấu nghiêm ngặt trước ngày `T` (`Date < T`) để tính 19 đặc trưng tiền trận, trả về bộ ba xác suất chuẩn hóa **chủ nhà thắng (`H`)**, **hòa (`D`)**, **đội khách thắng (`A`)** (tổng 100%) cùng bảng so sánh Elo, phong độ 5 trận và số ngày nghỉ.

- **Báo cáo Bài tập lớn hoàn chỉnh:** [`BTL_IT3190_Nhom5.pdf`](BTL_IT3190_Nhom5.pdf) *(53 trang · chuẩn SoICT & yêu cầu `L0-intro.pdf`)*
- **Hướng dẫn cài đặt/chạy dạng văn bản (theo yêu cầu L0):** [`readme.txt`](readme.txt)

## Thành viên nhóm

| MSSV | Họ và tên | Vai trò chính |
|---|---|---|
| 202416356 | Nguyễn Đức Thiện | Kiến trúc, tải & làm sạch 12 CSV, giao diện Web Streamlit & tối ưu cache |
| 202416212 | Nguyễn Huy Hoàng | EDA 12 mùa, kỹ nghệ 19 đặc trưng chống rò rỉ, huấn luyện & đánh giá 4 mô hình |
| 202416381 | Dương Phương Tú | Đồng bộ 19 đặc trưng sang `src/features.py`, Refit Champion & đóng gói `.joblib` |
| 202416248 | Nguyễn Đăng Khoa | Bộ 35 kiểm thử tự động Pytest/AppTest & khắc phục `BUG-01..03` |
| 202416268 | Hồ Vương Long | Kiểm định VIF, trọng số `β`, Ablation 2.280 trận, trần thị trường & Báo cáo |

## Tổng quan dự án

| Thành phần | Nội dung |
|---|---|
| **Dữ liệu** | **4.560 trận sạch** qua 12 mùa giải `2014/15 – 2025/26` (tải sẵn 12 CSV công khai từ `Football-Data.co.uk`, không tự crawl). CSV gốc bất biến ở `data/raw/`, 12 CSV sạch và bảng đặc trưng ở `data/processed/`. |
| **Đặc trưng** | **19 đặc trưng tiền trận** chống Data Leakage (cập nhật theo lô cuối ngày `Date < T`): 6 biến phong độ chung 5 trận, 4 biến phong độ theo sân, 4 biến Elo động (`K=20`, sân nhà `+65`, hồi quy `25%` đầu mùa), 2 biến hiệu số phong độ và 3 biến ngày nghỉ (cắt trần `30` ngày). |
| **Thực nghiệm** | Chia tập nghiêm ngặt theo mùa: Warm-up `2014/15` (380), Train `2015/16–2022/23` (3.040), Validation `2023/24` (380), Test `2024/25–2025/26` (760). Đối sánh Dummy, Logistic Regression (`L2`), Random Forest (`300` cây, `depth=4, leaf=30`) và HistGradientBoosting (`lr=0,01, d=3`). |
| **Mô hình chọn** | **Multinomial Logistic Regression (`C=0.05`, `class_weight=None`)**, bọc trong `Pipeline(SimpleImputer → StandardScaler → LogisticRegression)` và Refit trên **3.420 trận Train + Val**. Đóng gói trọn bộ kèm lịch sử 4.560 trận vào `models/champion_logistic_regression.joblib`. |
| **Kiểm thử** | **36/36 bài kiểm thử tự động PASSED** (`pytest tests/ -v`) bao phủ dữ liệu (13), đặc trưng chống rò rỉ (12), mô hình & bundle (5) và giao diện Web AppTest (6). |

Trên **760 trận Test độc lập** (`2024/25 – 2025/26`), mô hình Champion đạt **Log Loss `1,0081`**, **Brier Score `0,6054`**, **RPS `0,2061`**, **ECE `0,0441`**, **Accuracy `49,87%`** và **Macro-F1 `0,3715`** — vượt trội có ý nghĩa thống kê trước Dummy (`Log Loss 1,0826`, `Acc 41,71%`), Random Forest và HistGradientBoosting theo Paired Bootstrap 95% CI, đồng thời thu giữ **83,1%** khoảng cải thiện Log Loss tới mốc trần thị trường nhà cái (`Market Avg`: `0,9929`, `Acc 51,84%`). Ở nhóm trận tự tin `≥ 65%`, độ chính xác đạt **68,07%**. Do bản chất hình học của quy tắc `argmax`, `Recall(D) = 0%`, nên giao diện Web hiển thị đồng thời cả 3 xác suất `P(H), P(D), P(A)`. Xem chi tiết tại [Đánh giá mô hình](docs/technical%20documentation/06_model_evaluation.md) và [Tổng kết dự án](docs/technical%20documentation/10_project_summary.md).

## Cài đặt, chạy Web và kiểm thử

Yêu cầu **Python 3.12+** (khuyến nghị Python 3.12 hoặc 3.13 khớp với `scikit-learn==1.8.0` trong `requirements.txt`). Tại thư mục gốc `project-ml-IT3190`:

```bash
# 1. Tạo và kích hoạt môi trường ảo
python -m venv .venv
# Windows PowerShell: .\.venv\Scripts\Activate.ps1
# macOS / Linux:      source .venv/bin/activate

# 2. Cài đặt các gói phụ thuộc
python -m pip install -r requirements.txt

# 3. Khởi chạy ứng dụng Web EPL Predictor (mặc định tại http://localhost:8501)
python -m streamlit run app.py
```

Các lệnh tái lập và kiểm chứng tùy chọn:

```bash
# Huấn luyện lại bundle Champion (models/champion_logistic_regression.joblib)
python scripts/train_champion.py

# Tái tạo kiểm định nâng cao (VIF, trọng số beta, RPS, ECE, Bootstrap, Ablation 6 mùa)
python scripts/evaluate_phase10_report.py

# Chạy toàn bộ 36 bài kiểm thử tự động
python -m pytest tests/ -v
```

> **Lưu ý nạp mô hình:** Repo đã kèm sẵn `models/champion_logistic_regression.joblib` để chạy ngay. Sau khi khắc phục `BUG-02` và `BUG-03`, `app.py` ưu tiên nạp trực tiếp bundle Champion và chỉ tự động fallback sang `models/model.joblib` nếu thiếu tệp chính (không còn phụ thuộc cứng vào file demo).

### Cách sử dụng ứng dụng Web
1. Mở địa chỉ Streamlit hiển thị trong terminal (`http://localhost:8501`).
2. Chọn hai câu lạc bộ khác nhau và ngày thi đấu sau mốc kết thúc huấn luyện (`20/05/2024`).
3. Bấm **Dự đoán** để xem nhãn dự đoán, biểu đồ 3 xác suất `H/D/A` và bảng so sánh Elo, phong độ 5 trận cùng số ngày nghỉ. Ứng dụng tự động chặn chọn trùng đội và cảnh báo nếu một đội chưa có lịch sử trước ngày chọn.

## Đọc tài liệu dự án theo thứ tự

| Khi cần | Mở tệp |
|---|---|
| Báo cáo Bài tập lớn hoàn chỉnh (PDF) | [`BTL_IT3190_Nhom5.pdf`](BTL_IT3190_Nhom5.pdf) |
| Hiểu bài toán, đầu vào và tiêu chí đánh giá | [Định nghĩa bài toán](docs/technical%20documentation/01_business_definition.md) |
| Hiểu nguồn dữ liệu và các quy tắc làm sạch `CL-01..04` | [Hiểu dữ liệu](docs/technical%20documentation/02_data_understanding.md) → [Notebook làm sạch](notebooks/02_data_cleaning.ipynb) |
| Xem phân bố kết quả EDA và các biểu đồ | [Khảo sát dữ liệu (EDA)](docs/technical%20documentation/03_eda.md) → [Biểu đồ](docs/figures/) |
| Theo dõi cách tạo 19 đặc trưng và chia tập | [Tiền xử lý dữ liệu](docs/technical%20documentation/04_data_preprocessing.md) → [Notebook tiền xử lý](notebooks/03_data_preprocessing.ipynb) |
| Xem lý do chọn Logistic Regression & kết quả Test | [Notebook thí nghiệm](notebooks/04_model_experiments.ipynb) → [Notebook đánh giá](notebooks/05_model_evaluation.ipynb) |
| Theo dõi đóng gói mô hình, mã Web và kiểm thử | [Đóng gói mô hình](docs/technical%20documentation/07_model_persistence.md) → [`src/features.py`](src/features.py) → [`app.py`](app.py) → [Kiểm thử](docs/technical%20documentation/09_testing.md) |

[Mục lục tài liệu kỹ thuật](docs/technical%20documentation/README.md) · [Tiến độ và bàn giao](docs/status.md) · [Phân công nhóm](docs/note/team_task.md) · [Sổ tay nhóm](docs/README.md)

![Ảnh minh họa giao diện ứng dụng EPL Predictor](src/assets/EPL_Predictor.png)
