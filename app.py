import math
import random
import streamlit as st

st.set_page_config(
    page_title="Tic-Tac-Toe",
    page_icon="🎮",
    layout="centered",
)

THEMES = {
    "Light Brown": {
        "app_bg": "#FAF5EE",
        "sidebar_bg": "#EFE4D6",
        "sidebar_border": "#D8C5AE",
        "text": "#2B1E14",
        "muted": "#664E38",
        "empty_bg": "#EFE5D5",
        "empty_hover": "#E2D2B8",
        "empty_border": "#C9B496",
        "filled_bg": "#F7E6CA",
        "filled_border": "#C99E63",
        "x_color": "#C92A2A",
        "o_color": "#1C3FAA",
        "banner_bg": "#EFE5D5",
        "banner_border": "#A67C52",
        "btn_bg": "#DEC7AA",
        "btn_hover": "#CFAF88",
    },
    "Pastel Violet": {
        "app_bg": "#FAF5EE",
        "sidebar_bg": "#EFE5DC",
        "sidebar_border": "#DECDBE",
        "text": "#2A1F38",
        "muted": "#5E4C75",
        "empty_bg": "#F1E8F8",
        "empty_hover": "#E2D2F2",
        "empty_border": "#C5AEE0",
        "filled_bg": "#E5D4F7",
        "filled_border": "#9D79C9",
        "x_color": "#B8255A",
        "o_color": "#2B3A9E",
        "banner_bg": "#F1E8F8",
        "banner_border": "#9D79C9",
        "btn_bg": "#DAC6F2",
        "btn_hover": "#C7ADE8",
    },
    "Blue": {
        "app_bg": "#F4F8FC",
        "sidebar_bg": "#E3EEF8",
        "sidebar_border": "#C5D9EC",
        "text": "#162A45",
        "muted": "#3E5D85",
        "empty_bg": "#E7F0FA",
        "empty_hover": "#D2E3F7",
        "empty_border": "#A8C5E8",
        "filled_bg": "#D5E8FC",
        "filled_border": "#4C82C4",
        "x_color": "#C92A2A",
        "o_color": "#16469E",
        "banner_bg": "#E7F0FA",
        "banner_border": "#4C82C4",
        "btn_bg": "#C7DDF5",
        "btn_hover": "#B0CEEF",
    },
    "Green": {
        "app_bg": "#F4F9F5",
        "sidebar_bg": "#E3EFE6",
        "sidebar_border": "#C2D8C7",
        "text": "#183020",
        "muted": "#3F634A",
        "empty_bg": "#E7F2EA",
        "empty_hover": "#D1E6D7",
        "empty_border": "#A3C9AE",
        "filled_bg": "#D4EEDB",
        "filled_border": "#458A5B",
        "x_color": "#C92A2A",
        "o_color": "#1B633B",
        "banner_bg": "#E7F2EA",
        "banner_border": "#458A5B",
        "btn_bg": "#C4E2CC",
        "btn_hover": "#AED5B9",
    },
}

EMPTY = " "
WIN_LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def check_winner(board):
    for a, b, c in WIN_LINES:
        if board[a] != EMPTY and board[a] == board[b] == board[c]:
            return board[a]
    if EMPTY not in board:
        return "DRAW"
    return None


@st.cache_data(show_spinner=False)
def solve_board(board_tuple, ai_mark, human_mark, is_ai_turn, depth, alpha, beta):
    winner = check_winner(board_tuple)
    if winner == ai_mark:
        return 10 - depth, None
    if winner == human_mark:
        return -10 + depth, None
    if winner == "DRAW":
        return 0, None

    board_list = list(board_tuple)
    best_move = None

    if is_ai_turn:
        best_score = -math.inf
        for i in range(9):
            if board_list[i] == EMPTY:
                board_list[i] = ai_mark
                score, _ = solve_board(
                    tuple(board_list), ai_mark, human_mark, False, depth + 1, alpha, beta
                )
                board_list[i] = EMPTY
                if score > best_score:
                    best_score = score
                    best_move = i
                alpha = max(alpha, best_score)
                if beta <= alpha:
                    break
        return best_score, best_move
    else:
        best_score = math.inf
        for i in range(9):
            if board_list[i] == EMPTY:
                board_list[i] = human_mark
                score, _ = solve_board(
                    tuple(board_list), ai_mark, human_mark, True, depth + 1, alpha, beta
                )
                board_list[i] = EMPTY
                if score < best_score:
                    best_score = score
                    best_move = i
                beta = min(beta, best_score)
                if beta <= alpha:
                    break
        return best_score, best_move


def get_ai_move(board, ai_mark, human_mark):
    if all(cell == EMPTY for cell in board):
        return random.choice([0, 2, 4, 6, 8])
    _, move = solve_board(
        tuple(board), ai_mark, human_mark, True, 0, -math.inf, math.inf
    )
    return move


def start_new_game(human_mark):
    ai_mark = "O" if human_mark == "X" else "X"
    board = [EMPTY] * 9
    if ai_mark == "X":
        first_move = get_ai_move(board, ai_mark, human_mark)
        if first_move is not None:
            board[first_move] = ai_mark
    st.session_state.board = board
    st.session_state.game_counted = False


def apply_style(t, board):
    # Build per-button color rules so X and O are always vivid and readable
    mark_css_rules = []
    for idx, val in enumerate(board):
        sel = f'button[data-testid="stBaseButton-secondary"][kind="secondary"]'
        # Target each button by matching its aria-label / key via nth-of-type in columns
        if val == "X":
            mark_css_rules.append(
                f"""
                .st-key-cell_{idx} button,
                .st-key-cell_{idx} button:disabled {{
                    background-color: {t["filled_bg"]} !important;
                    border: 2px solid {t["filled_border"]} !important;
                    opacity: 1 !important;
                }}
                .st-key-cell_{idx} button *,
                .st-key-cell_{idx} button:disabled * {{
                    color: {t["x_color"]} !important;
                    font-size: 2.4rem !important;
                    font-weight: 800 !important;
                    opacity: 1 !important;
                }}
                """
            )
        elif val == "O":
            mark_css_rules.append(
                f"""
                .st-key-cell_{idx} button,
                .st-key-cell_{idx} button:disabled {{
                    background-color: {t["filled_bg"]} !important;
                    border: 2px solid {t["filled_border"]} !important;
                    opacity: 1 !important;
                }}
                .st-key-cell_{idx} button *,
                .st-key-cell_{idx} button:disabled * {{
                    color: {t["o_color"]} !important;
                    font-size: 2.4rem !important;
                    font-weight: 800 !important;
                    opacity: 1 !important;
                }}
                """
            )
        else:
            mark_css_rules.append(
                f"""
                .st-key-cell_{idx} button {{
                    background-color: {t["empty_bg"]} !important;
                    border: 2px solid {t["empty_border"]} !important;
                    opacity: 1 !important;
                }}
                .st-key-cell_{idx} button:hover:not(:disabled) {{
                    background-color: {t["empty_hover"]} !important;
                    border-color: {t["filled_border"]} !important;
                }}
                .st-key-cell_{idx} button *,
                .st-key-cell_{idx} button:disabled * {{
                    color: {t["muted"]} !important;
                    font-size: 1.5rem !important;
                    font-weight: 600 !important;
                    opacity: 0.45 !important;
                }}
                """
            )

    per_cell_css = "\n".join(mark_css_rules)

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {t["app_bg"]};
            color: {t["text"]};
        }}
        section[data-testid="stSidebar"] {{
            background-color: {t["sidebar_bg"]};
            border-right: 1px solid {t["sidebar_border"]};
        }}
        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] span {{
            color: {t["text"]} !important;
        }}
        div[role="radiogroup"] label p {{
            color: {t["text"]} !important;
            font-weight: 500 !important;
        }}
        [data-testid="stMetricLabel"] {{
            color: {t["muted"]} !important;
            font-weight: 600 !important;
        }}
        [data-testid="stMetricValue"] {{
            color: {t["text"]} !important;
            font-weight: 700 !important;
        }}

        /* Board grid buttons */
        [class*="st-key-cell_"] button {{
            height: 102px !important;
            border-radius: 14px !important;
            box-shadow: 0 2px 6px rgba(0, 0, 0, 0.06) !important;
            transition: transform 0.1s ease, background-color 0.14s ease !important;
        }}
        [class*="st-key-cell_"] button:hover:not(:disabled) {{
            transform: translateY(-2px);
        }}

        {per_cell_css}

        /* Sidebar New Round button */
        section[data-testid="stSidebar"] .stButton > button {{
            background-color: {t["btn_bg"]} !important;
            border: 1px solid {t["sidebar_border"]} !important;
            border-radius: 10px !important;
            height: 42px !important;
        }}
        section[data-testid="stSidebar"] .stButton > button * {{
            color: {t["text"]} !important;
            font-size: 0.96rem !important;
            font-weight: 700 !important;
            opacity: 1 !important;
        }}
        section[data-testid="stSidebar"] .stButton > button:hover {{
            background-color: {t["btn_hover"]} !important;
        }}

        .turn-banner {{
            text-align: center;
            font-size: 1.6rem;
            font-weight: 700;
            color: {t["text"]};
            background-color: {t["banner_bg"]};
            border-left: 5px solid {t["banner_border"]};
            border-radius: 10px;
            padding: 10px 16px;
            margin-top: 16px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


if "theme_name" not in st.session_state:
    st.session_state.theme_name = "Light Brown"
if "human_mark" not in st.session_state:
    st.session_state.human_mark = "X"
if "board" not in st.session_state:
    st.session_state.board = [EMPTY] * 9
if "scores" not in st.session_state:
    st.session_state.scores = {"You": 0, "AI": 0, "Draws": 0}
if "game_counted" not in st.session_state:
    st.session_state.game_counted = False

with st.sidebar:
    st.header("🎨 Look & Feel")
    picked_theme = st.selectbox(
        "Theme",
        list(THEMES.keys()),
        index=list(THEMES.keys()).index(st.session_state.theme_name),
    )
    if picked_theme != st.session_state.theme_name:
        st.session_state.theme_name = picked_theme
        st.rerun()

    st.divider()
    st.header("🎮 Your Side")
    human_mark = st.session_state.human_mark
    chosen_side = st.radio(
        "Play as",
        ["X (Goes first)", "O (Goes second)"],
        index=0 if human_mark == "X" else 1,
    )
    new_mark = "X" if chosen_side.startswith("X") else "O"
    if new_mark != human_mark:
        st.session_state.human_mark = new_mark
        start_new_game(new_mark)
        st.rerun()

    st.divider()
    st.subheader("🏆 Score")
    c1, c2, c3 = st.columns(3)
    c1.metric("You", st.session_state.scores["You"])
    c2.metric("AI", st.session_state.scores["AI"])
    c3.metric("Draws", st.session_state.scores["Draws"])

    if st.button("🔄 New Round", use_container_width=True):
        start_new_game(st.session_state.human_mark)
        st.rerun()

theme = THEMES[st.session_state.theme_name]
apply_style(theme, st.session_state.board)

human_mark = st.session_state.human_mark
ai_mark = "O" if human_mark == "X" else "X"
winner = check_winner(st.session_state.board)

if winner == human_mark:
    if not st.session_state.game_counted:
        st.session_state.scores["You"] += 1
        st.session_state.game_counted = True
    status_text = "🎉 You Win!"
elif winner == ai_mark:
    if not st.session_state.game_counted:
        st.session_state.scores["AI"] += 1
        st.session_state.game_counted = True
    status_text = "🤖 AI Wins!"
elif winner == "DRAW":
    if not st.session_state.game_counted:
        st.session_state.scores["Draws"] += 1
        st.session_state.game_counted = True
    status_text = "🤝 It's a Draw!"
else:
    status_text = f"{human_mark}'s Turn!"

st.title("🎮 Tic-Tac-Toe")

for row in range(3):
    cols = st.columns(3)
    for col in range(3):
        idx = row * 3 + col
        cell = st.session_state.board[idx]
        disabled = cell != EMPTY or winner is not None
        label = "X" if cell == "X" else ("O" if cell == "O" else "+")

        with cols[col]:
            if st.button(label, key=f"cell_{idx}", disabled=disabled, use_container_width=True):
                st.session_state.board[idx] = human_mark
                if check_winner(st.session_state.board) is None:
                    ai_move = get_ai_move(st.session_state.board, ai_mark, human_mark)
                    if ai_move is not None:
                        st.session_state.board[ai_move] = ai_mark
                st.rerun()

st.markdown(f'<div class="turn-banner">{status_text}</div>', unsafe_allow_html=True)