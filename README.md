# Tiny Checkers Engine (4 KB)

A checkers (8x8 English draughts) engine in a single `main.py` of at most
4,096 bytes, built for the make.fun bounty "The strongest checkers engine
in 4 KB of Python" (tiny-checkers-01-run-20261201).

It plays through the env at `MAKEFUN_ENV_URL`: bitboard move generation,
negamax alpha-beta search with a transposition table, iterative deepening
under a fixed node budget (never a clock, so replays match), capture
extensions, and a material + piece-square evaluation that plays for the
40-ply no-capture draw when behind.

Python 3.13, standard library only. MIT licensed.
