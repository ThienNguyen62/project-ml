import sys
from pathlib import Path

import joblib
import pandas as pd
import streamlit as st
from streamlit import runtime

from src import dashboard
from src.features import features

ROOT = Path(__file__).resolve().parent
DEMO = ROOT / "data/processed/matches.csv"

# VS Code Run Code starts Python directly. Launch Streamlit before registering caches.
if __name__ == "__main__" and not runtime.exists():
    from streamlit.web import cli

    sys.argv = ["streamlit", "run", str(Path(__file__).resolve()), "--server.address=localhost"]
    raise SystemExit(cli.main())


@st.cache_resource(max_entries=2, show_spinner=False)
def load_data(path, version):
    bundle = joblib.load(path)
    matches = bundle.get("match_history")
    if matches is None:
        matches = pd.read_csv(DEMO, parse_dates=["Date"])
    names = bundle.get("feature_names")
    if names is None:
        names = list(bundle["model"].feature_names_in_)
    return bundle, matches, names


@st.cache_data(max_entries=256, show_spinner=False)
def predict(version, home, away, day, _matches, _model, _names):
    values = features(_matches, home, away, day)
    frame = pd.DataFrame([[values[name] for name in _names]], columns=_names)
    return values, dict(zip(_model.classes_, _model.predict_proba(frame)[0]))


def main():
    st.set_page_config(page_title="EPL Predictor", layout="centered")
    dashboard.header()
    bundle_path = ROOT / "models/champion_logistic_regression.joblib"
    if not bundle_path.exists():
        bundle_path = ROOT / "models/model.joblib"
    if not bundle_path.exists():
        st.info("Chạy pipeline huấn luyện để tạo bundle mô hình.")
        st.stop()

    # Use file revisions as cache keys instead of hashing the model and history.
    version = (bundle_path.name, bundle_path.stat().st_mtime_ns,
               DEMO.stat().st_mtime_ns if DEMO.exists() else None)
    bundle, matches, names = load_data(bundle_path, version)
    home, away, day, submit = dashboard.fixture(bundle, matches, names)
    if submit:
        if home == away:
            st.error("Hãy chọn hai đội khác nhau.")
        else:
            try:
                values, probs = predict(version, home, away, day, matches, bundle["model"], names)
            except ValueError as error:
                st.warning(str(error))
            else:
                dashboard.prediction(home, away, day, values, probs)
    dashboard.footer(bundle, matches)


if __name__ == "__main__":
    main()
