# Daily Solana Research Formula

[![Make.fun](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/himiiiuuu/solana-research-formula-01/rank.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![Reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/himiiiuuu/solana-research-formula-01/reward.svg)](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f)

A practical AI workflow formula for automating daily Solana market research and alerting: a 06:00 UTC loop that pulls price, on-chain, TVL and sentiment data from named sources (Birdeye, Helius, Dune, LunarCrush, CoinGecko), scores signals with real thresholds (z-score, volume >2.5x 30d average, TVL change >5%, whale inflow >$1M), routes severity-tagged Telegram alerts with 6-hour dedup and quiet hours, and fails safely and loudly (retry 3x, then PagerDuty, $5/day cost cap).

Run: `python3 main.py` — writes the 598-character formula to `/output/entry.txt`.

Entry for [The Daily Solana Research Formula on make.fun](https://make.fun/c/u-cukimbekk-the-daily-solana-research-formula-6210d10f).
