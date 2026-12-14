"""Phase 10 read-only analytical verification and figure generation for the final report.

This script DOES NOT modify any raw/processed datasets or trained model bundles.
It loads the locked `models/champion_logistic_regression.joblib` bundle and the 12
cleaned season CSVs in `data/processed/epl_*.csv` using `src.features.build_features`
to reproduce all extended analyses presented in the final BTL IT3190 report:
  1. Spearman rank correlation (with match goal difference) and VIF multicollinearity check.
  2. Standardized weights (beta) and intercepts of Champion Logistic Regression (C=0.05).
  3. Extended probabilistic metrics (Log Loss, Brier, RPS, ECE, Accuracy, Macro-F1)
     and comparison against overround-removed Bookmaker Odds (Bet365 & Market Average).
  4. Paired Bootstrap (2,000 resamples) 95% confidence intervals on the 760 Test matches.
  5. 4-tier confidence breakdown, Top 10 biggest upsets, and Draw margin rule experiment.
  6. Rolling-origin multi-season feature group ablation (2018/19-2023/24, n=2,280 matches).
"""

from pathlib import Path
import glob
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import joblib
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, log_loss
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.features import FEATURE_COLS, build_features

SKLEARN_CLASSES = ["A", "D", "H"]
DISPLAY_CLASSES = ["H", "D", "A"]
TRAIN_SEASONS = [f"{y}/{y + 1}" for y in range(2015, 2023)]
VAL_SEASONS = ["2023/2024"]
TEST_SEASONS = ["2024/2025", "2025/2026"]


def multiclass_brier(y_true, probs_adh):
    y_oh = np.zeros((len(y_true), 3))
    for idx, label in enumerate(y_true):
        y_oh[idx, SKLEARN_CLASSES.index(label)] = 1.0
    return float(np.mean(np.sum((probs_adh - y_oh) ** 2, axis=1)))


def multiclass_rps(y_true, probs_adh):
    """Ranked Probability Score for ordinal football outcomes H > D > A."""
    probs_hda = probs_adh[:, [2, 1, 0]]
    y_oh = np.zeros((len(y_true), 3))
    order_map = {"H": 0, "D": 1, "A": 2}
    for idx, label in enumerate(y_true):
        y_oh[idx, order_map[label]] = 1.0
    cum_p = np.cumsum(probs_hda, axis=1)[:, :2]
    cum_y = np.cumsum(y_oh, axis=1)[:, :2]
    return float(np.mean(0.5 * np.sum((cum_p - cum_y) ** 2, axis=1)))


def compute_ece(y_true_binary, prob_class, n_bins=10):
    """Expected Calibration Error across M uniform probability bins."""
    bins = np.linspace(0.0, 1.0, n_bins + 1)
    ece = 0.0
    total = len(y_true_binary)
    for b in range(n_bins):
        if b == n_bins - 1:
            mask = (prob_class >= bins[b]) & (prob_class <= bins[b + 1])
        else:
            mask = (prob_class >= bins[b]) & (prob_class < bins[b + 1])
        if np.any(mask):
            ece += (np.sum(mask) / total) * abs(
                np.mean(prob_class[mask]) - np.mean(y_true_binary[mask])
            )
    return float(ece)


def per_match_logloss(y_true, probs_adh):
    clipped = np.clip(probs_adh, 1e-15, 1.0 - 1e-15)
    clipped = clipped / clipped.sum(axis=1, keepdims=True)
    indices = [SKLEARN_CLASSES.index(lbl) for lbl in y_true]
    return -np.log(clipped[np.arange(len(y_true)), indices])


def paired_bootstrap_ci(loss_new, loss_ref, n_boot=2000, seed=42):
    rng = np.random.default_rng(seed)
    diff = loss_new - loss_ref
    n = len(diff)
    boots = np.array([np.mean(diff[rng.integers(0, n, size=n)]) for _ in range(n_boot)])
    return (
        float(np.mean(diff)),
        float(np.percentile(boots, 2.5)),
        float(np.percentile(boots, 97.5)),
    )


def get_probs_adh(model, X):
    raw = model.predict_proba(X)
    frame = pd.DataFrame(raw, columns=list(model.classes_))
    for cls in SKLEARN_CLASSES:
        if cls not in frame:
            frame[cls] = 0.0
    return frame[SKLEARN_CLASSES].values


def evaluate_probabilities(y_true, probs_adh):
    preds = np.array([SKLEARN_CLASSES[i] for i in np.argmax(probs_adh, axis=1)])
    ece_h = compute_ece((y_true == "H").astype(float), probs_adh[:, 2])
    ece_d = compute_ece((y_true == "D").astype(float), probs_adh[:, 1])
    ece_a = compute_ece((y_true == "A").astype(float), probs_adh[:, 0])
    return {
        "log_loss": float(log_loss(y_true, probs_adh, labels=SKLEARN_CLASSES)),
        "brier": multiclass_brier(y_true, probs_adh),
        "rps": multiclass_rps(y_true, probs_adh),
        "ece_mean": float(np.mean([ece_h, ece_d, ece_a])),
        "accuracy": float(accuracy_score(y_true, preds)),
        "macro_f1": float(
            f1_score(y_true, preds, labels=DISPLAY_CLASSES, average="macro", zero_division=0)
        ),
    }


def compute_vif(df_imputed, columns):
    scaled = StandardScaler().fit_transform(df_imputed[columns])
    vifs = {}
    for idx, col in enumerate(columns):
        target = scaled[:, idx]
        others = np.delete(scaled, idx, axis=1)
        r2 = LinearRegression().fit(others, target).score(others, target)
        vifs[col] = float("inf") if r2 >= 0.999999 else float(1.0 / (1.0 - r2))
    return vifs


def load_cleaned_matches_with_odds():
    frames = []
    for path_str in sorted(glob.glob(str(ROOT / "data" / "processed" / "epl_*.csv"))):
        path = Path(path_str)
        season = path.stem.replace("epl_", "").replace("_", "/")
        raw = pd.read_csv(path)
        core = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]
        odds = [c for c in ["B365H", "B365D", "B365A", "AvgH", "AvgD", "AvgA"] if c in raw.columns]
        sub = raw[core + odds].copy()
        sub["Season"] = season
        frames.append(sub)
    matches = pd.concat(frames, ignore_index=True)
    matches["Date"] = pd.to_datetime(matches["Date"], format="%Y-%m-%d")
    return matches.sort_values(["Date", "HomeTeam", "AwayTeam"]).reset_index(drop=True)


def main():
    matches = load_cleaned_matches_with_odds()
    core_cols = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR", "Season"]
    feat_table = build_features(matches[core_cols])
    merged = feat_table.merge(
        matches[["Season", "Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG",
                 "B365H", "B365D", "B365A", "AvgH", "AvgD", "AvgA"]],
        on=["Season", "Date", "HomeTeam", "AwayTeam"],
        how="left",
    )
    merged["Goal_Diff"] = merged["FTHG"] - merged["FTAG"]

    train_df = merged[merged["Season"].isin(TRAIN_SEASONS)].reset_index(drop=True)
    val_df = merged[merged["Season"].isin(VAL_SEASONS)].reset_index(drop=True)
    trainval_df = merged[merged["Season"].isin(TRAIN_SEASONS + VAL_SEASONS)].reset_index(drop=True)
    test_df = merged[merged["Season"].isin(TEST_SEASONS)].reset_index(drop=True)

    # 1. Spearman & VIF on Train
    base_14 = [
        "Home_Points_5", "Home_Goals_For_5", "Home_Goals_Against_5",
        "Away_Points_5", "Away_Goals_For_5", "Away_Goals_Against_5",
        "Home_Venue_Points_5", "Home_Venue_GD_5",
        "Away_Venue_Points_5", "Away_Venue_GD_5",
        "Home_Elo", "Away_Elo", "Home_Rest_Days", "Away_Rest_Days",
    ]
    train_imp = pd.DataFrame(
        SimpleImputer(strategy="median").fit_transform(train_df[FEATURE_COLS]),
        columns=FEATURE_COLS,
    )
    vifs = compute_vif(train_imp, base_14)
    print("=== 1. SPEARMAN CORRELATION (WITH GOAL DIFF) & VIF ON TRAIN (n=3040) ===")
    for col in FEATURE_COLS:
        valid = train_df[[col, "Goal_Diff"]].dropna()
        rs, pval = spearmanr(valid[col], valid["Goal_Diff"])
        vif_str = f"{vifs[col]:6.3f}" if col in vifs else "derived"
        print(f"  {col:22s} | r_s = {rs:+.4f} | p = {pval:.2e} | VIF = {vif_str}")

    # 2. Load locked Champion bundle & evaluate on Test (n=760)
    bundle = joblib.load(ROOT / "models" / "champion_logistic_regression.joblib")
    champ_pipe = bundle["model"]
    y_test = test_df["FTR"].to_numpy()

    candidates = {
        "Dummy (Prior)": DummyClassifier(strategy="prior").fit(trainval_df[FEATURE_COLS], trainval_df["FTR"]),
        "Champion LR (C=0.05)": champ_pipe,
        "Random Forest": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("clf", RandomForestClassifier(
                n_estimators=300, max_depth=4, min_samples_leaf=30,
                max_features=0.5, random_state=42, n_jobs=-1,
            )),
        ]).fit(trainval_df[FEATURE_COLS], trainval_df["FTR"]),
        "HistGradientBoosting": Pipeline([
            ("imputer", SimpleImputer(strategy="median")),
            ("clf", HistGradientBoostingClassifier(
                learning_rate=0.01, max_iter=200, max_depth=3,
                min_samples_leaf=60, l2_regularization=1.0,
                early_stopping=False, random_state=42,
            )),
        ]).fit(trainval_df[FEATURE_COLS], trainval_df["FTR"]),
    }

    probs_map = {name: get_probs_adh(mdl, test_df[FEATURE_COLS]) for name, mdl in candidates.items()}
    for prefix, label in [("B365", "Market Bet365"), ("Avg", "Market Avg")]:
        inv = 1.0 / test_df[[f"{prefix}A", f"{prefix}D", f"{prefix}H"]].to_numpy(dtype=float)
        probs_map[label] = inv / inv.sum(axis=1, keepdims=True)

    print("\n=== 2. TEST BENCHMARK (2024/25-2025/26, n=760) ===")
    for name, probs in probs_map.items():
        m = evaluate_probabilities(y_test, probs)
        print(
            f"  {name:22s} | LL={m['log_loss']:.4f} | Brier={m['brier']:.4f} "
            f"| RPS={m['rps']:.4f} | ECE={m['ece_mean']:.4f} "
            f"| Acc={m['accuracy']*100:.2f}% | F1={m['macro_f1']:.4f}"
        )

    print("\n=== 3. PAIRED BOOTSTRAP 95% CI (2,000 RESAMPLES) FOR TEST LOG LOSS ===")
    ll_champ = per_match_logloss(y_test, probs_map["Champion LR (C=0.05)"])
    for ref in ["Dummy (Prior)", "Random Forest", "HistGradientBoosting", "Market Bet365", "Market Avg"]:
        diff, lo, hi = paired_bootstrap_ci(ll_champ, per_match_logloss(y_test, probs_map[ref]))
        print(f"  Champion vs {ref:22s}: delta = {diff:+.4f} [{lo:+.4f}; {hi:+.4f}]")

    # 4. Standardized weights of Champion Logistic Regression
    clf = champ_pipe.named_steps["clf"]
    print("\n=== 4. CHAMPION STANDARDIZED WEIGHTS (BETA) & INTERCEPTS ===")
    print(f"  Intercepts: H={clf.intercept_[2]:+.4f} | D={clf.intercept_[1]:+.4f} | A={clf.intercept_[0]:+.4f}")
    for idx, feat in enumerate(bundle["feature_names"]):
        print(f"  {feat:22s} | beta_H={clf.coef_[2, idx]:+.4f} | beta_D={clf.coef_[1, idx]:+.4f} | beta_A={clf.coef_[0, idx]:+.4f}")

    # 5. Confidence tiers, Top 10 Upsets, and Draw Margin Rule
    p_champ = probs_map["Champion LR (C=0.05)"]
    max_p = np.max(p_champ, axis=1)
    pred_lbl = np.array([SKLEARN_CLASSES[i] for i in np.argmax(p_champ, axis=1)])
    print("\n=== 5. TEST CONFIDENCE TIERS (n=760) ===")
    for tname, mask in [
        ("Can bang (<45%)", max_p < 0.45),
        ("Nhinh hon (45-55%)", (max_p >= 0.45) & (max_p < 0.55)),
        ("Ro ret (55-65%)", (max_p >= 0.55) & (max_p < 0.65)),
        ("Ap dao (>=65%)", max_p >= 0.65),
    ]:
        sub_y, sub_p, sub_pred = y_test[mask], p_champ[mask], pred_lbl[mask]
        print(
            f"  {tname:20s} | n={np.sum(mask):3d} | LL={log_loss(sub_y, sub_p, labels=SKLEARN_CLASSES):.4f} "
            f"| Acc={accuracy_score(sub_y, sub_pred)*100:.2f}% | Actual_D={np.mean(sub_y == 'D')*100:.2f}%"
        )

    test_df = test_df.copy()
    test_df["P_actual"] = [p_champ[i, SKLEARN_CLASSES.index(lbl)] for i, lbl in enumerate(y_test)]
    test_df["P_H"], test_df["P_D"], test_df["P_A"] = p_champ[:, 2], p_champ[:, 1], p_champ[:, 0]
    print("\n=== 6. TOP 10 BIGGEST UPSETS ON TEST (2024/25-2025/26) ===")
    for row in test_df.sort_values("P_actual").head(10).itertuples():
        print(
            f"  {row.Date.strftime('%Y-%m-%d')} | {row.HomeTeam:15s} {int(row.FTHG)}-{int(row.FTAG)} "
            f"{row.AwayTeam:15s} ({row.FTR}) | P(H/D/A)={row.P_H*100:.1f}/{row.P_D*100:.1f}/{row.P_A*100:.1f}%"
        )

    # Draw margin rule tuned on Validation (2023/24)
    val_lr = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("clf", LogisticRegression(C=0.05, max_iter=1000, random_state=42)),
    ]).fit(train_df[FEATURE_COLS], train_df["FTR"])
    p_val = get_probs_adh(val_lr, val_df[FEATURE_COLS])
    y_val = val_df["FTR"].to_numpy()
    best_delta, best_f1 = 0.0, -1.0
    for delta in np.linspace(0.01, 0.15, 29):
        preds_v = [
            "D" if abs(r[2] - r[0]) < delta and r[1] >= 0.24 else ("H" if r[2] >= r[0] else "A")
            for r in p_val
        ]
        score = f1_score(y_val, preds_v, labels=DISPLAY_CLASSES, average="macro", zero_division=0)
        if score > best_f1:
            best_f1, best_delta = score, float(delta)
    preds_margin = np.array([
        "D" if abs(r[2] - r[0]) < best_delta and r[1] >= 0.24 else ("H" if r[2] >= r[0] else "A")
        for r in p_champ
    ])
    draw_mask = preds_margin == "D"
    print(
        f"\n=== 7. DRAW MARGIN RULE (delta*={best_delta:.2f} tuned on Val) ===\n"
        f"  Test Acc={accuracy_score(y_test, preds_margin)*100:.2f}% | "
        f"Macro-F1={f1_score(y_test, preds_margin, labels=DISPLAY_CLASSES, average='macro', zero_division=0):.4f} | "
        f"Draw Recall={np.sum((y_test == 'D') & draw_mask)/np.sum(y_test == 'D')*100:.2f}%"
    )

    # 8. Rolling-Origin 6-season Ablation (2018/19-2023/24, n=2280)
    elo_c = ["Home_Elo", "Away_Elo", "Elo_Diff", "Elo_Home_Exp"]
    form_c = [
        "Home_Points_5", "Home_Goals_For_5", "Home_Goals_Against_5",
        "Away_Points_5", "Away_Goals_For_5", "Away_Goals_Against_5",
        "Points_5_Diff", "GD_5_Diff",
    ]
    venue_c = ["Home_Venue_Points_5", "Home_Venue_GD_5", "Away_Venue_Points_5", "Away_Venue_GD_5"]
    rest_c = ["Home_Rest_Days", "Away_Rest_Days", "Rest_Days_Diff"]
    ablation_sets = {
        "Full 19 features": FEATURE_COLS,
        "Drop Elo (15 cols)": form_c + venue_c + rest_c,
        "Drop Venue (15 cols)": elo_c + form_c + rest_c,
        "Drop Global Form (11 cols)": elo_c + venue_c + rest_c,
        "Drop Rest Days (16 cols)": elo_c + form_c + venue_c,
        "Elo Only (4 cols)": elo_c,
    }
    roll_seasons = [f"{y}/{y + 1}" for y in range(2018, 2024)]
    roll_probs = {k: [] for k in ablation_sets}
    roll_dummy, roll_y = [], []
    for s_eval in roll_seasons:
        y0 = int(s_eval.split("/")[0])
        tr_sub = merged[merged["Season"].isin([f"{y}/{y + 1}" for y in range(2015, y0)])]
        ev_sub = merged[merged["Season"] == s_eval]
        roll_y.append(ev_sub["FTR"].to_numpy())
        dm = DummyClassifier(strategy="prior").fit(tr_sub[FEATURE_COLS], tr_sub["FTR"])
        roll_dummy.append(get_probs_adh(dm, ev_sub[FEATURE_COLS]))
        for label, cols in ablation_sets.items():
            mdl = Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
                ("clf", LogisticRegression(C=0.05, max_iter=1000, random_state=42)),
            ]).fit(tr_sub[cols], tr_sub["FTR"])
            roll_probs[label].append(get_probs_adh(mdl, ev_sub[cols]))
    ry = np.concatenate(roll_y)
    ll_full = per_match_logloss(ry, np.vstack(roll_probs["Full 19 features"]))
    ll_dm = per_match_logloss(ry, np.vstack(roll_dummy))
    print("\n=== 8. ROLLING-ORIGIN ABLATION (2018/19-2023/24, n=2280) ===")
    for label, plist in roll_probs.items():
        pa = np.vstack(plist)
        ll_cur = per_match_logloss(ry, pa)
        ref_ll = ll_dm if label == "Elo Only (4 cols)" else ll_full
        diff, lo, hi = paired_bootstrap_ci(ll_cur, ref_ll)
        print(f"  {label:26s} | Rolling LL={np.mean(ll_cur):.4f} | delta={diff:+.4f} [{lo:+.4f}; {hi:+.4f}]")


if __name__ == "__main__":
    main()
