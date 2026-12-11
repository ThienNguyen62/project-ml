# Chạy demo trên máy

Từ thư mục chứa `app.py`, mở terminal trong VS Code. Trên Windows, ví dụ dùng Python 3.11:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Nếu có Python 3.12, dùng `py -3.12` ở bước tạo môi trường. Trên macOS/Linux, tạo môi trường với `python3 -m venv .venv` rồi dùng `.venv/bin/python` cho hai lệnh sau. Mở địa chỉ Streamlit hiện trong terminal, chọn hai đội khác nhau và gửi dự đoán.

Web dùng [bảng demo](../data/processed/matches.csv) và [mô hình đã lưu](../models/model.joblib). Các notebook 01–05 hiện là file trống dành cho pipeline 12 mùa. Thứ tự và vai trò từng bước nằm trong [tài liệu kỹ thuật](technical%20documentation/README.md).
