# mst-blitz-makefun

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shanlanc/mst-blitz-makefun/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/shanlanc/mst-blitz-makefun/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

A fast, exact minimum spanning tree solver in pure Python 3.13
(standard library only, no network). Built for the make.fun "Minimum
Spanning Tree Blitz: Fastest Solver Wins" bounty. It reads one
undirected weighted graph (up to 50,000 vertices and 100,000 edges,
weights below 2^62, loops and repeated edges allowed) and writes the
exact MST total weight, or -1 when the graph is disconnected. All
arithmetic is exact integer arithmetic, so totals past 2^63 print in
full.

## Run it

The program reads the graph from the single `*.in` file in `/input`
and writes the answer to `/output/<same-id>.out`:

```sh
python3 main.py
```

For local testing with explicit files:

```sh
python3 main.py <input.in> <output.out>
```

Input format: first line `n m`, then `m` lines `u v w` with 0-based
vertices. Output: one line, the MST total weight or `-1`.

## How it solves each case

Kruskal's algorithm with two edge orderings, picked by input shape:

1. **Packed-integer sort** (the usual path) — edges are streamed from
   a single `map(int, data.split())` parse and packed into single
   integers `w << 32 | u << 16 | v`, so ordering the edges is one
   built-in sort of plain ints instead of tuple comparisons.
2. **Weight bucketing** (compact input, i.e. short weights) — edges
   are bucketed by weight in one pass, a counting sort that skips
   comparison sorting entirely when many weights repeat (weights of
   1-3, say). A weight too large to bucket falls back to path 1.

Both paths share an inlined union-find scan (path halving, union by
size, loops skipped, stop as soon as the tree has n-1 edges), and
trivial shapes (one vertex, fewer edges than a tree needs) answer
immediately. Locally this runs roughly 25-55% faster than a plain
tuple-sort Kruskal across dense, sparse, giant-weight and
equal-weight shapes.

## Files

- `main.py` — the solver (the entrypoint).
- `LICENSE` — MIT.

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
