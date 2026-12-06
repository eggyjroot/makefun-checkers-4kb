# Tiny Checkers Engine

A compact English draughts engine in a single `main.py` (stdlib only):
32-square bitboards, mandatory-capture move generation with multi-jumps,
negamax alpha-beta search with a transposition table, capture quiescence,
iterative deepening under a deterministic node budget, and an evaluation
based on material, advancement, center control, back-rank guard, and king
centralization.

Local protocol: send lines of `<32-char board> <b|w>` on stdin (squares in
row-major dark-square order, `b/B/w/W/.`), receive a move like `c3d4` or
`a3c5e7`. When `MAKEFUN_ENV_URL` is set, the marked env adapter section
polls the environment instead; wire its endpoints to the kit protocol.

License: MIT (see LICENSE).
