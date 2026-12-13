"""Stabla i sume: provera pet ekvivalentnih uslova iz rada.

Graf se zadaje skupom cvorova V i listom grana E (parovi cvorova), bez petlji
i paralelnih grana.
"""
from itertools import combinations


def susedi(V, E):
    s = {v: set() for v in V}
    for u, v in E:
        s[u].add(v)
        s[v].add(u)
    return s


def broj_komponenti(V, E):
    s, vidjen, k = susedi(V, E), set(), 0
    for start in V:
        if start in vidjen:
            continue
        k += 1
        vidjen.add(start)
        stek = [start]
        while stek:
            u = stek.pop()
            for v in s[u] - vidjen:
                vidjen.add(v)
                stek.append(v)
    return k


def povezan(V, E):
    return broj_komponenti(V, E) == 1


def aciklican(V, E):
    # Graf je suma ako i samo ako je |E| = |V| - omega(G).
    return len(E) == len(V) - broj_komponenti(V, E)


def broj_puteva(s, u, v, poseceni):
    if u == v:
        return 1
    return sum(broj_puteva(s, w, v, poseceni | {w}) for w in s[u] - poseceni)


# Pet uslova iz teoreme o karakterizaciji stabla
def uslov_1(V, E):
    s = susedi(V, E)
    ima_konturu = False
    for u, v in E:
        bez = [g for g in E if g != (u, v)]
        t = susedi(V, bez)
        if broj_puteva(t, u, v, {u}) > 0:  # obilaznica za granu uv
            ima_konturu = True
    return povezan(V, E) and not ima_konturu and len(s) > 0


def uslov_2(V, E):
    s = susedi(V, E)
    return all(broj_puteva(s, u, v, {u}) == 1 for u, v in combinations(V, 2))


def uslov_3(V, E):
    return povezan(V, E) and len(E) == len(V) - 1


def uslov_4(V, E):
    return povezan(V, E) and all(
        not povezan(V, [g for g in E if g != e]) for e in E)


def uslov_5(V, E):
    postojece = {frozenset(g) for g in E}
    return aciklican(V, E) and all(
        not aciklican(V, E + [p]) for p in combinations(V, 2)
        if frozenset(p) not in postojece)


if __name__ == "__main__":
    V = [1, 2, 3, 4, 5]
    E = [(1, 2), (1, 3), (3, 4), (3, 5)]
    print("Grane:", E)
    for i, f in enumerate([uslov_1, uslov_2, uslov_3, uslov_4, uslov_5], 1):
        print(f"uslov ({'i ii iii iv v'.split()[i-1]}):", f(V, E))
