# Zano Quest Planner

A small, dependency-free Python tool for [Zano Quest](https://quest.zano.org) participants (@zano_project).

Zano Quest pays XP for learn-to-earn quizzes, on-chain onboarding tasks, content creation, and referrals. XP contributed to a season pool is paid out proportionally in native ZANO after the season closes — but the total pool XP isn't published, so your payout is a range, not a number. This tool makes that range explicit, and plans the small amount of native ZANO the on-chain steps need.

## Usage

```bash
python3 zano_quest_planner.py --my-xp 4150 --pool-zano 500 --price 2.0
```

Output: payout scenarios at several total-pool sizes, plus the on-chain fee plan.

## On-chain onboarding costs (approx.)

| Step | XP | ZANO |
|---|---|---|
| Register alias | 300 | ~0.11 |
| First transaction | 200 | ~0.02 |
| Mint confidential asset | 450 | ~0.01 |
| Zano Trade offer | 450 | ~0.02 |
| Remaining quizzes | 950 | free |
| Completion bonus | 1,000 | free |

Network fee is a flat 0.01 ZANO per transaction. 1–2 native ZANO covers everything with buffer. Note: native ZANO lives on its own chain — wrapped wZANO in an EVM wallet won't work for Quest tasks. Use the official Zano Mobile/desktop wallet from zano.org.

## Notes

- Multiple XP contributions per season are allowed (300 XP minimum each); contributed XP is locked.
- Estimates only — pool totals and prices move. Not financial advice.
- No wallet connection, no keys, no network calls. MIT licensed.
