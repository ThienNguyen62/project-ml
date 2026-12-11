# Phase 6 – Đánh giá mô hình (Model Evaluation)

## 6.1. Tổng quan và thiết lập đánh giá

Giai đoạn đánh giá kiểm chứng khả năng tổng quát hóa của 4 mô hình đã chốt ở [Phase 5](05_model_training.md) trên tập kiểm tra độc lập gồm **2 mùa giải gần nhất (`2024/25` và `2025/26`, tổng 760 trận)**. Toàn bộ kết quả và biểu đồ được tái tạo trong [Notebook đánh giá](../../notebooks/05_model_evaluation.ipynb).

- **Ngày thực hiện:** 2026-12-11
- **Thứ tự nhãn:** Khớp tuyệt đối theo `model.classes_` (`['A', 'D', 'H']`) khi tính Log Loss và Brier Score; bảng nhầm lẫn trình bày theo thứ tự nghiệp vụ `H` (Chủ nhà thắng), `D` (Hòa), `A` (Đội khách thắng).
- **Quy trình huấn luyện trước khi kiểm tra:** Đánh giá ở cả hai kịch bản — giữ nguyên mô hình huấn luyện trên Train (`2015/16–2022/23`, n = 3.040) và huấn luyện lại (refit) trên Train + Validation (`2015/16–2023/24`, n = 3.420) với đúng siêu tham số đã chốt.

## 6.2. Kết quả so sánh 4 mô hình trên tập Test (2024/25–2025/26, n = 760)

### Kịch bản A – Huấn luyện trên Train (`2015/16–2022/23`, n = 3.040)

| Mô hình | Log Loss ↓ | Brier Score ↓ | Accuracy ↑ | Macro-F1 ↑ |
|---|---:|---:|---:|---:|
| Dummy Classifier (Prior) | 1.0822 | 0.6557 | 0.4171 | 0.1962 |
| **Logistic Regression (`C=0.05`)** | **1.0093** | **0.6061** | 0.4987 | 0.3716 |
| Random Forest (`depth=4, leaf=30`) | 1.0178 | 0.6099 | **0.5066** | **0.3773** |
| Gradient Boosting (HGB) | 1.0224 | 0.6122 | 0.4961 | 0.3678 |

### Kịch bản B – Huấn luyện lại trên Train + Val (`2015/16–2023/24`, n = 3.420) *(Báo cáo chính)*

| Mô hình | Log Loss ↓ | Brier Score ↓ | Accuracy ↑ | Macro-F1 ↑ |
|---|---:|---:|---:|---:|
| Dummy Classifier (Prior) | 1.0826 | 0.6559 | 0.4171 | 0.1962 |
| **Logistic Regression (`C=0.05`)** | **1.0081** | **0.6054** | 0.4987 | **0.3715** |
| Random Forest (`depth=4, leaf=30`) | 1.0169 | 0.6095 | **0.5039** | 0.3707 |
| Gradient Boosting (HGB) | 1.0256 | 0.6145 | 0.4934 | 0.3694 |

![So sánh 4 mô hình trên Validation và Test](../figures/phase6_model_comparison.png)

**Nhận xét tổng hợp:**
- **Logistic Regression** tiếp tục giữ vị trí #1 trên tập Test ở cả hai chỉ số xác suất cốt lõi (**Log Loss = 1.0081**, **Brier Score = 0.6054**), khẳng định tính nhất quán từ Validation sang Test và không bị quá khớp.
- So với Dummy baseline trên Test, mô hình Champion giảm **0.0745 Log Loss** (-6.88%), giảm **0.0505 Brier Score** (-7.70%) và tăng **+8.16 điểm phần trăm Accuracy** (từ 41.71% lên 49.87%).
- Hiệu năng trên Test (`Log Loss ≈ 1.008`, `Acc ≈ 50%`) thấp hơn Validation (`2023/24`, `Log Loss ≈ 0.935`, `Acc ≈ 58%`) phản ánh tính biến động tự nhiên giữa các mùa Ngoại hạng Anh: mùa `2023/24` có tỷ lệ chủ nhà thắng cao (46.1%) và ít hòa (21.6%), trong khi giai đoạn `2024/25–2025/26` cân bằng hơn với tỷ lệ hòa tăng lên **25.9%** (197/760 trận).

## 6.3. Đánh giá chi tiết theo lớp H / D / A và Ma trận nhầm lẫn

### Ma trận nhầm lẫn – Logistic Regression (Refit Champion, Test n = 760)

| Thực tế \ Dự đoán | Dự đoán `H` | Dự đoán `D` | Dự đoán `A` | Tổng thực tế |
|---|---:|---:|---:|---:|
| **Thực tế `H` (Chủ thắng)** | **256** | 0 | 61 | 317 |
| **Thực tế `D` (Hòa)** | 125 | **0** | 72 | 197 |
| **Thực tế `A` (Khách thắng)** | 122 | 1 | **123** | 246 |
| **Tổng dự đoán** | **503** | **1** | **256** | **760** |

### Chỉ số theo từng lớp (Classification Report – Logistic Regression)

| Lớp | Precision | Recall | F1-score | Support (Số trận) |
|---|---:|---:|---:|---:|
| `H` (Chủ nhà thắng) | 0.5089 | 0.8076 | 0.6244 | 317 |
| `D` (Hòa) | 0.0000 | 0.0000 | 0.0000 | 197 |
| `A` (Đội khách thắng) | 0.4805 | 0.5000 | 0.4900 | 246 |
| **Macro Avg** | **0.3298** | **0.4359** | **0.3715** | **760** |

![Ma trận nhầm lẫn trên tập Test](../figures/phase6_confusion_matrices.png)

## 6.4. Độ ổn định theo từng mùa kiểm tra

| Mùa kiểm tra | Số trận | Tỷ lệ thực tế (H / D / A) | Log Loss ↓ | Brier Score ↓ | Accuracy ↑ | Macro-F1 ↑ |
|---|---:|---|---:|---:|---:|---:|
| `2024/25` | 380 | 40.8% / 24.5% / 34.7% | 0.9900 | 0.5938 | 0.5184 | 0.3885 |
| `2025/26` | 380 | 42.6% / 27.4% / 30.0% | 1.0261 | 0.6170 | 0.4789 | 0.3523 |
| **Gộp Test** | **760** | **41.7% / 25.9% / 32.4%** | **1.0081** | **0.6054** | **0.4987** | **0.3715** |

Mùa `2025/26` có tỷ lệ trận Hòa tăng lên 27.4% (104/380 trận — cao nhất trong các mùa gần đây), khiến Log Loss tăng nhẹ 0.0361 và Accuracy giảm 3.95 điểm phần trăm so với mùa `2024/25`.

## 6.5. Độ hiệu chuẩn xác suất và Tầm quan trọng đặc trưng

### Hiệu chuẩn xác suất (Calibration)

![Đường cong hiệu chuẩn xác suất](../figures/phase6_calibration_curve.png)

Thống kê xác suất dự đoán của mô hình Champion trên 760 trận Test:
- **`H`:** Trung bình 45.95% (phạm vi 4.2% – 91.6%) so với tần suất thực tế 41.71%.
- **`D`:** Trung bình 22.92% (phạm vi 6.7% – **35.53%**) so với tần suất thực tế 25.92%.
- **`A`:** Trung bình 31.13% (phạm vi 1.7% – 84.2%) so với tần suất thực tế 32.37%.

Đường cong hiệu chuẩn của cả ba lớp bám khá sát đường chéo lý tưởng, xác nhận mô hình đưa ra ước lượng xác suất đáng tin cậy thay vì quá tự tin.

### Tầm quan trọng đặc trưng (Permutation Importance theo Log Loss trên Validation)

![Tầm quan trọng đặc trưng](../figures/phase6_feature_importance.png)

Nhóm đặc trưng đóng góp mạnh nhất vào việc giảm Log Loss gồm: `Home_Elo` (+0.0461), `Elo_Home_Exp` (+0.0374), `Elo_Diff` (+0.0295), `Home_Venue_GD_5` (+0.0193) và `Home_Venue_Points_5` (+0.0092). Sức mạnh dài hạn (Elo) và phong độ sân nhà 5 trận gần nhất mang lại tín hiệu dự báo rõ rệt hơn nhiều so với số ngày nghỉ (`Rest_Days`).

## 6.6. Phân tích lỗi và khuyến nghị bàn giao

1. **Nguyên nhân lớp Hòa (`D`) có Recall = 0% khi lấy `argmax`:** Đây là hiện tượng phổ biến trong dự đoán bóng đá đa lớp. Xác suất hòa cao nhất mà mô hình gán chỉ đạt **35.53%**, do đó tổng xác suất của hai cửa thắng còn lại luôn $\ge 64.5\%$ và gần như luôn có một cửa (`H` hoặc `A`) lớn hơn `D`. Vì vậy, trên giao diện Web App, việc **hiển thị đầy đủ 3 xác suất `P(H)`, `P(D)`, `P(A)`** có giá trị thực tiễn cao hơn nhiều so với chỉ nhìn nhãn `argmax`.
2. **Hạn chế dữ liệu hiện tại:** Mô hình chỉ dùng kết quả và bàn thắng lịch sử; chưa có thông tin chấn thương, đội hình ra sân, động lực thi đấu cuối mùa hay dữ liệu bàn thắng kỳ vọng (xG).
3. **Bàn giao sang Phase 7 (Model Persistence) và Phase 8 (Web Application):**
   - Khuyến nghị đóng gói **Logistic Regression (`C=0.05`)** cùng hàm tính 19 đặc trưng chống Data Leakage vào `src/features.py` và lưu bundle mới tại `models/model.joblib` (thực hiện ở Phase 7).
   - Cần đồng bộ công thức 19 đặc trưng giữa notebook huấn luyện và `src/features.py` trước khi cập nhật `app.py`.
