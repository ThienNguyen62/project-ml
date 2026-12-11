# Làm sạch và tạo đặc trưng

## Làm sạch CSV

[Notebook làm sạch](../../notebooks/02_clean_data.ipynb) đang trống. Kiểm tra ban đầu phát hiện một dòng có `FTR` trống trong `epl_2014_2015.csv`. Quyết định xử lý và số dòng đầu ra sẽ được ghi sau khi chạy notebook.

| File hoặc mùa | Vấn đề và bằng chứng | Cách xử lý | Số dòng trước và sau | Kiểm tra đầu ra |
|---|---|---|---|---|
| 2014/15 | 381 dòng, một dòng có FTR trống | Chờ kiểm tra bản ghi | 381 trước xử lý | Chờ chạy notebook |

## Tạo đặc trưng

[src/features.py](../../src/features.py) lấy tối đa 5 trận có ngày nhỏ hơn ngày dự đoán cho mỗi đội. Mỗi đội có ba giá trị trung bình gồm điểm (thắng 3, hòa 1, thua 0), bàn ghi và bàn thua. Bảng huấn luyện bỏ các trận nếu một trong hai đội chưa có lịch sử. [Notebook tiền xử lý](../../notebooks/03_data_preprocessing.ipynb) đang trống.
