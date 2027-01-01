# Poredjenje algoritama sa potpunom pretragom na malim slucajnim primerima
import random
from itertools import combinations, permutations, product
from dijkstra import dijkstra
from najkraci_putevi import belman_ford, flojd_varsal
from stabla import kruskal, prim, boruvka, prifer_niz, stablo_iz_niza
from protok import maksimalni_protok, protok_min_cene
from transport import severozapadni_ugao, vogel, modi, trosak
from graf import lista_suseda

random.seed(14)
INF = float("inf")

def grubo_put(V, W, s, t):
    ost = [v for v in V if v not in (s, t)]
    best = 0 if s == t else INF
    if s != t:
        for k in range(len(ost) + 1):
            for p in permutations(ost, k):
                q = (s,) + p + (t,)
                best = min(best, sum(W.get((a, b), INF) for a, b in zip(q, q[1:])))
    return best

def povezan(V, T):
    kom = {V[0]}
    for _ in V:
        for u, v, *_ in T:
            if u in kom or v in kom:
                kom |= {u, v}
    return len(kom) == len(V)

# 1) najkraci putevi i MST na 300 povezanih grafova sa 5 cvorova
V = "abcde"
broj = 0
while broj < 300:
    G = [(u, v, random.randint(1, 9)) for u, v in combinations(V, 2) if random.random() < 0.6]
    if not povezan(V, G):
        continue
    broj += 1
    usmerene = G + [(v, u, w) for u, v, w in G]
    W = {(u, v): w for u, v, w in usmerene}
    tacno = {v: grubo_put(V, W, "a", v) for v in V}
    assert dijkstra(lista_suseda(V, G), "a")[0] == tacno
    assert belman_ford(V, usmerene, "a") == tacno
    assert flojd_varsal(V, usmerene)["a"] == tacno
    najmanje = min(sum(g[2] for g in T) for T in combinations(G, 4) if povezan(V, T))
    for T in (kruskal(V, G), prim(V, G, "a"), boruvka(V, G)):
        assert povezan(V, T) and len(T) == 4 and sum(g[2] for g in T) == najmanje
print("najkraci putevi i MST: 300 grafova, u redu")

# 2) Priferov niz: svi nizovi za n = 3,...,7
for n in range(3, 8):
    for niz in product(range(1, n + 1), repeat=n - 2):
        assert prifer_niz(n, stablo_iz_niza(list(niz))) == list(niz)
    print("Prifer n =", n, ":", n ** (n - 2), "nizova, u redu")

# 3) maksimalni protok = minimalni rez
for _ in range(500):
    L = [(u, v, random.randint(1, 9)) for u, v in combinations("sabct", 2) if random.random() < 0.7]
    L += [("s", "a", 1), ("c", "t", 1)]
    L = list({(u, v): (u, v, c) for u, v, c in L}.values())
    rez = min(sum(c for u, v, c in L if u in S and v not in S)
              for k in range(4) for x in combinations("abc", k) for S in [{"s", *x}])
    assert maksimalni_protok(L, "s", "t")[0] == rez
print("maksimalni protok: 500 mreza, u redu")

# 4) protok minimalne cene: poredjenje sa svim celobrojnim protocima
for _ in range(150):
    L = [(u, v, random.randint(1, 3), random.randint(1, 9)) for u, v in combinations("sabt", 2)]
    F = maksimalni_protok([(u, v, c) for u, v, c, _ in L], "s", "t")[0]
    best = INF
    for f in product(*[range(c + 1) for _, _, c, _ in L]):
        b = {x: 0 for x in "sabt"}
        for (u, v, _, _), q in zip(L, f):
            b[u] += q
            b[v] -= q
        if b["a"] == 0 and b["b"] == 0 and b["s"] == F:
            best = min(best, sum(q * l[3] for q, l in zip(f, L)))
    assert protok_min_cene(L, "s", "t", F)[0] == best
print("protok minimalne cene: 150 mreza, u redu")

# 5) transportni problem 3x3 sa potpunom pretragom
def raspodele(a, b):
    if not a:
        yield []
        return
    for x in product(*[range(min(a[0], bj) + 1) for bj in b]):
        if sum(x) == a[0]:
            for ostatak in raspodele(a[1:], [bj - xj for bj, xj in zip(b, x)]):
                yield [x] + ostatak

for _ in range(150):
    a = [random.randint(1, 5) for _ in range(3)]
    s = sum(a)
    p, q = sorted(random.randint(0, s) for _ in range(2))
    b = [p, q - p, s - q]
    C = [[random.randint(1, 9) for _ in range(3)] for _ in range(3)]
    best = min(sum(X[i][j] * C[i][j] for i in range(3) for j in range(3)) for X in raspodele(a, b))
    for X0 in (severozapadni_ugao(a, b), vogel(a, b, C)):
        assert trosak(modi(X0, C)[0], C) == best
print("transportni problem: 150 primera, u redu")
