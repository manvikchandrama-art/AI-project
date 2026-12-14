
import random
import streamlit as st

# ROCK PAPER SCISSORS - AI GAME

choices = ["rock", "paper", "scissors"]

emojis = {
    "rock": "🪨",
    "paper": "📄",
    "scissors": "✂️"
}


# Initialise game
def initialise_game():

    st.session_state.rps_player_score = 0
    st.session_state.rps_ai_score = 0
    st.session_state.rps_draw_score = 0

    st.session_state.rps_history = []

    st.session_state.rps_last_player = None
    st.session_state.rps_last_ai = None
    st.session_state.rps_last_result = None


# AI predicts player's next move
def ai_move():

    player_history = st.session_state.rps_history

    if len(player_history) < 2:
        return random.choice(choices)

    move_counts = {
        move: player_history.count(move)
        for move in choices
    }

    predicted_move = max(
        move_counts,
        key=move_counts.get
    )

    counter_moves = {
        "rock": "paper",
        "paper": "scissors",
        "scissors": "rock"
    }

    return counter_moves[predicted_move]


# Decide winner
def check_winner(player, ai):

    if player == ai:
        return "draw"

    winning_combinations = {
        "rock": "scissors",
        "paper": "rock",
        "scissors": "paper"
    }

    if winning_combinations[player] == ai:
        return "player"

    return "ai"


# Play one round
def play_round(player):

    ai = ai_move()

    result = check_winner(player, ai)

    if result == "player":
        st.session_state.rps_player_score += 1

    elif result == "ai":
        st.session_state.rps_ai_score += 1

    else:
        st.session_state.rps_draw_score += 1

    # Store player's move for future AI predictions
    st.session_state.rps_history.append(player)

    st.session_state.rps_last_player = player
    st.session_state.rps_last_ai = ai
    st.session_state.rps_last_result = result


# Main game interface
def render_game():

    if "rps_player_score" not in st.session_state:
        initialise_game()

    st.title("ROCK PAPER SCISSORS")

    st.caption("AI EDITION | PLAYER VS COMPUTER")

    st.markdown("---")

    st.write("### ARCADE SCOREBOARD")

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "PLAYER WINS",
        st.session_state.rps_player_score
    )

    col2.metric(
        "AI WINS",
        st.session_state.rps_ai_score
    )

    col3.metric(
        "DRAWS",
        st.session_state.rps_draw_score
    )

    st.markdown("---")

    st.subheader("MAKE YOUR MOVE!")

    st.write("Choose Rock, Paper or Scissors.")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("🪨 ROCK", use_container_width=True):
            play_round("rock")
            st.rerun()

    with col2:
        if st.button("📄 PAPER", use_container_width=True):
            play_round("paper")
            st.rerun()

    with col3:
        if st.button("✂️ SCISSORS", use_container_width=True):
            play_round("scissors")
            st.rerun()

    st.markdown("---")

    # Display previous round
    player = st.session_state.rps_last_player
    ai = st.session_state.rps_last_ai
    result = st.session_state.rps_last_result

    if player is not None:

        st.subheader("ROUND RESULTS")

        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### YOU")
            st.markdown(f"# {emojis[player]}")
            st.write(player.upper())

        with col2:
            st.markdown("### AI")
            st.markdown(f"# {emojis[ai]}")
            st.write(ai.upper())

        if result == "player":
            st.success("YOU WIN THIS ROUND!")

        elif result == "ai":
            st.error("AI WINS THIS ROUND!")

        else:
            st.info("IT'S A DRAW!")

    else:
        st.info("WAITING FOR YOUR FIRST MOVE...")

    st.markdown("---")

    # Display AI information
    st.subheader("AI OPPONENT")

    st.write(
        "The AI studies your previous moves "
        "and tries to predict your next choice."
    )

    st.write(
        f"Total moves recorded: "
        f"{len(st.session_state.rps_history)}"
    )

    # Reset game
    if st.button("RESET GAME", use_container_width=True):
        initialise_game()
        st.rerun()
