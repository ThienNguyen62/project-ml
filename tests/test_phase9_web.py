from pathlib import Path
from datetime import timedelta

import joblib
import pandas as pd
import pytest

from src.features import FEATURE_COLS, build_features

ROOT = Path(__file__).resolve().parents[1]
# Web tests require the existing Streamlit dependency.
from streamlit.testing.v1 import AppTest


@pytest.fixture(scope='module')
def bundle():
    return joblib.load(ROOT / 'models' / 'champion_logistic_regression.joblib')


def open_app():
    app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=30).run()
    assert not app.exception
    assert len(app.selectbox) >= 2 and len(app.date_input) >= 1
    return app


def submit(app, home, away, day):
    app.selectbox[0].set_value(home)
    app.selectbox[1].set_value(away)
    app.date_input[0].set_value(pd.Timestamp(day).date())
    app.button[0].click().run()
    assert not app.exception
    return app


def test_web_same_team_is_rejected(bundle):
    app = open_app()
    team = app.selectbox[0].options[0]
    day = pd.Timestamp(bundle['train_end']).date() + timedelta(days=1)
    submit(app, team, team, day)
    assert any('hai đội khác nhau' in e.value.lower() for e in app.error)
    assert len(app.metric) == 0


def test_web_missing_history_is_rejected(bundle):
    history = bundle['match_history'].copy()
    first_seen = pd.concat([
        history[['Date', 'HomeTeam']].rename(columns={'HomeTeam': 'Team'}),
        history[['Date', 'AwayTeam']].rename(columns={'AwayTeam': 'Team'}),
    ]).groupby('Team').Date.min()
    cutoff = pd.Timestamp(bundle['train_end'])
    new_teams = first_seen[first_seen > cutoff]
    assert not new_teams.empty, 'No new club to test in this dataset'
    team = new_teams.index[0]
    day = new_teams.loc[team]
    other = first_seen[first_seen < day].index[0]
    app = submit(open_app(), team, other, day)
    assert any('chưa có lịch sử' in w.value.lower() for w in app.warning)
    assert len(app.metric) == 0


def test_web_matches_batch_prediction(bundle):
    # A historical fixture well inside a season, not a season-opening fixture.
    table = build_features(bundle['match_history'])
    rows = table[table.Date.between('2025-01-01', '2025-03-01')]
    row = rows.dropna(subset=FEATURE_COLS).iloc[0]
    X = pd.DataFrame([row[FEATURE_COLS].to_dict()], columns=FEATURE_COLS)
    model = bundle['model']
    expected = dict(zip(model.classes_, model.predict_proba(X)[0]))
    app = submit(open_app(), row.HomeTeam, row.AwayTeam, row.Date)
    observed = {metric.label: metric.value for metric in app.metric}
    assert observed[f'{row.HomeTeam} thắng'] == f"{expected['H']:.1%}"
    assert observed['Hòa'] == f"{expected['D']:.1%}"
    assert observed[f'{row.AwayTeam} thắng'] == f"{expected['A']:.1%}"
def test_web_runs_without_legacy_model(monkeypatch):
    from pathlib import Path
    from streamlit.testing.v1 import AppTest

    original_exists = Path.exists

    def patched_exists(self):
        if self.name == "model.joblib":
            return False
        return original_exists(self)

    monkeypatch.setattr(Path, "exists", patched_exists)

    root = Path(__file__).resolve().parents[1]
    app = AppTest.from_file(str(root / "app.py"))
    app.run(timeout=60)

    assert len(app.exception) == 0
    assert len(app.selectbox) >= 2

def test_web_handles_missing_both_models(monkeypatch):
    from pathlib import Path
    from streamlit.testing.v1 import AppTest

    original_exists = Path.exists

    def patched_exists(self):
        if self.name in {
            "model.joblib",
            "champion_logistic_regression.joblib",
        }:
            return False

        return original_exists(self)

    monkeypatch.setattr(Path, "exists", patched_exists)

    root = Path(__file__).resolve().parents[1]
    app = AppTest.from_file(str(root / "app.py"))
    app.run(timeout=60)

    assert len(app.exception) == 0
    assert len(app.selectbox) == 0
    assert any(
        "huấn luyện" in message.value
        for message in app.info
    )


def test_web_falls_back_to_legacy_model(monkeypatch):
    from pathlib import Path
    from streamlit.testing.v1 import AppTest

    original_exists = Path.exists

    def patched_exists(self):
        if self.name == "champion_logistic_regression.joblib":
            return False

        return original_exists(self)

    monkeypatch.setattr(Path, "exists", patched_exists)

    root = Path(__file__).resolve().parents[1]
    app = AppTest.from_file(str(root / "app.py"))
    app.run(timeout=60)

    assert len(app.exception) == 0
    assert len(app.selectbox) >= 2

    app.button[0].click().run(timeout=60)

    assert len(app.exception) == 0
    assert len(app.metric) == 3