# Dữ liệu đầu vào

## Tổng quan Phase 2

Phase 2 – Data Understanding giúp nhóm hiểu dữ liệu lịch sử Premier League trước khi quyết định cách làm sạch. Giai đoạn này ghi nhận nguồn, quy mô, cấu trúc và những vấn đề cần kiểm tra để các thành viên cùng sử dụng một bộ dữ liệu có thể đối chiếu.

| Hạng mục | Mô tả |
|---|---|
| Mục tiêu | Xác định dữ liệu đến từ đâu, mỗi mùa có bao nhiêu bản ghi, các cột nào có mặt và cấu trúc thay đổi ra sao giữa các mùa. |
| Đầu vào | 12 CSV gốc trong `data/raw/`, từ mùa 2014/15 đến 2025/26, cùng mô tả nguồn và cột tham chiếu. |
| Đầu ra | Bảng kiểm kê từng mùa, danh sách cột chung và khác biệt, từ điển thuộc tính, bảng đối chiếu kiểu, thống kê giá trị thiếu, kết quả kiểm tra trùng, tính hợp lệ và nhất quán, cùng các thông tin về nguồn còn chờ xác minh. |
| Công nghệ | Jupyter Notebook chạy kernel Python 3. Pandas đọc và thống kê CSV, `pathlib` xác định đường dẫn trong repo. |
| Phạm vi hiện tại | Bước 2.1 kiểm kê cấu trúc. Bước 2.2 lập từ điển dữ liệu. Bước 2.3 khảo sát kiểu. Bước 2.4 khảo sát giá trị thiếu. Bước 2.5 kiểm tra dữ liệu trùng. Bước 2.6 kiểm tra tính hợp lệ. Bước 2.7 kiểm tra tính nhất quán. Bước 2.8 tổng hợp kết quả và bàn giao. |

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

## 2.2. Data Dictionary

Từ điển dữ liệu mô tả ý nghĩa, đơn vị, vai trò, thời điểm khả dụng và nguy cơ Data Leakage của **183 tên cột** quan sát được trong 12 CSV. Vai trò là cách dùng dự kiến theo Phase 1. Thời điểm khả dụng trong bảng là mốc nghiệp vụ, còn thời điểm truy cập thực tế phải được đối chiếu trước khi đưa cột vào mô hình. [Bảng tra cứu đầy đủ trong notebook](../../notebooks/01_data_understanding.ipynb) · [Chú giải của Football-Data](https://football-data.co.uk/notes.txt).

| Nhóm | Số cột | Đơn vị và thời điểm khả dụng |
|---|---:|---|
| Thông tin trận | 5 | Mã giải, ngày, giờ và tên đội. Dùng khi lịch đã công bố tại mốc dự đoán. |
| Kết quả | 6 | Bàn thắng hoặc nhãn H/D/A. Có sau hiệp một hoặc sau trận, tùy cột. |
| Thống kê trận | 8 | Số cú sút, sút trúng đích, lỗi và phạt góc theo đội. Tổng cả trận có sau trận. |
| Thẻ và trọng tài | 5 | Số thẻ vàng, đỏ của từng đội có sau trận. Tên trọng tài có thể biết khi phân công đã công bố. |
| Tỷ lệ 1X2 | 105 | Hệ số thập phân theo cửa H/D/A, từ ảnh chụp trước closing hoặc closing. |
| Tỷ lệ tổng bàn | 24 | Hệ số thập phân theo cửa trên hoặc dưới 2,5 bàn, từ các ảnh chụp thị trường. |
| Tỷ lệ kèo chấp | 24 | Hệ số thập phân theo phía chủ nhà hoặc đội khách, từ các ảnh chụp thị trường. |
| Mức chấp | 3 | Số bàn chấp phía chủ nhà tại ảnh chụp tương ứng. |
| Số nhà cái | 3 | Số nhà cái góp vào thống kê BetBrain tại ảnh chụp tương ứng. |
| **Tổng** | **183** | Mỗi tên cột được ánh xạ đúng một lần. |

### Các thuộc tính gắn trực tiếp với H/D/A

- `Div`, `Date`, `Time`, `HomeTeam`, `AwayTeam` nhận diện giải, trận và thứ tự lịch sử. `Date` và `Time` mô tả ngày và giờ khai cuộc trong nguồn. Múi giờ, lịch hoãn và thời điểm lịch được công bố cần kiểm chứng trước khi mô phỏng dự đoán theo giờ.
- `FTR` là nhãn H/D/A sau trận. Xét từ phía đội nhà, H tương ứng `FTHG > FTAG`, D tương ứng bằng nhau và A tương ứng nhỏ hơn. Đây là quan hệ nghiệp vụ, bước 2.2 chưa kiểm tra sự khớp nhau trên từng bản ghi.
- `FTHG` và `FTAG` là bàn thắng cả trận của hai đội. `HTHG`, `HTAG`, `HTR` mô tả bàn thắng và kết quả khi hết hiệp một. Các cột này gây rò rỉ nếu đưa dữ liệu chính trận mục tiêu vào dự đoán trước giờ đá. Các trận trước đã kết thúc có thể cung cấp lịch sử để tính phong độ.
- Cú sút, sút trúng đích, lỗi, góc và thẻ được ghi nhận trong trận. Giá trị tổng cả trận chỉ đầy đủ sau trận và có thể được dùng làm lịch sử khi đã khả dụng. `Referee` có thể được công bố trước trận, nhưng CSV chỉ ghi tên và chưa xác minh lịch công bố hoặc thay đổi phân công.

### Quy ước tên cột tỷ lệ cược

| Mẫu | Cách đọc |
|---|---|
| `B365H`, `B365D`, `B365A` | Tỷ lệ Bet365 cho chủ nhà thắng, hòa và khách thắng. H/D/A ở đây chỉ cửa cược, còn `FTR` ghi kết quả thực tế. |
| `B365CH`, `PSCA` | `C` sau mã nguồn đánh dấu closing. `PSCA` là tỷ lệ đóng cửa cho khách thắng của Pinnacle. Nhóm pre-closing là ảnh chụp trước khi thị trường đóng. |
| `MaxH`, `AvgCD`, `BbMxH`, `BbAvD` | `Max` và `Avg` là cao nhất và trung bình thị trường, còn `BbMx` và `BbAv` là các trường tổng hợp BetBrain trong dữ liệu cũ. |
| `B365>2.5`, `PC<2.5` | Cửa trên và dưới 2,5 bàn. `PC<2.5` là tỷ lệ closing của Pinnacle cho tối đa 2 bàn. Mã Pinnacle là `P` trong nhóm này và kèo chấp, còn ở 1X2 dùng `PS`. |
| `B365AHH`, `AvgCAHA` | `AHH` là tỷ lệ kèo chấp phía đội nhà, `AHA` là phía đội khách. `AvgCAHA` là tỷ lệ closing trung bình phía khách. |
| `Bb1X2`, `BbOU`, `BbAH` | Số nhà cái trong tổng hợp BetBrain, đơn vị nhà cái. |
| `BbAHh`, `AHh`, `AHCh` | Mức chấp phía chủ nhà, đơn vị bàn. `AHCh` được diễn giải là mức chấp closing theo mẫu tên và cần đối chiếu thêm. |

Tỷ lệ cược là hệ số thập phân không có đơn vị. Ví dụ, hệ số 2,00 cho xác suất hàm ý thô là 1/2,00 = 50%. Tổng ba xác suất hàm ý thô có thể khác 100% do cách định giá thị trường. Chưa xác minh thời điểm thu thập và phát hành theo từng trận. Mốc closing có thể sau thời điểm hệ thống phải đưa ra dự đoán, kể cả khi thị trường đóng trước giờ bóng lăn.

### Nội dung cần xác minh

- `AHCh` và tám tên cột Betfair Exchange thuộc nhóm tổng bàn hoặc kèo chấp được diễn giải theo quy ước tên. Notebook đánh dấu riêng các trường này để nhóm đối chiếu thêm với nguồn. `Date`, `Time` và `Referee` đã rõ ý nghĩa cơ bản, còn múi giờ, lịch hoãn và lịch sử công bố phân công cần kiểm chứng.
- Với các cột thị trường, cần kiểm chứng thời điểm lấy và thời điểm nhóm có thể truy cập ảnh chụp tại mốc dự đoán. Football-Data mô tả hai ảnh chụp pre-closing và closing, đồng thời ghi nhận dữ liệu tỷ lệ Pinnacle có thể chậm so với các nguồn khác từ 23/07/2025. [Mô tả dữ liệu của Football-Data](https://football-data.co.uk/data.php).
- Trang của nguồn nêu giới hạn với một số mục đích sử dụng tự động, thương mại và sản phẩm huấn luyện dữ liệu. Nhóm cần xác minh điều kiện áp dụng cho đồ án và việc chia sẻ lại CSV. [Mô tả phạm vi sử dụng của Football-Data](https://football-data.co.uk/data.php).

Ngày 2026-12-11, notebook đã chạy từ đầu bằng Python 3.12.16 và Pandas 2.2.3 tại `.venv/py312`. Kiểm tra xác nhận từ điển bao phủ đủ 183 tên cột, mỗi tên xuất hiện một lần, và kết quả bước 2.1 khớp với lần chạy trước.

## 2.3. Data Types

### Phương pháp

[Notebook Data Understanding](../../notebooks/01_data_understanding.ipynb) đọc lại 12 CSV vào các bảng khảo sát riêng với `pd.read_csv(encoding="utf-8-sig", skip_blank_lines=False, low_memory=False)`. Pandas tự suy luận kiểu và nhận diện giá trị thiếu theo mặc định. Cách đọc này giữ nguyên số dòng và số cột theo mùa ở bước 2.1. Ngày và giờ vẫn ở dạng gốc. Kiểu dự kiến được xác định theo ý nghĩa và đơn vị từ Data Dictionary.

### Kiểu suy luận theo mùa

| Mùa giải | `int64` | `float64` | `object` |
|---|---:|---:|---:|
| 2014/15 | 0 | 61 | 7 |
| 2015/16–2017/18 | 19 | 39 | 7 |
| 2018/19 | 19 | 36 | 7 |
| 2019/20–2023/24 | 16 | 82 | 8 |
| 2024/25 | 16 | 96 | 8 |
| 2025/26 | 16 | 108 | 8 |

Mỗi số đếm trong bảng áp dụng cho **một mùa** thuộc hàng tương ứng. Có **1.107 cặp mùa–cột** trên toàn bộ 12 CSV, trong đó **110 cặp** cần xem xét chuẩn hóa theo quy ước đối chiếu ở bước này. Các cặp đó thuộc **27 tên cột**.

### Đối chiếu với kiểu dự kiến

| Cột hoặc nhóm | Kiểu dự kiến | Quan sát và việc cần xem xét khi xử lý |
|---|---|---|
| `Date` | `datetime64[ns]` | Kiểu hiện tại là `object` ở 12 mùa. Ví dụ `16/08/14` và `15/08/2025` có hai cách ghi năm. Cần xác định định dạng trước khi phân tích ngày. |
| `Time` | `timedelta64[ns]` | Kiểu hiện tại là `object` ở 7 mùa có cột. Ví dụ `20:00` có thể biểu diễn thành khoảng cách từ nửa đêm. Múi giờ và cách kết hợp ngày với giờ còn chờ xác minh. |
| `FTR`, `HTR` | `category` | Cả hai đang là `object` trong 12 mùa. H/D/A là tập nhãn dự kiến. |
| `Div`, `HomeTeam`, `AwayTeam`, `Referee` | `string` | Bốn cột là `object` trong 12 mùa. Kiểu `string` thể hiện rõ đây là mã hoặc tên. |
| Bàn thắng, thống kê đếm, thẻ và số nhà cái | `Int64` | Cả 19 tên cột thuộc nhóm này là `float64` năm 2014/15 và `int64` ở các mùa khác có cột. Ví dụ `FTHG` có cả giá trị `2.0` và giá trị thiếu ở 2014/15. |
| Tỷ lệ cược và mức chấp | `float64` | Tất cả 156 tên cột phù hợp với kiểu suy luận ở các mùa có cột. Ví dụ `AHh` có thể mang giá trị `-2.25`. |

Có **19 tên cột đổi kiểu giữa các mùa**, đều thuộc nhóm số đếm. Cột vắng trong header được hiển thị riêng trong notebook và được bỏ qua khi so sánh kiểu. Bước này tính `int64` là phù hợp ở cấp nhóm số nguyên, nên **188 cặp** đang là `int64` nằm ngoài 110 cặp cần xem xét ở trên. Nếu chọn schema nullable thống nhất, các cặp này cũng sẽ cần chuẩn hóa sang `Int64`.

Đã chạy lại notebook bằng Python 3.12.16 và Pandas 2.2.3 tại `.venv/py312`. Đầu ra bước 2.1 và 2.2 khớp với lần chạy trước. Bước 2.3 chỉ khảo sát kiểu dữ liệu và minh họa, chưa áp dụng chuyển kiểu.

## 2.4. Missing Data

### Định nghĩa và mẫu số

- **Ô thiếu** là giá trị Pandas nhận là NA khi đọc ở bước 2.3 hoặc ô trống hay chỉ có khoảng trắng trong bảng chuỗi bước 2.1. Tỷ lệ cho một cặp mùa–cột bằng số ô thiếu chia cho số bản ghi trong mùa đó.
- **Cột vắng** là tên cột không có trong header của một mùa. Ví dụ, `Time` vắng ở năm mùa đầu. Các mùa này nằm ngoài mẫu số khi gộp tỷ lệ thiếu của `Time`.
- **Giá trị 0** là dữ liệu có mặt. Có 1.060 ô `FTHG` và 1.405 ô `FTAG` mang giá trị 0, đều được tính là có dữ liệu.

### Kết quả theo mùa

| Mùa giải | Số ô xét | Số ô thiếu | Tỷ lệ thiếu | Số dòng có ô thiếu |
|---|---:|---:|---:|---:|
| 2014/15 | 25.908 | 1.091 | 4,211% | 341 |
| 2015/16 | 24.700 | 3 | 0,012% | 1 |
| 2016/17 | 24.700 | 0 | 0,000% | 0 |
| 2017/18 | 24.700 | 0 | 0,000% | 0 |
| 2018/19 | 23.560 | 0 | 0,000% | 0 |
| 2019/20 | 40.280 | 0 | 0,000% | 0 |
| 2020/21 | 40.280 | 0 | 0,000% | 0 |
| 2021/22 | 40.280 | 13 | 0,032% | 5 |
| 2022/23 | 40.280 | 4 | 0,010% | 1 |
| 2023/24 | 40.280 | 1.166 | 2,895% | 195 |
| 2024/25 | 45.600 | 1.440 | 3,158% | 155 |
| 2025/26 | 50.160 | 3.971 | 7,917% | 170 |
| **Tổng** | **420.728** | **7.688** | **1,827%** | **868** |

Tỷ lệ gộp dùng tổng số ô thuộc các cột thực sự tồn tại. Có 7.665 ô thiếu thuộc các nhóm tỷ lệ cược, mức chấp và số nhà cái. Chẳng hạn, mỗi cột `SJH`, `SJD`, `SJA` thiếu 341/381 ô (89,501%) ở mùa duy nhất có cột. [Notebook](../../notebooks/01_data_understanding.ipynb) lưu bảng 183 tên cột, số mùa vắng và chi tiết từng cặp mùa–cột có ô thiếu.

### Đối chiếu theo nhóm thuộc tính

Bảng dùng chín nhóm từ Data Dictionary. Cột «Trong bản ghi trống» là phần đã nằm trong tổng, tính trên đúng 68 cột có trong header mùa 2014/15.

| Nhóm | Tổng ô thiếu | Trong bản ghi trống | Ngoài bản ghi trống |
|---|---:|---:|---:|
| Thông tin trận | 4 | 4 | 0 |
| Kết quả | 6 | 6 | 0 |
| Thống kê trận | 8 | 8 | 0 |
| Thẻ và trọng tài | 5 | 5 | 0 |
| Tỷ lệ 1X2 | 6.066 | 33 | 6.033 |
| Tỷ lệ tổng bàn | 822 | 4 | 818 |
| Tỷ lệ kèo chấp | 772 | 4 | 768 |
| Mức chấp | 2 | 1 | 1 |
| Số nhà cái | 3 | 3 | 0 |
| **Tổng** | **7.688** | **68** | **7.620** |

Bản ghi trống đóng góp **23 ô thiếu** thuộc thông tin trận, kết quả, thống kê, thẻ và trọng tài, cùng **45 ô thiếu** thuộc nhóm thị trường. Sau khi tách riêng 68 ô này để đối chiếu, toàn bộ 7.620 ô thiếu còn lại thuộc nhóm thị trường. Phép đối chiếu không thay đổi bộ dữ liệu.

### Sáu thuộc tính quan trọng và ảnh hưởng

`Date`, `HomeTeam`, `AwayTeam`, `FTHG`, `FTAG` và `FTR` có mặt trong cả 12 header. Mỗi cột thiếu đúng 1/4.561 ô (0,022%). Cả sáu ô nằm trên cùng một bản ghi.

| Mùa | File | Vị trí bản ghi sau header | Cột quan trọng thiếu | Số ô có dữ liệu trên bản ghi |
|---|---|---:|---|---:|
| 2014/15 | `epl_2014_2015.csv` | 381 | Date, HomeTeam, AwayTeam, FTHG, FTAG, FTR | 0/68 |

Bản ghi hoàn toàn trống này không cung cấp thông tin nhận diện trận, tỷ số dùng để tính phong độ hay nhãn H/D/A. Còn 4.560 bản ghi đủ sáu trường theo tiêu chí giá trị thiếu. Tính hợp lệ của giá trị sẽ được đánh giá riêng. Mức thiếu tập trung ở nhóm thị trường ảnh hưởng đến độ bao phủ nếu các biến đó được xem xét làm đặc trưng.

**Đề xuất cho Phase 4.** Loại bản ghi hoàn toàn trống khi tạo dữ liệu đã làm sạch, giữ CSV gốc và ghi số dòng trước, sau cùng kết quả kiểm tra trong nhật ký. Nếu chỉ áp dụng quy tắc này, mùa 2014/15 dự kiến giảm từ 381 xuống 380 bản ghi. [Nhật ký làm sạch](04_data_preprocessing.md).

Đã chạy lại notebook bằng Python 3.12.16 và Pandas 2.2.3, xác nhận kết quả bước 2.1–2.3 khớp với lần trước. Bước 2.4 chỉ khảo sát. Dữ liệu gốc và toàn bộ bản ghi được giữ nguyên.

## 2.5. Duplicate Data

### Phương pháp

- **Dòng trùng hoàn toàn** có cùng tập tên cột và cùng giá trị chuỗi ở tất cả các cột. Các cột được đối chiếu theo tên để thứ tự trong header không ảnh hưởng. Phép kiểm xét cả 4.561 bản ghi.
- **Trận trùng** có cùng khóa `Date`, `HomeTeam`, `AwayTeam`. Khi tạo khóa đối chiếu tạm, ngày được đọc theo hai định dạng `dd/mm/yy` và `dd/mm/yyyy`. Tên đội chỉ được bỏ khoảng trắng ở hai đầu. Cách viết tên đội và vai trò sân nhà/sân khách được giữ theo dữ liệu hiện tại.
- **Mâu thuẫn** là cùng khóa trận nhưng có ít nhất hai giá trị gốc khác nhau tại một cột ngoài khóa, trong các bản ghi có dữ liệu ở cột đó. Cột vắng và ô thiếu không được tính là giá trị mâu thuẫn. Notebook lưu tên file và vị trí bản ghi để truy vết nếu có kết quả.

Một nhóm trùng giữa CSV phải xuất hiện ở ít nhất hai file. Số dòng trùng đếm tất cả bản ghi trong nhóm, kể cả bản ghi đầu tiên. Tỷ lệ lấy số dòng trùng chia cho số dòng được xét.

### Kết quả

| Phạm vi | Phép kiểm | Số dòng xét | Nhóm trùng | Dòng trùng | Tỷ lệ |
|---|---|---:|---:|---:|---:|
| Trong từng CSV, cộng 12 phép kiểm | Toàn dòng | 4.561 | 0 | 0 | 0% |
| Trong từng CSV, cộng 12 phép kiểm | Khóa trận | 4.560 | 0 | 0 | 0% |
| Giữa các CSV | Toàn dòng | 4.561 | 0 | 0 | 0% |
| Giữa các CSV | Khóa trận | 4.560 | 0 | 0 | 0% |

Mỗi mùa có 380 bản ghi đủ điều kiện để đối chiếu khóa trận. Bản ghi trống đã ghi nhận ở bước 2.4 được xét trong phép kiểm toàn dòng và nằm ngoài phép kiểm khóa trận. Không có ngày không phân tích được trong các bản ghi đủ trường khóa. Không có nhóm trùng khóa để đối chiếu mâu thuẫn.

Đã chạy lại [notebook Data Understanding](../../notebooks/01_data_understanding.ipynb) bằng Python 3.12.16. Kết quả các bước 2.1–2.4 khớp với lần trước. Bước 2.5 không phát sinh đề xuất xử lý trùng. Đề xuất xử lý bản ghi trống ở Phase 4 vẫn đang chờ triển khai.

## 2.6. Data Validity

### Quy tắc theo Data Dictionary

| Nhóm | Kiểm tra miền giá trị hoặc tính nhất quán | Dấu hiệu cần đối chiếu |
|---|---|---|
| Ngày và giờ | Ngày đọc được theo `dd/mm/yy` hoặc `dd/mm/yyyy`. Giờ có dạng `HH:MM` và thuộc khoảng 00:00–23:59. | Lịch thực tế và giờ công bố cần nguồn đối chiếu riêng. |
| Kết quả và bàn thắng | `FTR` và `HTR` thuộc H/D/A và khớp tỷ số tương ứng. Bàn thắng là số nguyên không âm. Số bàn hiệp một không vượt số bàn cả trận của từng đội. | Các kiểm tra chỉ đánh giá tính nhất quán nội bộ. |
| Thống kê trận và thẻ | Cú sút, sút trúng đích, lỗi, phạt góc và thẻ là số đếm nguyên không âm. | Sút trúng đích vượt tổng cú sút của cùng đội. |
| Dữ liệu thị trường | Hệ số thập phân hữu hạn và lớn hơn 1. Mức chấp hữu hạn, có thể âm, dương hoặc bằng 0. Số nhà cái là số nguyên không âm. | Giá trị trung bình vượt giá trị cao nhất của cùng cửa và ảnh chụp khi có cả hai cột để so sánh. |

**Thiếu** theo định nghĩa bước 2.4. **Không hợp lệ** là giá trị có mặt nhưng vi phạm định dạng, miền giá trị hoặc quan hệ bắt buộc. **Đáng nghi** là dấu hiệu cần đối chiếu nguồn trước khi kết luận giá trị nào sai. Các ô thiếu hoặc cột vắng nằm ngoài mẫu số của quy tắc liên quan. Phép so sánh nhiều cột chỉ xét những dòng có đủ giá trị hợp lệ theo miền. Các giới hạn dựa vào định dạng và ý nghĩa thuộc tính. Bước này chưa xác minh dữ liệu theo lịch thực tế hoặc định nghĩa ngoại lai.

### Kết quả theo mùa

| Mùa | Ô thiếu từ bước 2.4 | Phát hiện không hợp lệ | Phát hiện đáng nghi | Bản ghi có phát hiện |
|---|---:|---:|---:|---:|
| 2014/15 | 1.091 | 0 | 0 | 0/381 (0%) |
| 2015/16 | 3 | 0 | 0 | 0/380 (0%) |
| 2016/17–2020/21 | 0 mỗi mùa | 0 mỗi mùa | 0 mỗi mùa | 0/380 (0%) mỗi mùa |
| 2021/22 | 13 | 2 | 1 | 2/380 (0,5263%) |
| 2022/23 | 4 | 0 | 0 | 0/380 (0%) |
| 2023/24 | 1.166 | 0 | 0 | 0/380 (0%) |
| 2024/25 | 1.440 | 0 | 0 | 0/380 (0%) |
| 2025/26 | 3.971 | 0 | 0 | 0/380 (0%) |
| **Tổng** | **7.688** | **2** | **1** | **2/4.561 (0,0439%)** |

Theo lượt áp dụng quy tắc, toàn bộ dữ liệu có 2/413.040 lượt không hợp lệ (0,0005%) và 1/59.658 lượt đáng nghi (0,0017%). Riêng mùa 2021/22 có 2/40.267 (0,0050%) và 1/6.080 (0,0164%) tương ứng. Một bản ghi có thể được kiểm bởi nhiều quy tắc. [Notebook](../../notebooks/01_data_understanding.ipynb) hiển thị mẫu số và tỷ lệ theo từng mùa.

### Mẫu phát hiện và bàn giao

| File và vị trí sau header | Trận | Giá trị gốc | Kết quả |
|---|---|---|---|
| `epl_2021_2022.csv`, 167 | Newcastle – Man City, 19/12/2021 | `B365C>2.5=0`, `B365C<2.5=0` | Hai hệ số closing không hợp lệ. |
| `epl_2021_2022.csv`, 9 | Newcastle – West Ham, 15/08/2021 | `AST=9`, `AS=8` | Đáng nghi vì số cú sút trúng đích của đội khách vượt tổng cú sút. |

Hai phát hiện ở nhóm tỷ lệ cược ảnh hưởng đến các phân tích dùng các hệ số đó. Mâu thuẫn về cú sút ảnh hưởng đến các đặc trưng thống kê nếu được sử dụng. Các nhãn kết quả và tỷ số đã vượt qua những quy tắc của bước này trên các bản ghi đủ dữ liệu. Đã ghi hai trường hợp ở [Phase 4](04_data_preprocessing.md#làm-sạch-csv) với trạng thái **Pending**.

Đã chạy lại notebook bằng Python 3.12.16 và Pandas 2.2.3, đối chiếu kết quả các bước 2.1–2.5. CSV gốc được giữ nguyên.

## 2.7. Data Consistency

### Đối chiếu trong từng trận

Tái sử dụng bảng quy tắc và danh sách phát hiện ở bước 2.6. Mỗi quy tắc có hai lượt trên một trận đủ điều kiện, tương ứng với hiệp một và cả trận hoặc với hai đội. Mỗi mùa có 760 lượt xét cho từng quy tắc. Bản ghi trống đã ghi ở bước 2.4 nằm ngoài mẫu số.

| Quy tắc | Lượt xét | Lượt có phát hiện | Ghi nhận |
|---|---:|---:|---|
| `FTR` và `HTR` khớp tỷ số tương ứng | 9.120 | 0 (0%) | So sánh theo nhãn H/D/A suy ra từ tỷ số. |
| Bàn thắng hiệp một của từng đội không vượt bàn cả trận | 9.120 | 0 (0%) | Đối chiếu `HTHG` với `FTHG` và `HTAG` với `FTAG`. |
| Sút trúng đích không vượt tổng cú sút | 9.120 | 1 (0,0110%) | Dẫn lại phát hiện mùa 2021/22, `AST=9` và `AS=8` ở trận Newcastle – West Ham. Tỷ lệ riêng mùa là 1/760 lượt (0,1316%). |

Trường hợp cú sút vẫn được theo dõi ở đúng một mục Pending của bước 2.6. Bước 2.7 không cộng lại phát hiện này vào số lỗi mới.

### Đối chiếu giữa các CSV

| Nội dung | Phương pháp | Kết quả |
|---|---|---|
| Định dạng ngày | Đếm chuỗi ngày theo mẫu hai hoặc bốn chữ số cho năm, dùng lại ngày đã phân tích ở bước 2.5. | **760** giá trị `dd/mm/yy` ở mùa 2014/15 và 2016/17. **3.800** giá trị `dd/mm/yyyy` ở mười mùa còn lại. Không có định dạng khác trong 4.560 ô có ngày. |
| Phạm vi mùa | Đối chiếu năm của ngày thi đấu với hai năm ghi trên tên file, rồi so sánh khoảng ngày đầu và cuối. | 0/4.560 ngày nằm ngoài hai năm tương ứng. Khoảng ngày quan sát của 12 file không chồng nhau. |
| Tên đội giữa các file | Tạo khóa tạm bằng Unicode NFKC, bỏ khoảng trắng thừa và so sánh không phân biệt hoa/thường. | **35 tên gốc** cho **35 khóa đối chiếu**, không thấy biến thể theo phép kiểm này. Bí danh có chính tả khác cần danh mục hoặc nguồn đối chiếu riêng. |
| Vai trò và cặp đấu | So sánh tập tên đội nhà/khách, kiểm tra mỗi cặp có thứ tự xuất hiện một lần trong từng mùa. | Mỗi mùa có **20 đội và 380 cặp chủ nhà–đội khách**. Không phát hiện đội chỉ có một vai trò, trận tự gặp, cặp lặp hoặc cặp vắng. |
| Mã giải và header | Kiểm tra mã giải có mặt, đối chiếu tập tên cột từ bước 2.1. | Tất cả 4.560 bản ghi có mã giải đều là `E0`. Có 35 cột chung và 6 nhóm header. Khi ghép mùa, dùng tên cột để đối chiếu. |

Khác biệt định dạng ngày là vấn đề mới cần chuẩn hóa. **Đề xuất Pending cho Phase 4** là đọc tường minh cả hai định dạng, xác nhận năm theo mùa và xuất ngày theo `YYYY-MM-DD` trong dữ liệu sạch. [Bàn giao Phase 4](04_data_preprocessing.md#bàn-giao-từ-bước-27).

Đã chạy lại [notebook](../../notebooks/01_data_understanding.ipynb) bằng Python 3.12.16, đối chiếu đầu ra bước 2.1–2.6. Các phép chuẩn hóa chỉ thực hiện trên khóa đối chiếu tạm. CSV gốc được giữ nguyên.

## 2.8. Data Understanding Summary

### Kết quả bước 2.1–2.7

| Bước | Kết quả kiểm chứng |
|---|---|
| 2.1 – Nguồn và cấu trúc | 12 CSV mùa 2014/15–2025/26, 4.561 bản ghi, 62–132 cột mỗi file. Có 35 cột chung, 183 tên cột trong tập hợp và 6 nhóm header. |
| 2.2 – Từ điển dữ liệu | 183 tên cột được phân thành 9 nhóm. Đã ghi vai trò, thời điểm khả dụng, nguy cơ Data Leakage và các trường cần đối chiếu nguồn. |
| 2.3 – Kiểu dữ liệu | 1.107 cặp mùa–cột. Có 19 cột số đếm đổi kiểu giữa các mùa và 110 cặp thuộc 27 tên cột cần xem xét chuẩn hóa. Hai phép đếm này có phần giao. |
| 2.4 – Giá trị thiếu | 7.688/420.728 ô thiếu (1,827%), gồm 68 ô của bản ghi hoàn toàn trống và 7.620 ô thị trường ở các bản ghi khác. Có 4.560 bản ghi đủ sáu trường chính theo phép kiểm giá trị thiếu. |
| 2.5 – Dữ liệu trùng | 0 nhóm trùng toàn dòng trên 4.561 bản ghi. 0 nhóm trùng khóa trận trên 4.560 bản ghi xét được, cả trong từng CSV và giữa các CSV. |
| 2.6 – Tính hợp lệ | 2 hệ số đóng cửa bằng 0 và 1 trường hợp sút trúng đích vượt tổng cú sút. Cả ba phát hiện nằm trên 2 bản ghi mùa 2021/22. |
| 2.7 – Tính nhất quán | 0 lệch nhãn–tỷ số và 0 trường hợp bàn hiệp một vượt cả trận. Có 35 tên đội, 20 đội và 380 cặp chủ–khách mỗi mùa. Có hai định dạng ngày. Trường hợp cú sút được dẫn lại từ 2.6. |

### Vấn đề và hướng xử lý dự kiến

| Vấn đề hoặc khác biệt | Quy mô | Ảnh hưởng | Hướng xử lý và trạng thái |
|---|---|---|---|
| Bản ghi trống mùa 2014/15 | 1 bản ghi, 68 ô đã tính trong 7.688 ô thiếu | Thiếu cả khóa trận, tỷ số và nhãn. | **Pending Phase 4.** Loại bản ghi hoàn toàn trống khi tạo dữ liệu sạch, kiểm đếm trước và sau. |
| Ngày ghi theo hai định dạng | 760 ngày `dd/mm/yy`, 3.800 ngày `dd/mm/yyyy` | Đọc theo một định dạng duy nhất có thể bỏ sót một phần lịch sử. | **Pending Phase 4.** Đọc tường minh hai mẫu, kiểm tra năm theo mùa, xuất `YYYY-MM-DD`. |
| Hai hệ số closing bằng 0 | 2 ô cùng bản ghi 167 mùa 2021/22 | Hai ô nằm ngoài miền hệ số thập phân. | **Pending Phase 4.** Đối chiếu nguồn. Dùng giá trị thay thế đã xác minh hoặc ghi không khả dụng trong dữ liệu đầu ra. |
| Sút trúng đích vượt tổng cú sút | 1 phát hiện ở bản ghi 9 mùa 2021/22, `AST=9`, `AS=8` | Có thể ảnh hưởng đặc trưng về cú sút. | **Pending Phase 4.** Đối chiếu số liệu và định nghĩa trước khi quyết định cách xử lý. Dùng chung mục đã ghi ở 2.6. |
| Ô thiếu ở nhóm thị trường ngoài bản ghi trống | 7.620 ô | Độ bao phủ khác nhau nếu nhóm dùng dữ liệu thị trường. | Chỉ quyết định cách xử lý sau khi chốt nhóm biến và kiểm tra thời điểm khả dụng. |
| Khác biệt tập cột và kiểu suy luận | 6 nhóm header. 19 cột đổi kiểu, 110 cặp mùa–cột cần xem xét chuẩn hóa, gồm các cặp ngày đã nêu. | Ghép file theo vị trí cột hoặc dựa vào kiểu suy luận từng mùa có thể dẫn đến biểu diễn sai. | Ghép theo tên cột và chốt kiểu sau khi chọn thuộc tính. Dùng mục Pending về ngày cho phần định dạng ngày. |
| Thông tin nguồn và nhóm cột thị trường còn mở | 12 bản CSV cần đối chiếu nguồn. Có 9 tên cột thị trường diễn giải theo mẫu cần xác minh riêng. | Ảnh hưởng khả năng tái tạo, điều kiện sử dụng và kiểm soát rò rỉ theo thời điểm. | Xác minh xuất xứ, phiên bản, điều kiện sử dụng và mốc khả dụng trước khi dùng các biến liên quan. |

### Đối chiếu bàn giao

Bảng tổng hợp dẫn về **bốn mục Pending hiện có** của Phase 4. Bản ghi trống thuộc bước 2.4, hai trường hợp thị trường và cú sút thuộc bước 2.6, còn định dạng ngày thuộc bước 2.7. Số liệu trong bảng mô tả những đơn vị khác nhau, như ô, bản ghi và cặp mùa–cột. Chẳng hạn, 68 ô của bản ghi trống đã nằm trong tổng 7.688 ô thiếu và 4.560 bản ghi đủ sáu trường mới phản ánh tiêu chí có dữ liệu. [Danh sách Pending của Phase 4](04_data_preprocessing.md).
