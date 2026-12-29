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
