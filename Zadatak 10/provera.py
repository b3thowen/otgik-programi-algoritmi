"""Provera programa iz ovog rada poredjenjem sa pretragom grubom silom.

1) Za sve multigrafove na 4 cvora (svaki par cvorova spojen sa 0, 1 ili 2 grane)
   uslov iz Teorema 105 i 106 poredi se sa potpunom pretragom Ojlerovih staza.
2) Algoritam ojlerova_staza proverava se funkcijom proveri_stazu.
3) Priferovo dekodiranje i kodiranje proveravaju se na svim nizovima za n <= 7.
"""
from itertools import combinations, product
from ojler import (je_ojlerov, je_polu_ojlerov, je_povezan,
                   ojlerova_staza, proveri_stazu)
from prifer import dekodiraj, kodiraj


def postoji_staza_grubom_silom(grane, zatvorena):
    """Isprobava sve redosledove grana kroz DFS. Vraca True ako Ojlerova staza postoji."""
    m = len(grane)
    cvorovi = {x for g in grane for x in g}

    def dfs(x, koristene, start):
        if len(koristene) == m:
            return (x == start) if zatvorena else True
        for i, (u, v) in enumerate(grane):
            if i in koristene or x not in (u, v):
                continue
            y = v if x == u else u
            if dfs(y, koristene | {i}, start):
                return True
        return False

    return any(dfs(s, frozenset(), s) for s in cvorovi)


def provera_ojlera():
    parovi = list(combinations(range(4), 2))
    broj = ojlerovih = polu = 0
    for mult in product(range(3), repeat=len(parovi)):
        grane = [p for p, k in zip(parovi, mult) for _ in range(k)]
        if not grane:
            continue
        broj += 1
        povezan = je_povezan(grane)
        ima_turu = postoji_staza_grubom_silom(grane, True)
        ima_put = postoji_staza_grubom_silom(grane, False)
        assert je_ojlerov(grane) == ima_turu, grane
        assert je_polu_ojlerov(grane) == (ima_put and not ima_turu), grane
        s = ojlerova_staza(grane)
        if ima_put:
            assert proveri_stazu(grane, s), grane
        else:
            assert s is None, grane
        ojlerovih += ima_turu
        polu += (ima_put and not ima_turu)
    print(f"multigrafovi na 4 cvora: provereno {broj}, Ojlerovih {ojlerovih}, polu-Ojlerovih {polu}")


def provera_prifera():
    ukupno = 0
    for n in range(2, 8):
        videna = set()
        for kod in product(range(1, n + 1), repeat=n - 2):
            grane = dekodiraj(list(kod))
            assert len(grane) == n - 1
            assert kodiraj(grane) == list(kod)
            videna.add(frozenset(frozenset(g) for g in grane))
            ukupno += 1
        assert len(videna) == n ** (n - 2)
    print(f"Priferovi nizovi za n <= 7: provereno {ukupno}")


if __name__ == "__main__":
    provera_ojlera()
    provera_prifera()
    print("Sve provere su prosle.")
