"""Primeri iz rada. Pokretanje: python primeri.py"""
from itertools import combinations
from hamilton import *


def iz_teksta(s, cvorovi=""):
    return graf([(e[0], e[1]) for e in s.split()], cvorovi)


def kompletan_graf(n):
    return graf(combinations(range(1, n + 1), 2))


def bipartitni(m, n):
    return graf([(f"x{i}", f"y{j}") for i in range(m) for j in range(n)])


def petersen():
    return graf([(i, (i + 1) % 5) for i in range(5)]
                + [(i, i + 5) for i in range(5)]
                + [(5 + i, 5 + (i + 2) % 5) for i in range(5)])


# Primer 1
HERSEL = "ad ac db cb ae af dj ck bg bh ej ei fi fk jg gi ih hk"
G1 = iz_teksta(HERSEL)
G2 = iz_teksta(HERSEL + " ef")
# Primeri 4, 5 i 6
G4 = iz_teksta("ac ad ab bc bd cd cf ce de df ef")
G5 = iz_teksta("ab ac ad bc bd cd xa xb")
G6 = iz_teksta("ab ac ad bc be de")
# Primer 10
MREZA = iz_teksta("ab bc ad de ch hg ef fg bj do fm hq "
                  "ij jk op pq nm ml io on jp pm kq ql")
# Primer 11
M3 = iz_teksta("ab bc de ef gh hi ad dg be eh cf fi")
V = iz_teksta("ab bc cf fi ih hg gd da de fj")


def main():
    assert ispravna_setnja(G1, list("dacbhkfiejg"), False)
    assert ispravna_setnja(G2, list("dbcaefkhigjd"), True)
    assert nadji_konturu(G1) is None
    print("Primer 1: put u G1 i kontura u G2 su ispravni; G1 nema konturu")

    for n in range(3, 8):
        assert nadji_konturu(kompletan_graf(n))
    print("Primer 2: K3 do K7 imaju Hamiltonovu konturu")

    def parni(G):  # povezani grafovi: Ojlerov ako su svi stepeni parni
        return komponente(G) == 1 and all(len(G[v]) % 2 == 0 for v in G)

    leptir = iz_teksta("ab bc ca cd de ec")
    ciklus = iz_teksta("ab bc cd de ea")
    zvezda = iz_teksta("ab ac ad")
    for G, ojler, hamilton in ((leptir, True, False),
                               (kompletan_graf(4), False, True),
                               (ciklus, True, True),
                               (zvezda, False, False)):
        assert parni(G) == ojler and (nadji_konturu(G) is not None) == hamilton
    print("Primer 3: sve četiri kombinacije Ojler/Hamilton")

    assert ore(G4) and dirak(G4)
    assert ispravna_setnja(G4, list("abcefda"), True)
    print("Primer 4: Ore i Dirak važe, kontura a b c e f d a")

    assert ore(G5) and not dirak(G5)
    assert ispravna_setnja(G5, list("axbcda"), True)
    print("Primer 5: Ore važi, Dirak ne")

    H, dodate = zatvorenje(G6)
    assert not ore(G6) and kompletan(H)
    assert ispravna_setnja(G6, list("acbeda"), True)
    print("Primer 6: Ore ne važi, zatvorenje je K5, dodate grane:",
          " ".join(u + v for u, v in dodate))

    assert not ore(bipartitni(3, 4)) and nadji_konturu(bipartitni(3, 4)) is None
    assert ore_put(bipartitni(3, 4)) and nadji_put(bipartitni(3, 4))
    print("Primer 7: K3,4 ima put, nema konturu")

    assert not ore(ciklus) and not dirak(ciklus) and nadji_konturu(ciklus)
    print("Primer 8: C5 ima konturu, a ne ispunjava uslove Orea i Diraka")

    K23 = bipartitni(3, 2)
    assert komponente(K23, {"y0", "y1"}) == 3
    print("Primer 9: K2,3 minus dva čvora ima 3 komponente")

    assert komponente(MREZA, "bdfh") == 5 and komponente(MREZA, "jmoq") == 6
    assert nadji_put(MREZA) is None
    print("Primer 10: omega = 5 za S = {b,d,f,h}, 6 za S = {j,m,o,q}")

    assert komponente(M3, "bdfh") == 5 and komponente(V, "bdfh") == 6
    print("Primer 11: mreža 3x3 i graf sa visećim čvorovima")

    assert komponente(G1, "abijk") == 6
    assert uslov_nezavisnog_skupa(G1, "abijk")
    print("Primer 12: Heršelov graf, omega = 6 > 5 i 18 - 8 = 10 < 11")

    P = petersen()
    assert nadji_konturu(P) is None and narusava_komponente(P) is None
    put = nadji_put(P)
    assert ispravna_setnja(P, put, False)
    print("Primer 13: Petersenov graf ima put", put, "a nema konturu")

    assert nadji_konturu(G6) == list("acbeda")
    print("Primer 14: pretraga u G6 daje a c b e d a")

    for ime, G in (("G1", G1), ("G2", G2), ("G6", G6)):
        print(ime, ispitaj(G))


if __name__ == "__main__":
    main()
