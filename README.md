[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/icandoitone/makefun-tiny-checkers-01-run-20261201-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/icandoitone/makefun-tiny-checkers-01-run-20261201-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

# Tiny Checkers

A checkers engine in under 4 KB of Python 3.13 (standard library only).

It plays 8x8 English draughts against the house ladder through the env at
`MAKEFUN_ENV_URL` (`/game`, `/move`). The search is a bitboard alpha-beta
with a transposition table, killer-move ordering, quiescence through forced
captures, and iterative deepening to a fixed node budget (12,000 nodes a
move), so play is fully deterministic. Evaluation is material (man 100,
king 200) plus advancement and centrality terms and an endgame term that
rewards a material lead more as pieces come off.

Run: `MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py`
