
import random
import streamlit as st


# NUMBER BATTLE - PLAYER VS AI

DIFFICULTIES = {
    "Easy": {"minimum": 1, "maximum": 20, "attempts": 10},
    "Medium": {"minimum": 1, "maximum": 100, "attempts": 8},
    "Hard": {"minimum": 1, "maximum": 500, "attempts": 7}
}


# Start a new round
def new_round(difficulty):

    settings = DIFFICULTIES[difficulty]

    st.session_state.nb_secret = random.randint(
        settings["minimum"],
        settings["maximum"]
    )

    st.session_state.nb_attempts_left = settings["attempts"]
    st.session_state.nb_max_attempts = settings["attempts"]
    st.session_state.nb_guesses = []
    st.session_state.nb_result = None
    st.session_state.nb_hint = "THE AI HAS PICKED A SECRET NUMBER!"


# Initialise game
def initialise_game():

    st.session_state.nb_wins = 0
    st.session_state.nb_losses = 0
    st.session_state.nb_points = 0

    st.session_state.number_difficulty = "Medium"
    st.session_state.nb_active_difficulty = "Medium"

    new_round("Medium")


# Process player's guess
def check_guess(guess):

    secret = st.session_state.nb_secret

    if guess in st.session_state.nb_guesses:
        st.session_state.nb_hint = "YOU ALREADY TRIED THAT NUMBER!"
        return

    st.session_state.nb_guesses.append(guess)
    st.session_state.nb_attempts_left -= 1

    if guess == secret:

        st.session_state.nb_result = "won"
        st.session_state.nb_wins += 1

        # More points for fewer attempts
        points = (
            100
            + st.session_state.nb_attempts_left * 20
        )

        if st.session_state.nb_active_difficulty == "Medium":
            points += 50

        elif st.session_state.nb_active_difficulty == "Hard":
            points += 100

        st.session_state.nb_points += points
        st.session_state.nb_round_points = points

        st.session_state.nb_hint = (
            f"CORRECT! YOU EARNED {points} POINTS!"
        )

    elif st.session_state.nb_attempts_left == 0:

        st.session_state.nb_result = "lost"
        st.session_state.nb_losses += 1

        st.session_state.nb_hint = (
            f"GAME OVER! THE AI'S NUMBER WAS {secret}."
        )

    elif guess < secret:

        st.session_state.nb_hint = "TOO LOW! TRY A HIGHER NUMBER."

    else:

        st.session_state.nb_hint = "TOO HIGH! TRY A LOWER NUMBER."


# Main game interface
def render_game():

    # Initialise session
    if "nb_secret" not in st.session_state:
        initialise_game()

    st.title("🔢 NUMBER BATTLE")

    st.caption("PLAYER VS AI | GUESS THE SECRET NUMBER")

    st.markdown("---")

    # Difficulty selection
    difficulty = st.selectbox(
        "SELECT DIFFICULTY",
        ["Easy", "Medium", "Hard"],
        key="number_difficulty"
    )

    # Reset round if difficulty changes
    if difficulty != st.session_state.nb_active_difficulty:

        st.session_state.nb_active_difficulty = difficulty
        new_round(difficulty)

        st.rerun()

    settings = DIFFICULTIES[difficulty]

    minimum = settings["minimum"]
    maximum = settings["maximum"]

    st.markdown("---")

    # Scoreboard
    st.subheader("ARCADE SCOREBOARD")

    col1, col2, col3 = st.columns(3)

    col1.metric("WINS", st.session_state.nb_wins)
    col2.metric("LOSSES", st.session_state.nb_losses)
    col3.metric("TOTAL POINTS", st.session_state.nb_points)

    st.markdown("---")

    # Game instructions
    st.subheader("THE AI HAS CHOSEN A NUMBER!")

    st.write(
        f"Guess a number between **{minimum} and {maximum}**."
    )

    st.write(
        f"Attempts remaining: "
        f"**{st.session_state.nb_attempts_left}**"
    )

    # Guess input
    with st.form("number_battle_form"):

        guess = st.number_input(
            "ENTER YOUR GUESS",
            min_value=minimum,
            max_value=maximum,
            value=minimum,
            step=1
        )

        submitted = st.form_submit_button(
            "LOCK IN GUESS",
            use_container_width=True,
            disabled=st.session_state.nb_result is not None
        )

        if submitted:

            check_guess(int(guess))
            st.rerun()

    st.markdown("---")

    # AI feedback
    st.subheader("🤖 AI OPPONENT")

    result = st.session_state.nb_result

    if result == "won":
        st.success(st.session_state.nb_hint)

    elif result == "lost":
        st.error(st.session_state.nb_hint)

    else:
        st.info(st.session_state.nb_hint)

    # Previous guesses
    st.subheader("YOUR PREVIOUS GUESSES")

    if st.session_state.nb_guesses:

        st.write(
            " → ".join(
                str(g) for g in st.session_state.nb_guesses
            )
        )

    else:
        st.caption("No guesses yet. Make your first move!")

    # Game result
    if result == "won":

        st.balloons()
        st.success("YOU DEFEATED THE AI!")

    elif result == "lost":

        st.warning("THE AI BEAT YOU THIS TIME!")

    # New round
    if st.button("START NEW ROUND", use_container_width=True):

        new_round(difficulty)
        st.rerun()

    # Reset scoreboard
    if st.button("RESET SCOREBOARD", use_container_width=True):

        st.session_state.nb_wins = 0
        st.session_state.nb_losses = 0
        st.session_state.nb_points = 0

        new_round(difficulty)
        st.rerun()
