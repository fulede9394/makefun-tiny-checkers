# Tiny Checkers — 4 KB Python Engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/fulede9394/makefun-tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/fulede9394/makefun-tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A from-scratch 8x8 English draughts engine in under 4 KB of Python: 32-square board, own move generation (compulsory multi-jump captures, crowning ends the move), iterative-deepening alpha-beta search under a fixed node budget with a transposition table, capture-first ordering, quiescence through forced captures, and a material + piece-square evaluation. Deterministic: fixed node budget, no clock, no randomness.

Local grade (kit practice trial-0, env server + kit scorer, Python 3.12): Elo 1000, 8 wins / 13 draws / 3 losses over 24 games, 2,493 plies to spare; total own thinking ~91 s of the 360 s clock, max move ~207 ms. A second run of the identical code scored Elo 902 (8W/13D/3L run-to-run house variation is expected — each trial draws a fresh house seed).
