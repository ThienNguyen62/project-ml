# Quy tắc làm việc trong project-ml

## Trước khi sửa

- Đọc `docs/status.md`, đối chiếu trạng thái Git và mở tài liệu liên quan từ `docs/README.md`.
- Dùng `docs/technical documentation/README.md` để tìm chương kỹ thuật. Với việc A–E, xem đầu vào, đầu ra và người nhận trong `docs/note/team_task.md`.
- Nếu code và tài liệu mô tả khác nhau, nêu chỗ khác và xác nhận hành vi mong đợi trước khi đổi nghiệp vụ.

## Khi triển khai

- Tính đặc trưng chỉ từ thông tin có trước trận. Khi đổi đặc trưng, kiểm tra notebook huấn luyện và web dùng cùng công thức và thứ tự đầu vào.
- Ghép xác suất với nhãn H, D, A theo `model.classes_`. Khi ghi kết quả, nêu mùa dữ liệu, cách chia tập và chỉ số đã chạy.
- Khi sửa web dự đoán, kiểm tra cặp đội hợp lệ, hai đội trùng nhau, thiếu lịch sử và tổng xác suất trước khi làm tròn.

## Cập nhật tài liệu theo từng mốc

- Ngay khi hoàn thành một phần việc có kết quả kiểm tra, cập nhật chương liên quan trong `docs/technical documentation/` cùng thay đổi code, notebook hoặc dữ liệu. Với đầu việc nhiều mốc, ghi sau từng mốc đã kiểm tra.
- Ghi ngày, phạm vi, đầu vào và đầu ra, quyết định và lý do, số liệu thực đo, cách tái tạo và kết quả kiểm tra. Liên kết tới file, notebook hoặc hình làm bằng chứng. Nêu phần còn chờ và giữ dấu vết của các quyết định quan trọng.
- Sau khảo sát, ghi phát hiện ở `03_eda.md`. Sau làm sạch, cập nhật `04_data_preprocessing.md` với vấn đề theo file hoặc mùa, cách xử lý, lý do loại dòng, số dòng trước và sau, đường dẫn đầu ra và kết quả kiểm tra. Nếu đổi nguồn hoặc phạm vi dữ liệu, cập nhật thêm `02_data_understanding.md`.
- Khi thêm, đổi tên hoặc gộp chương, sửa mục lục kỹ thuật và các liên kết. Với thay đổi đáng bàn giao, thêm ngày, việc đã làm, kiểm tra và phần còn dở vào đầu mục bàn giao của `docs/status.md`.
