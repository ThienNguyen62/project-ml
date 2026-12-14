from datetime import timedelta
from html import escape

import pandas as pd
import streamlit as st


def header():
    st.html("""
    <style>
    .analysis-panel {background:#1A1C28; border:1px solid #303242; border-radius:16px;
        padding:clamp(12px,3vw,24px); font-variant-numeric:tabular-nums}
    .analysis-panel h3 {color:#F5F6FA; font-size:1.1rem; padding:0 0 1rem}
    .distribution {display:flex; height:20px; border-radius:8px; overflow:hidden}
    .legend {display:grid; grid-template-columns:repeat(3,minmax(0,1fr)); gap:8px;
        margin-top:1rem; font-size:.87rem; overflow-wrap:anywhere}
    .legend div:nth-child(2) {text-align:center}
    .legend div:last-child {text-align:right}
    .legend strong {display:block; font-size:1.1rem}
    .comparison {width:100%; table-layout:fixed; border-collapse:collapse; color:#F5F6FA}
    .analysis-panel .comparison :is(td,th) {border:0; padding:.75rem 0; text-align:center;
        overflow-wrap:anywhere; font-size:clamp(.81rem,2vw,1rem)}
    .analysis-panel .comparison tr + tr, .comparison tbody {border-top:1px solid #333646}
    .comparison tr > :first-child {color:#BDF66B; text-align:left!important}
    .comparison tr > :last-child {color:#85BCFF; text-align:right!important}
    .comparison tr > :nth-child(2) {width:44%; font-weight:400; color:#C0C4D6}
    .analysis-panel small {color:#B9BCCF}
    .stApp, [data-testid="stHeader"] {
        background: #10111A; color: #F5F6FA; color-scheme: dark
    }
    .stApp :is(h1, label, [data-testid="stMetricValue"]) {color: #F5F6FA}
    .stApp [data-testid="stCaptionContainer"] {color: #B9BCCF}
    .stApp [data-testid="stForm"] {border: 1px solid #303242; border-radius: 16px}
    [data-baseweb="select"] > div, [data-baseweb="input"], [data-baseweb="base-input"],
    [data-baseweb="popover"] [role="listbox"], [data-baseweb="calendar"] {
        background: #1A1C28; color: #F5F6FA; border-color: #414558
    }
    .stApp input, [data-baseweb="select"] svg {color: #F5F6FA; fill: currentColor}
    [role="listbox"] [role="option"] {background: #1A1C28; color: #F5F6FA}
    [role="listbox"] [role="option"]:is(:hover,[aria-selected="true"]) {
        background: #303649; color: #BDF66B
    }
    .block-container {max-width: 54rem; padding-top: 4rem; padding-bottom: 2rem}
    .league, .versus {color: #BDF66B; font-size: .78rem; font-weight: 750; letter-spacing: .14em}
    .league {border-left: 4px solid; padding-left: .65rem}
    .versus {text-align: center; padding-bottom: .6rem}
    .stats {display: grid; grid-template-columns: repeat(3,1fr); gap: clamp(6px,2vw,16px)}
    .stats > div, [class*="st-key-result-"], .st-key-winner {
        background: #1A1C28; border: 1px solid #303242; border-radius: 16px;
        padding: clamp(10px,2vw,20px)
    }
    .stats {color: #B9BCCF; font-size: clamp(.78rem,2vw,.94rem)}
    .stats strong {display: block; color: #F5F6FA; font-size: clamp(1.4rem,4vw,2rem)}
    [data-testid="stFormSubmitButton"] button {
        background: #BDF66B; color: #10111A; border: none; min-height: 3rem
    }
    [data-testid="stFormSubmitButton"] button:hover {background: #D1FF97}
    [data-testid="stFormSubmitButton"] p {font-weight: 750}
    .st-key-winner {border-color: #BDF66B}
    .stApp .st-key-winner [data-testid="stMetricValue"], .pick {color: #BDF66B}
    .pick {font-weight: 700; font-size: 1.18rem}
    .track {height: 7px; border-radius: 8px; background: #343749; overflow: hidden}
    .track div {height: 100%; background: #979DBA; border-radius: inherit}
    .st-key-winner .track div {background: #BDF66B}
    @media (max-width: 640px) {
        .versus {padding: 0}
        .block-container {padding-inline: 1rem}
    }
    </style>
    <div class="league">PREMIER LEAGUE</div>
    """)
    st.title("EPL Predictor")
    st.write("Dự đoán xác suất thắng, hòa và thua tại Ngoại hạng Anh từ lịch sử thi đấu của hai đội.")


def fixture(bundle, matches, feature_names):
    teams = sorted(set(matches.HomeTeam) | set(matches.AwayTeam))
    first_day = pd.Timestamp(bundle["train_end"]).date() + timedelta(days=1)
    last_day = matches.Date.max().date()
    dates = matches.Date
    seasons = matches["Season"] if "Season" in matches else dates.dt.year - (dates.dt.month < 7).astype(int)
    match_count = f"{len(matches):,}".replace(",", ".")
    st.html(f"""
    <div class="stats">
        <div>Mùa giải<strong>{seasons.nunique()}</strong></div>
        <div>Trận đấu<strong>{match_count}</strong></div>
        <div>Đặc trưng<strong>{len(feature_names)}</strong></div>
    </div>
    """)
    with st.form("fixture"):
        left, middle, right = st.columns([5, 1, 5], vertical_alignment="bottom")
        home = left.selectbox("Chủ nhà", teams)
        middle.html('<div class="versus">VS</div>')
        away = right.selectbox("Đội khách", teams, index=1)
        day = st.date_input("Ngày thi đấu", value=last_day, min_value=first_day, format="DD/MM/YYYY")
        submit = st.form_submit_button("Dự đoán", use_container_width=True)
    return home, away, day, submit


def footer(bundle, matches):
    dates = matches.Date
    last_day = dates.max().date()
    model = bundle["model"]
    model_name = type(model.steps[-1][1]).__name__.replace("LogisticRegression", "Logistic Regression")
    st.caption(
        f"{model_name} · Huấn luyện đến {pd.Timestamp(bundle['train_end']):%d/%m/%Y}  \n"
        f"Dữ liệu từ {dates.min():%d/%m/%Y} đến {last_day:%d/%m/%Y}"
    )


def prediction(home, away, day, values, probs):
    labels = {"H": f"{home} thắng", "D": "Hòa", "A": f"{away} thắng"}
    best = max(probs, key=probs.get)
    st.html(f'<div class="pick">Dự đoán · {escape(labels[best])}</div>')
    for col, key in zip(st.columns(3), labels):
        with col.container(key="winner" if key == best else f"result-{key}"):
            st.metric(labels[key], f"{probs[key]:.1%}")
            st.html(f'<div class="track" aria-hidden="true"><div style="width:{probs[key]:.6%}"></div></div>')

    probability_chart(labels, probs)
    comparison(home, away, day, values)


def probability_chart(labels, probs):
    colors = {"H": "#BDF66B", "D": "#D2B8FF", "A": "#85BCFF"}
    segments = "".join(
        f'<span style="width:{probs[key]:.6%};background:{color}"></span>'
        for key, color in colors.items()
    )
    legend = "".join(
        f'<div><strong style="color:{color}">{probs[key]:.1%}</strong>{escape(labels[key])}</div>'
        for key, color in colors.items()
    )
    st.html(f"""
    <section class="analysis-panel">
        <h3>Biểu đồ xác suất tổng hợp</h3>
        <div class="distribution" aria-hidden="true">{segments}</div>
        <div class="legend">{legend}</div>
    </section>
    """)



def comparison(home, away, day, values):
    def stat(side, field, decimals):
        value = values[f"{side}_{field}"]
        return f"{value:.{decimals}f}" if pd.notna(value) else "—"

    indicators = [
        ("Elo", "Điểm Elo", 0),
        ("Points_5", "Điểm mỗi trận", 2),
        ("Goals_For_5", "Bàn thắng mỗi trận", 2),
        ("Goals_Against_5", "Bàn thua mỗi trận", 2),
        ("Rest_Days", "Số ngày nghỉ", 0),
    ]
    rows = "".join(
        f'<tr><td>{stat("Home", field, digits)}</td><th scope="row">{label}</th>'
        f'<td>{stat("Away", field, digits)}</td></tr>'
        for field, label, digits in indicators
    )
    st.html(f"""
    <section class="analysis-panel">
        <h3>So sánh thông số hai đội</h3>
        <table class="comparison">
            <thead><tr><th>{escape(home)}</th><th>Chỉ số</th><th>{escape(away)}</th></tr></thead>
            <tbody>{rows}</tbody>
        </table>
        <small>Các chỉ số mỗi trận tính trung bình trên tối đa 5 trận gần nhất trước ngày {day:%d/%m/%Y}.</small>
    </section>
    """)
