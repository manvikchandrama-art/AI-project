
import streamlit as st
import math


# TIC TAC TOE - HUMAN VS AI


# Check for winner
def check_winner(b):

    winning_patterns = [
        [0, 1, 2],
        [3, 4, 5],
        [6, 7, 8],
        [0, 3, 6],
        [1, 4, 7],
        [2, 5, 8],
        [0, 4, 8],
        [2, 4, 6]
    ]

    for pattern in winning_patterns:
        a, c, d = pattern

        if b[a] != " " and b[a] == b[c] == b[d]:
            return b[a]

    if " " not in b:
        return "Draw"

    return None


# Minimax algorithm
def minimax(b, is_maximizing):

    result = check_winner(b)

    if result == "O":
        return 10

    if result == "X":
        return -10

    if result == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if b[i] == " ":
                b[i] = "O"
                score = minimax(b, False)
                b[i] = " "

                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if b[i] == " ":
                b[i] = "X"
                score = minimax(b, True)
                b[i] = " "

                best_score = min(score, best_score)

        return best_score


# AI makes its move
def ai_move(b):

    best_score = -math.inf
    best_move = None

    for i in range(9):

        if b[i] == " ":

            b[i] = "O"
            score = minimax(b, False)
            b[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    return best_move


# Initialise game
def initialise_game():

    st.session_state.ttt_board = [" "] * 9
    st.session_state.ttt_result = None


# Update scoreboard
def update_score(result):

    if result == "X":
        st.session_state.player_score += 1

    elif result == "O":
        st.session_state.ai_score += 1

    elif result == "Draw":
        st.session_state.draw_score += 1


# Handle player move
def player_move(position):

    board = st.session_state.ttt_board

    if board[position] != " ":
        return

    if st.session_state.ttt_result is not None:
        return

    # Player plays X
    board[position] = "X"

    result = check_winner(board)

    if result:
        st.session_state.ttt_result = result
        update_score(result)
        return

    # AI plays O
    move = ai_move(board)

    if move is not None:
        board[move] = "O"

    result = check_winner(board)

    if result:
        st.session_state.ttt_result = result
        update_score(result)


# Main game interface
def render_game():

    # Initialise session variables
    if "ttt_board" not in st.session_state:
        initialise_game()

    if "player_score" not in st.session_state:
        st.session_state.player_score = 0

    if "ai_score" not in st.session_state:
        st.session_state.ai_score = 0

    if "draw_score" not in st.session_state:
        st.session_state.draw_score = 0

    # Game heading
    st.title("TIC TAC TOE")
    st.caption("PLAYER VS ARTIFICIAL INTELLIGENCE")

    st.markdown("---")

    st.write("**YOU PLAY AS X**")
    st.write("**AI PLAYS AS O**")

    # Scoreboard
    st.subheader("ARCADE SCOREBOARD")

    col1, col2, col3 = st.columns(3)

    col1.metric("PLAYER WINS", st.session_state.player_score)
    col2.metric("AI WINS", st.session_state.ai_score)
    col3.metric("DRAWS", st.session_state.draw_score)

    st.markdown("---")

    # Game result
    result = st.session_state.ttt_result

    if result == "X":
        st.success("CONGRATULATIONS! YOU WON!")

    elif result == "O":
        st.error("AI WINS! BETTER LUCK NEXT TIME!")

    elif result == "Draw":
        st.info("IT'S A DRAW!")

    else:
        st.write("CHOOSE YOUR POSITION TO MAKE A MOVE.")

    # Display game board
    board = st.session_state.ttt_board

    for row in range(3):

        columns = st.columns(3)

        for col in range(3):

            index = row * 3 + col

            symbol = board[index]

            # Show position number for empty cells
            label = symbol if symbol != " " else str(index + 1)

            with columns[col]:

                if st.button(
                    label,
                    key=f"ttt_position_{index}",
                    use_container_width=True,
                    disabled=(
                        symbol != " "
                        or st.session_state.ttt_result is not None
                    )
                ):

                    player_move(index)
                    st.rerun()

    st.markdown("---")

    # Restart game
    if st.button("PLAY AGAIN", use_container_width=True):

        initialise_game()
        st.rerun()

    if st.button("RESET SCOREBOARD", use_container_width=True):

        st.session_state.player_score = 0
        st.session_state.ai_score = 0
        st.session_state.draw_score = 0

        initialise_game()
        st.rerun()
