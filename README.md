# Tiny Checkers Engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bbulls013/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bbulls013/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in under 4 KB of Python for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine (Python 3.13, standard library only). It
plays every game through the env at `MAKEFUN_ENV_URL`: `POST /game {}`
serves the game in play, `POST /move {"game": n, "move": "c3d4"}` plays
a move, and the loop ends when the env answers status `"done"`.

The search is iterative-deepening negamax alpha-beta to a fixed budget
of 20,000 nodes per move (never a clock, so replays match), with a
transposition table, capture/promotion move ordering, killer moves, a
history table, and capture extension past the nominal depth (captures
are compulsory, so a leaf is never a position with a capture to make).
Evaluation is material (man 100, king 175) plus piece-square terms for
advancement, centralisation and back-rank guard. Move generation covers
forced captures, multi-jumps with immediate removal, and crowning that
ends the move, per OpenSpiel's checkers dialect.

---

<sub>Entered on [make.fun](https://make.fun/?ref=p1s79ayf&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
