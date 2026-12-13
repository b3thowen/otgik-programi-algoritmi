"""Minimalno pokrivajuce stablo: Kruskal, Prim i Boruvka.

Grane su trojke (u, v, tezina). Za nepovezan graf se prijavljuje greska.
Jednake tezine se razresavaju redosledom (tezina, u, v).
"""
import heapq

from primer_graf import CVOROVI, GRANE


def kljuc(g):
    u, v, w = g
    return (w, min(u, v), max(u, v))


class Skupovi:
    """Union-Find struktura."""

    def __init__(self, V):
        self.rod = {v: v for v in V}
        self.vel = {v: 1 for v in V}

    def nadji(self, x):
        while self.rod[x] != x:
            self.rod[x] = self.rod[self.rod[x]]
            x = self.rod[x]
        return x

    def spoji(self, a, b):
        a, b = self.nadji(a), self.nadji(b)
        if a == b:
            return False
        if self.vel[a] < self.vel[b]:
            a, b = b, a
        self.rod[b] = a
        self.vel[a] += self.vel[b]
        return True


def proveri(V, T):
    if len(T) != len(V) - 1:
        raise ValueError("graf nije povezan")
    return T


def kruskal(V, E):
    s, T = Skupovi(V), []
    for u, v, w in sorted(E, key=kljuc):
        if s.spoji(u, v):
            T.append((u, v, w))
    return proveri(V, T)


def prim(V, E, start=None):
    sus = {v: [] for v in V}
    for g in E:
        u, v, _ = g
        sus[u].append((kljuc(g), v, g))
        sus[v].append((kljuc(g), u, g))
    start = V[0] if start is None else start
    u_stablu, T, red = {start}, [], list(sus[start])
    heapq.heapify(red)
    while red and len(u_stablu) < len(V):
        _, v, g = heapq.heappop(red)
        if v in u_stablu:
            continue
        u_stablu.add(v)
        T.append(g)
        for stavka in sus[v]:
            if stavka[1] not in u_stablu:
                heapq.heappush(red, stavka)
    return proveri(V, T)


def boruvka(V, E):
    s, T = Skupovi(V), []
    while len(T) < len(V) - 1:
        naj = {}
        for g in E:
            a, b = s.nadji(g[0]), s.nadji(g[1])
            if a == b:
                continue
            for k in (a, b):
                if k not in naj or kljuc(g) < kljuc(naj[k]):
                    naj[k] = g
        if not naj:
            break
        for g in sorted(naj.values(), key=kljuc):
            if s.spoji(g[0], g[1]):
                T.append(g)
    return proveri(V, T)


if __name__ == "__main__":
    for alg in (kruskal, prim, boruvka):
        T = alg(CVOROVI, GRANE)
        print(f"{alg.__name__:8s} tezina = {sum(g[2] for g in T)}  grane: "
              + ", ".join(f"{u}{v}({w})" for u, v, w in T))
