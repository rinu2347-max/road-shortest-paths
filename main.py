#!/usr/bin/env python3
"""Multi-source Dijkstra over T weighted directed road networks.

Input (stdin, or /input/<id>.in when stdin is empty):
    T, then per map: "N M S", S hub indices, M lines "u v w" (0 <= w <= 10^6).
Output: one line per map, "<reachable_count> <sum_of_shortest_distances>".
In file mode each result is also written to /output/<id>.out when possible.

Edges are packed into single ints ((v << 20) | w; w < 2^20) to avoid tuple
allocation. Large inputs use NumPy (when available) for C-speed parsing and
CSR-style adjacency construction; small inputs stay pure Python so interpreter
startup is not taxed by the NumPy import.
"""
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62
MASK = (1 << 20) - 1


def run_map(adj, hubs):
    n = len(adj)
    shift = max(13, n.bit_length())  # heap items packed as (dist << shift) | node
    node_mask = (1 << shift) - 1
    dist = [INF] * n
    heap = []
    for h in hubs:
        if dist[h]:
            dist[h] = 0
            heap.append(h)
    seen = bytearray(n)
    pop, push = heappop, heappush
    while heap:
        item = pop(heap)
        u = item & node_mask
        if seen[u]:
            continue
        seen[u] = 1
        d = item >> shift
        for code in adj[u]:
            v = code >> 20
            nd = d + (code & MASK)
            if nd < dist[v]:
                dist[v] = nd
                push(heap, (nd << shift) | v)
    reach = [d for d in dist if d != INF]
    return f"{len(reach)} {sum(reach)}"


def solve_pure(data: bytes) -> str:
    ints = list(map(int, data.split()))
    if not ints:
        return ""
    i, out = 1, []
    for _ in range(ints[0]):
        if i + 2 >= len(ints):
            break
        n, m, s = ints[i], ints[i + 1], ints[i + 2]
        i += 3
        hubs = ints[i:i + s]
        i += s
        seg = ints[i:i + 3 * m]
        i += 3 * m
        adj = [[] for _ in range(n)]
        append = [lst.append for lst in adj]
        for u, v, w in zip(seg[0::3], seg[1::3], seg[2::3]):
            append[u]((v << 20) | w)
        out.append(run_map(adj, hubs))
    return "\n".join(out) + ("\n" if out else "")


def solve_numpy(data: bytes, np) -> str:
    a = np.fromstring(data, dtype=np.int64, sep=" ")
    if a.size == 0:
        return ""
    i, out = 1, []
    for _ in range(int(a[0])):
        n, m, s = int(a[i]), int(a[i + 1]), int(a[i + 2])
        i += 3
        hubs = a[i:i + s].tolist()
        i += s
        seg = a[i:i + 3 * m]
        i += 3 * m
        u, v, w = seg[0::3], seg[1::3], seg[2::3]
        order = np.argsort(u, kind="stable")
        codes = ((v[order] << 20) | w[order]).tolist()
        starts = np.zeros(n + 1, dtype=np.int64)
        np.cumsum(np.bincount(u, minlength=n), out=starts[1:])
        starts = starts.tolist()
        adj = [codes[starts[j]:starts[j + 1]] for j in range(n)]
        out.append(run_map(adj, hubs))
    return "\n".join(out) + ("\n" if out else "")


def solve(data: bytes) -> str:
    if len(data) > 200_000:
        try:
            import numpy as np
        except ImportError:
            pass
        else:
            return solve_numpy(data, np)
    return solve_pure(data)


def main() -> None:
    data = sys.stdin.buffer.read()
    if data.strip():
        sys.stdout.write(solve(data))
        return
    # File mode: /input/<id>.in -> stdout + /output/<id>.out (best effort)
    try:
        names = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    except OSError:
        return
    for name in names:
        with open(os.path.join("/input", name), "rb") as fh:
            result = solve(fh.read())
        sys.stdout.write(result)
        try:
            os.makedirs("/output", exist_ok=True)
            with open(os.path.join("/output", name[:-3] + ".out"), "w") as fh:
                fh.write(result)
        except OSError:
            pass


if __name__ == "__main__":
    main()
