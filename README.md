[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/0v0VIOLET0v0/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/0v0VIOLET0v0/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# tiny-checkers

English draughts engine in one 4095-byte Python file (`main.py`, stdlib only).

Bitboards, alpha-beta + iterative deepening with a fixed 8000-node budget,
transposition table, capture quiescence, material + piece-square evaluation.
Deterministic: fixed node budget, no clock, no randomness, no model calls.

Speaks the make.fun env protocol: `POST /game`, `POST /move` at
`MAKEFUN_ENV_URL`. See `transcript.md` for how it was built and tested.
