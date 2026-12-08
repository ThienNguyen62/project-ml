# C · Chia mùa và tạo đặc trưng (ngày 2)

1. Nhận CSV sạch từ B, sắp theo ngày thực đá và gắn vai trò từng mùa theo [bảng của A](A-thu-thap.md). Giữ 2014/15 làm lịch sử khởi tạo.
2. Dùng lại `src/features.py`. Tính điểm, bàn ghi, bàn thua trung bình trong tối đa 5 trận trước cho từng đội, kể cả khi đổi vai sân nhà/sân khách. Lưu số trận đã có.
3. Thêm chênh lệch Elo trước trận, ngày nghỉ, phong độ riêng tại sân nhà và sân khách. Ghi công thức, cách xử lý đội mới, đầu mùa và lịch sử ít hơn 5 trận.
4. Với mỗi ngày, tính toàn bộ đầu vào trước rồi mới cập nhật lịch sử và Elo bằng kết quả ngày đó. Giữ FTR riêng làm đáp án. Phần điền thiếu hoặc chuẩn hóa cần học tham số do D fit trên train.
5. Xuất `data/processed/epl_features.csv` kèm ngày, mùa, hai đội, vai trò tập, tên cột đặc trưng và FTR. E dùng lại cùng hàm tính trong web.

**Kiểm tay:** chọn một trận, in đúng 5 trận cũ của mỗi đội. Với chuỗi thắng–hòa–thua–thắng–hòa, điểm trung bình là 1,6. Kiểm tra cả trường hợp đội khách thắng để tránh đảo điểm.

**D nghiệm thu:** đổi tỷ số trận đang xét trên bản sao, tạo lại bảng, xác nhận đặc trưng của chính trận đó giữ nguyên. Ghi ví dụ vào notebook trước khi push.
