"""Grafovi iz rada i provera brojčanih tvrdnji iz primera."""
from math import sqrt
from matrice import (susedstvo, incidencija, laplasova, laplasova_usmerenog,
                     proizvod, transponovana, ispisi)
from setnje import stepen, broj_setnji
from spektar import sopstvene_vrednosti, put, kontura, zvezda, bipartitan
from kirhof import broj_stabala

# prost graf G1: trougao sa "repom"
G1 = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
# Kenigsberški mostovi, A=1, B=2, C=3, D=4
MOSTOVI = [(1, 2), (1, 2), (1, 3), (1, 3), (1, 4), (2, 4), (3, 4)]
# usmeren graf H
H = [(1, 2), (2, 1), (1, 3), (3, 2), (3, 4), (4, 1)]
# bipartitan graf sa temenima a..f = 1..6
BIP = [(1, 4), (1, 5), (2, 4), (2, 5), (2, 6), (3, 5), (3, 6)]
# dva trougla spojena mostom
DVA_TROUGLA = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5), (4, 6), (5, 6)]
# par grafova sa istim Laplasovim spektrom
H1 = [(1, 3), (1, 4), (1, 5), (1, 6), (2, 5), (2, 6), (3, 4)]
H2 = [(1, 3), (1, 5), (1, 6), (2, 3), (2, 5), (2, 6), (3, 4)]


def blizu(a, b):
    return len(a) == len(b) and all(abs(x - y) < 1e-8 for x, y in zip(a, b))


def signal(n, grane, f):
    L = laplasova(n, grane)
    return sum(f[i] * L[i][j] * f[j] for i in range(n) for j in range(n))


def main():
    A = susedstvo(5, G1)
    assert stepen(A, 2) == [[2, 1, 1, 1, 0], [1, 2, 1, 1, 0], [1, 1, 3, 0, 1],
                            [1, 1, 0, 2, 0], [0, 0, 1, 0, 1]]
    assert sum(stepen(A, 3)[i][i] for i in range(5)) == 6
    assert broj_stabala(5, G1) == 3
    assert susedstvo(4, MOSTOVI) == [[0, 2, 2, 1], [2, 0, 0, 1],
                                     [2, 0, 0, 1], [1, 1, 1, 0]]
    assert broj_stabala(4, MOSTOVI) == 21
    M = incidencija(4, H, usmeren=True)
    assert proizvod(M, transponovana(M)) == laplasova_usmerenog(4, H) == [
        [4, -2, -1, -1], [-2, 3, -1, 0], [-1, -1, 3, -1], [-1, 0, -1, 2]]
    assert broj_setnji(susedstvo(6, BIP), 1, 4, 3) == 4
    P4 = susedstvo(4, put(4))
    assert stepen(P4, 7) == [[0, 13, 0, 8], [13, 0, 21, 0],
                             [0, 21, 0, 13], [8, 0, 13, 0]]
    P3 = susedstvo(3, put(3))
    assert broj_setnji(P3, 1, 2, 2024) == 0
    assert broj_setnji(P3, 1, 3, 2024) == 2 ** 1011
    K23 = bipartitan(2, 3)
    assert signal(5, K23, [1, 1, 1, 1, 1]) == 0
    assert signal(5, K23, [1, 1, -4, -3, 5]) == 114
    assert broj_stabala(5, K23) == 12
    assert blizu(sopstvene_vrednosti(laplasova(4, put(4))),
                 [0, 2 - sqrt(2), 2, 2 + sqrt(2)])
    lam = sopstvene_vrednosti(laplasova(6, DVA_TROUGLA))[1]
    assert abs(lam - (5 - sqrt(17)) / 2) < 1e-8
    s = [0, 3 - sqrt(5), 2, 3, 3, 3 + sqrt(5)]
    assert blizu(sopstvene_vrednosti(laplasova(6, H1)), s)
    assert blizu(sopstvene_vrednosti(laplasova(6, H2)), s)
    assert broj_stabala(6, H1) == broj_stabala(6, H2)
    for g in (zvezda(5), kontura(4)):
        assert blizu(sopstvene_vrednosti(susedstvo(5, g)), [-2, 0, 0, 0, 2])
    ispisi("L(H)", laplasova_usmerenog(4, H))
    print("G1:", [round(x, 4) for x in sopstvene_vrednosti(laplasova(5, G1))])
    print("t(H1) =", broj_stabala(6, H1))
    print("Svi primeri iz rada su provereni.")


if __name__ == "__main__":
    main()
