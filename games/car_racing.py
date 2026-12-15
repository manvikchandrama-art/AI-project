import streamlit as st
import random

def render_game():
    st.header("🏎️ CAR RACING")
    st.write("Choose your lane and avoid the AI opponent!")

    if "race_round" not in st.session_state:
        st.session_state.race_round = 1
        st.session_state.player_score = 0
        st.session_state.ai_score = 0
        st.session_state.race_over = False
        st.session_state.race_history = []

    st.write(f"### Round {st.session_state.race_round} / 5")

    st.write("🚗 Your car: Choose a lane")
    st.write("🚙 AI car: Random lane")

    cols = st.columns(3)

    for i, lane in enumerate(["LEFT", "MIDDLE", "RIGHT"]):
        with cols[i]:
            if st.button(lane, key=f"lane_{i}", disabled=st.session_state.race_over):
                ai_lane = random.randint(0, 2)
                st.session_state.race_history.append(
                    (lane, ["LEFT", "MIDDLE", "RIGHT"][ai_lane])
                )

                if i == ai_lane:
                    st.error("💥 CRASH! The AI blocked your lane!")
                    st.session_state.ai_score += 1
                    st.session_state.race_over = True
                elif st.session_state.race_round == 5:
                    st.success("🏆 YOU WON THE RACE!")
                    st.session_state.player_score += 1
                    st.session_state.race_over = True
                else:
                    st.success("Great driving! You avoided the AI.")
                    st.session_state.race_round += 1

                st.rerun()

    if st.session_state.race_history:
        st.subheader("Race history")
        for round_no, (player, ai) in enumerate(st.session_state.race_history, 1):
            st.write(f"Round {round_no}: 🚗 {player} | 🚙 {ai}")

    st.divider()
    st.subheader("🏆 SCOREBOARD")
    st.write(f"Player wins: {st.session_state.player_score}")
    st.write(f"AI wins: {st.session_state.ai_score}")

    if st.session_state.race_over:
        if st.button("Race Again"):
            st.session_state.race_round = 1
            st.session_state.race_over = False
            st.session_state.race_history = []
            st.rerun()

