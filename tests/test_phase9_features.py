import numpy as np
import pandas as pd
import pytest

from src.features import FEATURE_COLS, build_features, features, recent_stats

COLUMNS = ['Season', 'Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR']


def matches(rows):
    return pd.DataFrame(rows, columns=COLUMNS)


def assert_features_equal(left, right):
    np.testing.assert_allclose(
        [left[name] for name in FEATURE_COLS],
        [right[name] for name in FEATURE_COLS],
        rtol=0, atol=1e-9, equal_nan=True,
    )


def test_recent_stats_uses_only_last_five():
    history = [(3, 99, 99)] + [(3, 2, 0), (1, 1, 1), (0, 0, 2),
                               (3, 1, 0), (3, 3, 1)]
    np.testing.assert_allclose(recent_stats(history), [2, 1.4, 0.8])


def test_recent_stats_empty_history():
    assert np.isnan(recent_stats([])).all()


@pytest.fixture
def history():
    return matches([
        ('2023/2024', '2023-08-11', 'A', 'B', 2, 0, 'H'),
        ('2023/2024', '2023-08-18', 'B', 'A', 1, 1, 'D'),
        ('2023/2024', '2023-08-25', 'A', 'B', 0, 1, 'A'),
        ('2023/2024', '2023-09-01', 'B', 'A', 3, 0, 'H'),
    ])


def test_known_form_and_rest(history):
    row = features(history, 'A', 'B', '2023-08-25')
    assert list(row) == FEATURE_COLS
    assert len(row) == 19
    assert row['Home_Points_5'] == pytest.approx(2.0)
    assert row['Away_Points_5'] == pytest.approx(0.5)
    assert row['Home_Goals_For_5'] == pytest.approx(1.5)
    assert row['Away_Goals_For_5'] == pytest.approx(0.5)
    assert row['Home_Venue_Points_5'] == pytest.approx(3.0)
    assert row['Away_Venue_Points_5'] == pytest.approx(0.0)
    assert row['Home_Rest_Days'] == row['Away_Rest_Days'] == 7
    assert row['Points_5_Diff'] == pytest.approx(1.5)
    assert row['Rest_Days_Diff'] == 0


def test_inference_ignores_current_and_future_results(history):
    changed = history.copy()
    mask = changed['Date'] >= '2023-08-25'
    changed.loc[mask, ['FTHG', 'FTAG', 'FTR']] = [9, 0, 'H']
    original = features(history, 'A', 'B', '2023-08-25')
    updated = features(changed, 'A', 'B', '2023-08-25')
    assert_features_equal(original, updated)


def test_batch_does_not_leak_same_day():
    # Deliberately artificial: team A appears twice on one date to stress batch updates.
    df = matches([
        ('2023/2024', '2023-08-11', 'A', 'B', 2, 0, 'H'),
        ('2023/2024', '2023-08-18', 'A', 'B', 1, 1, 'D'),
        ('2023/2024', '2023-08-18', 'A', 'C', 0, 1, 'A'),
    ])
    table = build_features(df)
    day = table[table.Date.eq(pd.Timestamp('2023-08-18'))]
    assert len(day) == 2
    assert day.Home_Points_5.tolist() == [3.0, 3.0]
    assert day.Home_Elo.nunique() == 1


def test_batch_and_inference_match_within_season(history):
    row = build_features(history).iloc[2]
    actual = features(history, row.HomeTeam, row.AwayTeam, row.Date)
    assert_features_equal(row, actual)


def test_missing_history_raises_clear_error(history):
    with pytest.raises(ValueError, match='Chưa có lịch sử'):
        features(history, 'NewTeam', 'A', '2023-08-25')


def test_rest_days_are_capped(history):
    row = features(history, 'A', 'B', '2023-12-01')
    assert row['Home_Rest_Days'] == row['Away_Rest_Days'] == 30


def test_batch_and_inference_match_on_first_day_of_new_season():
    # Regression test: first fixture in a new season must use the same Elo
    # reversion in training and in inference.
    df = matches([
        ('2023/2024', '2024-05-19', 'A', 'B', 3, 0, 'H'),
        ('2024/2025', '2024-08-16', 'A', 'B', 0, 0, 'D'),
    ])
    row = build_features(df).iloc[1]
    actual = features(df, row.HomeTeam, row.AwayTeam, row.Date)
    assert_features_equal(row, actual)
def test_elo_reversion_for_unseen_new_season_fixture():
    df = matches([
        ("2023/2024", "2024-05-19", "A", "B", 3, 0, "H"),
    ])

    old = features(df, "A", "B", "2024-05-20")
    new = features(df, "A", "B", "2024-08-16")

    for name in ["Home_Elo", "Away_Elo"]:
        expected = 0.75 * old[name] + 0.25 * 1500.0

        np.testing.assert_allclose(
            new[name],
            expected,
            rtol=0,
            atol=1e-9
        )

def test_elo_reversion_is_not_applied_twice():
    df = matches([
        ("2023/2024", "2024-05-19", "A", "B", 3, 0, "H"),
        ("2024/2025", "2024-08-16", "A", "B", 2, 1, "H"),
        ("2024/2025", "2024-08-23", "B", "A", 1, 1, "D"),
    ])

    row = build_features(df).iloc[2]

    actual = features(
        df, row.HomeTeam, row.AwayTeam, row.Date
    )

    assert_features_equal(row, actual)

def test_season_transition_does_not_leak_future_results():
    df = matches([
        ("2023/2024", "2024-05-19", "A", "B", 3, 0, "H"),
        ("2024/2025", "2024-08-16", "A", "B", 2, 1, "H"),
        ("2024/2025", "2024-08-23", "B", "A", 1, 1, "D"),
    ])

    day = "2024-08-16"

    original = features(df, "A", "B", day)
    modified = df.copy()
    mask = pd.to_datetime(modified["Date"]) >= pd.Timestamp(day)
    modified.loc[mask, "FTHG"] = 0
    modified.loc[mask, "FTAG"] = 10
    modified.loc[mask, "FTR"] = "A"

    actual = features(modified, "A", "B", day)

    assert_features_equal(original, actual)