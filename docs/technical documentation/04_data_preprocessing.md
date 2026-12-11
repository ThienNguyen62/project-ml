# Phase 4 – Data Preprocessing

## Tổng quan

Phase 4 gồm làm sạch cơ bản, xây dựng đặc trưng và chuẩn bị dữ liệu cho mô hình. Phần A nhận bằng chứng của Phase 2 và xác định cách xử lý từng file trước khi chuẩn bị đầu ra sạch. Phần B và C theo mục lục dưới đây. [Tổng hợp Phase 2](02_data_understanding.md#28-data-understanding-summary).

<a id="làm-sạch-csv"></a>

## Phần A – Basic Data Cleaning

### 4.1. Cleaning Rules – Quy tắc làm sạch

Mục tiêu là chuyển bốn đề xuất bàn giao từ Phase 2 thành các quy tắc có điều kiện áp dụng, cách xử lý, lý do và kết quả kỳ vọng. [Notebook làm sạch](../../notebooks/02_data_cleaning.ipynb).

- Đầu vào dự kiến gồm 12 CSV gốc trong `data/raw/` từ mùa 2014/15 đến 2025/26 và bằng chứng đã kiểm chứng ở Phase 2.
- Đầu ra của **bước 4.1** là bảng quy tắc và tiêu chí kiểm chứng. Đầu ra dự kiến của **bước 4.3** là 12 CSV sạch riêng trong `data/processed/`, mỗi mùa giữ tên file, tên cột và thứ tự cột như file nguồn, kèm nhật ký xử lý.
- Xử lý từng CSV độc lập và giữ thứ tự tương đối của các bản ghi được giữ lại. Tích hợp dữ liệu theo mùa thuộc bước 4.4. Bước 4.1 chỉ mô tả quy tắc, chưa áp dụng và chưa xuất CSV.
- Các ô thị trường thiếu khác, khác biệt kiểu dữ liệu ngoài `Date` và quyết định dùng nhóm đặc trưng vẫn theo dõi ở Phase 2. Các ô tỷ số có giá trị 0 vẫn được xem là có dữ liệu như quy ước bước 2.4.

#### Bảng quy tắc

Bảng này lưu trạng thái tại thời điểm đặc tả bước 4.1. Kết quả áp dụng được ghi ở bước 4.2. [Giá trị thiếu](02_data_understanding.md#24-missing-data) · [Tính hợp lệ](02_data_understanding.md#26-data-validity) · [Tính nhất quán](02_data_understanding.md#27-data-consistency).

<a id="bàn-giao-từ-bước-27"></a>

| Mã quy tắc | Vấn đề và bằng chứng | Phương pháp dự kiến | Lý do | Kết quả kỳ vọng | Trạng thái |
|---|---|---|---|---|---|
| CL-01 | `epl_2014_2015.csv`, bản ghi 381 sau header, thiếu 68/68 ô. | Xác định bản ghi thiếu ở **mọi cột hiện có** theo tiêu chí bước 2.4, rồi loại khỏi bản sạch. Ghi tên file và vị trí gốc để đối chiếu. | Bản ghi không cung cấp khóa trận, tỷ số hay nhãn H/D/A. | Mùa 2014/15 dự kiến giảm từ 381 xuống 380 dòng. Thứ tự tương đối của các dòng còn lại được giữ nguyên. | Pending |
| CL-02 | `Date` có 760 giá trị `dd/mm/yy` và 3.800 giá trị `dd/mm/yyyy`. | Đọc tường minh hai mẫu theo ngày/tháng/năm, đối chiếu năm với tên file và ghi `YYYY-MM-DD` trong bản sạch. Ghi lại trường hợp không đọc được hoặc lệch năm để kiểm tra. | Cùng một quy ước ngày giữa các mùa giúp so sánh chuỗi thời gian chính xác. | 4.560 ngày hợp lệ đã quan sát dự kiến được biểu diễn thống nhất. Giá trị ngày và thứ tự bản ghi được giữ nguyên về nghĩa. | Pending |
| CL-03 | `epl_2021_2022.csv`, bản ghi 167, Newcastle – Man City. Hai hệ số closing `B365C>2.5` và `B365C<2.5` bằng 0. | Đối chiếu ảnh chụp closing cùng trận, nguồn và cửa cược. Nếu xác minh được hệ số hợp lệ thì dùng giá trị đó. Nếu 0 là ký hiệu thiếu hoặc không truy xuất được hệ số hợp lệ, ghi ô không khả dụng trong bản sạch và giải thích trong nhật ký. | Hệ số thập phân hợp lệ phải hữu hạn và lớn hơn 1. | Chỉ hai ô được xem xét theo quy tắc này. Bản ghi trận và nhãn được giữ lại. | Pending |
| CL-04 | `epl_2021_2022.csv`, bản ghi 9, Newcastle – West Ham. `AST=9` vượt `AS=8`. | Đối chiếu định nghĩa và thống kê của trận tại nguồn. Chỉ sửa trường xác định được giá trị đúng. Nếu chưa xác minh được, giữ hai giá trị và ghi cảnh báo trong nhật ký để xem xét trước khi dùng làm đặc trưng. | Mâu thuẫn chỉ cho biết cần kiểm tra, chưa chỉ ra cột nào sai. | Bản ghi được giữ lại. Nhật ký có bằng chứng sửa hoặc ghi rõ vấn đề còn mở. | Pending |

#### Tiêu chí kiểm chứng khi triển khai

- Có đúng 12 đầu ra theo mùa. So sánh tên file, tên và thứ tự cột, và thứ tự tương đối của các bản ghi với đầu vào.
- Ghi số dòng trước và sau theo từng mùa. Theo bốn quy tắc trên, dự kiến chỉ loại một bản ghi trống, từ 4.561 xuống 4.560 dòng trên 12 file. Đây là số kỳ vọng, cần đối chiếu ở bước 4.3.
- Kiểm tra ngày đầu ra theo `YYYY-MM-DD` và đối chiếu ngày thực tế trước và sau. Ghi rõ các ô đã sửa, nguồn xác minh và giá trị còn chờ xử lý. Lưu nhật ký riêng để giữ nguyên header CSV.
- Kiểm tra CSV gốc được giữ nguyên. `data/processed/matches.csv` là bảng demo hiện có và nằm ngoài đầu ra làm sạch theo mùa.

### 4.2. Data Cleaning – Làm sạch dữ liệu

[Notebook làm sạch](../../notebooks/02_data_cleaning.ipynb) đọc từng CSV bằng Pandas dưới dạng chuỗi và dùng mặt nạ giá trị thiếu từ quy ước bước 2.4. Hàm `clean_season` tạo một bản sao cho mỗi mùa. Biến `cleaned_matches` giữ 12 DataFrame riêng trong bộ nhớ khi notebook chạy. Chỉ số dòng gốc được giữ lại để truy vết và nhật ký nằm ngoài cấu trúc cột của dữ liệu trận.

| Mùa giải | Số dòng trước | Số dòng sau | CL-01 dòng loại | CL-02 ngày chuẩn hóa | CL-03 ô không khả dụng | CL-04 cảnh báo giữ nguyên |
|---|---:|---:|---:|---:|---:|---:|
| 2014/15 | 381 | 380 | 1 | 380 | 0 | 0 |
| 2021/22 | 380 | 380 | 0 | 380 | 2 | 1 |
| 10 mùa còn lại, mỗi mùa | 380 | 380 | 0 | 380 | 0 | 0 |
| **Tổng** | **4.561** | **4.560** | **1** | **4.560** | **2** | **1** |

- **CL-01.** Loại khỏi DataFrame sạch bản ghi thứ 381 mùa 2014/15 vì thiếu ở cả 68 cột.
- **CL-02.** Đổi cách biểu diễn 4.560 ngày sang `YYYY-MM-DD`. Ngày sau khi phân tích vẫn khớp ngày gốc và không có trường hợp lệch năm cần xem lại.
- **CL-03.** Đánh dấu `pd.NA` cho `B365C>2.5` và `B365C<2.5` tại bản ghi thứ 167 mùa 2021/22. Đã dùng nhánh không khả dụng vì chưa có hệ số thay thế được xác minh trong hồ sơ bàn giao.
- **CL-04.** Giữ nguyên `AST=9` và `AS=8` tại bản ghi thứ 9 mùa 2021/22. Cảnh báo đã được ghi và việc xác minh nguồn vẫn **Pending**.

Đã chạy toàn bộ notebook trên kernel mới bằng Python 3.12 và Pandas 2.2.3. Đối chiếu xác nhận tên và thứ tự cột, thứ tự tương đối của bản ghi và mọi ô ngoài phạm vi thay đổi đều khớp nguồn. Mã băm của CSV gốc và CSV demo khớp trước và sau lần chạy. Bước 4.2 dừng ở kết quả trong bộ nhớ.

### 4.3. Validation & Export – Kiểm chứng và xuất dữ liệu

Đã kiểm chứng `cleaned_matches` trước khi xuất, kiểm tra bộ CSV tạm rồi đọc lại 12 file tại đường dẫn cuối. Hai lượt chạy toàn bộ [notebook làm sạch](../../notebooks/02_data_cleaning.ipynb) từ kernel mới bằng Python 3.12.16 và Pandas 2.2.3 cho cùng nội dung theo SHA-256 ở cả 12 file đầu ra.

| Kiểm tra | Kết quả |
|---|---|
| CL-01 · Số bản ghi | 4.561 dòng đầu vào, 4.560 dòng đầu ra, mỗi mùa 380 dòng. Chỉ loại bản ghi thứ 381 trống toàn bộ ở mùa 2014/15. |
| CL-02 · Ngày và trường chính | Cả 4.560 ngày đúng dạng `YYYY-MM-DD`, giữ nguyên ngày lịch. Sáu cột chính đầy đủ trên mọi bản ghi xuất. |
| CL-03 · Hệ số closing | Hai giá trị 0 tại bản ghi thứ 167 mùa 2021/22 là NA trong bộ nhớ, được xuất thành ô rỗng và đọc lại thành NaN theo cách đọc mặc định của Pandas. |
| CL-04 · Cú sút | `AST=9`, `AS=8` tại bản ghi thứ 9 mùa 2021/22 vẫn giữ nguyên. |
| Ô thiếu còn lại | Giữ 7.620 ô thiếu gốc ngoài bản ghi trống. Sau CL-03 có 7.622 ô thiếu trong dữ liệu xuất, tính theo tiêu chí bước 2.4. |
| Dữ liệu trùng | 0 dòng trùng hoàn toàn và 0 khóa `Date`, `HomeTeam`, `AwayTeam` trùng, cả trong và giữa các file. |
| Cấu trúc và đối chiếu sau xuất | 12/12 file đọc lại khớp DataFrame sạch theo biểu diễn CSV. Tên và thứ tự cột, thứ tự tương đối của các bản ghi, cùng mọi giá trị ngoài phạm vi thay đổi đều khớp nguồn. |
| Tính toàn vẹn | SHA-256 của 12 CSV gốc và `matches.csv` của demo khớp trước và sau cả hai lượt chạy. |

#### Kết quả bàn giao Phần A

**Hoàn thành (4.1–4.3).** Có 12 CSV riêng theo mùa trong [`data/processed/`](../../data/processed/), giữ nguyên tên file nguồn, mã hóa UTF-8 và không có cột index. Notebook lưu bảng kiểm chứng, nhật ký xử lý và danh sách file đã đọc lại.

**Vấn đề còn mở.** Cặp `AST=9`, `AS=8` vẫn Pending đối chiếu nguồn trước khi cân nhắc dùng thống kê cú sút. Hai ô closing vẫn không khả dụng vì chưa có hệ số thay thế được xác minh. Các ô thiếu còn lại được giữ trong CSV. Phần A dừng ở bộ CSV theo mùa. Tích hợp và xây dựng đặc trưng thuộc Phần B.

## Phần B – Feature Engineering

Toàn bộ quy trình Phần B và Phần C được triển khai, kiểm chứng và xuất dữ liệu trong [Notebook tiền xử lý](../../notebooks/03_data_preprocessing.ipynb) (ngày 2026-12-11).

### 4.4. Data Integration – Tích hợp dữ liệu

- **Đầu vào:** 12 CSV sạch theo mùa trong `data/processed/epl_2014_2015.csv` đến `epl_2025_2026.csv`.
- **Cách xử lý:** Đọc thống nhất 6 cột cốt lõi (`Date`, `HomeTeam`, `AwayTeam`, `FTHG`, `FTAG`, `FTR`) và gắn thêm cột `Season` suy ra từ tên file. Chuyển `Date` sang `datetime64[ns]` theo định dạng `YYYY-MM-DD`, gộp toàn bộ thành một bảng liên tục và sắp xếp tăng dần theo `Date`, `HomeTeam`, `AwayTeam`.
- **Kiểm chứng:** Tổng 4.560 bản ghi (`2014-08-16` đến `2026-05-24`), 0 ô thiếu trên 6 cột cốt lõi, 0 bản ghi trùng khóa `(Date, HomeTeam, AwayTeam)`.

### 4.5. Feature Construction – Xây dựng đặc trưng

Mở rộng từ 6 đặc trưng phong độ cơ bản trong `src/features.py` thành **19 đặc trưng tiền trận** dựa trên các phát hiện của [Phase 3 – EDA](03_eda.md). Quy tắc chống Data Leakage được thực thi ở cấp độ ngày: gom nhóm các trận theo `(Season, Date)`, tính toàn bộ đặc trưng từ lịch sử có `Date < match_date`, sau khi ghi nhận xong mọi trận trong ngày mới cập nhật lịch sử và hệ số Elo.

| Nhóm đặc trưng | Số lượng | Tên cột | Công thức và thiết kế |
|---|---:|---|---|
| Phong độ 5 trận toàn cục | 6 | `Home_Points_5`, `Home_Goals_For_5`, `Home_Goals_Against_5`, `Away_Points_5`, `Away_Goals_For_5`, `Away_Goals_Against_5` | Điểm trung bình (3/1/0), bàn thắng TB và bàn thua TB trong tối đa 5 trận gần nhất trước ngày thi đấu. |
| Phong độ 5 trận theo sân | 4 | `Home_Venue_Points_5`, `Home_Venue_GD_5`, `Away_Venue_Points_5`, `Away_Venue_GD_5` | Điểm TB và hiệu số bàn TB trong tối đa 5 trận sân nhà gần nhất (với chủ nhà) và 5 trận sân khách gần nhất (với đội khách). |
| Sức mạnh tích lũy Elo | 4 | `Home_Elo`, `Away_Elo`, `Elo_Diff`, `Elo_Home_Exp` | Khởi tạo 1500 cho đội mới; đầu mỗi mùa mới hồi quy 25% về 1500 (`0.75 * elo + 0.25 * 1500`); lợi thế sân nhà `+65`, $K=20$, hệ số nhân cách biệt bàn thắng $\ln(|\Delta g|+1)$ khi $|\Delta g| \ge 2$. `Elo_Home_Exp` là xác suất thắng kỳ vọng của chủ nhà từ Elo. |
| Chênh lệch & Ngày nghỉ | 5 | `Points_5_Diff`, `GD_5_Diff`, `Home_Rest_Days`, `Away_Rest_Days`, `Rest_Days_Diff` | Hiệu điểm TB 5 trận, hiệu hiệu số 5 trận, số ngày nghỉ từ trận gần nhất (cắt ngưỡng tối đa 30 ngày) và chênh lệch ngày nghỉ giữa chủ nhà và khách. |

### 4.6. Feature Validation – Kiểm chứng đặc trưng

1. **Đối chiếu chống Data Leakage:** Kiểm tra chéo thủ công trên trận mẫu `Arsenal` mùa `2023/24` (ngày `2024-01-20`) xác nhận `Home_Points_5 = 0.8000` khớp tuyệt đối với trung bình điểm 5 trận hoàn tất trước ngày `2024-01-20`, không sử dụng bất kỳ thông tin nào của chính trận mục tiêu hoặc các trận cùng ngày.
2. **Kiểm kê giá trị thiếu do lịch sử đầu mùa / đội mới thăng hạng:**

| Tập dữ liệu | Số trận | Ô thiếu (trên 19 đặc trưng) | Số trận có ít nhất 1 ô thiếu | Nguyên nhân |
|---|---:|---:|---:|---|
| Warm-up (`2014/15`) | 380 | 190 | 20 | Vòng đấu mở màn chưa có lịch sử trước đó |
| Train (`2015/16–2022/23`) | 3.040 | 143 | 26 (0,86%) | Vòng đầu của các đội mới thăng hạng chưa có trận EPL trước đó |
| Validation (`2023/24`) | 380 | 11 | 2 (0,53%) | Trận ra quân sân nhà/khách của đội mới thăng hạng |
| Test (`2024/25–2025/26`) | 760 | 11 | 2 (0,26%) | Trận ra quân sân nhà/khách của đội mới thăng hạng |

3. **Tương quan giữa các đặc trưng:** Các nhóm đặc trưng Elo (`Elo_Diff`, `Elo_Home_Exp`) và phong độ (`Points_5_Diff`, `GD_5_Diff`) có tương quan thuận hợp lý; việc sử dụng Logistic Regression có điều chuẩn L2 (`C=0.05`) và các mô hình cây ở Phase 5 xử lý tốt đa cộng tuyến mà không cần loại bỏ sớm biến giải thích.

![Ma trận tương quan 19 đặc trưng tiền trận](../figures/phase4_feature_correlation.png)

## Phần C – Model Preprocessing

### 4.7. Feature Selection – Lựa chọn đặc trưng

- **Loại bỏ bắt buộc (chống rò rỉ):** Toàn bộ các cột kết quả và sự kiện trong trận (`FTHG`, `FTAG`, `HTHG`, `HTAG`, `HTR`, `HS`, `AS`, `HST`, `AST`, `HF`, `AF`, `HC`, `AC`, `HY`, `AY`, `HR`, `AR`).
- **Không sử dụng có chủ đích:** Cột cú sút (`AS`, `AST`) vì cảnh báo CL-04 (`AST=9 > AS=8` mùa 2021/22) vẫn Pending xác minh nguồn; các cột tỷ lệ cược nhà cái (156 cột) vì thiếu không đồng đều giữa các mùa và để giữ mô hình thuần lịch sử thi đấu.
- **Bộ đặc trưng chốt đưa vào huấn luyện:** Toàn bộ **19 đặc trưng tiền trận** đã xây dựng ở bước 4.5.

### 4.8. Data Splitting – Chia tập dữ liệu

Dữ liệu được chia hoàn toàn theo ranh giới mùa giải (không xáo trộn ngẫu nhiên) để mô phỏng đúng bài toán dự đoán tương lai:

- **Warm-up:** `2014/15` (380 trận — chỉ dùng tạo lịch sử và Elo, loại khỏi tập huấn luyện/đánh giá).
- **Train:** `2015/16` – `2022/23` (3.040 trận).
- **Validation:** `2023/24` (380 trận).
- **Test:** `2024/25` – `2025/26` (760 trận — giữ độc lập hoàn toàn cho Phase 6).

Bảng đặc trưng hoàn chỉnh đã được xuất tại [`data/processed/features_12_seasons.csv`](../../data/processed/features_12_seasons.csv) (4.560 dòng × 24 cột gồm 5 cột định danh/nhãn + 19 đặc trưng).

### 4.9. Data Transformation – Biến đổi dữ liệu

Để đảm bảo không có rò rỉ thống kê (data leakage) từ tập Validation hay Test, mọi bước biến đổi đều được đóng gói bên trong `sklearn.pipeline.Pipeline` và chỉ gọi `.fit()` trên tập Train:

- **Xử lý giá trị thiếu:** `SimpleImputer(strategy="median")` điền các ô thiếu ở trận ra quân của đội mới thăng hạng bằng trung vị tính trên tập Train.
- **Chuẩn hóa thang đo:** `StandardScaler()` (đưa về trung bình 0, phương sai 1) áp dụng cho Logistic Regression; các mô hình cây (Random Forest, Gradient Boosting) dùng trực tiếp dữ liệu sau `SimpleImputer`.
- **Kiểm chứng:** Đã chạy thử `preprocessor.fit_transform(X_train)` và `preprocessor.transform(X_val)` xác nhận đầu ra `(3040, 19)` và `(380, 19)` sạch hoàn toàn (0 giá trị `NaN`).

## Tổng kết Phase 4

Phase 4 đã hoàn thành trọn vẹn cả 3 phần: **Phần A (4.1–4.3)** làm sạch 12 CSV gốc thành 4.560 trận sạch; **Phần B (4.4–4.6)** tích hợp 12 mùa và xây dựng, kiểm chứng 19 đặc trưng tiền trận chống Data Leakage; **Phần C (4.7–4.9)** chốt đặc trưng, chia tập theo thời gian, xuất `data/processed/features_12_seasons.csv` và thiết lập pipeline biến đổi dữ liệu sẵn sàng cho [Phase 5 – Huấn luyện mô hình](05_model_training.md).
