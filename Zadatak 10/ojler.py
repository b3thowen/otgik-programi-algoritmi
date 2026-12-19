"""Ojlerov graf: provera uslova i odredjivanje Ojlerove ture / puta.

Graf se zadaje listom grana (u, v). Dozvoljene su paralelne grane,
ali ne i petlje (kao u Zadatku 10). Pokretanje: python ojler.py
"""
from collections import defaultdict


def napravi_listu_susedstva(grane):
    """Vraca recnik: cvor -> lista parova (sused, indeks grane)."""
    sused = defaultdict(list)
    for i, (u, v) in enumerate(grane):
        sused[u].append((v, i))
        sused[v].append((u, i))
    return sused


def je_povezan(grane):
    """Povezanost se gleda samo na cvorovima koji imaju bar jednu granu."""
    sused = napravi_listu_susedstva(grane)
    if not sused:
        return True
    start = next(iter(sused))
    videni = {start}
    stek = [start]
    while stek:
        x = stek.pop()
        for y, _ in sused[x]:
            if y not in videni:
                videni.add(y)
                stek.append(y)
    return len(videni) == len(sused)


def neparni_cvorovi(grane):
    sused = napravi_listu_susedstva(grane)
    return sorted(v for v in sused if len(sused[v]) % 2 == 1)


def je_ojlerov(grane):
    return je_povezan(grane) and len(neparni_cvorovi(grane)) == 0


def je_polu_ojlerov(grane):
    """Polu-Ojlerov u smislu Teoreme 106: nije Ojlerov, a ima Ojlerov put."""
    return je_povezan(grane) and len(neparni_cvorovi(grane)) == 2


def ojlerova_staza(grane, start=None):
    """Hirholcerov algoritam. Vraca listu cvorova ture/puta ili None."""
    if not grane:
        return None
    neparni = neparni_cvorovi(grane)
    if not je_povezan(grane) or len(neparni) not in (0, 2):
        return None
    sused = napravi_listu_susedstva(grane)
    if neparni:
        if start is not None and start not in neparni:
            return None
        start = neparni[0] if start is None else start
    elif start is None:
        start = min(sused)
    iskoriscena = [False] * len(grane)
    pok = defaultdict(int)          # sledeca neprovevena grana u listi cvora
    stek = [start]
    rezultat = []
    while stek:
        x = stek[-1]
        while pok[x] < len(sused[x]) and iskoriscena[sused[x][pok[x]][1]]:
            pok[x] += 1
        if pok[x] == len(sused[x]):
            rezultat.append(stek.pop())
        else:
            y, i = sused[x][pok[x]]
            iskoriscena[i] = True
            stek.append(y)
    rezultat.reverse()
    return rezultat


def proveri_stazu(grane, staza):
    """Proverava da staza koristi svaku granu tacno jednom."""
    if staza is None or len(staza) != len(grane) + 1:
        return False
    preostalo = sorted(tuple(sorted(g)) for g in grane)
    for a, b in zip(staza, staza[1:]):
        par = tuple(sorted((a, b)))
        if par not in preostalo:
            return False
        preostalo.remove(par)
    return not preostalo


def ispisi(naziv, grane):
    print(naziv)
    print("  grane:", grane)
    print("  povezan:", je_povezan(grane), "| neparni cvorovi:", neparni_cvorovi(grane))
    if je_ojlerov(grane):
        print("  Ojlerov graf")
    elif je_polu_ojlerov(grane):
        print("  polu-Ojlerov graf")
    else:
        print("  nije ni Ojlerov ni polu-Ojlerov")
    s = ojlerova_staza(grane)
    if s is not None:
        print("  staza:", " ".join(map(str, s)), "| ispravna:", proveri_stazu(grane, s))
    print()


if __name__ == "__main__":
    # Sedam mostova Kenigsberga: b je ostrvo (Kneiphof), a i c su obale,
    # d je istocni deo grada (oznake kao na slici u radu)
    kenigsberg = [("a", "b"), ("a", "b"), ("b", "c"), ("b", "c"),
                  ("a", "d"), ("b", "d"), ("c", "d")]
    ispisi("Sedam mostova Kenigsberga", kenigsberg)
    # G1 i G2 iz Primera 15 u prilogu (a, b, c, d)
    g1 = [("a", "b"), ("a", "b"), ("b", "c"), ("b", "c"), ("a", "d"), ("c", "d")]
    g2 = g1 + [("a", "c")]
    ispisi("Primer 15: G1", g1)
    ispisi("Primer 15: G2", g2)
