import streamlit as st
import random

st.title("🪨📄✂️ Rock, Paper, Scissors")

# 1. Setup the memory bank for scores (so they don't reset on click)
if "player_score" not in st.session_state:
    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.tie_score = 0
    st.session_state.result_msg = ""
    st.session_state.result_type = "info"
    st.session_state.game_over = False
winning_score = 5

# 2. Display the live Scoreboard
st.write(f"### Scoreboard")
st.write(f"**Player:** {st.session_state.player_score} | **Computer:** {st.session_state.computer_score} | **Ties:** {st.session_state.tie_score}")
st.write("---")
if st.session_state.result_msg != "":
    if st.session_state.result_type == "warning":
        st.warning(st.session_state.result_msg)
    elif st.session_state.result_type == "success":
        st.success(st.session_state.result_msg)
    else:
        st.error(st.session_state.result_msg)

if not st.session_state.game_over:
    choices = ["rock", "scissors", "paper"]
    col1, col2, col3 = st.columns(3)
    player_choice = ""
    computer_choice = ""

    if col1.button("🪨 Rock", use_container_width=True):
        player_choice = "rock"
        computer_choice = random.choice(choices)

    if col2.button("📄 Paper", use_container_width=True):
        player_choice = "paper"
        computer_choice = random.choice(choices)

    if col3.button("✂️ Scissors", use_container_width=True):
        player_choice = "scissors"
        computer_choice = random.choice(choices)
    if player_choice != "":
        base_text = f"You Chose **{player_choice.upper()}** | Computer chose: **{computer_choice.upper()}**"

        if player_choice == computer_choice:
            st.session_state.result_msg = f"{base_text}  \n\n🤝 IT'S a tie!!"
            st.session_state.result_type = "warning"
            st.session_state.tie_score += 1
        elif (player_choice == "rock" and computer_choice == "scissors") or \
             (player_choice == "paper" and computer_choice == "rock") or \
             (player_choice == "scissors" and computer_choice == "paper"):
            st.session_state.result_msg = f"{base_text}  \n\n🎉 YAY !! you win this round"
            st.session_state.result_type = "success"
            st.session_state.player_score += 1
        else:
            st.session_state.result_msg = f"{base_text}  \n\n💻 Computer wins this round"
            st.session_state.result_type = "error"
            st.session_state.computer_score += 1
        if st.session_state.player_score == winning_score:
            st.session_state.game_over = True
            st.session_state.result_msg = f"you beat the computer {winning_score}-- {st.session_state.computer_score}"
            st.session_state.result_type = "success"
        elif st.session_state.computer_score == winning_score:
            st.session_state.game_over = True
            st.session_state.result_msg = f"computer beats you: {winning_score}-- {st.session_state.player_score}"
            st.session_state.result_type = "error"
        st.rerun()
else:
    if st.button("🔄 Play Again / Restart Match", type="primary", use_container_width=True):
        st.session_state.player_score = 0
        st.session_state.computer_score = 0
        st.session_state.tie_score = 0
        st.session_state.result_msg = "Game restarted! Make your first move."
        st.session_state.result_type = "info"
        st.session_state.game_over = False
        st.rerun()
