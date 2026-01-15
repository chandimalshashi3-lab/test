import streamlit as st

st.set_page_config(page_title="Cricket Review & Analysis", layout="wide")

st.title("Cricket Match Review, Player Review & Analysis Tool")
st.write(
    "Capture match highlights, review player performances, and generate quick insights."
)

st.sidebar.header("Match Details")
team_a = st.sidebar.text_input("Team A", "Team A")
team_b = st.sidebar.text_input("Team B", "Team B")
match_date = st.sidebar.date_input("Match Date")
venue = st.sidebar.text_input("Venue", "Home Ground")
format_type = st.sidebar.selectbox("Format", ["T20", "ODI", "Test"])

col1, col2 = st.columns(2)
with col1:
    team_a_runs = st.number_input(f"{team_a} Runs", min_value=0, step=1)
    team_a_overs = st.number_input(f"{team_a} Overs", min_value=0.0, step=0.1)
with col2:
    team_b_runs = st.number_input(f"{team_b} Runs", min_value=0, step=1)
    team_b_overs = st.number_input(f"{team_b} Overs", min_value=0.0, step=0.1)

st.subheader("Match Review")
summary = st.text_area(
    "Match Summary",
    "Add a concise match review: turning points, momentum shifts, and result.",
    height=140,
)
key_moments = st.text_area(
    "Key Moments",
    "e.g., 12th over wicket burst, 18-run final over chase, injury impact",
    height=120,
)

st.subheader("Player Review")
player_rows = st.data_editor(
    [
        {
            "Player": "Player 1",
            "Team": team_a,
            "Runs": 0,
            "Balls": 0,
            "Wickets": 0,
            "Overs": 0.0,
            "Notes": "",
        },
        {
            "Player": "Player 2",
            "Team": team_b,
            "Runs": 0,
            "Balls": 0,
            "Wickets": 0,
            "Overs": 0.0,
            "Notes": "",
        },
    ],
    num_rows="dynamic",
    use_container_width=True,
)

st.subheader("Analysis Tools")
analysis_col1, analysis_col2, analysis_col3 = st.columns(3)

with analysis_col1:
    st.metric("Team A Run Rate", "-" if team_a_overs == 0 else f"{team_a_runs / team_a_overs:.2f}")
    st.metric("Team B Run Rate", "-" if team_b_overs == 0 else f"{team_b_runs / team_b_overs:.2f}")

with analysis_col2:
    run_diff = team_a_runs - team_b_runs
    st.metric("Run Differential", f"{run_diff:+d}")
    overs_diff = team_a_overs - team_b_overs
    st.metric("Overs Differential", f"{overs_diff:+.1f}")

with analysis_col3:
    total_runs = team_a_runs + team_b_runs
    st.metric("Total Runs", total_runs)
    st.metric("Format", format_type)

st.divider()

st.subheader("Insight Summary")
if player_rows:
    best_batter = max(player_rows, key=lambda row: row.get("Runs", 0))
    best_bowler = max(player_rows, key=lambda row: row.get("Wickets", 0))

    batter_name = best_batter.get("Player", "-")
    batter_runs = best_batter.get("Runs", 0)
    bowler_name = best_bowler.get("Player", "-")
    bowler_wickets = best_bowler.get("Wickets", 0)

    st.write(
        f"**Top Scorer:** {batter_name} ({batter_runs} runs)"
    )
    st.write(
        f"**Best Bowling Figure:** {bowler_name} ({bowler_wickets} wickets)"
    )
else:
    st.info("Add player rows to generate insights.")

st.subheader("Review Export")
export_block = f"""
Match: {team_a} vs {team_b} ({format_type})
Date: {match_date}
Venue: {venue}

Score: {team_a} {team_a_runs}/{team_a_overs} overs
Score: {team_b} {team_b_runs}/{team_b_overs} overs

Summary:
{summary}

Key Moments:
{key_moments}
"""

st.text_area("Copy-ready Review", export_block, height=240)
