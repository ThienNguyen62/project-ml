# B · Khảo sát và làm sạch (ngày 1–2)

**Đầu vào:** CSV của A trong `data/raw/football-data/`. **Bàn giao cho C:** `data/processed/epl_matches_clean.csv`. Nên đặt notebook chính thức trong `notebooks/chinh_thuc/` để phân biệt với bản demo.

## M3 · Khảo sát trước khi sửa

Tạo `01_khao_sat.ipynb`. Với từng mùa, ghi số dòng, số cột, tên cột, khoảng ngày, số thiếu từng cột bắt buộc, số dòng giống hệt, số khóa trận bị trùng và số nhãn lệch tỷ số. Giữ ví dụ kèm file và dòng nguồn. Xuất `reports/eda_theo_mua.csv`. [Chú giải cột](https://www.football-data.co.uk/notes.txt)

## M4 · Áp dụng quy tắc

Tạo `02_lam_sach.ipynb`. Dùng Date, HomeTeam, AwayTeam, FTHG, FTAG, FTR và thêm Season từ tên file.

| Kiểm tra | Xử lý và bằng chứng |
|---|---|
| Thiếu cột phụ như tỷ lệ cược | Giữ trận nếu đủ 6 trường bắt buộc. Tránh xóa thiếu trên toàn bộ bảng |
| Thiếu ngày, đội, tỷ số hoặc nhãn | Ghi file/dòng, đối chiếu gốc, lưu quyết định |
| Trùng nguyên dòng | Giữ một bản và đếm số bản bỏ |
| Trùng mùa, ngày, hai đội nhưng khác tỷ số | Đưa vào danh sách đối chiếu trước khi chọn bản đúng |
| Ngày hoặc tên đội bất thường | Chuẩn hóa ngày và khoảng trắng, ghi bảng ánh xạ tên nếu cần; kiểm tra hai đội khác nhau |
| Tỷ số hoặc FTR sai | Kiểm tra số bàn nguyên không âm. So hai số bàn để suy ra H/D/A, ghi mâu thuẫn với nhãn gốc |

Lưu `reports/nhat_ky_lam_sach.csv` với mùa, dòng nguồn, vấn đề, giá trị ban đầu, quyết định và lý do. Xuất bảng đếm trước/sau mỗi bước. Với lỗi không xuất hiện, ghi 0.

**Nghiệm thu:** A chọn một mùa. B mở CSV gốc, nêu số dòng trước/sau và đối chiếu số dòng chênh với nhật ký. Chạy lại từ CSV gốc phải cho cùng kết quả. Tách commit `eda: khảo sát dữ liệu theo mùa` và `clean: xuất bảng sạch và nhật ký`.
