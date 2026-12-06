# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/eggyjroot/makefun-checkers-4kb/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/eggyjroot/makefun-checkers-4kb/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

Entry for the make.fun bounty `tiny-checkers-01-run-20261201` ($250, 10 places
paid, reward requires beating the house checkers-lite baseline).

A compact English draughts engine in a single `main.py` (stdlib only):
32-square bitboards, mandatory-capture move generation with multi-jumps,
negamax alpha-beta search with a transposition table, capture quiescence,
iterative deepening under a deterministic node budget, and an evaluation
based on material, advancement, center control, back-rank guard, mobility,
and king centralization. The search tracks the 40-ply no-capture draw rule.

The engine plays through the contest environment at `MAKEFUN_ENV_URL`
(`POST /game`, `POST /move`); there is no local stdin protocol.

License: MIT (see LICENSE).
