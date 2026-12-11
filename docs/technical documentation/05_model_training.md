# Phase 5 – Huấn luyện mô hình (Model Training)

## 5.1. Tổng quan và phạm vi

Giai đoạn huấn luyện mô hình thực hiện trên bộ dữ liệu sạch 12 mùa Ngoại hạng Anh (`2014/15` – `2025/26`, tổng 4.560 trận) đã xuất từ Phase 4A tại [`data/processed/`](../../data/processed/). Toàn bộ thí nghiệm được triển khai và có thể tái tạo trong [Notebook thí nghiệm](../../notebooks/04_model_experiments.ipynb).

- **Ngày thực hiện:** 2026-12-11
- **Đầu vào:** 12 file CSV sạch `data/processed/epl_2014_2015.csv` đến `epl_2025_2026.csv` (mỗi mùa 380 trận, 6 cột cốt lõi `Date`, `HomeTeam`, `AwayTeam`, `FTHG`, `FTAG`, `FTR` không có giá trị thiếu).
- **Đầu ra:** Bảng so sánh 4 ứng viên mô hình trên tập Validation (`2023/24`), cấu hình siêu tham số tốt nhất cho từng mô hình và lựa chọn mô hình đại diện (Champion) để bàn giao sang [Phase 6 – Đánh giá mô hình](06_model_evaluation.md).

## 5.2. Chia tập dữ liệu theo thời gian

Tuân thủ thiết kế chống Data Leakage trong [Phase 1](01_business_definition.md#19-định-hướng-mô-hình-và-phương-pháp-thực-nghiệm), dữ liệu được chia theo ranh giới mùa giải:

| Tập dữ liệu | Mùa giải | Số trận | Vai trò |
|---|---|---:|---|
| Warm-up | `2014/15` | 380 | Khởi tạo lịch sử phong độ và điểm Elo; không đưa vào huấn luyện hay đánh giá |
| **Train** | `2015/16` – `2022/23` (8 mùa) | 3.040 | Huấn luyện các ứng viên mô hình |
| **Validation** | `2023/24` (1 mùa) | 380 | Tinh chỉnh siêu tham số và chọn mô hình tốt nhất |
| **Test** | `2024/25` – `2025/26` (2 mùa) | 760 | Kiểm tra cuối độc lập tại Phase 6 |
| **Tổng cộng** | **12 mùa** | **4.560** | |

## 5.3. Đặc trưng đầu vào và quy tắc chống Data Leakage

Để tránh rò rỉ dữ liệu, đặc trưng của mọi trận trong cùng một ngày `day` được tính trước từ lịch sử có `Date < day`, sau đó mới cập nhật kết quả và Elo của cả ngày đó. Các cột thống kê cú sút (`AS`, `AST`) tạm không sử dụng vì cảnh báo CL-04 còn Pending; các cột tỷ lệ cược thị trường không dùng để giữ mô hình thuần lịch sử thi đấu.

Bộ đầu vào gồm **19 đặc trưng tiền trận**:

1. **Phong độ 5 trận gần nhất (6 đặc trưng, kế thừa `src/features.py`):** `Home_Points_5`, `Home_Goals_For_5`, `Home_Goals_Against_5`, `Away_Points_5`, `Away_Goals_For_5`, `Away_Goals_Against_5`.
2. **Phong độ sân nhà / sân khách 5 trận gần nhất (4 đặc trưng):** `Home_Venue_Points_5`, `Home_Venue_GD_5`, `Away_Venue_Points_5`, `Away_Venue_GD_5`.
3. **Sức mạnh tích lũy Elo (4 đặc trưng):** `Home_Elo`, `Away_Elo`, `Elo_Diff`, `Elo_Home_Exp` (khởi tạo 1500, $K=20$, lợi thế sân nhà 65, hồi quy 25% về 1500 ở đầu mỗi mùa mới).
4. **Chênh lệch phong độ và ngày nghỉ (5 đặc trưng):** `Points_5_Diff`, `GD_5_Diff`, `Home_Rest_Days`, `Away_Rest_Days`, `Rest_Days_Diff` (số ngày nghỉ từ trận trước, cắt ngưỡng ở 30 ngày).

Các giá trị thiếu ở vòng đầu tiên của đội mới thăng hạng (143 ô trên Train, 11 ô trên Validation, 11 ô trên Test) được điền bằng trung vị (`SimpleImputer(strategy="median")`) chỉ fit trên tập Train bên trong `sklearn.pipeline.Pipeline`.

## 5.4. Ứng viên mô hình và tinh chỉnh siêu tham số

Thứ tự xác suất được ghép chuẩn theo `model.classes_` (`['A', 'D', 'H']`) khi tính `log_loss` và Brier Score. Chỉ số ưu tiên để chọn cấu hình là **Validation Log Loss** (vì bài toán xuất phân phối xác suất 3 cửa H/D/A).

| Mô hình | Tiền xử lý trong Pipeline | Không gian tìm kiếm | Cấu hình tốt nhất (theo Val Log Loss) |
|---|---|---|---|
| **Dummy Classifier** | Không | `strategy="prior"` | `strategy="prior"` (baseline phân phối lớp Train) |
| **Logistic Regression** | `SimpleImputer(median)` + `StandardScaler` | `C` ∈ `{0.005, 0.01, 0.05, 0.1, 0.5, 1.0, 5.0}`, `class_weight` ∈ `{None, "balanced"}` | `C=0.05`, `class_weight=None`, `max_iter=1000` |
| **Random Forest** | `SimpleImputer(median)` | `n_estimators=300`, `max_depth` ∈ `{4, 6, 8, 10}`, `min_samples_leaf` ∈ `{5, 10, 20, 30}`, `max_features` ∈ `{"sqrt", 0.5}` | `n_estimators=300`, `max_depth=4`, `min_samples_leaf=30`, `max_features=0.5` |
| **Gradient Boosting (HGB / XGBoost)\*** | `SimpleImputer(median)` | `learning_rate` ∈ `{0.01, 0.03, 0.05}`, `max_depth` ∈ `{2, 3, 4}`, `min_samples_leaf` ∈ `{20, 40, 60}`, `l2_regularization` ∈ `{1.0, 5.0, 10.0}` | `learning_rate=0.01`, `max_iter=200`, `max_depth=3`, `min_samples_leaf=60`, `l2_regularization=1.0` |

> \* **Ghi chú môi trường:** Môi trường chạy thực nghiệm không có gói `xgboost` cài sẵn, nên nhóm sử dụng `HistGradientBoostingClassifier` của scikit-learn (thuật toán cây tăng cường theo histogram tương đương). Trong `notebooks/04_model_experiments.ipynb` đã viết sẵn nhánh tự động chạy `XGBClassifier` khi môi trường cục bộ cài thêm `xgboost`.

## 5.5. Kết quả chọn mô hình trên tập Validation (2023/24, n = 380)

| Mô hình | Log Loss ↓ | Brier Score ↓ | Accuracy ↑ | Macro-F1 ↑ |
|---|---:|---:|---:|---:|
| Dummy Classifier (Prior) | 1.0540 | 0.6371 | 0.4605 | 0.2102 |
| **Logistic Regression (`C=0.05`)** | **0.9347** | **0.5508** | 0.5816 | 0.4289 |
| Random Forest (`depth=4, leaf=30`) | 0.9397 | 0.5539 | 0.5763 | 0.4198 |
| Gradient Boosting (HGB) | 0.9399 | 0.5528 | **0.5895** | **0.4328** |

### Quyết định chọn mô hình và lý do

1. **Chọn Logistic Regression (`C=0.05`, `class_weight=None`) làm mô hình Champion:** Đạt **Log Loss = 0.9347** và **Brier Score = 0.5508** tốt nhất trên tập Validation (giảm 0.1193 Log Loss so với Dummy). Với dữ liệu bóng đá có mức nhiễu cao (~3.040 mẫu Train), mô hình tuyến tính có điều chuẩn mạnh cho phân phối xác suất mượt, ít quá khớp (overfitting) hơn các mô hình cây.
2. **Đánh đổi với `class_weight="balanced"`:** Thử nghiệm cho thấy dùng `class_weight="balanced"` giúp đẩy Macro-F1 lên nhưng làm xấu đáng kể Log Loss và Brier Score do bóp méo xác suất thực của ba cửa. Vì đầu ra ứng dụng là xác suất thực tế cho người dùng, nhóm giữ `class_weight=None`.
3. **Khả năng tái tạo:** Chạy toàn bộ `notebooks/04_model_experiments.ipynb` với `random_state=42`. Chưa ghi đè `models/model.joblib` của bản demo (việc đóng gói mô hình chính thức thuộc Phase 7).
