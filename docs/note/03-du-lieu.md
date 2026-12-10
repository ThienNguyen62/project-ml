# Dữ liệu và quy tắc xử lý

Bản mẫu có 380 trận EPL mùa 2023/24. [OpenFootball · dữ liệu gốc](https://github.com/openfootball/football.json/blob/master/2023-24/en.1.json)

| Cột | Ý nghĩa |
|---|---|
| Date | Ngày đá |
| HomeTeam, AwayTeam | Chủ nhà, đội khách |
| FTHG, FTAG | Số bàn cả trận theo thứ tự nhà, khách |
| FTR | H = chủ nhà thắng, D = hòa, A = khách thắng |

Khi mở rộng, lấy CSV Premier League từng mùa từ [Football-Data](https://www.football-data.co.uk/englandm.php). Kiểm tra điều kiện sử dụng, dùng nhất quán tên đội và tránh đưa cùng mùa từ hai nguồn vào bảng ghép. Xem [chú giải cột](https://www.football-data.co.uk/notes.txt).

Notebook 01 bỏ dòng thiếu trường bắt buộc, bỏ dòng giống hệt, kiểm tra khóa ngày–hai đội và đối chiếu nhãn với tỷ số. Notebook 02 chỉ lấy trận có ngày nhỏ hơn ngày dự đoán. Tỷ số trận đang xét chỉ cung cấp đáp án.

## Sổ bổ sung mùa

| Mùa | URL nguồn | Ngày lấy | Số dòng trước/sau xử lý | Ghi chú |
|---|---|---|---|---|
| | | | | |
