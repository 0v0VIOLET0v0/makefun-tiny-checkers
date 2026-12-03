# tiny-checkers

English draughts engine in one 4095-byte Python file (`main.py`, stdlib only).

Bitboards, alpha-beta + iterative deepening with a fixed 8000-node budget,
transposition table, capture quiescence, material + piece-square evaluation.
Deterministic: fixed node budget, no clock, no randomness, no model calls.

Speaks the make.fun env protocol: `POST /game`, `POST /move` at
`MAKEFUN_ENV_URL`. See `transcript.md` for how it was built and tested.
