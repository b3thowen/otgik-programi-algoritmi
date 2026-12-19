"""Stablo iz Priferovog koda, njegova veza sa Ojlerovim grafom i tezinski graf.

Za stablo T kod svake grane dupliramo i dobijamo multigraf 2T u kome su svi
stepeni parni, pa on ima Ojlerovu turu (obilazak stabla). Tezina ture je 2w(T).
"""
from prifer import dekodiraj
from ojler import (je_ojlerov, je_polu_ojlerov, neparni_cvorovi,
                   ojlerova_staza, proveri_stazu)


def tezina_staze(staza, tezine):
    """tezine: recnik {frozenset({u, v}): w}. Zbir tezina grana duz staze."""
    return sum(tezine[frozenset(par)] for par in zip(staza, staza[1:]))


if __name__ == "__main__":
    kod = [4, 4, 2, 5, 5, 2]
    stablo = dekodiraj(kod)
    print("Stablo iz koda", kod, "ima grane", stablo)
    print("neparni cvorovi stabla:", neparni_cvorovi(stablo))
    print("Ojlerov:", je_ojlerov(stablo), "| polu-Ojlerov:", je_polu_ojlerov(stablo))

    udvostruceno = stablo + stablo
    tura = ojlerova_staza(udvostruceno, start=1)
    print("Ojlerova tura u 2T:", " ".join(map(str, tura)),
          "| ispravna:", proveri_stazu(udvostruceno, tura))

    tezine = {frozenset(g): w for g, w in zip(stablo, [3, 2, 4, 1, 5, 2, 6])}
    wT = sum(tezine.values())
    print("tezine:", {tuple(sorted(k)): w for k, w in tezine.items()})
    print("w(T) =", wT, "| tezina ture u 2T =", tezina_staze(tura, tezine), "= 2w(T) =", 2 * wT)
