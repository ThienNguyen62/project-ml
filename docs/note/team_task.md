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
| Xây dựng 19 đặc trưng tiền trận chống Data Leakage và chia tập theo thời gian | `notebooks/04_model_experiments.ipynb` |
| Huấn luyện, tinh chỉnh 4 ứng viên và chọn mô hình Champion (Phase 5) | `05_model_training.md` |
| Đánh giá 4 mô hình trên tập Test 2024/25–2025/26 và phân tích lỗi (Phase 6) | `06_model_evaluation.md` |
| Notebook đánh giá chi tiết, hiệu chuẩn xác suất và tầm quan trọng đặc trưng | `notebooks/05_model_evaluation.ipynb` |
| Xuất 4 biểu đồ so sánh mô hình, ma trận nhầm lẫn, calibration và feature importance | `docs/figures/` |
| Cập nhật nhật ký bàn giao và trạng thái hoàn thành Phase 5–6 | `docs/status.md` |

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
| Phase 3 – EDA | `03_eda.md` | Chưa làm |
| Phase 4B – Feature Engineering | `04_data_preprocessing.md` | Chưa làm |
| Phase 4C – Model Preprocessing | `04_data_preprocessing.md` | Chưa làm |
| Phase 5 – Model Training | `05_model_training.md` | Đã hoàn thành |
| Phase 6 – Model Evaluation | `06_model_evaluation.md` | Đã hoàn thành |
| Phase 7 – Model Persistence | `07_model_persistence.md` | Chưa làm |
| Phase 8 – Web Application | `08_web_application.md` | Chưa hoàn thiện |
| Phase 9 – Testing | `09_testing.md` | Chưa làm |
| Tổng kết dự án | `10_project_summary.md` | Chưa làm |

## 4. Lưu ý khi bàn giao

- Notebook khảo sát: `notebooks/01_data_understanding.ipynb`.
- Notebook làm sạch: `notebooks/02_data_cleaning.ipynb`.
- Dữ liệu sạch chưa được gộp, sắp xếp, tạo đặc trưng hoặc chia tập huấn luyện.
- Còn một trường hợp mâu thuẫn thống kê cú sút cần xác minh.
- Mỗi thành viên phải cập nhật tài liệu tương ứng và `docs/status.md` sau khi hoàn thành công việc.
