#!/usr/bin/env python3
"""Multi-source Dijkstra over T weighted directed road networks.

Input (stdin, or /input/*.in when stdin is empty):
    T
    For each map:  N M S / S hub indices / M lines "u v w"
Output: one line per map, "<reachable_count> <sum_of_shortest_distances>".
In file mode each result is also written to /output/<id>.out when possible.
"""
import os
import sys
from heapq import heappop, heappush

INF = 1 << 62


def solve(data: bytes) -> str:
    if not data.strip():
        return ""
    it = iter(map(int, data.split()))
    try:
        t = next(it)
    except StopIteration:
        return ""
    out = []
    for _ in range(t):
        try:
            n = next(it); m = next(it); s = next(it)
        except StopIteration:
            break
        adj = [[] for _ in range(n)]
        hubs = [next(it) for _ in range(s)]
        for _ in range(m):
            u = next(it); v = next(it); w = next(it)
            if u != v:
                adj[u].append((v, w))
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heap.append((0, h))
        # heap of distinct zero entries is already a valid heap
        while heap:
            d, u = heappop(heap)
            if d != dist[u]:
                continue
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    heappush(heap, (nd, v))
        reach = [d for d in dist if d != INF]
        out.append(f"{len(reach)} {sum(reach)}")
    return "\n".join(out) + ("\n" if out else "")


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
