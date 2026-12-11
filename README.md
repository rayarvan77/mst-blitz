# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rayarvan77/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/rayarvan77/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa): a Python 3.13 program that reads one weighted undirected graph and writes the exact total weight of its minimum spanning tree — or `-1` when the graph is not connected.

## The task

One case arrives as a file: the first line holds `n` (vertices) and `m` (edges), then `m` lines `u v w` for an undirected edge between vertices `u` and `v` of weight `w`. Vertices are numbered `0` to `n - 1`. Bounds: up to 50,000 vertices and 100,000 edges, weights from `0` to `2**62 - 1`, and a tree total that can pass `2**63` — so the answer must be an exact integer, never a float.

The program reads the graph from `/input/<id>.in` (the only file in `/input`) and writes its answer to `/output/<id>.out`; standard input and output are not used, per the rules.

## Method

Kruskal's algorithm, with the speed carried by three decisions:

- **Parse in bulk.** The whole file is read as bytes and split once, then `map(int, ...)` turns every token into a Python int in C speed. No per-line reading, no per-line parsing.
- **Sort once, then stop early.** Edges sort by weight as `(w, u, v)` triples, and the union loop breaks the moment `n - 1` edges are taken, so a dense graph never scans its tail.
- **Iterative union-find.** Find uses path halving in a tight loop and union joins by size, so no recursion and no deep chains — the long-chain shape in the brief's bug list cannot blow the stack.

Edge cases handled, each covered by the kit's examples or by the local stress test:

- `n == 1, m == 0` answers `0` (a single vertex is connected).
- A disconnected graph answers `-1`, even when it has many edges — the answer is the tree's weight only when `n - 1` edges are taken, never the weight of one component's forest.
- Self-loops are harmless: Kruskal skips them because both ends are already in the same set.
- Parallel edges are kept as-is; the lightest usable one wins.
- Zero-weight edges work, and equal weights are common — the total is the same for every minimum tree.
- Weights to `2**62 - 1` and totals past `2**63` stay exact: everything is a Python int, never a float, never truncated to 32 or 53 bits.

## Validation (local)

- Kit examples, all byte-identical to the reference: `ex1-brief`, `ex2-brief`, `ex3-brief`, `ex4-one-vertex`, `ex5-edges`, `ex6-no-edges`, `p1-practice` (17,600 vertices, 50,600 edges).
- Randomized trials against an independent reference implementation, covering disconnected graphs, self-loops, parallel edges, zero weights, weights near `2**62`, and totals past `2**63`.
- Ran twice on every example: outputs byte-identical.

## How it runs

```sh
python3 main.py   # reads /input/<id>.in, writes /output/<id>.out
```

Python 3.13 standard library only. No network, no randomness.

---

<sub>Entered on [make.fun](https://make.fun/?ref=kkgmy690&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
