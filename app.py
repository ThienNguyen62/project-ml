from pathlib import Path
from datetime import timedelta

import joblib
import pandas as pd
import streamlit as st

from src.features import FEATURE_COLS, features

root = Path(__file__).resolve().parent
st.title("Dự đoán Ngoại hạng Anh")
if not (root / "models/model.joblib").exists():
    st.info("Chạy ba notebook theo thứ tự để chuẩn bị dữ liệu và mô hình.")
    st.stop()

bundle_path = root / "models/champion_logistic_regression.joblib"
if not bundle_path.exists():
    bundle_path = root / "models/model.joblib"
if not bundle_path.exists():
    st.info("Chạy pipeline huấn luyện để tạo bundle mô hình.")
    st.stop()

bundle = joblib.load(bundle_path)
if "match_history" in bundle:
    matches = bundle["match_history"].copy()
else:
    matches = pd.read_csv(root / "data/processed/matches.csv", parse_dates=["Date"])
teams = sorted(set(matches.HomeTeam) | set(matches.AwayTeam))
first_day = pd.Timestamp(bundle["train_end"]).date() + timedelta(days=1)
last_day = matches.Date.max().date()
st.caption(f"Mô hình học đến {bundle['train_end']}. Lịch sử trận đấu đến {last_day}.")
with st.form("fixture"):
    home = st.selectbox("Chủ nhà", teams)
    away = st.selectbox("Đội khách", teams, index=1)
    day = st.date_input("Ngày thi đấu", value=last_day, min_value=first_day)
    submit = st.form_submit_button("Dự đoán")
if submit:
    if home == away:
        st.error("Hãy chọn hai đội khác nhau.")
        st.stop()
    try:
        feature_names = bundle.get("feature_names", FEATURE_COLS)
        values = features(matches, home, away, day)
        frame = pd.DataFrame([[values[name] for name in feature_names]], columns=feature_names)
    except ValueError as error:
        st.warning(str(error))
        st.stop()
    model = bundle["model"]
    probs = dict(zip(model.classes_, model.predict_proba(frame)[0]))
    labels = {"H": f"{home} thắng", "D": "Hòa", "A": f"{away} thắng"}
    for col, key in zip(st.columns(3), labels):
        col.metric(labels[key], f"{probs[key]:.1%}")
    st.write("Dự đoán:", labels[max(probs, key=probs.get)])
