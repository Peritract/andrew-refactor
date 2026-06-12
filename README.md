# Score Card

This project manages the leaderboard for a hypothetical online game, *Mercator III: Rise to Rome*.

## Set up

- Run `sqlite3 scores.sqlite < setup.sql` to create the initial database
- Create a `.env` file with the following keys:
    - `API_PORT`
    - `GAME_KEY`
- Create a new virtual environment and install all required libraries
    - `python3 -m venv .venv`
    - `source .venv/bin/activate`
    - `pip install -r requirements.txt`

## Development

- `python3 main.py` to run the API
