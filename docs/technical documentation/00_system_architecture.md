# 00. Kiến trúc hệ thống

EPL Predictor sử dụng lịch sử Ngoại hạng Anh để ước tính ba khả năng trước giờ bóng lăn. Người dùng chọn đội chủ nhà, đội khách và ngày thi đấu. Ứng dụng Streamlit tính đặc trưng, gọi mô hình đã lưu và hiển thị xác suất chủ nhà thắng (H), hòa (D) và đội khách thắng (A).

## 1. Hai luồng xử lý

Nhóm chuẩn bị dữ liệu và huấn luyện mô hình trước khi chạy web. Tệp `champion_logistic_regression.joblib` kết nối hai luồng này. Nhờ tệp đó, mỗi lần người dùng dự đoán, web chỉ cần tính đặc trưng cho cặp đội đã chọn và gọi mô hình.

```mermaid
flowchart TD
    A["12 CSV gốc"] --> B["Khảo sát và làm sạch"]
    B --> C["12 CSV sạch · 4.560 trận"]
    C --> D["Phân tích và tạo 19 đặc trưng"]
    D --> E["So sánh 4 mô hình và chọn cấu hình"]
    C --> F["Tạo lại đặc trưng và huấn luyện trên Train + Validation"]
    E --> F
    F --> G["Tệp mô hình và lịch sử thi đấu"]
    G --> H["Nạp dữ liệu trong app.py"]
    I["Hai đội và ngày thi đấu"] --> J["Tính đặc trưng trước trận"]
    H --> J
    J --> K["Tính xác suất theo từng nhãn"]
    K --> L["Hiển thị kết quả và so sánh hai đội"]
```

## 2. Chuẩn bị dữ liệu và huấn luyện

Các notebook trong [notebooks](../../notebooks/) khảo sát 4.561 bản ghi gốc, loại một dòng trống và giữ 4.560 trận từ mùa 2014/15 đến 2025/26. Nhóm lưu từng mùa đã làm sạch trong [data/processed](../../data/processed/) và xuất [bảng đặc trưng](../../data/processed/features_12_seasons.csv) để thử nghiệm.

| Giai đoạn | Mùa giải | Số trận | Mục đích |
|---|---|---:|---|
| Khởi tạo | 2014/15 | 380 | Tích lũy lịch sử phong độ và Elo |
| Train | 2015/16–2022/23 | 3.040 | Huấn luyện các mô hình ứng viên |
| Validation | 2023/24 | 380 | So sánh và chọn cấu hình |
| Test | 2024/25–2025/26 | 760 | Đánh giá độc lập sau khi chọn mô hình |

Sau khi chọn Logistic Regression với `C=0.05`, [train_champion.py](../../scripts/train_champion.py) đọc lại 12 CSV sạch và gọi `build_features` để tạo đặc trưng. Chương trình huấn luyện lại trên 3.420 trận Train và Validation, sau đó lưu [mô hình chính](../../models/champion_logistic_regression.joblib). Tệp này chứa cả quy trình điền giá trị thiếu, chuẩn hóa, phân loại, tên đặc trưng, nhãn, mốc huấn luyện, lịch sử trận đấu và điểm Elo.

Lịch sử trong tệp dài hơn giai đoạn huấn luyện. Ví dụ, khi dự đoán một trận tháng 2/2025, ứng dụng có thể dùng kết quả tháng 1/2025 để tính phong độ. Các trận đó không tham gia huấn luyện lại mô hình. Xem [tiền xử lý](04_data_preprocessing.md), [đánh giá](06_model_evaluation.md) và [lưu mô hình](07_model_persistence.md).

## 3. Các thành phần khi chạy web

| Thành phần | Trách nhiệm |
|---|---|
| [app.py](../../app.py) | Khởi động Streamlit, chọn tệp mô hình, quản lý bộ nhớ đệm và điều phối dự đoán. |
| [src/features.py](../../src/features.py) | Tính phong độ, lợi thế theo sân, Elo và ngày nghỉ. Khi dự đoán, chỉ dùng các trận có ngày thi đấu sớm hơn ngày đã chọn để cập nhật thống kê. |
| [src/dashboard.py](../../src/dashboard.py) | Nhận lựa chọn của người dùng, hiển thị thống kê dữ liệu, xác suất, biểu đồ và bảng so sánh. |
| [tests](../../tests/) | Kiểm tra dữ liệu, đặc trưng, mô hình đã lưu và kết quả trên web. |

Ứng dụng ưu tiên mô hình chính. Nếu thiếu tệp này, web thử [mô hình demo](../../models/model.joblib). Khi tệp mô hình không chứa lịch sử, web đọc [matches.csv](../../data/processed/matches.csv). Nếu thiếu cả hai mô hình, ứng dụng dừng trước bước chọn đội và thông báo cần huấn luyện.

## 4. Tính nhất quán giữa huấn luyện và dự đoán

- Khi tính Elo, hệ thống tính mức thay đổi cho từng trận trong ngày rồi mới cập nhật điểm. Kết quả một trận không ảnh hưởng đến dự đoán trận khác cùng ngày.
- Web sắp xếp đầu vào theo `feature_names` đã lưu hoặc `model.feature_names_in_` với mô hình cũ. Sau khi gọi `predict_proba`, web ghép từng xác suất với nhãn tương ứng trong `model.classes_`.
- Bộ nhớ đệm dùng phiên bản tệp để phân biệt các lần nạp. Khi thay tệp mô hình, ứng dụng có thể nạp phiên bản mới mà không dùng lại kết quả dự đoán của phiên bản cũ.

Xem [hướng dẫn chạy và kiểm tra giao diện](08_web_application.md) và [kết quả kiểm thử](09_testing.md).
