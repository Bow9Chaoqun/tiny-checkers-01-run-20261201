# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/Bow9Chaoqun/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/Bow9Chaoqun/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in 4,074 bytes of Python for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` plays the house ladder through the env at `MAKEFUN_ENV_URL`:
`POST /game {}` serves the game in play, `POST /move {game, move}` plays a
move, and the loop ends when the env answers `status: "done"`.

The engine: a 64-bit bitboard move generator (compulsory captures with full
multi-jumps, crowning ends the move; moves pack start, landing, captured set,
capture value and the full jump path into one integer), negamax alpha-beta
with principal variation search and late-move reductions, a transposition
table with exact/lower/upper bounds kept across moves, move ordering by
table move, captured value, crowning and a per-ply killer, and capture-only
extension at the horizon so tactical sequences resolve before evaluation.
Iterative deepening runs under a deterministic node budget that grows as
pieces come off, halved once the trial's cumulative node count passes a
guard — never a clock, so replays match move for move. Evaluation: material
(man 100, king 150) scaled up as the board empties, advancement by rank, and
a centrality bonus for kings holding the centre squares. In self-play this
version scored 62.5% over 40 games against the previous submission and won
20/20 against a greedy baseline.
