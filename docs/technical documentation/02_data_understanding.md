# Dữ liệu đầu vào

## Tổng quan Phase 2

Phase 2 – Data Understanding giúp nhóm hiểu dữ liệu lịch sử Premier League trước khi quyết định cách làm sạch. Giai đoạn này ghi nhận nguồn, quy mô, cấu trúc và những vấn đề cần kiểm tra để các thành viên cùng sử dụng một bộ dữ liệu có thể đối chiếu.

| Hạng mục | Mô tả |
|---|---|
| Mục tiêu | Xác định dữ liệu đến từ đâu, mỗi mùa có bao nhiêu bản ghi, các cột nào có mặt và cấu trúc thay đổi ra sao giữa các mùa. |
| Đầu vào | 12 CSV gốc trong `data/raw/`, từ mùa 2014/15 đến 2025/26, cùng mô tả nguồn và cột tham chiếu. |
| Đầu ra | Bảng kiểm kê từng mùa, tổng số bản ghi, danh sách cột chung và khác biệt, cùng các thông tin về nguồn còn chờ xác minh. |
| Công nghệ | Jupyter Notebook chạy kernel Python 3. Pandas đọc và thống kê CSV, `pathlib` xác định đường dẫn trong repo. |
| Phạm vi hiện tại | Bước 2.1 – Data Source & Structure. Đọc và so sánh cấu trúc dữ liệu gốc. Bước 2.2 đang chờ thực hiện. |

## 2.1. Data Source & Structure

### Nguồn và phạm vi

[Football-Data.co.uk — dữ liệu bóng đá Anh](https://football-data.co.uk/englandm.php) công bố liên kết tải CSV Premier League cho các mùa 2014/15–2025/26. [Tài liệu giải nghĩa cột](https://football-data.co.uk/notes.txt) mô tả các nhóm kết quả, thống kê trận và tỷ lệ cược. Bản kiểm kê này sử dụng 12 CSV cục bộ trong [`data/raw/`](../../data/raw/).

Ngày tải, phiên bản và URL đã dùng để lấy từng bản CSV cục bộ, mức độ trùng khớp với bản tại nguồn, cùng điều kiện sử dụng, trích dẫn và chia sẻ lại vẫn cần xác minh.

### Kiểm kê theo mùa

Ngày 2026-12-11, [notebook Data Understanding](../../notebooks/01_data_understanding.ipynb) đã chạy hết bằng kernel Python 3.12.16 với Pandas 2.2.3 theo `requirements.txt`. Notebook dùng `pd.read_csv` với `encoding="utf-8-sig"`, đọc toàn bộ cột dưới dạng chuỗi và giữ bản ghi trống nếu có. Mùa giải lấy từ tên file. Số dòng tính sau header và là số bản ghi đọc được trước khi kiểm tra chất lượng.

| Tên file | Mùa giải | Số dòng | Số cột |
|---|---|---:|---:|
| `epl_2014_2015.csv` | 2014/15 | 381 | 68 |
| `epl_2015_2016.csv` | 2015/16 | 380 | 65 |
| `epl_2016_2017.csv` | 2016/17 | 380 | 65 |
| `epl_2017_2018.csv` | 2017/18 | 380 | 65 |
| `epl_2018_2019.csv` | 2018/19 | 380 | 62 |
| `epl_2019_2020.csv` | 2019/20 | 380 | 106 |
| `epl_2020_2021.csv` | 2020/21 | 380 | 106 |
| `epl_2021_2022.csv` | 2021/22 | 380 | 106 |
| `epl_2022_2023.csv` | 2022/23 | 380 | 106 |
| `epl_2023_2024.csv` | 2023/24 | 380 | 106 |
| `epl_2024_2025.csv` | 2024/25 | 380 | 120 |
| `epl_2025_2026.csv` | 2025/26 | 380 | 132 |
| **Tổng** | **12 mùa** | **4.561** | — |

Lần kiểm đếm trước ghi nhận một bản ghi thiếu `FTR` ở mùa 2014/15. Bước 2.1 giữ nguyên mọi bản ghi khi đọc. Số trận hợp lệ sẽ được xác định trong bước kiểm tra chất lượng.

### Cột chung và khác biệt

So sánh theo tên cột, tập giao có **35 cột** và tập hợp có **183 tên cột khác nhau**. Các cột dùng để nhận diện trận và nhãn `FTR` đều có mặt trong header của cả 12 mùa. Sự hiện diện của tên cột chỉ xác nhận cấu trúc file.

| Nhóm | Tên cột chung |
|---|---|
| Thông tin trận | `Div`, `Date`, `HomeTeam`, `AwayTeam` |
| Kết quả | `FTHG`, `FTAG`, `FTR`, `HTHG`, `HTAG`, `HTR` |
| Trọng tài và thống kê | `Referee`, `HS`, `AS`, `HST`, `AST`, `HF`, `AF`, `HC`, `AC`, `HY`, `AY`, `HR`, `AR` |
| Tỷ lệ cược | `B365H`, `B365D`, `B365A`, `BWH`, `BWD`, `BWA`, `PSH`, `PSD`, `PSA`, `PSCH`, `PSCD`, `PSCA` |

Có **6 nhóm** mùa với tập tên cột giống nhau. Bảng dưới nêu các khác biệt tiêu biểu. Danh sách đầy đủ các tên cột ngoài phần chung nằm trong kết quả notebook.

| Mùa giải | Số cột | Khác biệt tiêu biểu |
|---|---:|---|
| 2014/15 | 68 | Có `SJH`, `SJD`, `SJA`, chỉ xuất hiện ở mùa này. |
| 2015/16–2017/18 | 65 | Cùng tập tên cột. Có nhóm `LBH`, `LBD`, `LBA` và các cột tổng hợp BetBrain như `Bb1X2`. |
| 2018/19 | 62 | So với nhóm ngay trước, giảm ba cột `LBH`, `LBD`, `LBA`. |
| 2019/20–2023/24 | 106 | Có `Time` và các nhóm tỷ lệ như `MaxH`, `AvgH`, `B365CH`. |
| 2024/25 | 120 | Có nhóm `1XBH`, `1XBD`, `1XBA` và các cột Betfair Exchange như `BFEH`. |
| 2025/26 | 132 | Có nhóm `BMGMH`, `BMGMD`, `BMGMA`. Ba cột `LBH`, `LBD`, `LBA` xuất hiện lại. |

`Time` có trong bảy mùa từ 2019/20. Phân biệt thời điểm dự đoán theo ngày hay theo giờ vẫn là quyết định mở của Phase 1. Khi dùng nhiều mùa, tên cột là căn cứ đối chiếu vì tập cột khác nhau theo mùa.

### Bảng demo hiện có

| Cột dùng trong demo | Ý nghĩa |
|---|---|
| Date | Ngày thi đấu |
| HomeTeam, AwayTeam | Tên đội chủ nhà và đội khách |
| FTHG, FTAG | Bàn thắng cả trận của hai đội |
| FTR | Kết quả cả trận theo nhãn H, D, A |

[Bảng demo](../../data/processed/matches.csv) có 380 dòng thuộc mùa 2023/24 và nằm ngoài tổng kiểm kê CSV gốc. Tên đội trong bảng demo có thể khác CSV gốc, ví dụ `Liverpool FC` và `Liverpool`. Tài liệu demo trước đây ghi nguồn OpenFootball cho dữ liệu mẫu.
