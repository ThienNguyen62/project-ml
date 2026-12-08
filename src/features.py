import pandas as pd

COLUMNS = ["Date", "HomeTeam", "AwayTeam", "FTHG", "FTAG", "FTR"]


def recent(matches, team, day):
    earlier = matches[matches.Date < pd.Timestamp(day)]
    played = earlier[(earlier.HomeTeam == team) | (earlier.AwayTeam == team)]
    return played.sort_values("Date").tail(5)


def features(matches, home, away, day):
    result = {}
    for prefix, team in [("Home", home), ("Away", away)]:
        games = recent(matches, team, day)
        if games.empty:
            raise ValueError(f"Chưa có lịch sử trước ngày đã chọn cho {team}")
        at_home = games.HomeTeam == team
        scored = games.FTHG.where(at_home, games.FTAG)
        conceded = games.FTAG.where(at_home, games.FTHG)
        points = 3 * (scored > conceded).astype(int) + (scored == conceded).astype(int)
        result[f"{prefix}_Points_5"] = points.mean()
        result[f"{prefix}_Goals_For_5"] = scored.mean()
        result[f"{prefix}_Goals_Against_5"] = conceded.mean()
    return result


def training_table(matches):
    rows = []
    for game in matches.sort_values("Date").itertuples():
        try:
            row = features(matches, game.HomeTeam, game.AwayTeam, game.Date)
        except ValueError:
            continue  # Cả hai đội cần có ít nhất một trận lịch sử.
        rows.append(dict(row, Date=game.Date, FTR=game.FTR))
    return pd.DataFrame(rows)
