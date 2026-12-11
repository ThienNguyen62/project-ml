# Phase 3 – Khảo sát dữ liệu (EDA)

## 3.1. Tổng quan và phạm vi

Giai đoạn khảo sát dữ liệu (Exploratory Data Analysis) phân tích bộ dữ liệu sạch gồm **12 mùa giải Ngoại hạng Anh (`2014/15` – `2025/26`, tổng 4.560 trận)** tại [`data/processed/`](../../data/processed/). Toàn bộ thống kê và biểu đồ có thể tái tạo trong [Notebook khảo sát](../../notebooks/01_explore_data.ipynb).

- **Ngày thực hiện:** 2026-12-11
- **Quy mô:** 4.560 trận (mỗi mùa đúng 380 trận), 35 đội bóng khác nhau qua 12 mùa, trong đó có 9 đội góp mặt đủ cả 12 mùa (456 trận/đội).
- **Trạng thái dữ liệu cốt lõi:** 6 cột `Date`, `HomeTeam`, `AwayTeam`, `FTHG`, `FTAG`, `FTR` đầy đủ 100%, không trùng khóa trận và đã chuẩn hóa ngày `YYYY-MM-DD`.

## 3.2. Phân bố nhãn kết quả `FTR` (H / D / A)

### Phân bố tổng thể trên 12 mùa (n = 4.560)

| Nhãn `FTR` | Ý nghĩa | Số trận | Tỷ lệ (%) |
|---|---|---:|---:|
| **`H`** | Chủ nhà thắng | 2.025 | **44,41%** |
| **`D`** | Hòa | 1.083 | **23,75%** |
| **`A`** | Đội khách thắng | 1.452 | **31,84%** |
| **Tổng** | | **4.560** | **100,00%** |

Nhãn đầu ra có độ lệch lớp vừa phải: cửa **Chủ nhà thắng (`H`)** chiếm ưu thế rõ rệt (+12,57 điểm phần trăm so với `A`), trong khi cửa **Hòa (`D`)** là lớp thiểu số (chỉ dưới 1/4 tổng số trận).

### Biến động tỷ lệ kết quả và bàn thắng theo từng mùa

| Mùa giải | Số trận | `H` | `D` | `A` | `H` (%) | `D` (%) | `A` (%) | Bàn TB / trận |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| `2014/15` | 380 | 172 | 93 | 115 | 45,26% | 24,47% | 30,26% | 2,57 |
| `2015/16` | 380 | 157 | 107 | 116 | 41,32% | 28,16% | 30,53% | 2,70 |
| `2016/17` | 380 | 187 | 84 | 109 | 49,21% | 22,11% | 28,68% | 2,80 |
| `2017/18` | 380 | 173 | 99 | 108 | 45,53% | 26,05% | 28,42% | 2,68 |
| `2018/19` | 380 | 181 | 71 | 128 | 47,63% | 18,68% | 33,68% | 2,82 |
| `2019/20` | 380 | 172 | 92 | 116 | 45,26% | 24,21% | 30,53% | 2,72 |
| `2020/21` *(COVID)* | 380 | **144** | 83 | **153** | **37,89%** | 21,84% | **40,26%** | 2,69 |
| `2021/22` | 380 | 163 | 88 | 129 | 42,89% | 23,16% | 33,95% | 2,82 |
| `2022/23` | 380 | 184 | 87 | 109 | 48,42% | 22,89% | 28,68% | 2,85 |
| `2023/24` *(Val)* | 380 | 175 | 82 | 123 | 46,05% | 21,58% | 32,37% | **3,28** |
| `2024/25` *(Test)* | 380 | 155 | 93 | 132 | 40,79% | 24,47% | 34,74% | 2,93 |
| `2025/26` *(Test)* | 380 | 162 | 104 | 114 | 42,63% | 27,37% | 30,00% | 2,75 |

![Biến động tỷ lệ kết quả H/D/A theo 12 mùa](../figures/phase3_ftr_by_season.png)

**Phát hiện nổi bật:**
- **Biến cố mùa `2020/21` (COVID-19, thi đấu không khán giả):** Đây là mùa duy nhất trong 12 năm mà tỷ lệ đội khách thắng (`40,26%`) vượt chủ nhà thắng (`37,89%`). Điều này khẳng định khán giả sân nhà đóng góp đáng kể vào lợi thế sân nhà.
- **Biến động giữa Validation và Test:** Mùa `2023/24` (Validation) có tỷ lệ hòa thấp (`21,58%`) và số bàn thắng cao kỷ lục (`3,28` bàn/trận), trong khi 2 mùa Test (`2024/25–2025/26`) có tỷ lệ hòa tăng lên `25,92%` (riêng `2025/26` là `27,37%`). Điều này giải thích hiện tượng độ khó tăng nhẹ ở tập Test trong Phase 6.

## 3.3. Phân bố bàn thắng và lợi thế sân nhà

| Chỉ số | Bàn chủ nhà (`FTHG`) | Bàn đội khách (`FTAG`) | Tổng bàn thắng / trận |
|---|---:|---:|---:|
| Trung bình | **1,543** | **1,258** | **2,801** |
| Độ lệch chuẩn | 1,305 | 1,193 | 1,657 |
| Trung vị | 1,0 | 1,0 | 3,0 |
| Lớn nhất | 9 | 9 | 9 |

![Phân bố số bàn thắng và xu hướng theo mùa](../figures/phase3_goals_distribution.png)

Trung bình mỗi trận đội chủ nhà ghi nhiều hơn đội khách **+0,285 bàn**. Hiệu ứng lợi thế sân nhà thể hiện đồng nhất trên cả 9 đội bóng góp mặt đủ 12 mùa (456 trận/đội):

| Đội bóng | Tỷ lệ thắng sân nhà | Tỷ lệ thắng sân khách | Chênh lệch (Nhà − Khách) | Tỷ lệ thắng chung |
|---|---:|---:|---:|---:|
| Man City | 75,44% | 61,40% | +14,04% | 68,42% |
| Liverpool | 67,54% | 51,75% | +15,79% | 59,65% |
| Arsenal | 67,11% | 46,49% | +20,62% | 56,80% |
| Chelsea | 54,82% | 47,37% | +7,45% | 51,10% |
| Man United | 58,33% | 41,67% | +16,66% | 50,00% |
| Tottenham | 57,46% | 41,23% | +16,23% | 49,34% |
| West Ham | 40,35% | 28,07% | +12,28% | 34,21% |
| Everton | 41,23% | 26,32% | +14,91% | 33,77% |
| Crystal Palace | 32,46% | 30,26% | +2,20% | 31,36% |

![Lợi thế sân nhà của 9 đội góp mặt đủ 12 mùa](../figures/phase3_home_advantage_teams.png)

## 3.4. Hàm ý cho Phase 4 (Feature Engineering) và Phase 5–6

1. **Cần tách riêng phong độ sân nhà và sân khách:** Khoảng cách 12–20 điểm phần trăm giữa tỷ lệ thắng sân nhà và sân khách của phần lớn các đội cho thấy phong độ tổng thể 5 trận là chưa đủ; cần bổ sung phong độ theo sân (`Home_Venue_*`, `Away_Venue_*`).
2. **Cần đặc trưng sức mạnh dài hạn (Elo):** Khoảng cách trình độ giữa nhóm dẫn đầu (Man City ~68%, Liverpool ~60%) và nhóm giữa bảng (~31–34%) rất ổn định qua nhiều mùa; hệ số Elo cập nhật tích lũy (có hồi quy nhẹ đầu mùa mới và cộng lợi thế sân nhà) giúp nắm bắt đẳng cấp đội bóng tốt hơn cửa sổ 5 trận ngắn hạn.
3. **Bắt buộc chia tập theo thời gian & ưu tiên chỉ số xác suất:** Do đặc tính giải đấu biến động theo từng mùa và lớp `D` chỉ chiếm ~23,8%, việc chia tập theo ranh giới mùa và dùng **Log Loss / Brier Score** làm chỉ số chọn mô hình là phù hợp nhất.
