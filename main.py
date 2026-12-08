"""Daily Solana Research Formula - writes the formula to /output/entry.txt."""
import os

FORMULA = (
    "DAILY SOL RESEARCH LOOP - 06:00 UTC cron. "
    "1) PULL: Birdeye price+volume, Helius RPC on-chain (new mints, whale wallets), "
    "Dune TVL, LunarCrush sentiment, CoinGecko market. "
    "2) SCORE: z-score 24h price vs 30d mean, volume >2.5x 30d avg, TVL change >5%, "
    "whale inflow >$1M. "
    "3) DECIDE: 2+ signals = WATCH; 3+ or whale+price = ACT. "
    "4) ALERT: Telegram bot, severity tags, dedup key signal+asset 6h, "
    "quiet hours 22:00-06:00 UTC except ACT. "
    "5) LOG: SQLite daily digest 18:00 UTC. "
    "Guardrails: Helius 100 req/min backoff, cache Birdeye 5 min, "
    "missing feed: retry 3x then PagerDuty 'FEED DOWN', cost cap $5/day."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORMULA)


if __name__ == "__main__":
    main()
