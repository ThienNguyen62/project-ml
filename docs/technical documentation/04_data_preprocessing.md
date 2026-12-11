# Làm sạch và tạo đặc trưng

## Làm sạch CSV

Khảo sát bước 2.4 xác nhận bản ghi thứ 381 sau header của `epl_2014_2015.csv` trống trên cả 68 cột. Đề xuất dưới đây dành cho Phase 4 và đang chờ triển khai. [Bằng chứng khảo sát giá trị thiếu](02_data_understanding.md#24-missing-data).

| File hoặc mùa | Vấn đề và bằng chứng | Cách xử lý | Số dòng trước và sau | Kiểm tra đầu ra |
|---|---|---|---|---|
| 2014/15 | Bản ghi thứ 381 trống 68/68 ô, gồm cả trường nhận diện trận và `FTR` | Đề xuất loại bản ghi hoàn toàn trống khi tạo dữ liệu sạch, giữ CSV gốc | Đã kiểm kê 381. Dự kiến còn 380 nếu chỉ áp dụng quy tắc này | Khi triển khai, kiểm đếm trước và sau, xác nhận bản ghi bị loại trống mọi cột |

## Tạo đặc trưng

[src/features.py](../../src/features.py) lấy tối đa 5 trận có ngày nhỏ hơn ngày dự đoán cho mỗi đội. Mỗi đội có ba giá trị trung bình gồm điểm (thắng 3, hòa 1, thua 0), bàn ghi và bàn thua. Bảng huấn luyện bỏ các trận nếu một trong hai đội chưa có lịch sử. [Notebook tiền xử lý](../../notebooks/03_data_preprocessing.ipynb) đang trống.
