"""Exact minimum spanning tree total weight, tuned for speed.

Reads the single graph file in /input and writes the answer (the MST
total weight, or -1 when the graph is disconnected) to /output.

Method: Kruskal's algorithm.  Edges are packed into single integers
``w << 32 | u << 16 | v`` (vertices are below 2**16), so sorting the
edges is one fast built-in sort of plain ints, and the union-find scan
decodes each edge with two shifts.  When the input is compact enough
that weights must be short, edges are instead bucketed by weight in a
single pass (counting sort), which skips the comparison sort entirely
for the many-equal-weights shape; a weight too large for bucketing
falls back to the packed sort.  All arithmetic is exact Python integer
arithmetic, so weights near 2**62 and totals past 2**63 are fine.
"""

import os
import sys


def _scan_packed(n, edges):
    """Kruskal scan over edges packed as w<<32 | u<<16 | v, ascending."""
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for e in edges:
        u = (e >> 16) & 65535
        v = e & 65535
        if u == v:
            continue
        ru = parent[u]
        if ru != u:
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            parent[u] = ru
        rv = parent[v]
        if rv != v:
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            parent[v] = rv
        if ru != rv:
            if size[ru] < size[rv]:
                ru, rv = rv, ru
            parent[rv] = ru
            size[ru] += size[rv]
            total += e >> 32
            taken += 1
            if taken == need:
                return total
    return -1


def _solve_bucketed(n, it):
    """Kruskal with edges bucketed by (small) weight in one pass.

    ``it`` yields u, v, w triples.  Returns None if a weight too large
    for bucketing shows up, handing the packed edges collected so far
    plus the rest of the stream back via the second return value.
    """
    buckets = []
    for u, v, w in zip(it, it, it):
        if w > 8192:
            edges = [(bw << 32) | e
                     for bw, bucket in enumerate(buckets) for e in bucket]
            if u != v:
                edges.append((w << 32) | (u << 16) | v)
            edges.extend((w2 << 32) | (u2 << 16) | v2
                         for u2, v2, w2 in zip(it, it, it))
            return None, edges
        if u == v:
            continue
        if w >= len(buckets):
            buckets.extend([] for _ in range(w - len(buckets) + 1))
        buckets[w].append((u << 16) | v)

    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for w, bucket in enumerate(buckets):
        for e in bucket:
            u = e >> 16
            v = e & 65535
            ru = parent[u]
            if ru != u:
                while parent[ru] != ru:
                    parent[ru] = parent[parent[ru]]
                    ru = parent[ru]
                parent[u] = ru
            rv = parent[v]
            if rv != v:
                while parent[rv] != rv:
                    parent[rv] = parent[parent[rv]]
                    rv = parent[rv]
                parent[v] = rv
            if ru != rv:
                if size[ru] < size[rv]:
                    ru, rv = rv, ru
                parent[rv] = ru
                size[ru] += size[rv]
                total += w
                taken += 1
                if taken == need:
                    return total, None
    return -1, None


def solve(data):
    nl = data.find(b"\n")
    head = data[:nl].split()
    n = int(head[0])
    m = int(head[1])
    if n == 1:
        return 0
    if m < n - 1:
        return -1

    it = map(int, data.split())
    next(it)
    next(it)

    # Compact input => short weights => bucketing beats sorting.
    # (Weights of 1-3 give ~13 bytes per edge; giant weights ~27.)
    if len(data) < 16 * m:
        answer, edges = _solve_bucketed(n, it)
        if edges is None:
            return answer
        edges.sort()
        return _scan_packed(n, edges)

    edges = [(w << 32) | (u << 16) | v for u, v, w in zip(it, it, it)]
    edges.sort()
    return _scan_packed(n, edges)


def main():
    if len(sys.argv) > 2:  # local testing: main.py <input.in> <output.out>
        with open(sys.argv[1], "rb") as f:
            data = f.read()
        with open(sys.argv[2], "w") as f:
            f.write(str(solve(data)) + "\n")
        return
    name = os.listdir("/input")[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    stem = name[:-3] if name.endswith(".in") else name
    with open("/output/" + stem + ".out", "w") as f:
        f.write(str(solve(data)) + "\n")


if __name__ == "__main__":
    main()
