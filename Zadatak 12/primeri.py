"""Grafovi iz rada i provera tvrdnji iz primera."""
from math import cos, sin, pi

from planarnost import (graf, planaran, ima_trougao, podgraf_kuratovskog,
                        tip_kuratovskog, oblasti_bloka)
from oblasti import bez_preseka, stepeni_oblasti


def E(s):
    return [tuple(x) for x in s.split()]


def krug(prefiks, r, pomeraj=0):
    return {prefiks + str(i): (r * cos(pi / 2 + pomeraj + 2 * pi * i / 5),
                               r * sin(pi / 2 + pomeraj + 2 * pi * i / 5))
            for i in range(5)}


def dodekaedar():
    pol = {}
    pol.update(krug("o", 5))
    pol.update(krug("p", 3.5))
    pol.update(krug("q", 2.4, pi / 5))
    pol.update(krug("r", 1.3, pi / 5))
    g = []
    for i in range(5):
        j = (i + 1) % 5
        g += [("o%d" % i, "o%d" % j), ("o%d" % i, "p%d" % i),
              ("p%d" % i, "q%d" % i), ("q%d" % i, "p%d" % j),
              ("q%d" % i, "r%d" % i), ("r%d" % i, "r%d" % j)]
    return pol, g


# Planarni crteži: (položaji čvorova, grane)
K4 = ({"a": (0, 2), "b": (-1.8, -1), "c": (1.8, -1), "d": (0, 0)},
      E("ab ac ad bc bd cd"))
Q3 = ({"a": (-2, -2), "b": (2, -2), "c": (2, 2), "d": (-2, 2),
       "h": (-1, -1), "g": (1, -1), "f": (1, 1), "e": (-1, 1)},
      E("ab bc cd de ef fg gh ha ad bg cf eh"))     # ujedno graf V1
K27 = ({"a": (0, 1.8), "b": (0, -1.8),
        **{str(i): (i - 4, 0) for i in range(1, 8)}},
       [(x, str(i)) for x in "ab" for i in range(1, 8)])
HERSEL = ({"a": (0, 3), "b": (0, -3), "d": (-3, 0), "c": (3, 0),
           "j": (-2, 0), "k": (2, 0), "i": (0, 0), "e": (-1, 1),
           "f": (1, 1), "g": (-1, -1), "h": (1, -1)},
          E("ad ac ae af dj db ck cb ej ei fi fk jg kh gi hi gb hb"))
# isti graf, dva crteža: viseća grana van kvadrata i unutar trougla
H1 = ({"a": (-1.5, -1.5), "b": (1.5, -1.5), "c": (1.5, 1.5),
       "d": (-1.5, 1.5), "e": (2.8, -2.6)}, E("ab bc cd da ac be"))
H2 = ({**H1[0], "e": (0.4, -0.5)}, H1[1])
OKTAEDAR = ({"a": (0, 3), "b": (-2.7, -1.5), "c": (2.7, -1.5),
             "d": (0, -0.8), "e": (0.7, 0.4), "f": (-0.7, 0.4)},
            E("ab bc ca de ef fd ae af bd bf cd ce"))
K5_BEZ = ({"a": (0, 3), "b": (-2.7, -1.5), "c": (2.7, -1.5),
           "d": (0, 1), "e": (0, -.2)},
          E("ab ac bc ad bd cd be ce de"))
K33_BEZ = ({"1": (0, 2), "x": (-2, 0), "y": (0, 0), "z": (2, 0),
            "2": (0, -2), "3": (1, 0)},
           E("1x 1y 1z 2x 2y 2z 3y 3z"))

# Grafovi za ispitivanje planarnosti (samo grane)
K5 = E("ab ac ad ae bc bd be cd ce de")
K33 = E("ax ay az bx by bz cx cy cz")
G_SLAJD = E("gh hi ij ge ea jf fd ab bc cd ef hc ib")
V1 = Q3[1]
V2 = V1 + E("af be")
PETERSEN = E("fg gh hi ij jf fa gb hc id je ac ce eb bd da")
Q4 = [(i, i ^ (1 << k)) for i in range(16) for k in range(4)
      if i < (i ^ (1 << k))]


def proveri():
    crtezi = {"K4": (K4, [3] * 4), "Q3": (Q3, [4] * 6),
              "K2,7": (K27, [4] * 7), "Herselov": (HERSEL, [4] * 9),
              "dodekaedar": (dodekaedar(), [5] * 12),
              "H1": (H1, [3, 3, 6]), "H2": (H2, [3, 4, 5]),
              "oktaedar": (OKTAEDAR, [3] * 8),
              "K5 bez grane": (K5_BEZ, [3] * 6),
              "K3,3 bez grane": (K33_BEZ, [4] * 4)}
    for ime, ((pol, gr), ocekivano) in crtezi.items():
        assert bez_preseka(pol, gr), ime
        st = stepeni_oblasti(pol, gr)
        assert st == ocekivano, (ime, st)
        assert len(st) == len(gr) - len(pol) + 2, ime
        assert sum(st) == 2 * len(gr), ime
        assert planaran(graf(gr)), ime
        print("%-15s n=%2d m=%2d f=%2d stepeni oblasti %s"
              % (ime, len(pol), len(gr), len(st), st))
    neplanarni = {"K5": K5, "K3,3": K33, "G (slajd)": G_SLAJD, "V2": V2,
                  "Petersen": PETERSEN, "Q4": Q4}
    for ime, gr in neplanarni.items():
        g = graf(gr)
        assert not planaran(g), ime
        k = podgraf_kuratovskog(g)
        tip, glavni = tip_kuratovskog(k)
        print("%-15s nije planaran: %s, čvorovi grananja %s" % (ime, tip, glavni))
    assert not ima_trougao(graf(V2)) and len(V2) == 14
    zapis = []
    assert oblasti_bloka(graf(K33), zapis) is None
    print("Tok algoritma za K3,3:", zapis)


if __name__ == "__main__":
    proveri()
