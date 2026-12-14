# 08. Ứng dụng web EPL Predictor

Ứng dụng Streamlit cho phép người dùng chọn một trận đấu, xem xác suất của ba kết quả và so sánh phong độ hai đội trước ngày thi đấu. Phần giao diện nằm trong [src/dashboard.py](../../src/dashboard.py). [app.py](../../app.py) là điểm khởi chạy duy nhất.

![Giao diện EPL Predictor](../../src/assets/EPL_Predictor.png)

## 1. Chạy ứng dụng

Từ thư mục gốc của dự án, dùng Python 3.12 và cài các phiên bản thư viện trong [requirements.txt](../../requirements.txt). Mô hình đã lưu được huấn luyện bằng scikit-learn 1.8.0. Dùng đúng phiên bản này để tránh cảnh báo khi nạp mô hình.

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Nếu đã cài đủ thư viện, chỉ cần chạy lệnh thứ hai. Có thể dùng `python app.py` hoặc nút **Run Code** trong VS Code khi trình soạn thảo dùng đúng môi trường Python. Mở địa chỉ mà Streamlit in trong Terminal. Nhấn `Ctrl+C` để dừng.

## 2. Dự đoán một trận đấu

1. Kiểm tra phạm vi dữ liệu ở đầu trang. Với mô hình chính, ba thẻ hiển thị 12 mùa giải, 4.560 trận và 19 đặc trưng. Các số này được lấy từ dữ liệu đang nạp.
2. Chọn **Chủ nhà** và **Đội khách** ở hai bên chữ VS. Chọn hai đội khác nhau.
3. Chọn **Ngày thi đấu**. Ngày sớm nhất là ngày kế tiếp mốc huấn luyện. Giá trị mặc định là ngày cuối cùng có trong lịch sử.
4. Nhấn **Dự đoán**. Ứng dụng lấy dữ liệu trước ngày đã chọn, tính đặc trưng và trả về ba xác suất. Khi đổi đội hoặc ngày, nhấn lại nút để tính kết quả mới.

Nếu chọn trùng đội, web yêu cầu chọn lại. Nếu một đội chưa có trận nào trước ngày đã chọn, web báo thiếu lịch sử. Trong cả hai trường hợp, ứng dụng không hiển thị xác suất cho lựa chọn không hợp lệ.

## 3. Đọc kết quả

| Thành phần | Cách đọc |
|---|---|
| Kết quả nổi bật | Nhãn có xác suất cao nhất trước khi làm tròn. Đây là dự đoán của mô hình, không đảm bảo kết quả thực tế. |
| Ba thẻ xác suất | Mỗi thẻ hiển thị một kết quả và thanh tỷ lệ riêng. Các số được làm tròn đến một chữ số thập phân. |
| Biểu đồ xác suất tổng hợp | Một thanh chia thành ba phần theo xác suất gốc. Xanh lá biểu thị chủ nhà thắng, tím biểu thị hòa và xanh dương biểu thị đội khách thắng. Tổng ba phần là 100% trước khi làm tròn. |
| Bảng so sánh | Cột trái là đội chủ nhà, cột phải là đội khách. Điểm Elo thể hiện sức mạnh tương đối trước trận. Điểm, bàn thắng và bàn thua mỗi trận là trung bình của tối đa 5 trận gần nhất. Số ngày nghỉ được giới hạn ở 30 ngày. Dấu gạch ngang biểu thị thiếu dữ liệu. |
| Chân trang | Tên mô hình, mốc kết thúc huấn luyện và khoảng thời gian có lịch sử thi đấu. |

Khi chọn ngày sau trận cuối trong dữ liệu, ứng dụng chỉ biết những trận đã lưu. Người dùng nên xem cả ba xác suất. Trên 760 trận Test mùa 2024/25–2025/26, mô hình không nhận diện đúng trận hòa nào khi chọn nhãn có xác suất cao nhất. Xem [phân tích kết quả](06_model_evaluation.md).

## 4. Tối ưu và đo thời gian phản hồi

Ứng dụng dùng `st.cache_resource` để nạp lại mô hình và lịch sử từ bộ nhớ. `st.cache_data` lưu tối đa 256 kết quả theo phiên bản dữ liệu, cặp đội có phân biệt chủ khách và ngày thi đấu. Với cặp đội mới, [features.py](../../src/features.py) duyệt các bản ghi theo mùa và ngày, tránh tạo một bảng Pandas riêng cho từng ngày.

Ngày 14/12/2026, nhóm dùng Streamlit AppTest với ngày mặc định và đội khách ở vị trí 1. Các vị trí trong danh sách bắt đầu từ 0. Thời gian được đo bằng `perf_counter` quanh mỗi lần bấm nút và chạy lại ứng dụng.

| Lượt đo | Trước tối ưu | Sau tối ưu |
|---|---:|---:|
| Mở ứng dụng lần đầu | 18,12 giây | 18,68 giây |
| Dự đoán lần đầu, đội nhà ở vị trí 0 | 5,19 giây | 1,84 giây |
| Đổi sang đội nhà ở vị trí 2 | 5,00 giây | 0,31 giây |
| Lặp lại cùng trận | 2,12 giây | 0,10 giây |
| Đổi sang đội nhà ở vị trí 3 | 1,22 giây | 0,28 giây |

Ba xác suất hiển thị khớp trước và sau tối ưu ở cả bốn lượt dự đoán. Lần mở đầu chưa nhanh hơn. Đây là kết quả một lần đo trên máy phát triển bằng AppTest, chưa phản ánh thời gian hiển thị trên trình duyệt.

## 5. Kiểm thử và bàn giao

Chạy `python -m pytest tests/test_phase9_web.py -q` để kiểm tra riêng web hoặc `python -m pytest tests -q` để kiểm tra toàn dự án. Lần chạy ngày 14/12/2026 trên Python 3.12 đạt 36/36 test, gồm 6 [test web](../../tests/test_phase9_web.py). Các test web kiểm tra chọn trùng đội, thiếu lịch sử, xác suất khớp với mô hình, thiếu mô hình demo, thiếu cả hai mô hình và chuyển sang mô hình dự phòng.

Khi bàn giao, cần có cả `src/dashboard.py` và ảnh minh họa trong `src/assets/`. Phần còn chờ là kiểm tra trực quan bố cục trên điện thoại, đặc biệt với tên đội dài.
