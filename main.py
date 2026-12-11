#!/usr/bin/env python3
"""Minimum Spanning Tree Blitz: Fastest Solver Wins.

Reads one weighted undirected graph from /input/<id>.in and writes the
exact total weight of its minimum spanning tree to /output/<id>.out,
or -1 when the graph is not connected. Python 3.13 standard library
only, deterministic, no network.

Method: Kruskal's algorithm. Sort all edges by weight, then grow the
tree with a union-find (iterative find with path halving, union by
size). Weights run to 2**62 - 1 and a tree total can pass 2**63, so
every weight and the running total stay exact Python ints, never
floats. Loops and parallel edges are handled by the algorithm itself:
a loop never joins two different sets, and of parallel edges Kruskal
simply takes the lightest usable one.
"""

import os


def main() -> None:
    names = os.listdir("/input")
    if len(names) != 1:
        raise SystemExit("expected exactly one file in /input")
    in_name = names[0]
    with open("/input/" + in_name, "rb") as f:
        data = f.read().split()
    nums = list(map(int, data))
    if len(nums) < 2:
        raise SystemExit("input must start with n and m")
    n = nums[0]
    m = nums[1]
    edges = [(nums[i + 2], nums[i], nums[i + 1])
             for i in range(2, 2 + 3 * m, 3)]
    edges.sort()
    # Union-find state: parent links and component sizes. The loop
    # below breaks as soon as n - 1 edges are taken, so a dense graph
    # never scans the sorted tail.
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    for w, u, v in edges:
        ru = u
        while parent[ru] != ru:
            parent[ru] = parent[parent[ru]]
            ru = parent[ru]
        rv = v
        while parent[rv] != rv:
            parent[rv] = parent[parent[rv]]
            rv = parent[rv]
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += w
            taken += 1
            if taken == n - 1:
                break
    answer = total if taken == n - 1 else -1
    os.makedirs("/output", exist_ok=True)
    out_name = in_name[:-3] + ".out" if in_name.endswith(".in") else in_name + ".out"
    with open("/output/" + out_name, "w", encoding="ascii") as f:
        f.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
