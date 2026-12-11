# Phase 1 – Business Definition

**Dự đoán kết quả trận đấu Ngoại hạng Anh bằng học máy**

Học phần Nhập môn Học máy · Nhóm 5 thành viên

## 1.1. Mục tiêu và ý nghĩa giai đoạn

Phase 1 xác định hệ thống cần trả lời câu hỏi nào, người dùng cung cấp gì, mô hình được phép dùng thông tin nào và nhóm sẽ kiểm tra sản phẩm ra sao. Tài liệu là căn cứ để người phụ trách dữ liệu, mô hình và web cùng làm việc với một định nghĩa về trận đấu, nhãn và thời điểm dự đoán.

| Trạng thái | Cách đọc tài liệu |
|---|---|
| Yêu cầu nghiệp vụ | Đặc tả sản phẩm cần đáp ứng, như dự đoán trước trận và trả ba xác suất H/D/A. |
| Phương án dự kiến | Cách làm đề xuất để thử nghiệm, gồm cách chia mùa, các nhóm đặc trưng, mô hình và chỉ số. |
| Giả định cần xác minh | Vấn đề về dữ liệu hoặc quyết định nhóm cần thống nhất ở mục 1.11. |
| Hiện trạng repo | Bằng chứng từ tệp, mã nguồn hoặc kiểm đếm đã ghi trong tài liệu dữ liệu. |

## 1.2. Bối cảnh và bài toán thực tế

Trước khi một trận Premier League diễn ra, người dùng muốn biết khả năng đội nhà thắng, hai đội hòa hoặc đội khách thắng. Các kết quả và thống kê của những trận trước cung cấp bằng chứng để ước lượng ba khả năng này. Dự đoán dưới dạng xác suất giúp người dùng thấy mức độ phân vân giữa các kết quả. Chẳng hạn, đội nhà có xác suất cao nhất ở cả hai dự đoán 38% và 70%, nhưng mức độ nghiêng về kết quả này khác nhau rõ rệt.

Nhóm khảo sát liệu phong độ gần đây, lợi thế sân nhà và sức mạnh đội bóng có giúp cải thiện dự đoán hay không. Đóng góp của mỗi nhóm thông tin sẽ được xem xét qua thay đổi chỉ số trên cùng tập đánh giá. Đây là bằng chứng về giá trị dự báo trong thiết kế thực nghiệm đã chọn. Kết luận về quan hệ nhân quả nằm ngoài phạm vi phân tích.

## 1.3. Mục tiêu dự án

| Mục tiêu | Sản phẩm dự kiến |
|---|---|
| Ước lượng kết quả trước trận | Mô hình trả xác suất cho ba lớp H/D/A từ dữ liệu lịch sử. |
| So sánh thuật toán và đặc trưng | Bảng kết quả của baseline và các mô hình ứng viên. Các thí nghiệm thêm hoặc bỏ từng nhóm đặc trưng giúp đánh giá đóng góp của nhóm đó. |
| Đưa dự đoán tới người dùng | Website Streamlit nhận hai đội và ngày thi đấu, hiển thị ba xác suất và kết quả dự đoán hoặc giải thích dữ liệu còn thiếu. |
| Phục vụ học tập và báo cáo | Tài liệu kỹ thuật mô tả nguồn, quyết định dữ liệu, cách chia tập, cấu hình, kết quả thực đo và giới hạn. |

## 1.4. Xác định bài toán Machine Learning

Đây là bài toán **Supervised Learning** (học có giám sát). Mỗi mẫu huấn luyện ứng với một trận đã diễn ra, gồm đặc trưng tính từ thông tin có trước trận và nhãn lấy từ kết quả cả trận. Mô hình học từ các cặp đặc trưng và nhãn này để ước lượng kết quả cho một trận khác.

Bài toán thuộc **Multiclass Classification** (phân loại đa lớp). Mỗi trận có đúng một nhãn trong ba lớp loại trừ nhau. Mô hình nhận một vector đặc trưng $x$ và ước lượng $P(Y=c \mid x)$ cho mỗi lớp $c \in \{H,D,A\}$. Khi dự đoán, hệ thống dựng $x$ theo cùng định nghĩa và quy tắc thời gian đã dùng lúc huấn luyện.

## 1.5. Input, Output và Target

| Thành phần | Nội dung | Vai trò |
|---|---|---|
| Input của người dùng | Đội chủ nhà, đội khách, ngày thi đấu | Xác định hai đội, vai trò sân nhà/sân khách và ngày giới hạn lịch sử được phép dùng. |
| Input của mô hình | Vector số do pipeline tính, ví dụ điểm và số bàn trung bình gần đây, chênh lệch Elo hoặc số ngày nghỉ | Tóm tắt thông tin trước trận. Việc chọn cột và thứ tự cột thuộc cấu hình mô hình. |
| Target khi huấn luyện | `FTR`, kết quả cả trận | H là chủ nhà thắng, D là hòa, A là khách thắng. Target dùng để học và đánh giá. |
| Output của hệ thống | P(H), P(D), P(A) và nhãn có xác suất cao nhất | Hệ thống ghép xác suất theo tên lớp để hiển thị đúng kết quả. |

Mỗi xác suất nằm trong khoảng $[0,1]$. Trước khi làm tròn để hiển thị, tổng bằng 1 trong sai số tính toán cho phép. Nhãn dự đoán lấy từ xác suất gốc.

$$
P(H)+P(D)+P(A)=1, \qquad \hat{y}=\arg\max_{c \in \{H,D,A\}} P(c)
$$

Ví dụ minh họa, nếu P(H) = 0,52, P(D) = 0,27 và P(A) = 0,21 thì nhãn dự đoán là H. Bộ số này chỉ minh họa cách đọc kết quả. Nếu hai lớp đồng hạng ở xác suất cao nhất, nhóm cần thống nhất quy tắc phân xử có thể tái lập.

## 1.6. Kịch bản sử dụng hệ thống

Người dùng chọn hai đội khác nhau và ngày thi đấu. Hệ thống tra lịch sử trước ngày đã chọn, tính các đặc trưng, gọi mô hình rồi hiển thị ba xác suất và nhãn. Ví dụ, khi người dùng chọn đội A đá sân nhà gặp đội B ở ngày T, điểm phong độ của mỗi đội được tính từ các trận đã có kết quả trước T.

```mermaid
flowchart LR
    A["Chọn hai đội và ngày"] --> B["Kiểm tra đầu vào và lịch sử trước trận"]
    B -->|Đủ điều kiện| C["Tính vector đặc trưng"]
    C --> D["Mô hình ước lượng P(H), P(D), P(A)"]
    D --> E["Hiển thị xác suất và nhãn"]
    B -->|Sai đầu vào hoặc thiếu lịch sử| F["Hiển thị thông báo"]
```

Theo mã nguồn, demo hiện lấy danh sách đội từ bảng lịch sử, yêu cầu ngày chọn sau mốc huấn luyện, báo lỗi khi chọn trùng đội và báo thiếu lịch sử nếu một đội chưa có trận trước ngày đã chọn. Phạm vi ngày và việc xác minh cặp đội có trong lịch thi đấu chính thức vẫn cần quyết định cho sản phẩm cuối. [Mã giao diện demo](../../app.py).

## 1.7. Phạm vi và giới hạn

- **Trong phạm vi đồ án** Dự đoán kết quả cả trận Premier League theo ba lớp H/D/A với dữ liệu lịch sử. Nội dung phân tích tập trung vào phong độ, sân nhà/sân khách và sức mạnh đội bóng.
- **Giới hạn thông tin** Đội mới lên hạng hoặc giai đoạn đầu chuỗi dữ liệu có thể có ít lịch sử. Kết quả phản ánh dữ liệu mô hình được cung cấp. Đội hình ra sân, chấn thương và các biến ngoài bộ dữ liệu chưa thuộc phương án cơ sở.
- **Hiện trạng repo** Có 12 CSV gốc, bảng demo 380 trận mùa 2023/24, mã Streamlit và tệp mô hình demo. Mã hiện tính sáu đặc trưng phong độ từ tối đa năm trận trước ngày chọn. Pipeline và kết quả đánh giá cho bộ 12 mùa vẫn ở mức dự kiến. [Tài liệu dữ liệu](02_data_understanding.md) · [Kiến trúc hệ thống](00_system_architecture.md) · [Mã tạo đặc trưng](../../src/features.py).
- **Mở rộng nếu đủ thời gian** Dự đoán tổng bàn thắng và tổng phạt góc là hai đầu ra riêng, cần định nghĩa target và cách đánh giá riêng. Có thể tái sử dụng phần tập hợp đặc trưng lịch sử.

## 1.8. Định hướng dữ liệu và Feature Engineering

Đề xuất ban đầu sử dụng dữ liệu Premier League từ 2014/15 đến 2025/26 của Football-Data.co.uk, khoảng 4.560 trận, với một bản ghi hợp lệ biểu diễn một trận. Repo đã có 12 CSV gốc. Lần kiểm đếm được ghi nhận trước đó cho thấy 4.561 dòng sau header, gồm 4.560 dòng có nhãn H/D/A và một dòng thiếu nhãn trong mùa 2014/15. Số dòng có nhãn là kết quả kiểm đếm ban đầu. Số trận hợp lệ sau xử lý sẽ được xác định khi kiểm tra chất lượng dữ liệu. [Trang nguồn theo đề xuất](https://www.football-data.co.uk/englandm.php) · [Kiểm đếm dữ liệu trong repo](02_data_understanding.md).

| Nhóm cột | Các cột | Vai trò dự kiến |
|---|---|---|
| Thông tin trận | Div, Date, HomeTeam, AwayTeam | Nhận diện giải, ngày và hai đội, xác định lịch sử theo thời gian. |
| Kết quả | FTHG, FTAG, FTR, HTHG, HTAG, HTR | Lấy `FTR` làm nhãn. Kết quả và tỷ số của các trận đã hoàn tất có thể dùng để tính lịch sử. |
| Thống kê | HS, AS, HST, AST, HF, AF, HC, AC | Số cú sút, sút trúng đích, lỗi và phạt góc. Có thể khảo sát các biến tổng hợp từ trận trước nếu chất lượng dữ liệu phù hợp. |
| Thẻ phạt và trọng tài | HY, AY, HR, AR, Referee | Khảo sát độ đầy đủ theo mùa. Nếu xem xét làm đặc trưng, cần xác minh thời điểm biết thông tin và cách sử dụng giữa các mùa. |

**Feature Engineering** là quá trình biến dữ liệu lịch sử thành các biến mô hình có thể dùng. Ví dụ, nếu ba trận gần nhất của một đội là thắng, hòa và thua, điểm trung bình là $(3+1+0)/3 = 1,33$. Khi dùng cửa sổ tối đa năm trận, số trận thực có cần được xét vì một trung bình từ một trận cung cấp ít bằng chứng hơn trung bình từ năm trận.

| Nhóm đặc trưng | Ứng viên và lý do xem xét |
|---|---|
| Phong độ gần đây | Cửa sổ 3–5 trận, điểm trung bình (`Home_Points_5`, `Away_Points_5`), bàn ghi (`Home_Goals_For_5`, `Away_Goals_For_5`), bàn thua (`Home_Goals_Against_5`, `Away_Goals_Against_5`) và tỷ lệ thắng. Cửa sổ ngắn nhạy với thay đổi phong độ nhưng cũng dễ dao động. |
| Sân nhà và sân khách | Tách thống kê theo vai trò sân nhà hoặc sân khách của các trận lịch sử để xem thông tin theo sân có giúp dự đoán thêm hay không. |
| Sức mạnh tương đối | Elo Rating cập nhật sau mỗi kết quả đã biết. `Elo_Diff` biểu diễn chênh lệch Elo chủ nhà trừ đội khách trước trận. |
| Lịch thi đấu và độ dài lịch sử | `Home_Rest_Days`, `Away_Rest_Days` dùng khoảng cách từ trận gần nhất đã hoàn tất. Số trận có lịch sử cho biết các thống kê được tính từ bao nhiêu trận. |
| Chênh lệch giữa hai đội | Hiệu của các chỉ số cùng loại, ví dụ điểm trung bình chủ nhà trừ điểm trung bình đội khách, để biểu diễn tương quan giữa hai đội. |

Danh sách trên gồm các ứng viên. Bộ đặc trưng cuối cùng sẽ dựa vào chất lượng dữ liệu, kiểm tra rò rỉ và kết quả trên validation.

**Quy tắc chống Data Leakage.** Data Leakage xảy ra khi mô hình nhận thông tin mà hệ thống chưa thể biết lúc dự đoán, khiến điểm đánh giá có thể cao hơn khả năng sử dụng thực tế. Với mỗi trận, tính đặc trưng và Elo từ lịch sử đã có, lưu hàng đặc trưng cùng nhãn phục vụ huấn luyện, rồi mới cập nhật lịch sử và Elo bằng kết quả đã hoàn tất. Các cột kết quả, bàn thắng và thống kê của chính trận mục tiêu bị loại khỏi đầu vào. Với dữ liệu chỉ tin cậy đến cấp ngày, áp dụng ngày lịch sử nhỏ hơn ngày dự đoán. Các trận cùng ngày dùng lịch sử tính đến hết ngày trước, rồi cập nhật kết quả của cả ngày sau khi tính xong đặc trưng cho các trận đó.

## 1.9. Định hướng mô hình và phương pháp thực nghiệm

| Mô hình dự kiến | Vai trò trong so sánh |
|---|---|
| Dummy Classifier | Baseline để kiểm tra mô hình học đặc trưng có đem lại giá trị so với một quy tắc đơn giản hay không. Một cấu hình ứng viên là dùng phân bố nhãn của tập huấn luyện làm xác suất chung. |
| Logistic Regression | Mô hình tuyến tính cho phân loại đa lớp. Tạo mốc so sánh với các mô hình cây và cho phép xem chiều liên hệ của đặc trưng thông qua hệ số khi cấu hình phù hợp. |
| Random Forest | Tập hợp nhiều cây quyết định, có thể học quan hệ phi tuyến và tương tác giữa các đặc trưng. |
| XGBoost | Mô hình tăng cường theo cây, trong đó các cây được bổ sung tuần tự để giảm sai số theo hàm mục tiêu. Cấu hình cần được chọn qua validation. |

**Chia theo thời gian.** Mô hình cần được đánh giá trong tình huống dự đoán các mùa đến sau dữ liệu huấn luyện. Chia ngẫu nhiên có thể trộn các giai đoạn và làm việc đánh giá khác với tình huống này.

| Mùa giải | Vai trò dự kiến |
|---|---|
| 2014/15 | Khởi tạo lịch sử, gồm các thống kê tích lũy và Elo nếu sử dụng. Kết quả mùa này giúp tính đặc trưng cho các trận đến sau. |
| 2015/16–2022/23 | Training, dùng để học tham số mô hình và khớp các bước tiền xử lý cần học từ dữ liệu. |
| 2023/24 | Validation, dùng để so sánh cấu hình, nhóm đặc trưng và mô hình. |
| 2024/25–2025/26 | Testing, dùng để báo cáo khả năng tổng quát hóa sau khi chốt lựa chọn. |

Các mô hình cần được so sánh trên cùng mốc thời gian và cùng tập trận đánh giá. Nếu một nhóm đặc trưng làm thay đổi số trận đủ dữ liệu, báo độ bao phủ và đối chiếu trên tập trận chung trước khi quy chênh lệch chỉ số cho nhóm đặc trưng đó. Có thể chọn bộ cơ sở rồi thêm hoặc bỏ từng nhóm phong độ, sân nhà/sân khách, Elo và ngày nghỉ trong khi giữ mô hình và cách đánh giá nhất quán. Quy trình có huấn luyện lại trên training và validation trước lần đánh giá cuối hay không sẽ được chốt trước khi xem kết quả test.

Trong đánh giá theo trình tự, có thể cập nhật lịch sử từ những trận validation hoặc test đã hoàn tất để dự đoán các trận sau đó, nếu đây là cách web sẽ vận hành. Việc cập nhật trạng thái lịch sử tuân theo mốc dự đoán. Tập test được giữ ngoài quá trình chọn đặc trưng, cấu hình và mô hình.

| Chỉ số dự kiến | Câu hỏi cần trả lời |
|---|---|
| Accuracy | Bao nhiêu phần trăm trận được chọn đúng nhãn? |
| Macro-F1 | Mô hình dự đoán từng lớp tốt đến đâu nếu H, D và A có trọng số như nhau? Tính F1 từ precision và recall của từng lớp rồi lấy trung bình ba lớp. |
| Confusion Matrix | Nhãn thực tế thường bị nhầm với nhãn nào? Báo hàng là nhãn thực tế, cột là nhãn dự đoán, theo thứ tự H/D/A. |
| Log Loss | Mô hình gán xác suất cho kết quả thực tế tốt đến đâu? Chỉ số trung bình của $-\log(p_{\mathrm{thực}})$ phạt mạnh khi xác suất dành cho kết quả đúng rất thấp. |
| Brier Score | Toàn bộ vector xác suất lệch bao nhiêu so với kết quả thực tế? Quy ước đề xuất là lấy trung bình theo trận của tổng bình phương sai lệch trên ba lớp, với mục tiêu bằng 1 ở lớp thực tế và 0 ở hai lớp còn lại. |

Accuracy và Macro-F1 càng cao càng tốt. Log Loss và Brier Score càng thấp càng tốt theo cùng quy ước tính. Confusion Matrix giúp đọc loại lỗi cụ thể. Nhóm cần thống nhất chỉ số ưu tiên và cách xử lý khi các chỉ số xếp hạng mô hình khác nhau.

## 1.10. Tiêu chí thành công

| Hạng mục | Bằng chứng nghiệm thu dự kiến |
|---|---|
| Đầu vào và đầu ra | Web nhận hai đội khác nhau cùng ngày hợp lệ. Với trường hợp đủ dữ liệu, ba xác suất có nhãn đúng, tổng trước khi làm tròn bằng 1 trong sai số tính toán và nhãn hiển thị thuộc lớp xác suất cao nhất. Trường hợp đầu vào sai hoặc thiếu lịch sử có thông báo rõ. |
| Tính hợp lệ theo thời gian | Có thể đối chiếu một số trận mẫu với lịch sử đã biết trước trận. Mốc chia theo mùa và việc dùng tập test được ghi rõ. |
| So sánh có thể tái tạo | Có kết quả của baseline và các mô hình ứng viên trên giao thức chung, cùng số trận, cấu hình, định nghĩa chỉ số và nhận xét về từng lớp. Có thực nghiệm đánh giá đóng góp của các nhóm đặc trưng. |
| Bàn giao sản phẩm | Mô hình được chọn nạp được trên Streamlit và dùng đúng đầu vào mô hình. Tài liệu có đường dẫn đến notebook, dữ liệu đầu ra, hướng dẫn chạy và kết quả kiểm thử. |

Mức cải thiện so với baseline và sự đánh đổi giữa các chỉ số sẽ được báo cáo từ số liệu thực nghiệm. Phase 1 chưa ấn định ngưỡng Accuracy hoặc mức hiệu quả tối thiểu.

## 1.11. Giả định và vấn đề cần xác minh

| Vấn đề | Điều cần xác minh hoặc thống nhất |
|---|---|
| Nguồn và điều kiện sử dụng | Đối chiếu xuất xứ từng CSV, ghi ngày tải và kiểm tra điều kiện sử dụng, trích dẫn và chia sẻ lại trong repo hoặc báo cáo. |
| Chất lượng dữ liệu và target | Kiểm tra dòng thiếu `FTR`, bản ghi trùng, định dạng ngày, tên đội qua các mùa, nhãn so với tỷ số và độ đầy đủ của các cột. Chốt quy tắc giữ, sửa hoặc loại dòng dựa trên bằng chứng. |
| Thời điểm dự đoán | Xác nhận dùng mốc theo ngày hay theo giờ, cách xử lý trận cùng ngày và lịch hoãn. Nếu dùng giờ, xác minh múi giờ, độ đầy đủ và thời điểm kết quả thực sự khả dụng. |
| Lịch sử ngắn và Elo | Chốt số trận lịch sử tối thiểu, cách xử lý đội mới lên hạng, cách chuyển trạng thái giữa các mùa, tham số Elo và quy tắc tính ngày nghỉ khi thiếu lịch sử. |
| Phạm vi của web | Chốt web cho phép thử cặp đội và ngày hợp lệ bất kỳ hay chỉ nhận trận có trong lịch chính thức. Nếu hỗ trợ ngày tương lai, xác định cách cập nhật lịch sử và thông báo mốc dữ liệu. Chốt quy tắc phân xử khi xác suất đồng hạng. |
| Chọn mô hình và đánh giá | Chốt chỉ số ưu tiên, công thức Brier Score, chính sách cập nhật lịch sử khi đánh giá và việc huấn luyện lại sau khi chọn cấu hình. Ghi trước khi dùng tập test. |

## 1.12. Kết luận và bàn giao

Phase 1 đã đặc tả bài toán phân loại ba lớp trước trận, đầu vào của người dùng và mô hình, đầu ra xác suất, ranh giới thông tin theo thời gian và cách nghiệm thu. Phương án mùa dữ liệu, đặc trưng và mô hình là điểm xuất phát cho các giai đoạn tiếp theo. Những vấn đề còn mở được ghi trong mục 1.11 để nhóm thống nhất theo bằng chứng.

Giai đoạn hiểu dữ liệu nhận 12 CSV gốc, định nghĩa `FTR`, nhóm cột ứng viên và các câu hỏi về nguồn, chất lượng, ngày giờ và tên đội. Đầu ra cần bàn giao cho bước sau là thông tin nguồn đã đối chiếu, bảng khảo sát theo mùa và danh sách vấn đề có bằng chứng. [Dữ liệu đầu vào](02_data_understanding.md) · [Khảo sát dữ liệu](03_eda.md).

Lần bàn giao này đối chiếu đặc tả với tài liệu và mã demo hiện có. Kết quả làm sạch, tạo đặc trưng và đánh giá mô hình 12 mùa sẽ được ghi khi các bước đó có kết quả kiểm chứng. [Trạng thái bàn giao](../status.md).
