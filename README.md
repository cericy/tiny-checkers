# tiny-checkers

A checkers (English draughts) engine in 4 KB of Python, built for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/cericy/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/cericy/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## Engine

`main.py` (4,089 bytes, Python 3.13 standard library only) plays up to 24
games a trial against the house ladder through the env at `MAKEFUN_ENV_URL`.

- 32-square bitboards, full legal move generation (compulsory capture,
  multi-jumps, crowning ends the move, 40-ply no-capture and 400-ply draws).
- Alpha-beta search with iterative deepening to a **fixed node budget**
  (never a clock), so every trial replays byte-for-byte.
- Transposition table, killer moves, and move ordering by captures taken,
  crowning, and TT move.
- Quiescence that extends through forced captures, so a leaf is never a
  position with a capture to make.
- Evaluation: material (man 100, king 130) plus piece-square terms for men
  and kings and a trade term that makes a material lead count more as
  pieces come off.
- No model calls, no network except the env, no files read.

## Layout

- `main.py` — the engine
- `LICENSE` — MIT
