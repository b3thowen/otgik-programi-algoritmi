"""Hamiltonovi grafovi: uslovi iz rada i pretraga sa vraćanjem.

Graf je rečnik {čvor: skup suseda}. Potrebna je samo standardna biblioteka.
"""
from itertools import combinations


def graf(grane, cvorovi=()):
    """Pravi prost neorijentisan graf iz liste grana."""
    G = {v: set() for v in cvorovi}
    for u, v in grane:
        if u == v:
            raise ValueError("petlje nisu dozvoljene")
        G.setdefault(u, set()).add(v)
        G.setdefault(v, set()).add(u)
    return G


def broj_grana(G):
    return sum(len(s) for s in G.values()) // 2


def komponente(G, S=()):
    """Broj komponenata povezanosti grafa G - S."""
    preostali = set(G) - set(S)
    broj = 0
    while preostali:
        broj += 1
        stek = [preostali.pop()]
        while stek:
            for y in G[stek.pop()]:
                if y in preostali:
                    preostali.remove(y)
                    stek.append(y)
    return broj


def nesusedni_parovi(G):
    return [(u, v) for u, v in combinations(sorted(G), 2) if v not in G[u]]


def ore(G):
    """Teorema 1: dovoljan uslov za Hamiltonovu konturu."""
    n = len(G)
    return n >= 3 and all(len(G[u]) + len(G[v]) >= n
                          for u, v in nesusedni_parovi(G))


def dirak(G):
    """Teorema 2: d(v) >= n/2 za svaki čvor."""
    n = len(G)
    return n >= 3 and all(2 * len(G[v]) >= n for v in G)


def zatvorenje(G):
    """Vraća (zatvorenje grafa, redosled dodatih grana)."""
    H = {v: set(s) for v, s in G.items()}
    n = len(H)
    dodate = []
    promena = True
    while promena:
        promena = False
        for u, v in nesusedni_parovi(H):
            if len(H[u]) + len(H[v]) >= n:
                H[u].add(v)
                H[v].add(u)
                dodate.append((u, v))
                promena = True
    return H, dodate


def kompletan(G):
    return all(len(G[v]) == len(G) - 1 for v in G)


def ore_put(G):
    """Teorema 4: dovoljan uslov za Hamiltonov put."""
    n = len(G)
    return n >= 3 and all(len(G[u]) + len(G[v]) >= n - 1
                          for u, v in nesusedni_parovi(G))


def _produzi(G, put, iskorisceni, kontura):
    if len(put) == len(G):
        return not kontura or put[0] in G[put[-1]]
    for y in sorted(G[put[-1]]):
        if y not in iskorisceni:
            put.append(y)
            iskorisceni.add(y)
            if _produzi(G, put, iskorisceni, kontura):
                return True
            put.pop()
            iskorisceni.remove(y)
    return False


def nadji_konturu(G):
    """Hamiltonova kontura kao lista čvorova, ili None."""
    if len(G) < 3 or komponente(G) != 1 or any(len(G[v]) < 2 for v in G):
        return None
    s = min(G)
    put = [s]
    return put + [s] if _produzi(G, put, {s}, True) else None


def nadji_put(G):
    """Hamiltonov put kao lista čvorova, ili None."""
    if komponente(G) != 1:
        return None
    for s in sorted(G):
        put = [s]
        if _produzi(G, put, {s}, False):
            return put
    return None


def narusava_komponente(G, dodatak=0):
    """Prvi skup S sa omega(G - S) > |S| + dodatak, ili None.

    Ispituje sve neprazne prave podskupove, pa je samo za male grafove.
    """
    for k in range(1, len(G)):
        for S in combinations(sorted(G), k):
            if komponente(G, S) > k + dodatak:
                return set(S)
    return None


def nezavisan(G, I):
    return all(v not in G[u] for u, v in combinations(I, 2))


def uslov_nezavisnog_skupa(G, I):
    """Teorema 8: True ako skup I dokazuje da G nije Hamiltonov."""
    if not nezavisan(G, I):
        raise ValueError("skup nije nezavisan")
    return broj_grana(G) - sum(len(G[v]) - 2 for v in I) < len(G)


def ispravna_setnja(G, niz, kontura):
    """Proverava da li je niz Hamiltonova kontura, odnosno put."""
    if kontura:
        if len(G) < 3 or len(niz) != len(G) + 1 or niz[0] != niz[-1]:
            return False
        jezgro = niz[:-1]
    else:
        jezgro = niz
    return (len(jezgro) == len(G) and set(jezgro) == set(G)
            and all(b in G[a] for a, b in zip(niz, niz[1:])))


def ispitaj(G):
    """Procedura HAMILTON iz rada: (odgovor, razlog, kontura)."""
    n = len(G)
    if n < 3 or komponente(G) != 1:
        return False, "n < 3 ili graf nije povezan", None
    if any(len(G[v]) < 2 for v in G):
        return False, "postoji čvor stepena 1", None
    if any(komponente(G, {v}) > 1 for v in G):
        return False, "postoji razdvajajući čvor", None
    H, _ = zatvorenje(G)
    if kompletan(H):
        return True, "zatvorenje je kompletan graf", nadji_konturu(G)
    C = nadji_konturu(G)
    if C:
        return True, "pretraga je našla konturu", C
    return False, "pretraga nije našla konturu", None
