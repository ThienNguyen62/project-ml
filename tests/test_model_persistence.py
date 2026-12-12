from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, log_loss

from src.features import FEATURE_COLS


ROOT = Path(__file__).resolve().parents[1]
SKLEARN_CLASSES = ["A", "D", "H"]


def multiclass_brier(y_true, probabilities):
    y_onehot = np.zeros((len(y_true), len(SKLEARN_CLASSES)))
    for index, label in enumerate(y_true):
        y_onehot[index, SKLEARN_CLASSES.index(label)] = 1.0
    return float(np.mean(np.sum((probabilities - y_onehot) ** 2, axis=1)))


def test_champion_bundle_reproduces_test_metrics():
    bundle = joblib.load(ROOT / "models" / "champion_logistic_regression.joblib")
    matches = bundle["match_history"].copy()

    season_paths = sorted((ROOT / "data" / "processed").glob("epl_*.csv"))
    frames = []
    for path in season_paths:
        season = path.stem.replace("epl_", "").replace("_", "/")
        frame = pd.read_csv(
            path,
            usecols=["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"],
        )
        frame["Season"] = season
        frames.append(frame)
    all_matches = pd.concat(frames, ignore_index=True)

    from src.features import build_features

    feature_table = build_features(all_matches)
    test = feature_table[feature_table["Season"].isin(["2024/2025", "2025/2026"])]
    X_test = test[bundle["feature_names"]]
    y_test = test["FTR"]

    model = bundle["model"]
    raw = model.predict_proba(X_test)
    frame = pd.DataFrame(raw, columns=list(model.classes_))
    probabilities = frame[SKLEARN_CLASSES].values
    predictions = frame.idxmax(axis=1).to_numpy()

    actual_log_loss = float(log_loss(y_test, probabilities, labels=SKLEARN_CLASSES))
    actual_brier = multiclass_brier(y_test, probabilities)
    actual_accuracy = float(accuracy_score(y_test, predictions))

    assert bundle["feature_names"] == FEATURE_COLS
    assert list(model.classes_) == bundle["classes"]
    assert len(test) == 760
    assert abs(actual_log_loss - 1.0081) < 0.0002
    assert abs(actual_brier - 0.6054) < 0.0002
    assert abs(actual_accuracy - 0.4987) < 0.001
