# Trạng thái và bàn giao

## Hiện tại

- Bước 2.1 đã kiểm kê 12 CSV gốc từ 2014/15 đến 2025/26 bằng Pandas. Có 4.561 bản ghi đọc được, 35 cột chung và 183 tên cột trong tập hợp. Xem [dữ liệu đầu vào](technical%20documentation/02_data_understanding.md).
- Web hiện dùng bảng 380 trận mùa 2023/24 và bundle mô hình demo. Logic phong độ nằm trong [src/features.py](../src/features.py), giao diện trong [app.py](../app.py).
- **Phase 2 – Data Understanding đã hoàn thành (2.1–2.8).** [Notebook](../notebooks/01_data_understanding.ipynb) đã chạy toàn bộ và số liệu tổng hợp đã được kiểm chứng.
- **Phase 4 · Phần A – Basic Data Cleaning đã hoàn thành (4.1–4.3).** Đã xuất và đọc lại 12 CSV sạch riêng theo mùa, tổng cộng 4.560 bản ghi. Cảnh báo cú sút vẫn Pending đối chiếu nguồn. Xem [kết quả bàn giao](technical%20documentation/04_data_preprocessing.md#kết-quả-bàn-giao-phần-a).

- **Phase 3 – EDA đã hoàn thành.** Phân tích 4.560 trận sạch qua 12 mùa (`H=44,41%`, `D=23,75%`, `A=31,84%`, trung bình `2,801` bàn/trận), làm rõ lợi thế sân nhà và biến cố mùa COVID `2020/21`, xuất 3 biểu đồ vào `docs/figures/`. Xem [Phase 3](technical%20documentation/03_eda.md) và [notebook EDA](../notebooks/01_explore_data.ipynb).
- **Phase 4 · Phần B & C – Feature Engineering & Model Preprocessing đã hoàn thành (4.4–4.9).** Tích hợp 12 mùa, tạo và kiểm chứng chống leakage cho 19 đặc trưng tiền trận, chia tập theo thời gian và xuất `data/processed/features_12_seasons.csv` cùng biểu đồ tương quan. Xem [Phase 4](technical%20documentation/04_data_preprocessing.md) và [notebook tiền xử lý](../notebooks/03_data_preprocessing.ipynb).
- **Phase 5 – Model Training đã hoàn thành.** Huấn luyện và tinh chỉnh 4 ứng viên mô hình (Dummy, Logistic Regression, Random Forest, Gradient Boosting HGB đại diện XGBoost) trên 19 đặc trưng tiền trận chống Data Leakage (Train `2015/16–2022/23`, Val `2023/24`). Chọn **Logistic Regression (`C=0.05`)** làm Champion với Validation Log Loss = 0.9347, Brier = 0.5508. Xem [Phase 5](technical%20documentation/05_model_training.md) và [notebook thí nghiệm](../notebooks/04_model_experiments.ipynb).
- **Phase 6 – Model Evaluation đã hoàn thành.** Đánh giá 4 mô hình trên tập Test độc lập `2024/25–2025/26` (760 trận): Logistic Regression (refit Train+Val) đạt Log Loss = 1.0081, Brier = 0.6054, Accuracy = 49.87%, Macro-F1 = 0.3715 (vượt Dummy ở mọi chỉ số). Đã xuất 4 biểu đồ đánh giá vào `docs/figures/` và phân tích lỗi lớp Hòa (`D`). Xem [Phase 6](technical%20documentation/06_model_evaluation.md) và [notebook đánh giá](../notebooks/05_model_evaluation.ipynb).

## Bàn giao gần nhất

**2026-12-12 · Phase 7 – Model Persistence** · Đồng bộ `src/features.py` với 19 đặc trưng tiền trận trong notebook; sai biệt tối đa giữa bảng mới và `features_12_seasons.csv` chỉ `2.2737367544323206e-13`. Tái huấn luyện Logistic Regression `C=0.05` trên Train+Val (`2015/16–2023/24`, 3.420 trận), lưu bundle mới `models/champion_logistic_regression.joblib` kèm 19 tên đặc trưng, `model.classes_`, mùa huấn luyện, ngày huấn luyện, lịch sử 4.560 trận và Elo cuối. Nạp lại bundle cho 760 trận Test đạt Log Loss `1.008098`, Brier `0.605422`, Accuracy `49.8684%`, Macro-F1 `0.371477`; pytest pass 1 test. Không ghi đè demo `models/model.joblib` và không sửa dữ liệu raw/processed. Còn đợi: kiểm thử tích hợp web và Phase 8–9.

**2026-12-11 · Phase 4B & 4C – Feature Engineering & Model Preprocessing (4.4–4.9)** · Hoàn thiện [notebook tiền xử lý](../notebooks/03_data_preprocessing.ipynb) và bổ sung Phần B, C vào [chương 04](technical%20documentation/04_data_preprocessing.md). Tích hợp 12 CSV sạch (4.560 trận), xây dựng 19 đặc trưng tiền trận chống Data Leakage (cập nhật theo ngày), kiểm chứng thủ công khớp 100%, xuất `data/processed/features_12_seasons.csv` và biểu đồ tương quan `docs/figures/phase4_feature_correlation.png`. Thiết lập pipeline `SimpleImputer(median)` + `StandardScaler` fit chỉ trên Train. Giữ nguyên Phần A và 12 CSV sạch theo mùa.

**2026-12-11 · Phase 3 – EDA** · Hoàn thiện [notebook EDA](../notebooks/01_explore_data.ipynb) và [chương 03](technical%20documentation/03_eda.md) trên 4.560 trận sạch (`2014/15–2025/26`). Thống kê phân bố H/D/A theo mùa, xu hướng bàn thắng (`2,801` bàn/trận; đỉnh `3,28` mùa `2023/24`), lợi thế sân nhà của 9 đội góp mặt đủ 12 mùa và bất thường mùa COVID `2020/21` (`A=40,26% > H=37,89%`). Xuất 3 biểu đồ vào `docs/figures/`.

**2026-12-11 · Phase 6 – Model Evaluation** · Hoàn thiện [notebook đánh giá](../notebooks/05_model_evaluation.ipynb) và [chương 06](technical%20documentation/06_model_evaluation.md). Đánh giá 4 mô hình trên tập Test `2024/25–2025/26` (760 trận) với thứ tự nhãn khớp `model.classes_`. Logistic Regression (refit Train+Val) dẫn đầu về xác suất (Log Loss = 1.0081, Brier = 0.6054, Acc = 49.87%, Macro-F1 = 0.3715), vượt Dummy baseline (Log Loss = 1.0826, Acc = 41.71%). Đã xuất 4 biểu đồ so sánh, ma trận nhầm lẫn, hiệu chuẩn xác suất và tầm quan trọng đặc trưng vào `docs/figures/`. Phân tích rõ nguyên nhân Recall lớp `D` bằng 0% theo `argmax`. Còn chờ: Phase 7 đồng bộ `src/features.py` và lưu `models/model.joblib` mới.

**2026-12-11 · Phase 5 – Model Training** · Hoàn thiện [notebook thí nghiệm](../notebooks/04_model_experiments.ipynb) và [chương 05](technical%20documentation/05_model_training.md). Xây dựng 19 đặc trưng tiền trận chống Data Leakage (phong độ 5 trận, phong độ sân nhà/khách, Elo hồi quy mùa, ngày nghỉ) từ 12 CSV sạch (`data/processed/`), chia theo thời gian Warm-up `2014/15` (380), Train `2015/16–2022/23` (3.040), Val `2023/24` (380), Test `2024/25–2025/26` (760). Tinh chỉnh và so sánh 4 ứng viên; chọn Logistic Regression (`C=0.05`) đạt Val Log Loss = 0.9347 thấp nhất. Lưu ý: dùng `HistGradientBoostingClassifier` thay thế `xgboost` trong môi trường không cài sẵn (notebook có nhánh tự động cho `XGBClassifier`). Không sửa `data/raw/`, `data/processed/` và `models/model.joblib` demo.

**2026-12-11 · Bước 4.3 – Validation & Export** · Hai lượt chạy toàn bộ notebook từ kernel Python 3.12.16 mới đều đạt kiểm chứng. Đã xuất 12 CSV UTF-8 vào `data/processed/` và đọc lại khớp DataFrame sạch. Mã băm đầu ra khớp giữa hai lượt, mã băm CSV gốc và demo được giữ nguyên. Hai hệ số closing được đọc lại thành NaN. Trường hợp `AST=9`, `AS=8` vẫn Pending. Phần B chưa bắt đầu.

**2026-12-11 · Bước 4.2 – Data Cleaning** · Đã chạy lại toàn bộ [notebook làm sạch](../notebooks/02_data_cleaning.ipynb) trên kernel Python 3.12 mới. Đã loại một bản ghi trống khỏi DataFrame, chuẩn hóa 4.560 ngày, đánh dấu hai ô closing không khả dụng và giữ nguyên cảnh báo `AST=9`, `AS=8`. Đã kiểm tra các ô thiếu khác, cấu trúc cột, thứ tự bản ghi và mã băm CSV. Kết quả chỉ nằm trong bộ nhớ khi notebook chạy. Bước 4.3 đang chờ.

**2026-12-11 · Bước 4.1 – Cleaning Rules** · Đã đối chiếu bốn mục Pending của Phase 2 và ghi quy tắc CL-01–CL-04. Đã khởi tạo [notebook làm sạch](../notebooks/02_data_cleaning.ipynb) với tổng quan, đầu vào, đầu ra dự kiến, phạm vi và tiêu chí kiểm chứng. Mỗi mùa sẽ có một CSV sạch riêng, giữ tên và thứ tự cột cùng thứ tự tương đối của bản ghi. Bước này chỉ đặc tả quy tắc.

**2026-12-11 · Bước 2.8 – Hoàn thành Phase 2** · Đã tổng hợp phát hiện, ảnh hưởng và hướng xử lý, đối chiếu bốn mục Pending hiện có của Phase 4. Chạy thành công 43 cell code bằng Python 3.12.16 và Pandas 2.2.3. Đầu ra bước 2.1–2.7 và mã băm của 12 CSV gốc khớp trước và sau lần chạy. Nguồn, điều kiện sử dụng và mốc khả dụng của dữ liệu thị trường vẫn cần xác minh. Xem [tổng hợp Phase 2](technical%20documentation/02_data_understanding.md#28-data-understanding-summary).

**2026-12-11 · Bước 2.7 – Data Consistency** · Đã chạy lại notebook bằng Python 3.12.16 và đối chiếu đầu ra cũ. Phát hiện cú sút từ bước 2.6 được dẫn lại một lần. Có 760 ngày ghi năm hai chữ số và 3.800 ngày ghi năm bốn chữ số. Kiểm tra phạm vi mùa, tên đội và cặp đấu chưa phát hiện mâu thuẫn. Đã ghi đề xuất chuẩn hóa ngày ở Phase 4 với trạng thái Pending. Xem [kiểm tra tính nhất quán](technical%20documentation/02_data_understanding.md#27-data-consistency).

**2026-12-11 · Bước 2.6 – Data Validity** · Đã chạy notebook bằng Python 3.12.16 và Pandas 2.2.3, phát hiện hai hệ số closing bằng 0 và một trường hợp sút trúng đích vượt tổng cú sút, cùng ở mùa 2021/22. Đã ghi đề xuất đối chiếu và xử lý ở Phase 4 với trạng thái Pending. Xem [quy tắc và kết quả kiểm tra](technical%20documentation/02_data_understanding.md#26-data-validity).

**2026-12-11 · Bước 2.5 – Duplicate Data** · Kiểm tra 4.561 bản ghi theo toàn dòng và 4.560 bản ghi theo khóa trận, cả trong từng CSV và giữa 12 CSV. Kết quả 0 nhóm trùng và 0 nhóm mâu thuẫn. Đã chạy lại notebook bằng Python 3.12.16 và đối chiếu đầu ra các bước trước. Xem [kiểm tra dữ liệu trùng](technical%20documentation/02_data_understanding.md#25-duplicate-data).

**2026-12-11 · Kiểm chứng bước 2.4** · Đã chạy lại notebook và đối chiếu tổng theo chín nhóm với tổng theo mùa. Kết quả khớp 7.688 ô thiếu, gồm 68 ô của một bản ghi hoàn toàn trống và 7.620 ô ở các bản ghi khác. Đã ghi đề xuất loại bản ghi trống khi tạo dữ liệu sạch ở Phase 4. CSV gốc được giữ nguyên.

**2026-12-11 · Bước 2.4 – Missing Data** · Đã kiểm kê 7.688 ô thiếu trên 420.728 ô có mặt. Xác định một bản ghi hoàn toàn trống ở vị trí 381 của mùa 2014/15, đồng thời thiếu cả sáu thuộc tính quan trọng. Đã chạy lại bằng Python 3.12.16 và Pandas 2.2.3, đối chiếu kết quả các bước trước. CSV gốc và các bản ghi được giữ nguyên. Xem [khảo sát giá trị thiếu](technical%20documentation/02_data_understanding.md#24-missing-data).

**2026-12-11 · Bước 2.3 – Data Types** · Đã khảo sát 1.107 cặp mùa–cột, ghi nhận 19 tên cột có kiểu suy luận khác nhau theo mùa và 27 tên cột cần xem xét chuẩn hóa ở ít nhất một mùa. Chạy lại thành công bằng Python 3.12.16 và Pandas 2.2.3, đối chiếu kết quả bước 2.1 và 2.2. Chưa áp dụng chuyển kiểu. Xem [khảo sát kiểu dữ liệu](technical%20documentation/02_data_understanding.md#23-data-types).

**2026-12-11 · Bước 2.2 – Data Dictionary** · Đã phân nhóm, giải nghĩa và đánh dấu thời điểm khả dụng, nguy cơ Data Leakage cùng các trường cần xác minh cho 183 tên cột. Đã chạy bằng Python 3.12.16 và Pandas 2.2.3, xác nhận đủ cột, mỗi tên một lần và đầu ra bước 2.1 khớp với lần chạy trước. Còn cần đối chiếu các trường diễn giải theo mẫu tên và thời điểm ảnh chụp tỷ lệ thực sự khả dụng. Xem [từ điển dữ liệu](technical%20documentation/02_data_understanding.md#22-data-dictionary).

**2026-12-11 · Kiểm chứng môi trường Jupyter** · Đã cài các gói theo `requirements.txt` và `ipykernel` vào môi trường Python 3.12.16 tại `.venv/py312`. `pip check` đạt. Đã xác nhận notebook dùng đúng kernel của môi trường này với Pandas 2.2.3 và cho cùng kết quả kiểm kê bước 2.1.

**2026-12-11 · Bước 2.1 – Data Source & Structure** · Đọc trọn 12 CSV bằng Pandas, kiểm kê dòng và cột theo mùa, đối chiếu tên cột và ghi nguồn tham chiếu. Đã chạy lại notebook bằng Jupyter và lưu đầu ra. Còn cần xác minh xuất xứ từng bản CSV cục bộ, điều kiện sử dụng và chất lượng dữ liệu. Phiên này dừng ở bước 2.1.

**2026-12-11 · Phase 1 – Business Definition** · Đã viết [đặc tả Phase 1](technical%20documentation/01_business_definition.md) gồm bài toán dự đoán trước trận, đầu vào và đầu ra, target H/D/A, quy tắc chống rò rỉ, phương án thực nghiệm và tiêu chí nghiệm thu. Đã đối chiếu với quy tắc repo, mã demo và tài liệu dữ liệu. Phiên này chỉ cập nhật tài liệu. Việc tiếp theo là xác minh nguồn và điều kiện sử dụng, chất lượng CSV, mốc thông tin trước trận và các quyết định còn mở ở mục 1.11.

**2026-12-11** · Rà soát tài liệu và notebook, đếm dòng và nhãn trực tiếp từ CSV, cập nhật mục lục kỹ thuật cùng hướng dẫn bàn giao. Chưa chạy web hay huấn luyện lại. Việc tiếp theo là ghi nguồn CSV và triển khai khảo sát, làm sạch có kiểm đếm trước và sau.

**2026-12-09** · Thêm hướng dẫn Git và bản đồ điểm vào code, đối chiếu tài liệu với file hiện có.

## Khi nhận việc

Đối chiếu nhánh và thay đổi local bằng `git status --short --branch` và `git log -5 --oneline`. Mở chương tương ứng trong [tài liệu kỹ thuật](technical%20documentation/README.md). Khi bàn giao, thêm mục mới ở đầu với ngày, việc đã làm, kết quả kiểm tra và việc còn dở.
