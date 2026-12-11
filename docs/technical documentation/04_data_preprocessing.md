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

### 4.4. Data Integration – Tích hợp dữ liệu

### 4.5. Feature Construction – Xây dựng đặc trưng

Trong demo hiện có, [src/features.py](../../src/features.py) lấy tối đa 5 trận có ngày nhỏ hơn ngày dự đoán cho mỗi đội. Mỗi đội có ba giá trị trung bình gồm điểm (thắng 3, hòa 1, thua 0), bàn ghi và bàn thua. Bảng huấn luyện bỏ các trận nếu một trong hai đội chưa có lịch sử. Bước 4.5 cho bộ 12 mùa đang chờ triển khai. [Notebook tiền xử lý](../../notebooks/03_data_preprocessing.ipynb).

### 4.6. Feature Validation – Kiểm chứng đặc trưng

## Phần C – Model Preprocessing

### 4.7. Feature Selection – Lựa chọn đặc trưng

### 4.8. Data Splitting – Chia tập dữ liệu

### 4.9. Data Transformation – Biến đổi dữ liệu

## Tổng kết Phase 4
