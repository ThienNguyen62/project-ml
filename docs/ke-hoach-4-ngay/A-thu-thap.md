# A · Thu thập dữ liệu (ngày 1)

**Giao cho B:** một CSV Premier League cho mỗi mùa và sổ nguồn. Giữ nguyên nội dung tải về.

1. Vào [Football-Data – England](https://www.football-data.co.uk/englandm.php), tìm tiêu đề mùa, bấm dòng **Premier League** bên dưới.
2. Tải 2014/15 trước, đổi tên thành `epl_2014_2015.csv`, lưu ở `data/raw/football-data/`. Gửi đường dẫn cho B ngay.
3. Tải các mùa còn lại theo bảng, thay hai năm trong tên file. Dùng thư mục riêng để tách khỏi CSV OpenFootball của demo.
4. Tạo `docs/nguon-du-lieu.csv` với mùa, tên file, URL tải trực tiếp, ngày tải, số dòng dữ liệu. Ghi điều kiện sử dụng nguồn trước khi đưa CSV lên repo công khai.

| Vai trò | Các mùa phải tải |
|---|---|
| Khởi tạo lịch sử | 2014/15 |
| Huấn luyện | 2015/16, 2016/17, 2017/18, 2018/19, 2019/20, 2020/21, 2021/22, 2022/23 |
| Chọn cấu hình | 2023/24 |
| Chấm cuối | 2024/25, 2025/26 |

**Kiểm tra:** đủ 12 mùa khác nhau, mỗi file mở được, có ngày, hai đội, tỷ số và nhãn. Khoảng 4.560 trận là ước tính của slide. Ghi số đọc thực tế. Nếu một mùa thiếu hoặc sai cấu trúc, đánh dấu trong sổ nguồn và báo B.

**Commit gợi ý:** `data: ghi nguồn và danh mục 12 mùa EPL`.
