from pathlib import Path

import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
PROCESSED = ROOT / 'data' / 'processed'
CORE = ['Date', 'HomeTeam', 'AwayTeam', 'FTHG', 'FTAG', 'FTR']
KEY = ['Date', 'HomeTeam', 'AwayTeam']
SEASONS = list(range(2014, 2026))


@pytest.mark.parametrize('year', SEASONS)
def test_clean_season(year):
    path = PROCESSED / f'epl_{year}_{year + 1}.csv'
    df = pd.read_csv(path)
    assert len(df) == 380
    assert set(CORE) <= set(df.columns)
    assert not df[CORE].isna().any().any()
    assert df['Date'].str.fullmatch(r'\d{4}-\d{2}-\d{2}').all()
    dates = pd.to_datetime(df['Date'], format='%Y-%m-%d', errors='raise')
    # The COVID-interrupted 2019/20 season ended on 2020-07-26.
    end = '2020-07-31' if year == 2019 else f'{year + 1}-06-30'
    assert dates.between(f'{year}-07-01', end).all()
    assert not df.duplicated(KEY).any()
    for col in ('HomeTeam', 'AwayTeam'):
        assert df[col].str.strip().ne('').all()
        assert df[col].eq(df[col].str.strip()).all()
    assert df['HomeTeam'].ne(df['AwayTeam']).all()
    for col in ('FTHG', 'FTAG'):
        goals = pd.to_numeric(df[col], errors='raise')
        assert goals.ge(0).all() and goals.mod(1).eq(0).all()
    expected = ['H' if h > a else 'A' if h < a else 'D'
                for h, a in zip(df.FTHG, df.FTAG)]
    assert df.FTR.tolist() == expected


def test_all_clean_seasons():
    paths = sorted(PROCESSED.glob('epl_*.csv'))
    assert {p.name for p in paths} == {
        f'epl_{year}_{year + 1}.csv' for year in SEASONS
    }
    frames = [pd.read_csv(p, usecols=CORE) for p in paths]
    all_matches = pd.concat(frames, ignore_index=True)
    assert len(all_matches) == 4560
    assert not all_matches.duplicated(KEY).any()
    assert set(all_matches.FTR) == {'H', 'D', 'A'}
