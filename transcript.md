# Transcript — tiny-checkers entry (Muse agent session, 2026-12-03)

## What was built
`main.py` (4095 bytes, Python 3.13 stdlib only): English draughts engine for
make.fun bounty tiny-checkers-01-run-20261201 ($250, 10 places, ends 2026-12-08
12:00 Beijing). Bitboards, alpha-beta + iterative deepening, fixed 8000-node
budget per move, transposition table, capture quiescence, material +
piece-square eval (man 100, king 130). Deterministic: fixed nodes, no clock,
no randomness, no model calls. Speaks the env protocol (`POST /game`,
`POST /move` at `MAKEFUN_ENV_URL`).

## Steps
1. Read the bounty page, requirements API, skill.md, and the kit; read the
   env server source for the exact rules, ladder, and Elo scoring.
2. Wrote a readable dev engine (mirrored on the house engine), then a test
   opponent from the real baseline (ljiang9/checkers-lite, 609355f, depth 7).
3. Validated move generation against pydraughts (3000 positions, 0
   mismatches), benchmarked node rate, ran local trials against the kit env
   server, scored with a Python port of the kit scorer.
4. Golfed the dev engine to 4095 bytes: dropped history/killers/trade terms
   and move dedup, tuple TT keys, encoded PST tables. Re-verified move
   generation and ran a full trial.

## Commands (local)
- `python3 -m venv venv && venv/bin/pip install open_spiel pydraughts`
- `venv/bin/python test_movegen.py` / `test_main.py` / `test_play.py 5000 6`
- `./run_trial.sh <trial> <nodes> <engine>` (starts env server, runs engine,
  SIGTERMs server, scores `export/state.json`)

## Test results
- Move gen vs pydraughts: 3000 positions, 0 mismatches (dev and golfed).
- Dev 5k nodes vs random/greedy: 6-0, 6-0. Vs checkers-lite depth 7: 12 games,
  W10 D2 L0.
- Local trials (24 games, 360 s clock): dev 5k Elo 1074 (150 s); dev 10k
  Elo 1184 (282 s); dev 8k Elo 1099 (187 s); golfed 8k Elo 1116, W4 D17 L3,
  154.5 s used, max 409 ms/move.
- Golfed speed: ~38,700 nodes/s. No illegal moves, no timeouts.
- Sizes: main.py 4095 B; repo total under 8192 B (see README).

## Notes
Baseline checkers-lite is fixed-depth-7 alpha-beta (man 100, king 300);
this engine beat it 10-2-0 head-to-head and rates ~1100 Elo on the house
ladder (depth-6 1087, depth-8 1235). No submission was made here.
