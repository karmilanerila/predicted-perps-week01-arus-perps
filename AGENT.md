# Agent notes

- Entrypoint: `main.py` (Python 3.13, stdlib only).
- Strategy code: `python/bot.py`.
- `PREDICTED.json` at repo root binds the fresh predicted.gg agent
  `arus-perps-week` to this entry (bind-by-receipt).
- Bot state (order sequence, split guard) persists in
  `BOT_STATE_PATH` (default `bot-state.json`, gitignored).
