# Quy tắc làm việc trong project-ml

## Trước khi sửa
- Đầu phiên, đọc `docs/status.md` và đối chiếu trạng thái Git. Dùng bảng điểm vào để mở các file liên quan đến việc đang làm.
- Đọc `docs/README.md` và tài liệu liên quan đến đầu việc.
- Khi sửa web hoặc dự đoán, đọc `docs/02-luong-nghiep-vu.md`.
- Khi sửa dữ liệu, đặc trưng hoặc mô hình, đọc `docs/03-du-lieu.md`
  và `docs/04-thi-nghiem.md`.
- Khi nhận một đầu việc A–E, xác định đầu vào, đầu ra và người nhận
  trong `docs/ke-hoach-4-ngay/`.
- Nếu code và tài liệu mô tả khác nhau, nêu rõ chỗ khác và xác nhận
  hành vi mong đợi trước khi thay đổi nghiệp vụ.

## Khi triển khai
- Tính đặc trưng của mỗi trận chỉ từ thông tin có trước trận đó.
- Khi đổi đặc trưng, kiểm tra cả notebook huấn luyện và đường dự đoán
  trên web để chúng dùng cùng công thức và thứ tự đầu vào.
- Khi hiển thị xác suất, ghép theo nhãn H, D, A của mô hình.
- Khi ghi kết quả, nêu rõ mùa dữ liệu, cách chia tập và metric đã chạy.

## Khi bàn giao
- Nếu có thay đổi đáng bàn giao, cập nhật `docs/status.md` với kết quả kiểm tra và việc còn dở.
- Nếu đổi hành vi, cập nhật tài liệu tương ứng trong cùng pull request.
- Nếu sửa web dự đoán, kiểm tra cặp đội hợp lệ, hai đội trùng nhau,
  trường hợp thiếu lịch sử và tổng xác suất trước khi làm tròn.
- Ghi rõ đã kiểm tra gì, kết quả thực tế và phần còn chờ xác nhận.
