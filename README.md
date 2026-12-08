# Project ML · Dự đoán Ngoại hạng Anh

Bản chạy thử có 380 trận mùa 2023/24, ba notebook và giao diện Streamlit. Chọn hai đội và ngày thi đấu để nhận xác suất chủ nhà thắng, hòa và khách thắng. Repo có sẵn bảng sạch và mô hình đã tạo từ dữ liệu đi kèm.

[Mở tài liệu và sổ ghi chú của nhóm](docs/README.md)

## Chạy trên Windows từ thư mục chứa app.py

Dùng Python 3.11 hoặc 3.12. Mở terminal trong VS Code.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Nếu dùng Python 3.12, thay -3.11 bằng -3.12. Trên macOS/Linux, dùng python3 -m venv .venv và dùng .venv/bin/python ở hai lệnh tiếp theo.

## Làm việc bằng Jupyter

Chọn kernel Python trong .venv. Mở lần lượt notebooks/01_du_lieu.ipynb, 02_phong_do.ipynb, 03_mo_hinh.ipynb và chọn Run All trong mỗi file. Có thể mở bằng JupyterLab với lệnh python -m jupyterlab trong môi trường đã kích hoạt. Notebook 01 tạo bảng sạch, 02 hiển thị các trận dùng để tính phong độ, 03 so Dummy với Logistic Regression và tạo models/model.joblib. Web và notebook dùng chung src/features.py.

## Dữ liệu và phạm vi

CSV mẫu được chuyển từ dữ liệu public domain của [OpenFootball](https://github.com/openfootball/football.json/blob/master/2023-24/en.1.json). Sáu cột tương thích với bảng trận trong đề xuất. Để mở rộng, tải EPL theo mùa từ [Football-Data](https://www.football-data.co.uk/englandm.php), thay bộ CSV mẫu bằng các CSV cùng nguồn để tên đội nhất quán. Giữ một bản mỗi mùa.

Mỗi đội dùng tối đa năm trận trước ngày dự đoán. Các trận chưa có lịch sử cho một trong hai đội được bỏ qua khi học. Bản thử chia theo ngày 80/20 trong một mùa. Để hoàn thiện đồ án, dùng 2014/15 khởi tạo, train 2015/16–2022/23, validation 2023/24, test 2024/25–2025/26. Thêm Elo, ngày nghỉ, Random Forest và XGBoost ở giai đoạn đó.

