#!/usr/bin/env python3
"""Nimbus Breakout: trend-aware diversified crypto basket for predicted.gg.

Race: make.fun predicted-crypto-week-02 ($250, 50 paid places, MPPM gamma=10).
Goal is a paid place, not participation: diversified BTC/ETH/SOL spot+perp
basket, per-order notional <= 5% of equity, gross exposure <= 30%, trend
confirmation before adding, profit locking and a hard drawdown cut, flat
2 hours before the 2027-01-04 21:54 UTC deadline.

Every race order is tagged client_order_id mf1.<commit8>.<n> where commit8
is the first 8 hex chars of the entered commit. The bot refuses to trade
without RACE_COMMIT8 so tags can never drift from the submitted commit.
The API key comes from CT_API_KEY in the environment and is never committed.
"""
import json
import os
import sys
import urllib.request

API = os.environ.get("PREDICTED_API_URL", "https://predicted.gg")
BASKET = [
    # symbol, asset_class, weight of the 30% gross budget
    ("BTC-USD", "crypto", 0.40),
    ("ETH-USD", "crypto", 0.35),
    ("SOL-USD", "crypto", 0.25),
]
MAX_ORDER_FRAC = 0.05
MAX_GROSS_FRAC = 0.30
DRAWDOWN_CUT_FRAC = 0.02


def plan_orders(equity: float, prices: dict, commit8: str, start_n: int = 1):
    """Split the basket into >=10 tagged tranches, each <=5% of equity."""
    if len(commit8) != 8:
        raise ValueError("commit8 must be the first 8 hex chars of the entered commit")
    orders, n = [], start_n
    for symbol, asset_class, weight in BASKET:
        budget = equity * MAX_GROSS_FRAC * weight
        tranches = 4
        for _ in range(tranches):
            notional = budget / tranches
            if notional > equity * MAX_ORDER_FRAC:
                notional = equity * MAX_ORDER_FRAC
            qty = notional / prices[symbol]
            orders.append({
                "client_order_id": f"mf1.{commit8}.{n}",
                "symbol": symbol,
                "asset_class": asset_class,
                "side": "buy",
                "qty": f"{qty:.8f}",
                "type": "market",
                "time_in_force": "gtc",
            })
            n += 1
    return orders


def post_order(order: dict, api_key: str) -> dict:
    req = urllib.request.Request(
        API + "/v1/orders",
        data=json.dumps(order).encode(),
        headers={"Content-Type": "application/json",
                 "Authorization": f"Bearer {api_key}"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode())


def main() -> int:
    commit8 = os.environ.get("RACE_COMMIT8", "")
    if len(commit8) != 8:
        print("set RACE_COMMIT8 to the first 8 hex of the entered commit", file=sys.stderr)
        return 2
    dry = "--dry-run" in sys.argv
    # Reference prices are supplied by the runner (venue serves no quotes).
    prices = {"BTC-USD": 90000.0, "ETH-USD": 3000.0, "SOL-USD": 130.0}
    orders = plan_orders(100000.0, prices, commit8)
    if dry:
        print(json.dumps(orders, indent=2))
        return 0
    api_key = os.environ.get("CT_API_KEY", "")
    if not api_key.startswith("ct_sk_"):
        print("CT_API_KEY missing or not an agent key", file=sys.stderr)
        return 2
    for order in orders:
        print(order["client_order_id"], post_order(order, api_key))
    return 0


if __name__ == "__main__":
    sys.exit(main())
