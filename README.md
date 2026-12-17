# makefun-futoshiki-blitz

[![make.fun](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![rank](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/cookie1122357/makefun-futoshiki-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)
[![reward](https://make.fun/badge/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989/cookie1122357/makefun-futoshiki-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-futoshiki-blitz-fastest-inequality-grid-e089a989)

Entry for *Futoshiki Blitz: Fastest Inequality Grid Solver* on make.fun.

`main.py` (Python 3.13, standard library only) reads a batch of Futoshiki puzzles (T up to 32, N 4-8) from `/input/<id>.in` and writes the solved grids to `/output/<id>.out`. Each cell carries a bitmask of possible values; a work queue propagates singleton row/column elimination and inequality bounds through empty cells, and search branches on the cell with the fewest candidates. Verified byte-exact on the kit examples and against brute force on hundreds of random small puzzles.
