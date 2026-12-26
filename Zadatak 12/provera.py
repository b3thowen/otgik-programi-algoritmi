"""Poređenje algoritma iz planarnost.py sa nezavisnim ispitivanjem minora.

Po Vagnerovoj teoremi graf je planaran ako i samo ako nema minor K5 ni K3,3.
Za male grafove minor se može tražiti direktno, isprobavanjem svih načina da
se čvorovima minora dodele disjunktni povezani skupovi čvorova.
"""
from itertools import combinations, permutations, product

from planarnost import graf, planaran, podgraf_kuratovskog, tip_kuratovskog

K5 = [(i, j) for i, j in combinations(range(5), 2)]
K33 = [(i, j) for i in range(3) for j in range(3, 6)]


def povezan(g, s):
    stek, vidjen = [next(iter(s))], set()
    while stek:
        x = stek.pop()
        if x not in vidjen:
            vidjen.add(x)
            stek.extend(g[x] & s)
    return vidjen == s


def ima_minor(g, k, grane_minora):
    v = sorted(g)
    if len(v) < k or sum(len(g[x]) for x in v) // 2 < len(grane_minora):
        return False
    for oznake in product(range(-1, k), repeat=len(v)):
        delovi = [set() for _ in range(k)]
        for x, o in zip(v, oznake):
            if o >= 0:
                delovi[o].add(x)
        if not all(delovi):
            continue
        if (all(povezan(g, d) for d in delovi) and
                all(any(g[x] & delovi[j] for x in delovi[i])
                    for i, j in grane_minora)):
            return True
    return False


def klasa(n, izbor, permutacije):
    """Isti ključ za sve izomorfne grafove."""
    return min(tuple(sorted(tuple(sorted((p[u], p[v]))) for u, v in izbor))
               for p in permutacije)


def main(najvise=6):
    ukupno = planarnih = 0
    for n in range(3, najvise + 1):
        parovi = list(combinations(range(n), 2))
        permutacije = list(permutations(range(n)))
        pamceno = {}
        for maska in range(1 << len(parovi)):
            izbor = [p for i, p in enumerate(parovi) if maska >> i & 1]
            g = graf(izbor, range(n))
            a = planaran(g)
            if len(izbor) < 9:          # K3,3 ima 9, a K5 ima 10 grana
                b = True
            else:
                kljuc = klasa(n, izbor, permutacije)
                if kljuc not in pamceno:
                    pamceno[kljuc] = not (ima_minor(g, 5, K5)
                                          or ima_minor(g, 6, K33))
                b = pamceno[kljuc]
            assert a == b, (n, izbor, a, b)
            if not a:
                tip_kuratovskog(podgraf_kuratovskog(g))
            ukupno += 1
            planarnih += a
        print("n =", n, "provereno; ukupno grafova:", ukupno,
              "planarnih:", planarnih, flush=True)


if __name__ == "__main__":
    main()
