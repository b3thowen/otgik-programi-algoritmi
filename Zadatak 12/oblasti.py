"""Oblasti ravanskog crteža sa pravim granama i njihovi stepeni."""
from math import atan2


def seku_se(p, q, r, s):
    def smer(a, b, c):
        x = (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
        return 0 if abs(x) < 1e-9 else (1 if x > 0 else -1)

    def na_duzi(a, b, c):
        return (smer(a, b, c) == 0
                and min(a[0], b[0]) - 1e-9 <= c[0] <= max(a[0], b[0]) + 1e-9
                and min(a[1], b[1]) - 1e-9 <= c[1] <= max(a[1], b[1]) + 1e-9)

    if smer(p, q, r) * smer(p, q, s) < 0 and smer(r, s, p) * smer(r, s, q) < 0:
        return True
    return any(na_duzi(a, b, c) for a, b, c in
               ((p, q, r), (p, q, s), (r, s, p), (r, s, q))
               if c != a and c != b)


def bez_preseka(polozaj, grane):
    """True ako se nikoje dve grane crteža ne seku i nijedna ne prolazi kroz čvor."""
    for i, (a, b) in enumerate(grane):
        for c, d in grane[i + 1:]:
            if seku_se(polozaj[a], polozaj[b], polozaj[c], polozaj[d]):
                return False
        for v in polozaj:
            if v not in (a, b) and seku_se(polozaj[a], polozaj[b],
                                           polozaj[v], polozaj[v]):
                return False
    return True


def oblasti(polozaj, grane):
    """Svaka oblast je niz čvorova na njenom rubu (graf mora biti povezan)."""
    susedi = {v: [] for v in polozaj}
    for a, b in grane:
        susedi[a].append(b)
        susedi[b].append(a)
    for v in susedi:
        x, y = polozaj[v]
        susedi[v].sort(key=lambda u: atan2(polozaj[u][1] - y, polozaj[u][0] - x))
    preostali = {(u, v) for u in susedi for v in susedi[u]}
    rez = []
    while preostali:
        start = min(preostali, key=str)
        u, v = start
        rub = []
        while True:
            preostali.discard((u, v))
            rub.append(u)
            i = susedi[v].index(u)
            u, v = v, susedi[v][i - 1]
            if (u, v) == start:
                break
        rez.append(rub)
    return rez


def stepeni_oblasti(polozaj, grane):
    return sorted(len(f) for f in oblasti(polozaj, grane))
