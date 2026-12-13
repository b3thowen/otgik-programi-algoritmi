"""Provera programa poredjenjem sa izracunavanjem "grubom silom"."""
import random
from itertools import combinations, product
from math import inf

import stabla
from mst import boruvka, kruskal, prim
from najkraci_put import dajkstra, put
from prifer import dekodiraj, kodiraj


def proveri_karakterizaciju(nmax=6):
    ukupno = 0
    for n in range(1, nmax + 1):
        V = list(range(1, n + 1))
        parovi = list(combinations(V, 2))
        stabala = 0
        for maska in range(1 << len(parovi)):
            E = [p for i, p in enumerate(parovi) if maska >> i & 1]
            r = {f(V, E) for f in (stabla.uslov_1, stabla.uslov_2, stabla.uslov_3,
                                   stabla.uslov_4, stabla.uslov_5)}
            assert len(r) == 1, (V, E)
            stabala += r.pop()
            ukupno += 1
        assert n == 1 or stabala == n ** (n - 2)
    return ukupno


def proveri_prifera(nmax=7):
    ukupno = 0
    for n in range(2, nmax + 1):
        stabala = set()
        for niz in product(range(1, n + 1), repeat=n - 2):
            E = dekodiraj(list(niz))
            assert stabla.uslov_3(list(range(1, n + 1)), E)
            assert kodiraj(n, E)[0] == list(niz)
            stabala.add(frozenset(frozenset(g) for g in E))
            ukupno += 1
        assert len(stabala) == n ** (n - 2)
    return ukupno


def slucajan_povezan(n):
    V = list(range(n))
    E = {(random.randrange(v), v) for v in range(1, n)}
    E |= {p for p in combinations(V, 2) if random.random() < 0.4}
    return V, [(u, v, random.randint(1, 8)) for u, v in sorted(E)]


def min_stablo_gruba_sila(V, E):
    return min(sum(g[2] for g in T) for T in combinations(E, len(V) - 1)
               if stabla.povezan(V, [(u, v) for u, v, _ in T]))


def rastojanja_fv(V, E):
    d = {(u, v): 0 if u == v else inf for u in V for v in V}
    for u, v, w in E:
        d[u, v] = d[v, u] = min(d[u, v], w)
    for k in V:
        for i in V:
            for j in V:
                d[i, j] = min(d[i, j], d[i, k] + d[k, j])
    return d


def proveri_tezinske(broj=2000):
    random.seed(9)
    for _ in range(broj):
        V, E = slucajan_povezan(random.randint(2, 6))
        najmanje = min_stablo_gruba_sila(V, E)
        for alg in (kruskal, prim, boruvka):
            assert sum(g[2] for g in alg(V, E)) == najmanje, (alg.__name__, E)
        tez = {frozenset((u, v)): w for u, v, w in E}
        fv = rastojanja_fv(V, E)
        d, p = dajkstra(V, E, 0)
        for t in V:
            P = put(p, 0, t)
            assert d[t] == fv[0, t]
            assert sum(tez[frozenset(g)] for g in zip(P, P[1:])) == d[t]
    return broj


if __name__ == "__main__":
    print("karakterizacija stabla, broj grafova:", proveri_karakterizaciju())
    print("Priferov kod, broj nizova:", proveri_prifera())
    print("MST i Dajkstra, broj slucajnih grafova:", proveri_tezinske())
