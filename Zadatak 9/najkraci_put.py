"""Dajkstrin algoritam za najkrace puteve (tezine grana su nenegativne)."""
import heapq
from math import inf

from primer_graf import CVOROVI, GRANE


def dajkstra(V, E, s):
    sus = {v: [] for v in V}
    for u, v, w in E:
        if w < 0:
            raise ValueError("Dajkstrin algoritam ne dozvoljava negativne tezine")
        sus[u].append((v, w))
        sus[v].append((u, w))
    d = {v: inf for v in V}
    p = {v: None for v in V}
    d[s] = 0
    red, gotovi = [(0, s)], set()
    while red:
        _, u = heapq.heappop(red)
        if u in gotovi:
            continue
        gotovi.add(u)
        for v, w in sus[u]:
            if v not in gotovi and d[u] + w < d[v]:
                d[v] = d[u] + w
                p[v] = u
                heapq.heappush(red, (d[v], v))
    return d, p


def put(p, s, t):
    """Najkraci put od s do t, ili None ako t nije dostizan."""
    niz = [t]
    while niz[-1] != s:
        if p[niz[-1]] is None:
            return None
        niz.append(p[niz[-1]])
    return niz[::-1]


if __name__ == "__main__":
    d, p = dajkstra(CVOROVI, GRANE, "a")
    for v in CVOROVI:
        print(f"a -> {v}: duzina {d[v]:2}, put {'-'.join(put(p, 'a', v))}")
