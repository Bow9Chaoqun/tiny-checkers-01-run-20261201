# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Bow9Chaoqun/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Bow9Chaoqun/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,084 bytes of Python for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` plays the house ladder through the env at `MAKEFUN_ENV_URL`:
`POST /game {}` serves the game in play, `POST /move {game, move}` plays a
move, and the loop ends when the env answers `status: "done"`.

The engine: a 64-bit bitboard move generator (compulsory captures with full
multi-jumps, crowning ends the move), negamax alpha-beta with a transposition
table, PVS with late-move reductions, capture quiescence at the horizon,
single-move extensions, and iterative deepening under a deterministic node
budget that grows as pieces come off — never a clock, so replays match move
for move. Evaluation: material (man 100, king 145) scaled up as the board
empties, advancement and passed-man bonuses, king centralisation, mobile-piece
count, and king-endgame edge play. The 40-ply no-capture draw is searched
explicitly.

## Grade it locally

    makefun grade-local --kit . --bot <this repository> --driver docker

---
<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>
