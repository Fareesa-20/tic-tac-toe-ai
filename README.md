# Tic-Tac-Toe AI

An interactive Tic-Tac-Toe web app built with Python and Streamlit, where you can choose to play as **X** or **O** against a fast AI opponent and switch between multiple visual color themes.

## Features

- **Choose Your Side (X or O):** Play first as `X` or let the AI open the game when you pick `O`. Switching sides immediately starts a fresh round.
- **Fast AI Moves:** Uses Minimax with Alpha-Beta pruning, an instant opening move on an empty board, and `@st.cache_data` memoization so moves respond quickly.
- **Selectable Color Themes:** Switch between **Light Brown**, **Pastel Violet**, **Blue**, and **Green** from the sidebar.
- **Scoreboard & Round Controls:** Tracks **You**, **AI**, and **Draws** across rounds, with a **New Round** button to reset the board anytime.

## Project Structure

```text
tic-tac-toe-ai/
├── app.py              # Streamlit application, game logic, AI engine, and theme CSS
├── requirements.txt    # Python dependencies
└── README.md           # Project documentation
```

## Run Locally

1. Open the project folder in VS Code or your terminal:

```
cd tic-tac-toe-ai
```

2. Create and activate a virtual environment:

```
python -m venv .venv
```

- **Windows (PowerShell):**

```
.venv\Scripts\Activate.ps1
```

- **Windows (Command Prompt):**

```
.venv\Scripts\activate
```

- **macOS / Linux:**

```
source .venv/bin/activate
```

3. Install dependencies:

```
python -m pip install -r requirements.txt
```

4. Run the Streamlit app:

```
python -m streamlit run app.py
```

## Deploy on Streamlit Community Cloud

1. Push `app.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. Go to [share.streamlit.io](https://share.streamlit.io) and sign in with your GitHub account.
3. Click **Create app**, choose your repository and branch, set **Main file path** to `app.py`, and click **Deploy**.
