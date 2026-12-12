from pathlib import Path
from datetime import date, datetime, timezone
import glob
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import joblib
import numpy as np
import pandas as pd
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, f1_score, log_loss

from src.features import FEATURE_COLS, build_features, team_elos
TRAIN_SEASONS = [
    "2015/2016", "2016/2017", "2017/2018", "2018/2019",
    "2019/2020", "2020/2021", "2021/2022", "2022/2023",
]
VAL_SEASONS = ["2023/2024"]
TEST_SEASONS = ["2024/2025", "2025/2026"]
SKLEARN_CLASSES = ["A", "D", "H"]
DISPLAY_CLASSES = ["H", "D", "A"]


def multiclass_brier(y_true, probabilities):
    y_onehot = np.zeros((len(y_true), len(SKLEARN_CLASSES)))
    for index, label in enumerate(y_true):
        y_onehot[index, SKLEARN_CLASSES.index(label)] = 1.0
    return float(np.mean(np.sum((probabilities - y_onehot) ** 2, axis=1)))


def probability_frame(model, X):
    probabilities = model.predict_proba(X)
    frame = pd.DataFrame(probabilities, columns=list(model.classes_))
    for label in SKLEARN_CLASSES:
        if label not in frame:
            frame[label] = 0.0
    return frame[SKLEARN_CLASSES]


def evaluate(model, X, y):
    frame = probability_frame(model, X)
    predictions = frame.idxmax(axis=1).to_numpy()
    return {
        "log_loss": float(log_loss(y, frame.values, labels=SKLEARN_CLASSES)),
        "brier": float(multiclass_brier(y, frame.values)),
        "accuracy": float(accuracy_score(y, predictions)),
        "macro_f1": float(f1_score(y, predictions, labels=DISPLAY_CLASSES, average="macro", zero_division=0)),
    }


def load_matches():
    frames = []
    for path_string in sorted(glob.glob(str(ROOT / "data" / "processed" / "epl_*.csv"))):
        path = Path(path_string)
        season = path.stem.replace("epl_", "").replace("_", "/")
        frame = pd.read_csv(
            path,
            usecols=["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"],
        )
        frame["Season"] = season
        frames.append(frame)
    matches = pd.concat(frames, ignore_index=True)
    matches["Date"] = pd.to_datetime(matches["Date"], format="%Y-%m-%d")
    return matches.sort_values(["Date", "HomeTeam", "AwayTeam"]).reset_index(drop=True)


def main():
    matches = load_matches()
    feature_table = build_features(matches)

    train = feature_table[feature_table["Season"].isin(TRAIN_SEASONS)]
    validation = feature_table[feature_table["Season"].isin(VAL_SEASONS)]
    test = feature_table[feature_table["Season"].isin(TEST_SEASONS)]
    train_validation = pd.concat([train, validation], ignore_index=True)

    X_train_validation = train_validation[FEATURE_COLS]
    y_train_validation = train_validation["FTR"]
    X_test = test[FEATURE_COLS]
    y_test = test["FTR"]

    pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(
            C=0.05,
            class_weight=None,
            max_iter=1000,
            random_state=42,
        )),
    ])
    pipeline.fit(X_train_validation, y_train_validation)
    metrics = evaluate(pipeline, X_test, y_test)

    bundle = {
        "model": pipeline,
        "feature_names": list(FEATURE_COLS),
        "classes": list(pipeline.classes_),
        "training_seasons": {
            "train": "2015/16-2022/23",
            "validation": "2023/24",
            "train_plus_validation": "2015/16-2023/24",
            "test": "2024/25-2025/26",
        },
        "train_end": "2024-05-19",
        "trained_at": datetime.now(timezone.utc).isoformat(),
        "train_rows": int(len(train_validation)),
        "test_rows": int(len(test)),
        "match_history": matches[["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR", "Season"]].copy(),
        "elo_state": team_elos(matches),
        "test_metrics": metrics,
        "model_name": "LogisticRegression",
        "model_params": {"C": 0.05, "class_weight": None, "max_iter": 1000, "random_state": 42},
    }

    output = ROOT / "models" / "champion_logistic_regression.joblib"
    output.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(bundle, output)

    print("Bundle:", output)
    print("Classes:", bundle["classes"])
    print("Feature names:", len(bundle["feature_names"]))
    print("Train+Val rows:", bundle["train_rows"])
    print("Test rows:", bundle["test_rows"])
    print("Metrics:", {key: round(value, 6) for key, value in metrics.items()})


if __name__ == "__main__":
    main()
