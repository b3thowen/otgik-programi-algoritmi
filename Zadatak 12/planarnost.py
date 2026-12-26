"""Ispitivanje planarnosti prostog grafa.

Graf se zadaje kao rečnik: čvor -> skup suseda.
Algoritam Demukrona, Malgranža i Pertuisea, a za neplanarne grafove
izdvajanje podgrafa Kuratovskog izbacivanjem grana.
"""


def graf(grane, cvorovi=()):
    g = {v: set() for v in cvorovi}
    for u, v in grane:
        if u == v:
            raise ValueError("graf mora biti prost: petlja " + str(u))
        g.setdefault(u, set()).add(v)
        g.setdefault(v, set()).add(u)
    return g


def grane(g):
    skup = {frozenset((u, v)) for u in g for v in g[u]}
    return sorted((tuple(sorted(e, key=str)) for e in skup), key=str)


def ima_trougao(g):
    return any(g[u] & g[v] for u, v in grane(g))


def krsi_granicu(g):
    """True ako broj grana sam po sebi pokazuje da graf nije planaran."""
    n, m = len(g), len(grane(g))
    if n < 3:
        return False
    if m > 3 * n - 6:
        return True
    return m > 2 * n - 4 and not ima_trougao(g)


def blokovi(g):
    """Blokovi grafa (maksimalni delovi bez reznih čvorova), kao liste grana."""
    broj, low, stek, rez = {}, {}, [], []

    def obidji(u, roditelj):
        broj[u] = low[u] = len(broj)
        for v in g[u]:
            if v not in broj:
                stek.append((u, v))
                obidji(v, u)
                low[u] = min(low[u], low[v])
                if low[v] >= broj[u]:
                    blok = []
                    while True:
                        e = stek.pop()
                        blok.append(e)
                        if e == (u, v):
                            break
                    rez.append(blok)
            elif v != roditelj and broj[v] < broj[u]:
                stek.append((u, v))
                low[u] = min(low[u], broj[v])

    for v in g:
        if v not in broj:
            obidji(v, None)
    return rez


def nadji_konturu(g):
    put, na_putu, poseceni = [], set(), set()

    def obidji(u, roditelj):
        put.append(u)
        na_putu.add(u)
        poseceni.add(u)
        for v in sorted(g[u], key=str):
            if v == roditelj:
                continue
            if v in na_putu:
                return put[put.index(v):]
            if v not in poseceni:
                k = obidji(v, u)
                if k:
                    return k
        put.pop()
        na_putu.remove(u)
        return None

    return obidji(min(g, key=str), None)


def fragmenti(g, cvorovi_h, grane_h):
    """Delovi grafa G koji još nisu nacrtani, sa čvorovima kojima su vezani za H."""
    rez = []
    for u, v in grane(g):
        if u in cvorovi_h and v in cvorovi_h and frozenset((u, v)) not in grane_h:
            rez.append((set(), {u, v}))
    obidjeni = set()
    for s in sorted(g, key=str):
        if s in cvorovi_h or s in obidjeni:
            continue
        unutra, kontakti, stek = {s}, set(), [s]
        while stek:
            x = stek.pop()
            for y in g[x]:
                if y in cvorovi_h:
                    kontakti.add(y)
                elif y not in unutra:
                    unutra.add(y)
                    stek.append(y)
        obidjeni |= unutra
        rez.append((unutra, kontakti))
    return rez


def put_kroz_fragment(g, unutra, kontakti):
    a = min(kontakti, key=str)
    if not unutra:
        return sorted(kontakti, key=str)
    pret, red = {a: None}, [a]
    for x in red:
        for y in sorted(g[x], key=str):
            if y in pret:
                continue
            if y in unutra:
                pret[y] = x
                red.append(y)
            elif y in kontakti and x != a:
                put = [y]
                while x is not None:
                    put.append(x)
                    x = pret[x]
                return put[::-1]
    raise RuntimeError("blok bez drugog kontaktnog čvora")


def oblasti_bloka(g, zapis=None):
    """Oblasti planarnog crteža 2-povezanog grafa, ili None ako on ne postoji."""
    n, m = len(g), len(grane(g))
    if m > 3 * n - 6:
        return None
    k = nadji_konturu(g)
    cvorovi_h = set(k)
    grane_h = {frozenset((k[i], k[i - 1])) for i in range(len(k))}
    oblasti = [list(k), list(k)[::-1]]
    if zapis is not None:
        zapis.append(("kontura", list(k), len(oblasti)))
    while len(grane_h) < m:
        izbor = None
        for unutra, kontakti in fragmenti(g, cvorovi_h, grane_h):
            moguce = [i for i, f in enumerate(oblasti) if kontakti <= set(f)]
            if not moguce:
                if zapis is not None:
                    zapis.append(("blokiran", sorted(unutra, key=str),
                                  sorted(kontakti, key=str)))
                return None
            if izbor is None or (len(moguce) == 1 and len(izbor[2]) > 1):
                izbor = (unutra, kontakti, moguce)
        unutra, kontakti, moguce = izbor
        put = put_kroz_fragment(g, unutra, kontakti)
        f = oblasti.pop(moguce[0])
        i = f.index(put[0])
        f = f[i:] + f[:i]
        j = f.index(put[-1])
        srednji = put[1:-1]
        oblasti.append(f[:j + 1] + srednji[::-1])
        oblasti.append(f[j:] + [f[0]] + srednji)
        cvorovi_h |= set(put)
        grane_h |= {frozenset(p) for p in zip(put, put[1:])}
        if zapis is not None:
            zapis.append(("put", put, len(oblasti)))
    return oblasti


def planaran(g):
    if krsi_granicu(g):
        return False
    for blok in blokovi(g):
        if len(blok) > 1 and oblasti_bloka(graf(blok)) is None:
            return False
    return True


def podgraf_kuratovskog(g):
    """Za neplanaran graf vraća grane podgrafa homeomorfnog sa K5 ili K3,3."""
    if planaran(g):
        return None
    ostale = grane(g)
    for e in list(ostale):
        proba = [x for x in ostale if x != e]
        if not planaran(graf(proba)):
            ostale = proba
    return ostale


def tip_kuratovskog(lista_grana):
    """Vraća ('K5' ili 'K3,3', čvorovi grananja)."""
    h = graf(lista_grana)
    glavni = sorted((v for v in h if len(h[v]) > 2), key=str)
    stepeni = sorted(len(h[v]) for v in glavni)
    if stepeni == [4] * 5:
        return "K5", glavni
    if stepeni == [3] * 6:
        return "K3,3", glavni
    raise ValueError("nije podgraf Kuratovskog")
