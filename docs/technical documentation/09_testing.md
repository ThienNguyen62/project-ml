# Kiểm thử (Testing)
Khoa
## 1. Mục tiêu

Kiểm chứng tính đúng đắn, nhất quán và khả năng hoạt động
của hệ thống dự đoán kết quả trận đấu Ngoại hạng Anh,
từ dữ liệu đầu vào đến kết quả hiển thị trên ứng dụng web.

Các mục tiêu chính:

- Kiểm tra chất lượng dữ liệu sau khi làm sạch.
- Kiểm tra công thức xây dựng 19 đặc trưng tiền trận.
- Kiểm tra nguy cơ rò rỉ dữ liệu (Data Leakage).
- Đảm bảo tính nhất quán giữa huấn luyện và dự đoán.
- Kiểm tra mô hình và quy trình tiền xử lý.
- Kiểm tra khả năng xử lý các tình huống bất thường trên web.
- Phát hiện, khắc phục lỗi và thực hiện kiểm thử hồi quy.

## 2. Môi trường và phạm vi kiểm thử

### 2.1. Môi trường

| Thành phần | Phiên bản |
|---|---|
| Hệ điều hành | Windows |
| Python | 3.13.5 |
| pytest | 9.2.0 |
| pandas | 2.2.3 |
| scikit-learn | 1.8.0 |
| joblib | 1.5.3 |
| NumPy | 2.5.5 |
| Streamlit | 1.68.0 |

### 2.2. Dữ liệu và mô hình

- Dữ liệu: 12 mùa giải từ 2014/15 đến 2025/26.
- Tổng số trận đấu: 4.560.
- Số đặc trưng của mô hình Champion: 19.
- Mô hình Champion: Logistic Regression.
- Siêu tham số C = 0.05.
- Tập Train + Validation: 3.420 trận.
- Tập Test: 760 trận.

### 2.3. Phương pháp kiểm thử

- Unit Testing: kiểm thử các hàm xử lý riêng lẻ.
- Integration Testing: kiểm thử sự phối hợp giữa
  các thành phần của hệ thống.
- Regression Testing: kiểm thử lại sau khi sửa lỗi.
- Edge Case Testing: kiểm thử các trường hợp biên.
- Negative Testing: kiểm thử các tình huống không hợp lệ.

Sử dụng pytest để tự động hóa kiểm thử và Streamlit
AppTest để mô phỏng thao tác trên ứng dụng web.

## 3. Kiểm thử dữ liệu (Data Validation)

**File:** [test_phase9_data.py](../../tests/test_phase9_data.py)

Kiểm tra 12 file CSV sạch trong data/processed/.

| Nội dung | Kết quả |
|---|---|
| Số mùa giải | 12 |
| Số trận mỗi mùa | 380 |
| Tổng số trận | 4.560 |
| Khóa trận đấu trùng lặp | Không phát hiện |
| Giá trị thiếu ở các cột cốt lõi | Không phát hiện |
| Ngày thi đấu không hợp lệ | Không phát hiện |
| Số bàn thắng âm | Không phát hiện |
| Hai đội trùng nhau | Không phát hiện |
| Nhãn FTR mâu thuẫn với tỷ số | Không phát hiện |

Sử dụng parametrized testing để kiểm tra riêng từng
mùa giải và một bài kiểm thử tổng hợp toàn bộ dữ liệu.

Kết quả: 13/13 test PASSED.

## 4. Kiểm thử đặc trưng (Feature Testing)

**File:** [test_phase9_features.py](../../tests/test_phase9_features.py)

| STT | Nội dung kiểm thử | Kết quả cuối |
|---|---|---|
| 1 | Chỉ sử dụng 5 trận gần nhất | PASS |
| 2 | Xử lý lịch sử trống | PASS |
| 3 | Tính phong độ và ngày nghỉ | PASS |
| 4 | Không sử dụng kết quả hiện tại và tương lai | PASS |
| 5 | Không rò rỉ kết quả các trận cùng ngày | PASS |
| 6 | Nhất quán training và inference trong cùng mùa | PASS |
| 7 | Xử lý đội chưa có lịch sử | PASS |
| 8 | Giới hạn ngày nghỉ tối đa 30 ngày | PASS |
| 9 | Nhất quán Elo ngày mở màn mùa mới | PASS |
| 10 | Dự đoán trận đầu mùa chưa có trong dataset | PASS |
| 11 | Không hồi quy Elo hai lần trong cùng mùa | PASS |
| 12 | Chống Data Leakage khi chuyển mùa | PASS |

Kết quả lần đầu: 8/9 test PASSED.

Phát hiện lỗi không nhất quán trong quá trình
tính Elo khi chuyển mùa giải (BUG-01).

Sau khi sửa lỗi và bổ sung các trường hợp biên:
12/12 test PASSED.

## 5. Kiểm thử mô hình (Model Testing)

**File:** [test_phase9_model.py](../../tests/test_phase9_model.py)

| Nội dung kiểm thử | Kết quả |
|---|---|
| Chia dữ liệu đúng thứ tự thời gian | PASS |
| Pipeline và thứ tự 19 đặc trưng | PASS |
| Thống kê tiền xử lý khớp Train + Validation | PASS |
| Xác suất dự đoán trên 760 trận Test | PASS |

Kiểm tra cấu trúc pipeline gồm:

1. SimpleImputer với strategy = median.
2. StandardScaler.
3. Logistic Regression với C = 0.05.

Kiểm tra xác suất đầu ra theo model.classes_,
giá trị xác suất hợp lệ và tổng xác suất bằng 1
trong phạm vi sai số số thực cho phép.

Kết quả: 4/4 test PASSED.

Ngoài ra, giữ nguyên bài kiểm thử Model Persistence
của Phase 7 để đảm bảo khả năng nạp lại mô hình và
tái lập các chỉ số đánh giá trên tập Test.

Kết quả Model Persistence: 1/1 test PASSED.

## 6. Kiểm thử ứng dụng web (Web Testing)

**File:** [test_phase9_web.py](../../tests/test_phase9_web.py)

Sử dụng Streamlit AppTest để mô phỏng thao tác
của người dùng mà không cần mở trình duyệt.

| STT | Tình huống kiểm thử | Kết quả cuối |
|---|---|---|
| 1 | Chọn hai đội giống nhau | PASS |
| 2 | Đội bóng chưa có lịch sử | PASS |
| 3 | Kết quả web khớp kết quả dự đoán batch | PASS |
| 4 | Chỉ tồn tại mô hình Champion | PASS |
| 5 | Không tồn tại cả hai mô hình | PASS |
| 6 | Chỉ tồn tại mô hình demo | PASS |

Sử dụng monkeypatch để giả lập các tình huống thiếu
file mô hình mà không xóa hoặc thay đổi file thật.

Kết quả cuối cùng: 6/6 test PASSED.

## 7. Các lỗi phát hiện và phương pháp khắc phục

### 7.1. BUG-01: Không nhất quán Elo khi chuyển mùa

**File liên quan:** [src/features.py](../../src/features.py)

**Hiện tượng:**

Khi dự đoán trận đầu tiên của mùa giải mới,
4/19 đặc trưng không khớp giữa build_features()
và features().

| Đặc trưng | Training | Inference trước sửa |
|---|---:|---:|
| Home_Elo | 1508.4744 | 1511.2992 |
| Away_Elo | 1491.5256 | 1488.7008 |
| Elo_Diff | 16.9489 | 22.5985 |
| Elo_Home_Exp | 0.615794 | 0.623459 |

**Nguyên nhân:**

Hàm build_features() thực hiện hồi quy Elo 25%
về mức 1500 khi chuyển mùa.

Tuy nhiên, hàm features() chỉ xử lý lịch sử trước
ngày dự đoán. Nếu trận mục tiêu thuộc ngày đầu tiên
của mùa mới, quá trình hồi quy Elo chưa được thực hiện.

Đây là hiện tượng Training-Serving Skew, tức sự
không nhất quán giữa quá trình huấn luyện và dự đoán.

**Giải pháp:**

- Xác định mùa giải của trận mục tiêu.
- So sánh với mùa giải cuối cùng trong lịch sử.
- Thực hiện hồi quy Elo nếu có sự chuyển mùa.
- Giữ nguyên công thức Elo của Phase 4B.

Công thức:

Elo_new = 0.75 * Elo_old + 0.25 * 1500

**Kiểm chứng:**

- Các đặc trưng khớp nhau trong test chuyển mùa.
- Dự đoán được trận chưa có trong dataset.
- Không hồi quy Elo hai lần trong cùng mùa.
- Thay đổi kết quả trận hiện tại và tương lai
  không làm thay đổi đặc trưng trong test đã thiết kế.

Trạng thái: Đã sửa và vượt qua kiểm thử.

### 7.2. BUG-02: Phụ thuộc không cần thiết vào model demo

**File liên quan:** [app.py](../../app.py)

**Hiện tượng:**

Website dừng hoạt động nếu models/model.joblib
không tồn tại, mặc dù mô hình Champion vẫn tồn tại.

**Nguyên nhân:**

Ứng dụng kiểm tra sự tồn tại của model demo trước
khi kiểm tra mô hình Champion.

**Giải pháp:**

- Loại bỏ điều kiện bắt buộc tồn tại model demo.
- Ưu tiên nạp champion_logistic_regression.joblib.
- Chỉ sử dụng model.joblib khi Champion không tồn tại.
- Hiển thị thông báo nếu không có cả hai mô hình.

**Kiểm chứng:**

Bài kiểm thử test_web_runs_without_legacy_model
thất bại trước khi sửa và thành công sau khi sửa.

Trạng thái: Đã sửa và vượt qua kiểm thử.

### 7.3. BUG-03: Không tương thích đặc trưng của model demo

**File liên quan:** [app.py](../../app.py)

**Hiện tượng:**

Khi sử dụng cơ chế fallback sang model demo,
ứng dụng phát sinh ValueError do tên đặc trưng
không khớp với dữ liệu lúc huấn luyện.

**Nguyên nhân:**

- Model demo sử dụng 6 đặc trưng.
- Model Champion sử dụng 19 đặc trưng.
- Bundle demo không có metadata feature_names.
- Ứng dụng mặc định sử dụng danh sách 19 đặc trưng.

**Giải pháp:**

Ưu tiên lấy feature_names từ bundle.

Nếu metadata này không tồn tại, sử dụng thuộc tính
feature_names_in_ của mô hình đã huấn luyện để lấy
đúng tên và thứ tự đặc trưng đầu vào.

Không cần huấn luyện lại mô hình hoặc sửa dataset.

**Kiểm chứng:**

Bài kiểm thử test_web_falls_back_to_legacy_model
thất bại trước khi sửa và thành công sau khi sửa.

Trạng thái: Đã sửa và vượt qua kiểm thử.

## 8. Tổng hợp kết quả kiểm thử

### 8.1. Kết quả ban đầu ngày 2026-12-12

| Hạng mục | Passed | Failed |
|---|---:|---:|
| Data Validation | 13 | 0 |
| Feature Testing | 8 | 1 |
| Model Testing | 4 | 0 |
| Web Testing | 3 | 0 |
| Model Persistence | 1 | 0 |
| Tổng | 29 | 1 |

- Tổng số test: 30.
- Tỷ lệ thành công: 96.67%.
- Thời gian thực thi: 11.37 giây.
- Số cảnh báo: 90.
- Lỗi được xác nhận trong lượt chạy: BUG-01.

Sau đó bổ sung bài kiểm thử BUG-02 và sửa hai lỗi.

Pull Request #4 được merge vào main với commit
05a0f44, bao gồm commit triển khai ae165be.

### 8.2. Kiểm thử bổ sung ngày 2026-12-13

Bổ sung 5 trường hợp biên:

- Trận đầu mùa chưa có trong dataset.
- Không hồi quy Elo hai lần.
- Không sử dụng kết quả tương lai khi chuyển mùa.
- Thiếu cả hai mô hình.
- Chỉ có mô hình demo.

Phát hiện và khắc phục thêm BUG-03.

### 8.3. Kết quả cuối cùng

| Hạng mục | Tổng test | Passed | Failed |
|---|---:|---:|---:|
| Data Validation | 13 | 13 | 0 |
| Feature Testing | 12 | 12 | 0 |
| Model Testing | 4 | 4 | 0 |
| Web Testing | 6 | 6 | 0 |
| Model Persistence | 1 | 1 | 0 |
| Tổng cộng | 36 | 36 | 0 |

- Tỷ lệ kiểm thử thành công: 100%.
- Số bài kiểm thử mới trong Phase 9: 35.
- Số lỗi phát hiện và khắc phục: 3.
- Không thay đổi dataset và mô hình đã huấn luyện.

## 9. Cảnh báo và hạn chế

### 9.1. Cảnh báo thư viện

Trong quá trình kiểm thử, joblib phát sinh
DeprecationWarning liên quan đến thao tác thay đổi
shape của mảng NumPy.

Cảnh báo không làm thất bại các bài kiểm thử.
Cần theo dõi khả năng tương thích của thư viện
trong các phiên bản tiếp theo.

### 9.2. Hạn chế

- Các test chỉ xác nhận những tình huống đã thiết kế,
  không đảm bảo hệ thống không còn bất kỳ lỗi nào.
- Đối với ngày chưa có trong dataset, mùa giải được
  suy ra theo quy ước bắt đầu từ tháng 8. Quy ước này
  có thể cần điều chỉnh nếu lịch thi đấu thay đổi.
- Chưa đánh giá tải lớn hoặc nhiều người dùng đồng thời.
- Chưa đo mức ảnh hưởng của BUG-01 đến xác suất dự đoán
  trên toàn bộ các trận đấu mở màn mùa giải.
- Tỷ lệ kiểm thử thành công không phải độ chính xác
  dự đoán của mô hình học máy.

## 10. Cách tái tạo kết quả

Cài đặt các thư viện:

    python -m pip install -r requirements.txt

Chạy kiểm thử dữ liệu:

    python -m pytest tests/test_phase9_data.py -v

Chạy kiểm thử đặc trưng:

    python -m pytest tests/test_phase9_features.py -v

Chạy kiểm thử mô hình:

    python -m pytest tests/test_phase9_model.py -v

Chạy kiểm thử website:

    python -m pytest tests/test_phase9_web.py -v

Chạy toàn bộ bộ kiểm thử:

    python -m pytest tests/ -v

Kết quả cuối cùng ghi nhận: 36 passed.

## 11. Kết luận

Phase 9 xây dựng bộ kiểm thử tự động bao phủ dữ liệu,
đặc trưng, mô hình và ứng dụng web.

Qua quá trình kiểm thử, phát hiện và khắc phục ba lỗi
liên quan đến tính nhất quán Elo, quy trình nạp mô hình
và tính tương thích ngược của mô hình dự phòng.

Toàn bộ 36 bài kiểm thử đã vượt qua trong môi trường
kiểm thử được sử dụng.

Bộ kiểm thử có thể tiếp tục được sử dụng để phát hiện
lỗi hồi quy khi nhóm cập nhật dữ liệu, mô hình hoặc
ứng dụng trong tương lai.

## 12. Nhật ký thực hiện

- 2026-12-11: Rà soát ban đầu dữ liệu CSV, notebook
  và mã nguồn web. Chưa thực thi toàn bộ hệ thống.
- 2026-12-12: Xây dựng bộ kiểm thử ban đầu, phát hiện
  và sửa BUG-01, BUG-02; push code và merge PR #4.
- 2026-12-13: Kiểm thử hồi quy, bổ sung trường hợp biên,
  sửa BUG-03 và xác nhận kết quả 36/36 test PASSED.