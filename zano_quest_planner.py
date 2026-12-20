#!/usr/bin/env python3
"""Zano Quest XP payout estimator + onboarding fee planner.

Estimates your share of a Zano Quest season pool and the native ZANO
needed for the on-chain onboarding steps. No wallet, no keys, no network.
"""
import argparse

# On-chain onboarding steps: (name, XP, approx ZANO cost incl. 0.01 fee)
ONCHAIN_STEPS = [
    ("Register alias", 300, 0.11),
    ("First transaction", 200, 0.02),      # 0.01 sent + 0.01 fee
    ("Mint confidential asset", 450, 0.01),
    ("Zano Trade offer", 450, 0.02),       # small trade + 0.01 fee
]
QUIZ_XP = 950          # remaining onboarding quizzes
COMPLETION_BONUS = 1000

def payout(my_xp, total_pool_xp, pool_zano=500.0, zano_price=None):
    if total_pool_xp <= 0:
        raise ValueError("total_pool_xp must be positive")
    share = my_xp / total_pool_xp
    zano = pool_zano * share
    usd = zano * zano_price if zano_price else None
    return share, zano, usd

def scenarios(my_xp, pool_zano=500.0, zano_price=2.0):
    for total in (250_000, 500_000, 1_000_000, 2_000_000, 4_000_000):
        share, zano, usd = payout(my_xp, total, pool_zano, zano_price)
        print(f"  total {total:>9,} XP -> {share*100:.3f}%  {zano:.3f} ZANO  (~${usd:.2f})")

def fee_plan(buffer=0.5):
    total_xp = sum(xp for _, xp, _ in ONCHAIN_STEPS)
    total_cost = sum(c for _, _, c in ONCHAIN_STEPS)
    print("On-chain onboarding steps:")
    for name, xp, cost in ONCHAIN_STEPS:
        print(f"  {name:<26} {xp:>4} XP   ~{cost:.2f} ZANO")
    print(f"  {'Quizzes (free)':<26} {QUIZ_XP:>4} XP")
    print(f"  {'Completion bonus':<26} {COMPLETION_BONUS:>4} XP")
    print(f"Total still earnable: {total_xp + QUIZ_XP + COMPLETION_BONUS:,} XP")
    print(f"Approx ZANO needed: {total_cost:.2f} (+{buffer} buffer = {total_cost+buffer:.2f}; 1-2 ZANO is plenty)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--my-xp", type=int, default=800)
    ap.add_argument("--pool-zano", type=float, default=500.0)
    ap.add_argument("--price", type=float, default=2.0, help="ZANO price in USD")
    args = ap.parse_args()
    print(f"Payout scenarios for {args.my_xp:,} XP in a {args.pool_zano:g} ZANO pool:")
    scenarios(args.my_xp, args.pool_zano, args.price)
    print()
    fee_plan()
