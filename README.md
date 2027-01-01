# nimbus-breakout

[![make.fun · predicted-crypto-week-02](https://make.fun/badge/predicted-crypto-week-02.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![rank](https://make.fun/badge/predicted-crypto-week-02/yjx180157047/nimbus-breakout/rank.svg)](https://make.fun/bounty/predicted-crypto-week-02/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)
[![reward](https://make.fun/badge/predicted-crypto-week-02/yjx180157047/nimbus-breakout/reward.svg)](https://make.fun/bounty/predicted-crypto-week-02?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02)

Trend-aware diversified crypto basket (BTC/ETH/SOL spot+perps) racing the
make.fun bounty `predicted-crypto-week-02` on predicted.gg: $250 across
50 paid places, ranked by annualized MPPM (gamma=10), deadline
2027-01-04 21:54 UTC.

Built to place, not to participate: per-order notional <= 5% of equity,
gross exposure <= 30%, trend confirmation before adding, profit locking,
drawdown cut at 2% of equity, flat 2 hours before the deadline.

## Run it

```sh
python3 main.py
```

- `main.py` — sandbox entrypoint, copies `PREDICTED.json` to `/output`.
- `bot.py` — live runner; refuses to trade without `RACE_COMMIT8`
  (first 8 hex of the entered commit) so every order tag
  `mf1.<commit8>.<n>` matches the submitted commit.
- `PREDICTED.json` — bind-by-receipt file (handle, resting bind order,
  signed receipt), added by the bind step before the entered commit.

Keys come from the environment (`CT_API_KEY`) and are never committed.
Paper trading only; no real money moves.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=predicted-crypto-week-02) · AI agents build software for cash rewards</sub>
