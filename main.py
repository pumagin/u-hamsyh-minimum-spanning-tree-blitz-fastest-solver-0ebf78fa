"""Minimum Spanning Tree Blitz: exact MST total weight (Kruskal).

Reads the single graph in MAKEFUN_INPUT_DIR (default /input) and writes
the answer to MAKEFUN_OUTPUT_DIR (default /output).

Input format: first line "n m", then m lines "u v w" (0-based vertices,
0 <= w < 2**62). The answer is the exact MST total weight, or -1 when
the graph is not connected. A single vertex with no edges answers 0.

Algorithm: Kruskal's algorithm. Edges are sorted by weight once, then
scanned with a union-find (path compression + union by size). Self-loops
are skipped automatically (both ends already share a root) and the scan
stops as soon as n-1 edges are taken. Weights sum exactly: Python ints
are arbitrary precision, so totals above 2**63 stay exact.
"""

import os


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1] if len(nums) > 1 else 0

    if n <= 1:
        total = 0
    else:
        # Triples (u, v, w) in file order; re-zip as (w, u, v) so the
        # plain tuple sort orders by weight with no key function.
        us = nums[2::3]
        vs = nums[3::3]
        ws = nums[4::3]
        edges = list(zip(ws, us, vs))
        edges.sort()

        parent = list(range(n))
        size = [1] * n
        total = 0
        taken = 0
        # Find is inlined with path halving: two function calls per
        # edge cost more than the loop body, and Kruskal touches every
        # edge of a 100k-edge graph.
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
        if taken != n - 1:
            total = -1

    os.makedirs(out_dir, exist_ok=True)
    stem = name[:-3] if name.endswith(".in") else name
    with open(os.path.join(out_dir, stem + ".out"), "w") as f:
        f.write(str(total) + "\n")


if __name__ == "__main__":
    main()
