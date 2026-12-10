# Luồng nghiệp vụ

## Người dùng dự đoán một trận

1. Mở web, chọn đội nhà, đội khách và ngày sau giai đoạn huấn luyện.
2. Bấm **Dự đoán**. Nếu chọn cùng một đội hai lần, web yêu cầu chọn lại.
3. Hệ thống tìm tối đa 5 trận gần nhất trước ngày đã chọn của mỗi đội, tính điểm, bàn ghi và bàn thua bình quân. Đội chưa có lịch sử sẽ nhận thông báo.
4. Mô hình trả xác suất H, D, A. Web ghép theo tên lớp và hiển thị kết quả có xác suất cao nhất.

Ngày tương lai dùng lịch sử có sẵn đến ngày cuối của CSV. Người dùng tự chọn cặp đấu. Nguồn lịch thi đấu trực tuyến chưa được tích hợp.

## Nhóm cập nhật mô hình

Thêm dữ liệu → chạy notebook 01 tạo bảng sạch → kiểm tra một trận bằng notebook 02 → chạy notebook 03 → thử lại web. Ghi lại mốc dữ liệu và điểm số trong sổ thí nghiệm.

## Ghi chú khi thử web

| Trận / ngày | Mong đợi | Kết quả thực tế |
|---|---|---|
| | | |
