# Lưu và nạp mô hình

**Ngày thực hiện:** 2026-12-12  
**Phạm vi:** Phase 7 – Model Persistence

## 1. Mục tiêu

Đồng bộ công thức 19 đặc trưng tiền trận giữa notebook và `src/features.py`, huấn luyện lại mô hình Champion trên Train+Val, xuất bundle mới và kiểm chứng bằng tập Test 760 trận. Không ghi đè `models/model.joblib` demo hiện tại.

## 2. Đầu vào và đầu ra

- **Đầu vào:** 12 CSV trong `data/processed/epl_*.csv`, 4.560 trận, các mùa `2014/15–2025/26`.
- **Warm-up:** `2014/15`, 380 trận.
- **Train:** `2015/16–2022/23`, 3.040 trận.
- **Validation:** `2023/24`, 380 trận.
- **Train+Val:** `2015/16–2023/24`, 3.420 trận.
- **Test:** `2024/25–2025/26`, 760 trận.
- **Đầu ra:** `models/champion_logistic_regression.joblib`.
- **Mã tái tạo:** `scripts/train_champion.py`.
- **Kiểm tra:** `tests/test_model_persistence.py`.

## 3. Đồng bộ đặc trưng

[src/features.py](../../src/features.py) đã được cập nhật theo công thức trong notebook sau khi xác nhận thay đổi nghiệp vụ:

1. Phong độ tổng 5 trận: `Home_Points_5`, `Home_Goals_For_5`, `Home_Goals_Against_5`, `Away_Points_5`, `Away_Goals_For_5`, `Away_Goals_Against_5`.
2. Phong độ sân nhà/sân khách 5 trận: `Home_Venue_Points_5`, `Home_Venue_GD_5`, `Away_Venue_Points_5`, `Away_Venue_GD_5`.
3. Elo: `Home_Elo`, `Away_Elo`, `Elo_Diff`, `Elo_Home_Exp` với khởi tạo 1500, `K=20`, lợi thế sân nhà 65, hồi quy mùa 25% về 1500.
4. Chênh lệch và nghỉ: `Points_5_Diff`, `GD_5_Diff`, `Home_Rest_Days`, `Away_Rest_Days`, `Rest_Days_Diff`, cắt ngày nghỉ tối đa 30.

So sánh bảng sinh bởi `src.features.build_features()` với `data/processed/features_12_seasons.csv` đạt 4.560 dòng và sai biệt tuyệt đối lớn nhất trên 19 đặc trưng là `2.2737367544323206e-13`.

## 4. Quyết định huấn luyện

- Champion: Logistic Regression.
- `C=0.05`, `class_weight=None`, `max_iter=1000`, `random_state=42`.
- Pipeline: `SimpleImputer(strategy="median")` rồi `StandardScaler`, fit chỉ trên Train+Val.
- Không dùng dữ liệu sau ngày trận; Elo và lịch sử chỉ cập nhật sau khi ghi nhận các trận trong ngày.
- Xác suất ghép theo `model.classes_` và không giả định thứ tự cố định. Thứ tự xác suất lưu trong bundle là `['A', 'D', 'H']`.

## 5. Bundle mới

`models/champion_logistic_regression.joblib` lưu:

- `model`: pipeline đã huấn luyện.
- `feature_names`: đúng thứ tự 19 đặc trưng.
- `classes`: nhãn theo `model.classes_`.
- `training_seasons`: phạm vi Train, Val và Test.
- `train_end`: 2024-05-19.
- `trained_at`: thời điểm huấn luyện thực tế.
- `train_rows`: 3420.
- `test_rows`: 760.
- `match_history`: 4.560 trận nguồn để web tính đặc trưng.
- `elo_state`: Elo cuối của mỗi đội sau dữ liệu lịch sử.
- `test_metrics`: số liệu kiểm tra Test.

## 6. Số liệu thực đo

Chạy huấn luyện và nạp lại bundle:

| Chỉ số | Thực đo |
|---|---:|
| Log Loss | 1.008098 |
| Brier | 0.605422 |
| Accuracy | 49.8684% |
| Macro-F1 | 0.371477 |

Kiểm tra nạp lại bằng pytest:

- `760` trận Test.
- `feature_names == 19 tên theo đúng thứ tự`.
- `model.classes_ == ['A', 'D', 'H']`.
- 1 test đã chạy, pass.
- Cảnh báo: 10 DeprecationWarning từ joblib/NumPy trong phiên chạy, không làm fail kiểm tra.

## 7. Cách tái tạo

```powershell
.venv\Scripts\python.exe scripts\train_champion.py
.venv\Scripts\python.exe -m pytest -q tests/test_model_persistence.py
```

Không thay đổi `data/raw/` hoặc `data/processed/`; không ghi đè `models/model.joblib`.

## 8. Phần còn chờ

- Phase 8: tích hợp bundle mới vào toàn bộ luồng web và kiểm thử ngày thi đấu tương lai.
- Phase 9: kiểm thử hồi quy app, xử lý cặp đội trùng/lịch sử thiếu và tổng xác suất.
