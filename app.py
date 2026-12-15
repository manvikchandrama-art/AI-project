
import streamlit as st
from games.number_battle import render_game as render_number_battle
from games.tic_tac_toe import render_game
from games.rock_paper_scissors import render_game as render_rps
from games.car_racing import render_game as render_car_racing
st.set_page_config(
    page_title="PIXEL ARCADE",
    page_icon="👾",
    layout="wide"
)

st.title("👾 PIXEL ARCADE")

st.caption("INSERT COIN. CHOOSE YOUR GAME. BEAT THE AI.")

st.sidebar.title("ARCADE MENU")

selected_game = st.sidebar.selectbox(
    "SELECT YOUR GAME",
    [
        "Home",
        "Tic-Tac-Toe",
        "Rock Paper Scissors",
        "Number Battle",
        "Car Racing",
    ]
)

if selected_game == "Home":

    st.header("WELCOME TO THE ARCADE!")

    st.write("Choose a game from the menu to start playing.")

    st.info("YOUR NEXT CHALLENGE AWAITS!")

elif selected_game == "Tic-Tac-Toe":

    render_game()

elif selected_game == "Rock Paper Scissors":

    render_rps()

elif selected_game == "Number Battle":

    render_number_battle()
    
elif selected_game == "Car Racing":
    
    render_car_racing()

else:

    st.header(selected_game)

    st.info("COMING SOON!")

