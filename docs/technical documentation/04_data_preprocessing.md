# Làm sạch và tạo đặc trưng

## Làm sạch CSV

Khảo sát bước 2.4 xác nhận bản ghi thứ 381 sau header của `epl_2014_2015.csv` trống trên cả 68 cột. Đề xuất dưới đây dành cho Phase 4 và đang chờ triển khai. [Bằng chứng khảo sát giá trị thiếu](02_data_understanding.md#24-missing-data).

| Trạng thái | File hoặc mùa | Vấn đề và bằng chứng | Cách xử lý | Số dòng trước và sau | Kiểm tra đầu ra |
|---|---|---|---|---|---|
| Pending | 2014/15 | Bản ghi thứ 381 trống 68/68 ô, gồm cả trường nhận diện trận và `FTR` | Đề xuất loại bản ghi hoàn toàn trống khi tạo dữ liệu sạch, giữ CSV gốc | Đã kiểm kê 381. Dự kiến còn 380 nếu chỉ áp dụng quy tắc này | Khi triển khai, kiểm đếm trước và sau, xác nhận bản ghi bị loại trống mọi cột |

### Bàn giao từ bước 2.6

| Trạng thái | Bằng chứng | Đề xuất xử lý trong Phase 4 |
|---|---|---|
| Pending | Mùa 2021/22, bản ghi 167, Newcastle – Man City. `B365C>2.5` và `B365C<2.5` đều bằng 0. | Đối chiếu ảnh chụp closing tại nguồn. Chỉ sửa trong dữ liệu đầu ra nếu có giá trị thay thế xác minh được. Nếu nguồn xác nhận 0 là ký hiệu thiếu hoặc không truy xuất được hệ số hợp lệ, ghi trạng thái không khả dụng cho hai ô khi xử lý. Giữ thông tin trận và nhãn đã qua các kiểm tra hiện có. |
| Pending | Mùa 2021/22, bản ghi 9, Newcastle – West Ham. `AST=9` và `AS=8`. | Đối chiếu định nghĩa và số liệu ở nguồn. Ghi bằng chứng trước khi sửa hoặc quyết định cách sử dụng hai trường trong đặc trưng. |

[Bằng chứng và quy tắc kiểm tra](02_data_understanding.md#26-data-validity).

### Bàn giao từ bước 2.7

| Trạng thái | Bằng chứng | Đề xuất xử lý trong Phase 4 |
|---|---|---|
| Pending | `Date` dùng `dd/mm/yy` ở mùa 2014/15 và 2016/17, `dd/mm/yyyy` ở mười mùa còn lại. Cả 4.560 giá trị có ngày đều đọc được theo hai mẫu. | Phân tích tường minh cả hai định dạng theo ngày/tháng/năm, kiểm tra năm khớp phạm vi mùa và xuất `YYYY-MM-DD` trong dữ liệu sạch. Đối chiếu số ngày hợp lệ trước và sau, giữ riêng bản ghi thiếu ngày đã ghi ở bước 2.4. |

Phát hiện `AST=9` và `AS=8` được theo dõi tại mục Pending của bước 2.6. [Bằng chứng kiểm tra tính nhất quán](02_data_understanding.md#27-data-consistency).

## Tạo đặc trưng

[src/features.py](../../src/features.py) lấy tối đa 5 trận có ngày nhỏ hơn ngày dự đoán cho mỗi đội. Mỗi đội có ba giá trị trung bình gồm điểm (thắng 3, hòa 1, thua 0), bàn ghi và bàn thua. Bảng huấn luyện bỏ các trận nếu một trong hai đội chưa có lịch sử. [Notebook tiền xử lý](../../notebooks/03_data_preprocessing.ipynb) đang trống.
