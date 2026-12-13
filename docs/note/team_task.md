## 1. Công việc đã hoàn thành – Thiện

| Công việc | Tài liệu |
|---|---|
| Thiết lập dự án và kiến trúc hệ thống | `00_system_architecture.md` |
| Xác định bài toán và mục tiêu | `01_business_definition.md` |
| Thu thập dữ liệu 12 mùa giải | `data/raw/` |
| Khảo sát và đánh giá dữ liệu | `02_data_understanding.md` |
| Làm sạch và kiểm chứng dữ liệu (4.1–4.3) | `04_data_preprocessing.md` |
| Xuất 12 CSV sạch, tổng cộng 4.560 trận | `data/processed/` |


### Công việc đã hoàn thành – Hoàng

| Công việc | Tài liệu |
|---|---|
| Khảo sát dữ liệu 12 mùa giải (Phase 3 – EDA) và xuất 3 biểu đồ | `03_eda.md`, `notebooks/01_explore_data.ipynb` |
| Tích hợp 12 mùa, xây dựng 19 đặc trưng chống Data Leakage và chia tập (Phase 4B–4C) | `04_data_preprocessing.md`, `notebooks/03_data_preprocessing.ipynb` |
| Xuất bảng đặc trưng 12 mùa giải | `data/processed/features_12_seasons.csv` |
| Huấn luyện, tinh chỉnh 4 ứng viên và chọn mô hình Champion (Phase 5) | `05_model_training.md`, `notebooks/04_model_experiments.ipynb` |
| Đánh giá 4 mô hình trên tập Test 2024/25–2025/26 và phân tích lỗi (Phase 6) | `06_model_evaluation.md`, `notebooks/05_model_evaluation.ipynb` |
| Xuất toàn bộ 8 biểu đồ EDA, tương quan đặc trưng và đánh giá mô hình | `docs/figures/` |
| Cập nhật nhật ký bàn giao và trạng thái tiến độ Phase 3–6 | `docs/status.md` |

### Công việc đã hoàn thành – Khoa

| Công việc | Tài liệu |
|---|---|
| Kiểm thử dữ liệu 12 mùa giải, tổng cộng 4.560 trận (13 test) | `tests/test_phase9_data.py` |
| Kiểm thử 19 đặc trưng, Data Leakage và tính nhất quán giữa Training và Inference (12 test) | `tests/test_phase9_features.py` |
| Kiểm thử mô hình, preprocessing pipeline và xác suất trên 760 trận Test (4 test) | `tests/test_phase9_model.py` |
| Kiểm thử tích hợp ứng dụng web và cơ chế fallback (6 test) | `tests/test_phase9_web.py` |
| Phát hiện và sửa lỗi không nhất quán Elo khi chuyển mùa giải (BUG-01) | `src/features.py` |
| Phát hiện và sửa lỗi phụ thuộc mô hình demo cũ (BUG-02) | `app.py` |
| Phát hiện và sửa lỗi không tương thích đặc trưng của mô hình dự phòng (BUG-03) | `app.py` |
| Bổ sung kiểm thử trường hợp biên và kiểm thử hồi quy toàn hệ thống đạt 36/36 test PASSED | `tests/` |
| Hoàn thiện tài liệu kỹ thuật và tổng hợp kết quả kiểm thử Phase 9 | `09_testing.md` |
| Cập nhật nhật ký bàn giao và trạng thái tiến độ | `docs/status.md` |


## 2. Thành viên cần đọc trước khi làm việc

- `01_business_definition.md`: Hiểu bài toán, mục tiêu, đầu vào và đầu ra.
- `02_data_understanding.md`: Hiểu cấu trúc, ý nghĩa và chất lượng dữ liệu.
- `04_data_preprocessing.md` – Phần A: Hiểu quy trình làm sạch.
- `docs/status.md`: Nắm tiến độ hiện tại.
- `docs/note/git.md`: Nắm quy trình làm việc với Git.

Sử dụng dữ liệu tại `data/processed/`. Không chỉnh sửa dữ liệu gốc.

## 3. Công việc còn lại

| Công việc | Tài liệu cần cập nhật | Trạng thái |
|---|---|---|
| Phase 3 – EDA | `03_eda.md` | Đã hoàn thành |
| Phase 4B – Feature Engineering | `04_data_preprocessing.md` | Đã hoàn thành |
| Phase 4C – Model Preprocessing | `04_data_preprocessing.md` | Đã hoàn thành |
| Phase 5 – Model Training | `05_model_training.md` | Đã hoàn thành |
| Phase 6 – Model Evaluation | `06_model_evaluation.md` | Đã hoàn thành |
| Phase 7 – Model Persistence | `07_model_persistence.md` | Đã hoàn thành |
| Phase 8 – Web Application | `08_web_application.md` | Chưa hoàn thiện |
| Phase 9 – Testing | `09_testing.md` | Đã hoàn thành |
| Tổng kết dự án | `10_project_summary.md` | Chưa làm |

## 4. Lưu ý khi bàn giao

- Notebook khảo sát: `notebooks/01_data_understanding.ipynb`.
- Notebook làm sạch: `notebooks/02_data_cleaning.ipynb`.
- Dữ liệu sạch chưa được gộp, sắp xếp, tạo đặc trưng hoặc chia tập huấn luyện.
- Còn một trường hợp mâu thuẫn thống kê cú sút cần xác minh.
- Mỗi thành viên phải cập nhật tài liệu tương ứng và `docs/status.md` sau khi hoàn thành công việc.