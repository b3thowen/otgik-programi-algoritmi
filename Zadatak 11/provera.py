"""Provera teorema na svim označenim grafovima sa 3 do 6 čvorova.

Postojanje konture i puta ovde se utvrđuje isprobavanjem svih permutacija,
nezavisno od pretrage sa vraćanjem. Ovo nije dokaz teorema.
"""
from itertools import combinations, permutations
from hamilton import *


def gruba_sila(G, kontura):
    cvorovi = sorted(G)
    if kontura:
        prvi, ostali = cvorovi[0], cvorovi[1:]
        return any(ispravna_setnja(G, [prvi, *p, prvi], True)
                   for p in permutations(ostali))
    return any(ispravna_setnja(G, list(p), False)
               for p in permutations(cvorovi))


def main():
    ukupno = hamiltonovi = polu = 0
    for n in range(3, 7):
        parovi = list(combinations(range(n), 2))
        for maska in range(1 << len(parovi)):
            G = graf([e for i, e in enumerate(parovi) if maska >> i & 1],
                     range(n))
            ukupno += 1
            h = gruba_sila(G, True)
            p = gruba_sila(G, False)
            hamiltonovi += h
            polu += p
            assert (nadji_konturu(G) is not None) == h
            assert (nadji_put(G) is not None) == p
            assert ispitaj(G)[0] == h
            # dovoljni uslovi
            if dirak(G):
                assert ore(G)
            if ore(G):
                assert h
            if ore_put(G):
                assert p
            assert gruba_sila(zatvorenje(G)[0], True) == h
            for u, v in nesusedni_parovi(G):
                if len(G[u]) + len(G[v]) >= n:
                    H = {x: set(s) for x, s in G.items()}
                    H[u].add(v)
                    H[v].add(u)
                    assert gruba_sila(H, True) == h
            # potrebni uslovi
            if h:
                assert narusava_komponente(G, 0) is None
            if p:
                assert narusava_komponente(G, 1) is None
            for k in range(1, n):
                for I in combinations(range(n), k):
                    if nezavisan(G, I) and uslov_nezavisnog_skupa(G, I):
                        assert not h
    print("grafova:", ukupno)
    print("Hamiltonovih:", hamiltonovi)
    print("polu-Hamiltonovih:", polu)
    print("Sve provere su prošle.")


if __name__ == "__main__":
    main()
