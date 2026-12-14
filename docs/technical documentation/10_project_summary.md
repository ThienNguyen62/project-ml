# Phase 10 – Tổng kết dự án và Báo cáo cuối kỳ

- **Ngày thực hiện:** 2026-12-14
- **Người thực hiện:** Hồ Vương Long (phối hợp tổng hợp kết quả toàn nhóm Nhóm 5 – IT3190)
- **Đầu vào:** 12 tệp CSV sạch (`data/processed/epl_*.csv`), bảng đặc trưng (`data/processed/features_12_seasons.csv`), gói mô hình chính (`models/champion_logistic_regression.joblib`), bộ 5 Jupyter Notebooks (`notebooks/01..05`), mã nguồn ứng dụng (`app.py`, `src/`), bộ kiểm thử (`tests/`) và 10 chương tài liệu kỹ thuật (`00`–`09`).
- **Đầu ra:**
  - Kịch bản kiểm định bổ sung chỉ-đọc [`scripts/evaluate_phase10_report.py`](../../scripts/evaluate_phase10_report.py) tái tạo toàn bộ phép đo VIF, tương quan Spearman, trọng số chuẩn hóa $\beta$, chỉ số RPS/ECE, đối chiếu Mốc trần Thị trường, Paired Bootstrap 95% CI, 4 dải tự tin, Top 10 trận bất ngờ và Ablation Rolling-Origin 6 mùa trực tiếp từ bundle đã khóa.
  - Báo cáo Bài tập lớn hoàn chỉnh [`Bao_cao_BTL_IT3190_Nhom_5.pdf`](../../Bao_cao_BTL_IT3190_Nhom_5.pdf) (bám sát mẫu trình bày học thuật SoICT và đầy đủ các yêu cầu trong `L0-intro.pdf`).
  - Ba biểu đồ phân tích tổng hợp bổ sung tại [`docs/figures/`](../figures/): [`phase10_end_to_end_pipeline.png`](../figures/phase10_end_to_end_pipeline.png), [`phase10_market_and_tiers.png`](../figures/phase10_market_and_tiers.png) và [`phase10_lr_weights_heatmap.png`](../figures/phase10_lr_weights_heatmap.png).

## 1. Tổng hợp kết quả toàn tuyến từ Dữ liệu đến Triển khai

| Giai đoạn | Phạm vi và Quyết định kỹ thuật | Kết quả thực đo & Bằng chứng |
|---|---|---|
| **Dữ liệu & Làm sạch** ([Phase 2](02_data_understanding.md), [Phase 4A](04_data_preprocessing.md)) | Kiểm kê 12 tệp CSV Football-Data.co.uk (`2014/15–2025/26`: 4.561 dòng, 35 cột giao / 183 cột hợp). Thực thi quy tắc `CL-01..CL-04`: loại 1 dòng trống mùa `2014/15`, chuẩn hóa 4.560 ngày sang `YYYY-MM-DD`, chuyển 2 ô closing `= 0` thành `NA`, gắn cờ cảnh báo `CL-04` (`AST=9 > AS=8`). | **4.560 trận sạch** (12 mùa × 380 trận), 6 cột cốt lõi đầy đủ 100%, 0 khóa trùng, bảo toàn SHA-256 dữ liệu gốc. |
| **Khảo sát EDA** ([Phase 3](03_eda.md)) | Thống kê phân phối kết quả, xu hướng bàn thắng và lợi thế sân nhà của 9 CLB góp mặt đủ 12 mùa (456 trận/đội). | `H = 44,41%` (2.025), `D = 23,75%` (1.083), `A = 31,84%` (1.452); trung bình `2,801` bàn/trận (chủ nhà `+0,285` bàn/trận); mùa COVID `2020/21` đảo chiều `A = 40,26% > H = 37,89%`. |
| **Đặc trưng & Chia tập** ([Phase 4B–4C](04_data_preprocessing.md)) | Trích xuất **19 đặc trưng tiền trận** (6 phong độ chung, 4 phong độ theo sân, 4 Elo có hồi quy đầu mùa 25%, 2 hiệu số phong độ, 3 ngày nghỉ) với cơ chế cập nhật theo lô cuối ngày chống rò rỉ (`Date < MatchDate`). Chia theo mùa giải. | Warm-up `2014/15` (380), Train `2015/16–2022/23` (3.040), Val `2023/24` (380), Test `2024/25–2025/26` (760). `Elo_Diff` có tương quan hạng Spearman cao nhất với hiệu số bàn thắng ($r_s = 0,4429$). |
| **Huấn luyện & Đóng gói** ([Phase 5](05_model_training.md), [Phase 7](07_model_persistence.md)) | So sánh Dummy, Logistic Regression, Random Forest và HistGradientBoosting trong `Pipeline` chống rò rỉ. Chọn **Logistic Regression (`C = 0.05`, `class_weight = None`)** đạt Val Log Loss `0,9347` tốt nhất; Refit trên 3.420 trận Train+Val và lưu bundle. | Sai biệt tối đa giữa `src/features.py` và notebook chỉ `2,27e-13`. Bundle `models/champion_logistic_regression.joblib` tái lập chính xác 100% chỉ số Test. |
| **Đánh giá & Đối chiếu trần thị trường** ([Phase 6](06_model_evaluation.md)) | Đánh giá trên **760 trận Test độc lập (`2024/25–2025/26`)** qua 6 thước đo xác suất/nhãn, kiểm định Paired Bootstrap (2.000 vòng) và đối chiếu xác suất ngụ ý từ tỷ lệ cược thị trường (`Bet365`, `Market Avg` đã khử overround 5,15%–5,52%). | Champion LR đạt **Log Loss = 1,0081**, **Brier = 0,6054**, **RPS = 0,2061**, **ECE = 0,0441**, **Accuracy = 49,87%**, **Macro-F1 = 0,3715** (vượt có ý nghĩa thống kê trước cả Dummy, RF và HGB; thu giữ **83,1%** khoảng cải thiện Log Loss tới mốc trần `Market Avg = 0,9929`). |
| **Ứng dụng Web & Kiểm thử** ([Phase 8](08_web_application.md), [Phase 9](09_testing.md)) | Xây dựng Streamlit UI (`app.py`, `src/dashboard.py`), tối ưu duyệt lịch sử + bộ nhớ đệm 2 tầng; xây dựng 36 bài kiểm thử Pytest & AppTest, khắc phục `BUG-01` (Elo đầu mùa), `BUG-02` & `BUG-03` (fallback mô hình cũ). | **36/36 bài kiểm thử PASSED (100%)** trong `2,59s`. Thời gian đổi cặp đấu giảm từ `5,00s` xuống **`0,28–0,31s`** (nhanh hơn ~16 lần). |

## 2. Kết quả phân tích chuyên sâu bổ sung cho Báo cáo cuối kỳ

Tham khảo khung đánh giá xác suất thể thao nâng cao, nhóm đã kiểm chứng thêm các phân tích định lượng trực tiếp trên dữ liệu và bundle đã khóa của dự án (không sửa dữ liệu hay mô hình):

1. **Đối chiếu Mốc trần Thị trường & Paired Bootstrap 95% CI trên 760 trận Test:**
   - `Champion LR` vs `Dummy (1,0826)`: $\Delta \text{Log Loss} = -0,0745$, KTC 95% `[-0,1014; -0,0469]`.
   - `Champion LR` vs `Random Forest (1,0169)`: $\Delta \text{Log Loss} = -0,0088$, KTC 95% `[-0,0174; -0,0003]`.
   - `Champion LR` vs `HistGradientBoosting (1,0256)`: $\Delta \text{Log Loss} = -0,0175$, KTC 95% `[-0,0279; -0,0070]`.
   - `Champion LR` vs `Market Avg (0,9929, Acc 51,84%)`: $\Delta \text{Log Loss} = +0,0152$, KTC 95% `[+0,0027; +0,0282]`.
2. **Phân rã theo 4 tầng độ tự tin $\max_c P(c)$ trên 760 trận Test:**
   - Cân bằng (`< 45%`, $n=227$): Accuracy `37,89%`, Log Loss `1,0900`, Hòa thực tế `24,23%`.
   - Nhỉnh hơn (`45%–55%`, $n=211$): Accuracy `44,08%`, Log Loss `1,0789`, Hòa thực tế đạt đỉnh `31,28%`.
   - Rõ rệt (`55%–65%`, $n=156$): Accuracy `55,77%`, Log Loss `0,9976`.
   - Áp đảo (`>= 65%`, $n=166$): Accuracy tăng vọt lên **`68,07%`**, Log Loss giảm sâu còn **`0,8159`**.
3. **Kiểm định Ablation đa mùa (Rolling-Origin `2018/19–2023/24`, $n = 2.280$ trận):**
   - Riêng 4 đặc trưng Elo giảm `-0,0956` Log Loss so với Dummy (`[-0,1129; -0,0785]`); bỏ nhóm Elo khỏi mô hình 19 biến làm Log Loss xấu đi `+0,0359` (`[+0,0240; +0,0476]`), khẳng định Elo là trụ cột dự báo cốt lõi.
4. **Thực nghiệm ngưỡng biên lớp Hòa (`|P(H) - P(A)| < 0,11` và `P(D) >= 0,24`, chọn trên Validation):**
   - Trên Test, Recall lớp Hòa tăng từ `0,00%` lên `14,21%` và Macro-F1 tăng từ `0,3715` lên `0,4128`, nhưng đánh đổi làm Accuracy tổng thể giảm từ `49,87%` xuống `47,11%` — củng cố quyết định giữ xác suất hiệu chuẩn gốc và hiển thị đồng thời cả 3 xác suất trên giao diện Web.

## 3. Cách tái tạo và kiểm chứng

```bash
python scripts/train_champion.py
python scripts/evaluate_phase10_report.py
python -m pytest tests/ -v
python -m streamlit run app.py
```

## 4. Hạn chế và hạng mục mở

- Chưa tích hợp dữ liệu ngoại sinh sát giờ bóng lăn (`xG`, đội hình xuất phát, chấn thương, lịch thi đấu cúp châu Âu).
- Cảnh báo `CL-04` (`AST=9 > AS=8` ở trận Newcastle – West Ham mùa 2021/22) vẫn giữ trạng thái ghi nhận chờ đối chiếu nguồn gốc; bộ 19 đặc trưng hiện tại không phụ thuộc cột cú sút.
- Kiểm tra trực quan bố cục giao diện trên màn hình điện thoại di động thực tế với tên CLB dài vẫn là bước rà soát bổ sung khi trình diễn demo.
