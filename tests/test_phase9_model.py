from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import pytest

from src.features import FEATURE_COLS

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope='module')
def bundle():
    # Only load the team's own reviewed/trusted repository artifact.
    return joblib.load(ROOT / 'models' / 'champion_logistic_regression.joblib')


@pytest.fixture(scope='module')
def feature_table():
    return pd.read_csv(ROOT / 'data' / 'processed' / 'features_12_seasons.csv',
                       parse_dates=['Date'])


def test_split_is_chronological(feature_table, bundle):
    df = feature_table
    # Accept either 2015/2016 or 2015/16 in the CSV season representation.
    start_year = df.Season.astype(str).str[:4].astype(int)
    warm = df[start_year == 2014]
    train = df[start_year.between(2015, 2022)]
    val = df[start_year == 2023]
    test = df[start_year.between(2024, 2025)]
    assert [len(x) for x in (warm, train, val, test)] == [380, 3040, 380, 760]
    assert warm.Date.max() < train.Date.min()
    assert train.Date.max() < val.Date.min()
    assert val.Date.max() < test.Date.min()
    assert pd.Timestamp(bundle['train_end']) == val.Date.max()
    assert bundle['train_rows'] == 3420 and bundle['test_rows'] == 760


def test_pipeline_and_feature_contract(bundle):
    model = bundle['model']
    assert bundle['feature_names'] == FEATURE_COLS
    assert list(model.feature_names_in_) == FEATURE_COLS
    assert list(model.classes_) == bundle['classes']
    assert set(model.classes_) == {'H', 'D', 'A'}
    assert model.n_features_in_ == 19
    assert model.named_steps['imputer'].strategy == 'median'
    assert model.named_steps['clf'].C == pytest.approx(0.05)
    assert model.named_steps['clf'].class_weight is None


def test_preprocessing_fitted_on_train_and_validation_only(bundle, feature_table):
    year = feature_table.Season.astype(str).str[:4].astype(int)
    X = feature_table.loc[year.between(2015, 2023), FEATURE_COLS]
    model = bundle['model']
    imputer = model.named_steps['imputer']
    scaler = model.named_steps['scaler']
    expected = X.median().to_numpy()
    np.testing.assert_allclose(imputer.statistics_, expected, rtol=0, atol=1e-8)
    filled = X.fillna(X.median()).to_numpy()
    np.testing.assert_allclose(scaler.mean_, filled.mean(axis=0), rtol=0, atol=1e-8)
    np.testing.assert_allclose(scaler.var_, filled.var(axis=0), rtol=1e-10, atol=1e-8)


def test_probabilities_on_all_760_test_rows(bundle, feature_table):
    year = feature_table.Season.astype(str).str[:4].astype(int)
    X = feature_table.loc[year.between(2024, 2025), FEATURE_COLS]
    probabilities = bundle['model'].predict_proba(X)
    assert probabilities.shape == (760, 3)
    assert np.isfinite(probabilities).all()
    assert ((probabilities >= 0) & (probabilities <= 1)).all()
    np.testing.assert_allclose(probabilities.sum(axis=1), 1, rtol=0, atol=1e-10)
