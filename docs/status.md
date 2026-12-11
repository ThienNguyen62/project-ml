# Trạng thái và bàn giao

## Hiện tại

- Bước 2.1 đã kiểm kê 12 CSV gốc từ 2014/15 đến 2025/26 bằng Pandas. Có 4.561 bản ghi đọc được, 35 cột chung và 183 tên cột trong tập hợp. Xem [dữ liệu đầu vào](technical%20documentation/02_data_understanding.md).
- Web hiện dùng bảng 380 trận mùa 2023/24 và bundle mô hình demo. Logic phong độ nằm trong [src/features.py](../src/features.py), giao diện trong [app.py](../app.py).
- [Notebook Data Understanding](../notebooks/01_data_understanding.ipynb) đã có mã và kết quả bước 2.1. Notebook 02–05 còn trống. Xem [phân công](note/team_task.md).

## Bàn giao gần nhất

**2026-12-11 · Kiểm chứng môi trường Jupyter** · Đã cài các gói theo `requirements.txt` và `ipykernel` vào môi trường Python 3.12.16 tại `.venv/py312`. `pip check` đạt. Đã xác nhận notebook dùng đúng kernel của môi trường này với Pandas 2.2.3 và cho cùng kết quả kiểm kê bước 2.1.

**2026-12-11 · Bước 2.1 – Data Source & Structure** · Đọc trọn 12 CSV bằng Pandas, kiểm kê dòng và cột theo mùa, đối chiếu tên cột và ghi nguồn tham chiếu. Đã chạy lại notebook bằng Jupyter và lưu đầu ra. Còn cần xác minh xuất xứ từng bản CSV cục bộ, điều kiện sử dụng và chất lượng dữ liệu. Phiên này dừng ở bước 2.1.

**2026-12-11 · Phase 1 – Business Definition** · Đã viết [đặc tả Phase 1](technical%20documentation/01_business_definition.md) gồm bài toán dự đoán trước trận, đầu vào và đầu ra, target H/D/A, quy tắc chống rò rỉ, phương án thực nghiệm và tiêu chí nghiệm thu. Đã đối chiếu với quy tắc repo, mã demo và tài liệu dữ liệu. Phiên này chỉ cập nhật tài liệu. Việc tiếp theo là xác minh nguồn và điều kiện sử dụng, chất lượng CSV, mốc thông tin trước trận và các quyết định còn mở ở mục 1.11.

**2026-12-11** · Rà soát tài liệu và notebook, đếm dòng và nhãn trực tiếp từ CSV, cập nhật mục lục kỹ thuật cùng hướng dẫn bàn giao. Chưa chạy web hay huấn luyện lại. Việc tiếp theo là ghi nguồn CSV và triển khai khảo sát, làm sạch có kiểm đếm trước và sau.

**2026-12-09** · Thêm hướng dẫn Git và bản đồ điểm vào code, đối chiếu tài liệu với file hiện có.

## Khi nhận việc

Đối chiếu nhánh và thay đổi local bằng `git status --short --branch` và `git log -5 --oneline`. Mở chương tương ứng trong [tài liệu kỹ thuật](technical%20documentation/README.md). Khi bàn giao, thêm mục mới ở đầu với ngày, việc đã làm, kết quả kiểm tra và việc còn dở.
