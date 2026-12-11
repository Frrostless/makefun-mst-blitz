# Minimum Spanning Tree Blitz: Fastest Solver Wins

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Frrostless/makefun-mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Frrostless/makefun-mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Exact minimum spanning tree weight (or -1 for a disconnected graph) for one undirected weighted graph of up to 50,000 vertices and 100,000 edges, in pure Python 3.13, standard library only. Entry for the make.fun bounty "Minimum Spanning Tree Blitz: Fastest Solver Wins".

Method: the input is read as bytes and split into integers in one C-level pass, then deinterleaved into endpoint and weight columns. Two cheap rejections run before any sorting: fewer edges than a spanning tree needs, and a vertex that appears in no edge. Kruskal's algorithm then runs with an iterative union-find (path halving, union by size) that stops as soon as the tree is complete. Edge order comes from a counting sort when the weight range is narrow (at most 65,536 wide, which covers the many-equal-weights shapes) and from an index sort keyed on the weight column otherwise, so weights stay exact Python integers of any size and the running total is never truncated. Loops are skipped, repeated edges are kept, and a graph whose tree cannot be completed answers -1. The program sets umask 022 and fchmods its output to 0644, so the grader can read it whatever umask it inherits.

## Run it

```sh
python3 main.py
```

reads the graph in `/input/<id>.in` and writes the MST total weight (or -1) to `/output/<id>.out`. With no `/input` case present it reads standard input and writes standard output.

---

<sub>Entered on [make.fun](https://make.fun/?ref=89k0z65b&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
