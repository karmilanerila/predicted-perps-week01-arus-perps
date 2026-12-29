# Arus Perps Week

Live crypto perpetuals paper-trading bot for predicted.gg
(BTC/ETH/SOL `-PERP.HYPERLIQUID` contracts, `asset_class: "crypto"`).

Volatility-scaled 7-day momentum, gross cap 1.8x equity, per-order
slices at most 0.20x equity, UTC-day drawdown guard (-1.2% flatten
and halt) and gain lock (+1.5% flatten and halt), final flatten
before the deadline. Every race order is tagged
`mf1.<commit8>.<n>`. Paper trading only; no real money moves.

Run: set `CT_API_KEY` and `RACE_COMMIT8`, then `python3 main.py`.
Without credentials `main.py` copies `PREDICTED.json` to
`/output/PREDICTED.json` and exits 0 (grader smoke mode).

[![make.fun · predicted-perps-week-01](https://make.fun/badge/predicted-perps-week-01.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![rank](https://make.fun/badge/predicted-perps-week-01/karmilanerila/predicted-perps-week01-arus-perps/rank.svg)](https://make.fun/bounty/predicted-perps-week-01/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
[![reward](https://make.fun/badge/predicted-perps-week-01/karmilanerila/predicted-perps-week01-arus-perps/reward.svg)](https://make.fun/bounty/predicted-perps-week-01?utm_source=github&utm_medium=readme&utm_campaign=predicted-perps-week-01)
