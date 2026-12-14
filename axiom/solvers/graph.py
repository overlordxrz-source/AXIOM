"""Graph solvers used by routes (charged to a Ledger).

Ops: one per heap push, one per heap pop, one per edge relaxation / traversal.
All return paths as node-index lists, or None when t is unreachable.
"""
from __future__ import annotations

import heapq
from collections import deque

from ..costs import Ledger


def adjacency(n: int, edges, led: Ledger) -> list[list[tuple[int, int]]]:
    adj: list[list[tuple[int, int]]] = [[] for _ in range(n)]
    for u, v, w in edges:
        adj[u].append((v, w))
        led.tick()
    return adj


def _walk_back(prev: list[int], s: int, t: int) -> list[int]:
    out = [t]
    while out[-1] != s:
        out.append(prev[out[-1]])
    return out[::-1]


def dijkstra(n: int, adj, s: int, t: int, led: Ledger) -> list[int] | None:
    dist = [None] * n
    prev = [-1] * n
    dist[s] = 0
    pq = [(0, s)]
    led.tick()
    done = [False] * n
    while pq:
        d, u = heapq.heappop(pq)
        led.tick()
        if done[u]:
            continue
        done[u] = True
        if u == t:
            return _walk_back(prev, s, t)
        for v, w in adj[u]:
            led.tick()
            nd = d + w
            if dist[v] is None or nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(pq, (nd, v))
                led.tick()
    return None


def widest(n: int, adj, s: int, t: int, led: Ledger) -> list[int] | None:
    """Maximise the bottleneck (minimum edge weight) along the path: Dijkstra with (max, min) semiring."""
    best = [-1] * n
    prev = [-1] * n
    best[s] = 10**18
    pq = [(-best[s], s)]
    led.tick()
    done = [False] * n
    while pq:
        nb, u = heapq.heappop(pq)
        led.tick()
        if done[u]:
            continue
        done[u] = True
        if u == t:
            return _walk_back(prev, s, t)
        for v, w in adj[u]:
            led.tick()
            b = min(-nb, w)
            if b > best[v]:
                best[v] = b
                prev[v] = u
                heapq.heappush(pq, (-b, v))
                led.tick()
    return None


def bfs_hops(n: int, adj, s: int, t: int, k: int, led: Ledger) -> list[int] | None:
    """Shortest-hop path if it has <= k edges, else None."""
    dist = [-1] * n
    prev = [-1] * n
    dist[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        led.tick()
        if u == t:
            break
        if dist[u] >= k:
            continue
        for v, _ in adj[u]:
            led.tick()
            if dist[v] < 0:
                dist[v] = dist[u] + 1
                prev[v] = u
                q.append(v)
    if dist[t] < 0 or dist[t] > k:
        return None
    return _walk_back(prev, s, t)
