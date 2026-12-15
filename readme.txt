================================================================================
HUONG DAN CAI DAT, CHAY CHUONG TRINH VA TAI LAP KET QUA (CHUAN L0 - IT3190)
================================================================================

De tai:   Xay dung he thong du doan ket qua tran dau Ngoai hang Anh (EPL)
          dua tren lich su thi dau bang Hoc may
Hoc phan: Nhap mon Hoc may va Khai pha du lieu (IT3190) - SoICT, DHBK Ha Noi
Nhom:     Nhom 5
Thanh vien:
  - 202416356  Nguyen Duc Thien
  - 202416212  Nguyen Huy Hoang
  - 202416381  Duong Phuong Tu
  - 202416248  Nguyen Dang Khoa
  - 202416268  Ho Vuong Long
Bao cao PDF: BTL_IT3190_Nhom5.pdf

--------------------------------------------------------------------------------
1. YEU CAU MOI TRUONG VA CAC GOI PHAN MEM SU DUNG
--------------------------------------------------------------------------------
- Ngon ngu: Python 3.12 hoac 3.13 (tuong thich Windows, macOS, Linux).
- Cac goi thu vien ma nguon mo su dung (khoa phien ban trong requirements.txt):
    * pandas==2.2.3           : Xu ly du lieu bang va chuoi thoi gian
    * scikit-learn==1.8.0     : Pipeline, SimpleImputer, StandardScaler,
                                DummyClassifier, LogisticRegression,
                                RandomForestClassifier, HistGradientBoostingClassifier
    * joblib==1.5.3           : Luu va nap goi mo hinh (.joblib)
    * streamlit>=1.40,<2      : Giao dien ung dung Web va AppTest
    * jupyterlab>=4,<5        : Thuc thi cac so tay thu nghiem (.ipynb)
    * pytest==9.2.0           : Kiem thu tu dong toan he thong (36 tests)
  (Ngoai ra, matplotlib/seaborn/scipy duoc dung trong cac notebook ve bieu do
   va kich ban kiem dinh bo sung scripts/evaluate_phase10_report.py.)

--------------------------------------------------------------------------------
2. HUONG DAN CAI DAT MOI TRUONG
--------------------------------------------------------------------------------
Mo terminal tai thu muc goc cua du an (project-ml-IT3190) va chay:

[Tren Windows PowerShell]
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt

[Tren macOS / Linux]
    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt

--------------------------------------------------------------------------------
3. CACH CHAY UNG DUNG WEB (EPL PREDICTOR)
--------------------------------------------------------------------------------
Kho ma da dong goi san mo hinh Champion tai:
    models/champion_logistic_regression.joblib

Khoi chay ung dung bang lenh:
    python -m streamlit run app.py

(Hoac chay truc tiep: python app.py - file app.py co nhanh tu khoi dong
 Streamlit CLI.)

Sau khi chay thanh cong:
  1. Mo trinh duyet tai dia chi http://localhost:8501.
  2. Chon Doi chu nha, Doi khach (hai doi khac nhau) va Ngay thi dau
     tu 20/05/2024 tro di (sau moc khoa huan luyen train_end = 19/05/2024).
  3. Nhan nut "Du doan" de xem nhan du doan, 3 xac suat H/D/A (tong 100%),
     bieu do thanh xac suat va bang so sanh Elo / phong do 5 tran / ngay nghi.

Vi du kiem chung nhanh:
  - Chu nha: Arsenal | Doi khach: Aston Villa | Ngay: 24/05/2026
    -> Arsenal thang 71,4% | Hoa 15,7% | Aston Villa thang 12,9%
  - Chon trung doi (Arsenal vs Arsenal) -> Web bao loi "Hay chon hai doi khac nhau."

--------------------------------------------------------------------------------
4. CACH TAI LAP HUAN LUYEN, KIEM DINH VA CHAY 36 BAI KIEM THU
--------------------------------------------------------------------------------
a) Tai huan luyen va dong goi lai bundle Champion (Train+Val 3.420 tran):
    python scripts/train_champion.py
   Dau ra: models/champion_logistic_regression.joblib
   Ket qua kiem chung tren 760 tran Test (2024/25-2025/26):
     Log Loss = 1.0081 | Brier = 0.6054 | Accuracy = 49.87% | Macro-F1 = 0.3715

b) Tai tao cac kiem dinh thong ke nang cao (VIF, Spearman, RPS, ECE,
   Paired Bootstrap 95% CI, 4 dai tu tin, Top 10 upsets, Ablation 6 mua):
    python scripts/evaluate_phase10_report.py

c) Chay toan bo 36 bai kiem thu tu dong (Data, Features, Model, Web):
    python -m pytest tests/ -v
   Ket qua ky vong: 36 passed (100%).

d) Chay lai tung so tay Jupyter Notebook (tuy chon):
    jupyter lab
   Thu tu notebook trong thu muc notebooks/:
    1. 01_data_understanding.ipynb  (Kiem ke 12 CSV goc, 183 cot)
    2. 02_data_cleaning.ipynb       (Ap dung CL-01..CL-04, xuat 4.560 tran sach)
    3. 01_explore_data.ipynb        (EDA 12 mua va xuat 3 bieu do)
    4. 03_data_preprocessing.ipynb  (Tao 19 dac trung chong ro ri & chia tap)
    5. 04_model_experiments.ipynb   (So sanh 4 mo hinh tren Validation 2023/24)
    6. 05_model_evaluation.ipynb    (Danh gia 760 tran Test & phan tich loi)

--------------------------------------------------------------------------------
5. CAU TRUC THU MUC MA NGUON
--------------------------------------------------------------------------------
project-ml-IT3190/
  app.py                              : Diem chay Web Streamlit, cache & du doan
  requirements.txt                    : Danh sach goi thu vien va phien ban
  README.md / readme.txt              : Tai lieu gioi thieu va huong dan chay
  BTL_IT3190_Nhom5.pdf                : Bao cao Bai tap lon hoan chinh (53 trang)
  data/raw/                           : 12 CSV goc bat bien (2014/15-2025/26)
  data/processed/                     : 12 CSV sach + features_12_seasons.csv
  models/champion_logistic_regression.joblib : Bundle mo hinh Champion + lich su
  models/model.joblib                 : Mo hinh demo 6 bien (du phong fallback)
  notebooks/                          : 6 Jupyter Notebooks (Phase 2-6)
  scripts/train_champion.py           : Kich ban Refit & dong goi bundle
  scripts/evaluate_phase10_report.py  : Kich ban kiem dinh thong ke chi-doc
  src/features.py                     : Tinh 19 dac trung & Elo chong ro ri
  src/dashboard.py                    : Giao dien UI, bieu do & bang so sanh
  tests/                              : 5 tep kiem thu Pytest/AppTest (36 tests)
  docs/                               : 11 chuong tai lieu ky thuat & bieu do

--------------------------------------------------------------------------------
6. TUYEN BO KE THUA DU LIEU VA MA NGUON (YEU CAU L0)
--------------------------------------------------------------------------------
- Du lieu tai san (khong tu crawl): 12 tep CSV lich su EPL (2014/15-2025/26)
  tu cong du lieu cong khai Football-Data.co.uk (https://www.football-data.co.uk/englandm.php);
  tep mau demo ban dau data/processed/matches.csv ke thua tu OpenFootball.
- Thu vien ma nguon mo: Python, pandas, NumPy, scikit-learn, joblib, Streamlit,
  pytest, JupyterLab, matplotlib/seaborn.
- Phan nhom tu phat trien 100%: Quy trinh kiem toan & lam sach CL-01..CL-04,
  mo-dun 19 dac trung Elo dong chong ro ri (src/features.py), kich ban huan luyen
  & kiem dinh (scripts/), giao dien Web (app.py, src/dashboard.py) va 36 bai
  kiem thu tu dong (tests/).
================================================================================
