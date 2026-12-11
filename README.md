# Minimum Spanning Tree Blitz

[![Minimum Spanning Tree Blitz](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/pumagin/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rank.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![Reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/pumagin/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/reward.svg)](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact MST solver for [make.fun](https://make.fun/competitions/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa).

`main.py` (Python 3.13, standard library only) reads the single graph in
`MAKEFUN_INPUT_DIR` (`/input` by default) and writes the answer to
`MAKEFUN_OUTPUT_DIR` (`/output` by default). Input: `n m` then `m` lines
`u v w`. Output: the exact MST total weight, or `-1` when disconnected.

Algorithm: Kruskal's algorithm — edges sorted once by weight, then scanned
with a union-find (inlined path halving + union by size), stopping as soon
as `n - 1` edges are taken. Python's arbitrary-precision integers keep
totals exact even when weights reach `2**62 - 1`. Self-loops and duplicate
edges are handled naturally: a self-loop never joins two components, and
the cheaper of two parallel edges is always taken first.

## Status

Built for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver
Wins". Referral code: `z9221bm1`.
