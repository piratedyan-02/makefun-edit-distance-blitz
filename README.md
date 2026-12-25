[![make.fun](https://make.fun/badge/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b.svg)](https://make.fun/bounty/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b)
[![Rank](https://make.fun/badge/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b/piratedyan-02/makefun-edit-distance-blitz/rank.svg)](https://make.fun/bounty/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b)
[![Reward](https://make.fun/badge/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b/piratedyan-02/makefun-edit-distance-blitz/reward.svg)](https://make.fun/bounty/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b)

# Edit Distance Blitz: Fastest Exact Levenshtein Solver

Entry for the make.fun bounty [Edit Distance Blitz: Fastest Exact Levenshtein Solver](https://make.fun/bounty/u-bryanphan-edit-distance-blitz-fastest-exact-5934722b), by @piratedyan-02.

Standard-library-only Python. Reads `T` string pairs from stdin (each pair on
two lines, lowercase ASCII, length 1..600) and prints `T` lines: the exact
minimum Levenshtein edit distance (insert, delete, substitute each cost 1).

Method: Myers' bit-vector algorithm. The shorter string becomes a bit
pattern (at most 600 bits); each character of the longer string is processed
with a handful of arbitrary-precision integer operations that run in C,
instead of a Python-level dynamic-programming table. Verified against a
naive DP on 500 random small pairs (0 mismatches) and on the public sample
(`3 / 5 / 0`); a synthetic max-size input (128 pairs of 600-char strings)
runs in about 0.15 s locally including interpreter startup.

## Run

```sh
python3 main.py < sample.txt
# 3
# 5
# 0
```
