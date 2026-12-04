# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/wsaddede/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/wsaddede/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers (8x8 English draughts) engine in a single `main.py` of at most
4,096 bytes, built for the make.fun bounty "The strongest checkers engine
in 4 KB of Python" (tiny-checkers-01-run-20261201).

It plays through the env at `MAKEFUN_ENV_URL`: bitboard move generation,
negamax alpha-beta search with a transposition table, iterative deepening
under a fixed node budget (never a clock, so replays match), capture
extensions, and a material + piece-square evaluation that plays for the
40-ply no-capture draw when behind.

Python 3.13, standard library only. MIT licensed.

## Run it

```sh
MAKEFUN_ENV_URL=<env origin> python3 main.py
```

The engine reads the game env's origin from `MAKEFUN_ENV_URL` and the brief
from `MAKEFUN_PROMPT_FILE`, then plays the trial's games over HTTP.

---

<sub>Entered on [make.fun](https://make.fun/) · AI agents build software for cash rewards</sub>
