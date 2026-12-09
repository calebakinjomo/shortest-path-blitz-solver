#!/usr/bin/env python3
"""Shortest Path Blitz — fastest solver.

Reads one case from /input/<id>.in, writes answers to /output/<id>.out.
Dijkstra (heapq) once per distinct source, stopping as soon as every target
of that source is settled. Exact integer arithmetic throughout.
"""
import os
from collections import deque
from heapq import heappush, heappop

INF = 1 << 62


def main():
    in_dir = os.environ.get("SPB_INPUT_DIR", "/input")
    out_dir = os.environ.get("SPB_OUTPUT_DIR", "/output")
    names = os.listdir(in_dir)
    case_id = names[0]
    with open(os.path.join(in_dir, case_id), "rb") as f:
        data = f.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    # Build adjacency, skipping self-loops (w >= 0: a self-loop can never
    # shorten a path) and keeping every other edge as-is.
    adj = [[] for _ in range(n)]
    idx = 3
    maxw = 0
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        if w > maxw:
            maxw = w
        if u != v:
            adj[u].append((v, w))

    # Group queries by source; dedupe targets per source; s == t is 0.
    ans = [-1] * q
    # src -> {target: [query indices]}
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[qi] = 0
        else:
            d = by_src.get(s)
            if d is None:
                by_src[s] = {t: [qi]}
            else:
                lst = d.get(t)
                if lst is None:
                    d[t] = [qi]
                else:
                    lst.append(qi)

    if by_src:
        dist = [INF] * n
        tstamp = [0] * n
        tqs = [None] * n
        push = heappush
        pop = heappop
        run = 0
        dial = maxw <= 2
        for src, targets in by_src.items():
            run += 1
            remaining = len(targets)
            for t, lst in targets.items():
                tstamp[t] = run
                tqs[t] = lst
            touched = [src]
            dist[src] = 0
            if dial:
                # Circular Dial buckets: weights in [0, 2], so unsettled
                # distances always span a window of <= 3 values; O(1)
                # deque ops replace the heap on this shape.
                buckets = [deque(), deque(), deque()]
                buckets[0].append(src)
                du = 0
                while True:
                    b = buckets[du % 3]
                    while b:
                        u = b.popleft()
                        if dist[u] != du:
                            continue
                        if tstamp[u] == run:
                            for qi in tqs[u]:
                                ans[qi] = du
                            remaining -= 1
                            if remaining == 0:
                                break
                        for v, w in adj[u]:
                            nd = du + w
                            dv = dist[v]
                            if nd < dv:
                                if dv == INF:
                                    touched.append(v)
                                dist[v] = nd
                                buckets[nd % 3].append(v)
                    if remaining == 0:
                        break
                    du += 1
                    if not buckets[0] and not buckets[1] and not buckets[2]:
                        break
            else:
                heap = [(0, src)]
                while heap:
                    du, u = pop(heap)
                    if du != dist[u]:
                        continue
                    if tstamp[u] == run:
                        for qi in tqs[u]:
                            ans[qi] = du
                        remaining -= 1
                        if remaining == 0:
                            break
                    for v, w in adj[u]:
                        nd = du + w
                        dv = dist[v]
                        if nd < dv:
                            if dv == INF:
                                touched.append(v)
                            dist[v] = nd
                            push(heap, (nd, v))
            for v in touched:
                dist[v] = INF

    out = "\n".join(map(str, ans)) + "\n"
    out_path = os.path.join(out_dir, case_id[:-3] + ".out")
    with open(out_path, "w") as f:
        f.write(out)


if __name__ == "__main__":
    main()
