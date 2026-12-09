# Shortest Path Blitz — Fastest Solver

[![Competition](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/calebakinjomo/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/calebakinjomo/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

A fast exact solver for the [Shortest Path Blitz: Fastest Solver Wins](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) bounty on make.fun.

## Task

Given a directed graph with non-negative integer edge weights (up to 10^12),
answer many shortest-path queries: for each query `(s, t)` write the exact
minimum total weight of a directed path from `s` to `t`, or `-1` if `t` is
unreachable. Answers can exceed 2^53 (up to ~10^16), so all arithmetic is
exact integer — never floats.

The program reads one case from `/input/<id>.in` and writes answers to
`/output/<id>.out` (file I/O, not stdin/stdout).

## Algorithm

Dijkstra's algorithm with a binary heap (`heapq`), run once per **distinct
source**, stopping as soon as every target of that source is settled:

- **Fast parse** — the whole input file is read as bytes and converted to
  integers in one pass (`map(int, data.split())`).
- **Query grouping** — queries are grouped by source; repeated query pairs
  are deduplicated, so each distinct `(source, target)` pair is answered once
  and shared by all its queries. `s == t` is answered as `0` without any
  search.
- **Early stop** — each source's search ends the moment its last target is
  popped from the heap; no work is spent past the last answer.
- **Reach-bounded state** — distances live in a single list allocated once;
  only the nodes a search actually touches are reset afterwards (a touched
  list), so a source with a small reachable set costs nothing like `O(N)`.
- **Self-loops dropped** — with non-negative weights a self-loop can never
  shorten a path, so those edges are skipped at load.
- **Exact integers** — distances are Python ints with an `INF` far above any
  possible path total; zero-weight edges and zero-cycles are handled by plain
  Dijkstra (no 0-1 BFS — weights go to 10^12).

## Layout

- `main.py` — the solver (Python 3.13, standard library only, no network).
- `LICENSE` — MIT.

## Verification

Checked against all four public examples in the kit (byte-identical outputs)
and against an independent per-source Dijkstra reference on stress cases:
a large random sparse graph (25,000 nodes / 60,000 edges / 50,000 queries),
a 20,000-node long chain with 10^11–10^12 weights, a wide fan-out, a
many-ties 0/1/2-weight graph, 291-source many-small-graphs, 50,000 repeated
queries over 25 pairs, and edge cases (single node, `s == t`, parallel edges,
0-cycles, unreachable targets, no edges at all).
