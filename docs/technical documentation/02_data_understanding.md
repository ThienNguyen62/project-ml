# Dữ liệu đầu vào

Ngày 2026-12-11, kiểm tra trực tiếp các CSV cho thấy `data/raw/` có đủ 12 file từ 2014/15 đến 2025/26. Có 4.561 dòng đọc được sau header, gồm 4.560 dòng có nhãn H/D/A và một dòng có nhãn trống trong mùa 2014/15. Đây là số đếm trên file gốc, trước khi kiểm tra chất lượng từng trận.

| Cột dùng trong demo | Ý nghĩa |
|---|---|
| Date | Ngày thi đấu |
| HomeTeam, AwayTeam | Tên đội chủ nhà và đội khách |
| FTHG, FTAG | Bàn thắng cả trận của hai đội |
| FTR | Kết quả cả trận theo nhãn H, D, A |

[Bảng demo](../../data/processed/matches.csv) có 380 dòng thuộc mùa 2023/24. Tên đội trong bảng demo có thể khác CSV gốc, ví dụ `Liverpool FC` và `Liverpool`. Tài liệu demo trước đây ghi nguồn OpenFootball cho dữ liệu mẫu. Khi bàn giao bộ 12 mùa, bổ sung link nguồn và ngày tải cho CSV gốc.
