from itertools import groupby
from operator import attrgetter

import pandas as pd
import numpy as np

COLUMNS = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]

FEATURE_COLS = [
    "Home_Points_5",
    "Home_Goals_For_5",
    "Home_Goals_Against_5",
    "Away_Points_5",
    "Away_Goals_For_5",
    "Away_Goals_Against_5",
    "Home_Venue_Points_5",
    "Home_Venue_GD_5",
    "Away_Venue_Points_5",
    "Away_Venue_GD_5",
    "Home_Elo",
    "Away_Elo",
    "Elo_Diff",
    "Elo_Home_Exp",
    "Points_5_Diff",
    "GD_5_Diff",
    "Home_Rest_Days",
    "Away_Rest_Days",
    "Rest_Days_Diff",
]


def recent_stats(history_list, window=5):
    if not history_list:
        return np.nan, np.nan, np.nan
    sub = history_list[-window:]
    return (
        float(np.mean([item[0] for item in sub])),
        float(np.mean([item[1] for item in sub])),
        float(np.mean([item[2] for item in sub])),
    )


def _prepare_matches(matches_df):
    matches = matches_df.copy()
    matches["Date"] = pd.to_datetime(matches["Date"])
    if "Season" not in matches.columns:
        matches["Season"] = matches["Date"].map(
            lambda value: f"{value.year}/{value.year + 1}"
            if value.month >= 8
            else f"{value.year - 1}/{value.year}"
        )
    return matches.sort_values(["Date", "HomeTeam", "AwayTeam"]).reset_index(drop=True)


def build_features(matches_df, k_elo=20.0, home_adv=65.0, season_reversion=0.25, window=5):
    matches_df = _prepare_matches(matches_df)
    elo, history, home_hist, away_hist, last_date = {}, {}, {}, {}, {}
    records = []
    prev_season = None

    for (season, day), day_games in matches_df.groupby(["Season", "Date"], sort=True):
        if prev_season is not None and season != prev_season:
            for team in list(elo.keys()):
                elo[team] = (1.0 - season_reversion) * elo[team] + season_reversion * 1500.0
        prev_season = season

        day_updates = []
        for row in day_games.itertuples():
            home, away = row.HomeTeam, row.AwayTeam
            home_elo = elo.get(home, 1500.0)
            away_elo = elo.get(away, 1500.0)

            h_pts5, h_gf5, h_ga5 = recent_stats(history.get(home, []), window)
            a_pts5, a_gf5, a_ga5 = recent_stats(history.get(away, []), window)
            hv_pts5, hv_gf5, hv_ga5 = recent_stats(home_hist.get(home, []), window)
            av_pts5, av_gf5, av_ga5 = recent_stats(away_hist.get(away, []), window)
            home_rest = float(min((day - last_date[home]).days, 30)) if home in last_date else np.nan
            away_rest = float(min((day - last_date[away]).days, 30)) if away in last_date else np.nan
            elo_home_exp = 1.0 / (
                1.0 + 10.0 ** ((away_elo - (home_elo + home_adv)) / 400.0)
            )

            records.append({
                "Season": season,
                "Date": day,
                "HomeTeam": home,
                "AwayTeam": away,
                "FTR": row.FTR,
                "Home_Points_5": h_pts5,
                "Home_Goals_For_5": h_gf5,
                "Home_Goals_Against_5": h_ga5,
                "Away_Points_5": a_pts5,
                "Away_Goals_For_5": a_gf5,
                "Away_Goals_Against_5": a_ga5,
                "Home_Venue_Points_5": hv_pts5,
                "Home_Venue_GD_5": hv_gf5 - hv_ga5 if pd.notna(hv_gf5) else np.nan,
                "Away_Venue_Points_5": av_pts5,
                "Away_Venue_GD_5": av_gf5 - av_ga5 if pd.notna(av_gf5) else np.nan,
                "Home_Elo": home_elo,
                "Away_Elo": away_elo,
                "Elo_Diff": home_elo - away_elo,
                "Elo_Home_Exp": elo_home_exp,
                "Points_5_Diff": h_pts5 - a_pts5 if pd.notna(h_pts5) and pd.notna(a_pts5) else np.nan,
                "GD_5_Diff": (h_gf5 - h_ga5) - (a_gf5 - a_ga5)
                if pd.notna(h_gf5) and pd.notna(a_gf5) else np.nan,
                "Home_Rest_Days": home_rest,
                "Away_Rest_Days": away_rest,
                "Rest_Days_Diff": home_rest - away_rest
                if pd.notna(home_rest) and pd.notna(away_rest) else np.nan,
            })
            day_updates.append(
                (home, away, row.FTHG, row.FTAG, row.FTR, home_elo, away_elo, elo_home_exp)
            )

        for home, away, home_goals, away_goals, result, home_elo, away_elo, elo_home_exp in day_updates:
            home_points = 3 if result == "H" else (1 if result == "D" else 0)
            away_points = 3 if result == "A" else (1 if result == "D" else 0)
            actual_home_score = 1.0 if result == "H" else (0.5 if result == "D" else 0.0)
            goal_diff = abs(home_goals - away_goals)
            multiplier = np.log(goal_diff + 1.0) if goal_diff >= 2 else 1.0
            delta = k_elo * multiplier * (actual_home_score - elo_home_exp)
            elo[home] = home_elo + delta
            elo[away] = away_elo - delta
            history.setdefault(home, []).append((home_points, home_goals, away_goals))
            history.setdefault(away, []).append((away_points, away_goals, home_goals))
            home_hist.setdefault(home, []).append((home_points, home_goals, away_goals))
            away_hist.setdefault(away, []).append((away_points, away_goals, home_goals))
            last_date[home] = day
            last_date[away] = day

    return pd.DataFrame(records)


def features(matches, home, away, day, k_elo=20.0, home_adv=65.0, season_reversion=0.25):
    matches = _prepare_matches(matches)
    day = pd.Timestamp(day)
    earlier = matches[matches["Date"] < day]

    elo, history, home_hist, away_hist, last_date = {}, {}, {}, {}, {}
    prev_season = None
    # Avoid creating a DataFrame and a tuple type for every match day.
    ordered = earlier.sort_values(["Season", "Date", "HomeTeam", "AwayTeam"])
    rows = ordered.itertuples(index=False)
    for (season, match_day), day_games in groupby(rows, attrgetter("Season", "Date")):
        if prev_season is not None and season != prev_season:
            for team in list(elo.keys()):
                elo[team] = (1.0 - season_reversion) * elo[team] + season_reversion * 1500.0
        prev_season = season

        day_updates = []
        for row in day_games:
            h, a = row.HomeTeam, row.AwayTeam
            h_elo = elo.get(h, 1500.0)
            a_elo = elo.get(a, 1500.0)
            exp_h = 1.0 / (1.0 + 10.0 ** ((a_elo - (h_elo + home_adv)) / 400.0))
            day_updates.append((h, a, row.FTHG, row.FTAG, row.FTR, h_elo, a_elo, exp_h))

        for h, a, h_goals, a_goals, result, h_elo, a_elo, exp_h in day_updates:
            h_points = 3 if result == "H" else (1 if result == "D" else 0)
            a_points = 3 if result == "A" else (1 if result == "D" else 0)
            actual_h = 1.0 if result == "H" else (0.5 if result == "D" else 0.0)
            goal_diff = abs(h_goals - a_goals)
            multiplier = np.log(goal_diff + 1.0) if goal_diff >= 2 else 1.0
            delta = k_elo * multiplier * (actual_h - exp_h)
            elo[h] = h_elo + delta
            elo[a] = a_elo - delta
            history.setdefault(h, []).append((h_points, h_goals, a_goals))
            history.setdefault(a, []).append((a_points, a_goals, h_goals))
            home_hist.setdefault(h, []).append((h_points, h_goals, a_goals))
            away_hist.setdefault(a, []).append((a_points, a_goals, h_goals))
            last_date[h] = match_day
            last_date[a] = match_day
    # Apply Elo reversion when predicting the first day of a new season.
    target_matches = matches[matches["Date"] == day]

    if not target_matches.empty:
        target_season = target_matches["Season"].iloc[0]
    else:
        start_year = day.year if day.month >= 8 else day.year - 1
        target_season = f"{start_year}/{start_year + 1}"

    if prev_season is not None and target_season != prev_season:
        for team in elo:
            elo[team] = (
                (1.0 - season_reversion) * elo[team]
                + season_reversion * 1500.0
            )
    
    home_elo = elo.get(home, 1500.0)
    away_elo = elo.get(away, 1500.0)
    h_pts5, h_gf5, h_ga5 = recent_stats(history.get(home, []))
    a_pts5, a_gf5, a_ga5 = recent_stats(history.get(away, []))
    hv_pts5, hv_gf5, hv_ga5 = recent_stats(home_hist.get(home, []))
    av_pts5, av_gf5, av_ga5 = recent_stats(away_hist.get(away, []))
    home_rest = float(min((day - last_date[home]).days, 30)) if home in last_date else np.nan
    away_rest = float(min((day - last_date[away]).days, 30)) if away in last_date else np.nan
    elo_home_exp = 1.0 / (1.0 + 10.0 ** ((away_elo - (home_elo + home_adv)) / 400.0))

    result = {
        "Home_Points_5": h_pts5,
        "Home_Goals_For_5": h_gf5,
        "Home_Goals_Against_5": h_ga5,
        "Away_Points_5": a_pts5,
        "Away_Goals_For_5": a_gf5,
        "Away_Goals_Against_5": a_ga5,
        "Home_Venue_Points_5": hv_pts5,
        "Home_Venue_GD_5": hv_gf5 - hv_ga5 if pd.notna(hv_gf5) else np.nan,
        "Away_Venue_Points_5": av_pts5,
        "Away_Venue_GD_5": av_gf5 - av_ga5 if pd.notna(av_gf5) else np.nan,
        "Home_Elo": home_elo,
        "Away_Elo": away_elo,
        "Elo_Diff": home_elo - away_elo,
        "Elo_Home_Exp": elo_home_exp,
        "Points_5_Diff": h_pts5 - a_pts5 if pd.notna(h_pts5) and pd.notna(a_pts5) else np.nan,
        "GD_5_Diff": (h_gf5 - h_ga5) - (a_gf5 - a_ga5)
        if pd.notna(h_gf5) and pd.notna(a_gf5) else np.nan,
        "Home_Rest_Days": home_rest,
        "Away_Rest_Days": away_rest,
        "Rest_Days_Diff": home_rest - away_rest
        if pd.notna(home_rest) and pd.notna(away_rest) else np.nan,
    }
    if home not in last_date and away not in last_date:
        raise ValueError(f"Chưa có lịch sử trước ngày đã chọn cho {home} và {away}")
    if home not in last_date:
        raise ValueError(f"Chưa có lịch sử trước ngày đã chọn cho {home}")
    if away not in last_date:
        raise ValueError(f"Chưa có lịch sử trước ngày đã chọn cho {away}")
    return result


def training_table(matches):
    matches = _prepare_matches(matches)
    rows = []
    feature_table = build_features(matches)
    return feature_table


def team_elos(matches_df, k_elo=20.0, home_adv=65.0, season_reversion=0.25):
    matches_df = _prepare_matches(matches_df)
    elo = {}
    prev_season = None
    for (season, day), day_games in matches_df.groupby(["Season", "Date"], sort=True):
        if prev_season is not None and season != prev_season:
            for team in list(elo.keys()):
                elo[team] = (1.0 - season_reversion) * elo[team] + season_reversion * 1500.0
        prev_season = season

        day_updates = []
        for row in day_games.itertuples():
            home, away = row.HomeTeam, row.AwayTeam
            home_elo = elo.get(home, 1500.0)
            away_elo = elo.get(away, 1500.0)
            elo_home_exp = 1.0 / (
                1.0 + 10.0 ** ((away_elo - (home_elo + home_adv)) / 400.0)
            )
            day_updates.append((home, away, row.FTHG, row.FTAG, row.FTR, home_elo, away_elo, elo_home_exp))

        for home, away, home_goals, away_goals, result, home_elo, away_elo, elo_home_exp in day_updates:
            actual_home = 1.0 if result == "H" else (0.5 if result == "D" else 0.0)
            goal_diff = abs(home_goals - away_goals)
            multiplier = np.log(goal_diff + 1.0) if goal_diff >= 2 else 1.0
            delta = k_elo * multiplier * (actual_home - elo_home_exp)
            elo[home] = home_elo + delta
            elo[away] = away_elo - delta
    return elo
