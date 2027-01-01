# Obilasci, minimalno pokrivajuce stablo i Priferov niz
from collections import deque
from graf import CVOROVI, GRANE, lista_suseda

def bfs(susedi, s):
    poseceni, red, redosled = {s}, deque([s]), []
    while red:
        u = red.popleft()
        redosled.append(u)
        for v, _ in sorted(susedi[u]):
            if v not in poseceni:
                poseceni.add(v)
                red.append(v)
    return redosled

def dfs(susedi, u, poseceni=None):
    if poseceni is None:
        poseceni = []
    poseceni.append(u)
    for v, _ in sorted(susedi[u]):
        if v not in poseceni:
            dfs(susedi, v, poseceni)
    return poseceni

def kruskal(cvorovi, grane):
    roditelj = {v: v for v in cvorovi}
    def nadji(v):
        while roditelj[v] != v:
            v = roditelj[v]
        return v
    stablo = []
    for u, v, w in sorted(grane, key=lambda g: g[2]):
        a, b = nadji(u), nadji(v)
        if a != b:
            roditelj[a] = b
            stablo.append((u, v, w))
    return stablo

def prim(cvorovi, grane, s):
    u_stablu, stablo = {s}, []
    while len(u_stablu) < len(cvorovi):
        kandidati = [g for g in grane if (g[0] in u_stablu) != (g[1] in u_stablu)]
        g = min(kandidati, key=lambda g: g[2])
        stablo.append(g)
        u_stablu.update(g[:2])
    return stablo

def boruvka(cvorovi, grane):
    komp, stablo = {v: v for v in cvorovi}, []
    redni = {g: i for i, g in enumerate(grane)}   # resava izjednacene tezine
    while len(set(komp.values())) > 1:
        najbolja = {}
        for g in grane:
            a, b = komp[g[0]], komp[g[1]]
            if a != b:
                for k in (a, b):
                    if k not in najbolja or (g[2], redni[g]) < (najbolja[k][2], redni[najbolja[k]]):
                        najbolja[k] = g
        for g in najbolja.values():
            a, b = komp[g[0]], komp[g[1]]
            if a != b:
                stablo.append(g)
                for v in komp:
                    if komp[v] == a:
                        komp[v] = b
    return stablo

def prifer_niz(n, grane):
    susedi = {v: set() for v in range(1, n + 1)}
    for u, v in grane:
        susedi[u].add(v)
        susedi[v].add(u)
    niz = []
    for _ in range(n - 2):
        list_ = min(v for v in susedi if len(susedi[v]) == 1)
        sused = susedi[list_].pop()
        niz.append(sused)
        susedi[sused].remove(list_)
        del susedi[list_]
    return niz

def stablo_iz_niza(niz):
    n = len(niz) + 2
    stepen = {v: 1 + niz.count(v) for v in range(1, n + 1)}
    grane = []
    for x in niz:
        list_ = min(v for v in stepen if stepen[v] == 1)
        grane.append((list_, x))
        stepen[list_] = 0
        stepen[x] -= 1
    grane.append(tuple(v for v in stepen if stepen[v] == 1))
    return grane

if __name__ == "__main__":
    s = lista_suseda(CVOROVI, GRANE)
    print("BFS:", bfs(s, "A"))
    print("DFS:", dfs(s, "A"))
    for ime, T in [("Kruskal", kruskal(CVOROVI, GRANE)), ("Prim", prim(CVOROVI, GRANE, "A")),
                   ("Boruvka", boruvka(CVOROVI, GRANE))]:
        print(ime, T, sum(g[2] for g in T))
    oznake = {v: i + 1 for i, v in enumerate(CVOROVI)}
    T = [(oznake[u], oznake[v]) for u, v, _ in kruskal(CVOROVI, GRANE)]
    niz = prifer_niz(8, T)
    print("Priferov niz:", niz)
    print("Stablo iz niza:", stablo_iz_niza(niz))
