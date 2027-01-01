"""Provera tvrđenja iz rada na svim malim grafovima (poređenje sa grubom silom)."""
from itertools import combinations, permutations
from matrice import (susedstvo, incidencija, laplasova, laplasova_usmerenog,
                     proizvod, transponovana)
from setnje import stepen, povezan
from spektar import (sopstvene_vrednosti, formula, kompletan, zvezda, put,
                     kontura, bipartitan)
from kirhof import broj_stabala, preko_spektra


def komponente(n, grane):
    rod = list(range(n + 1))

    def koren(x):
        while rod[x] != x:
            x = rod[x]
        return x
    for u, v in grane:
        rod[koren(u)] = koren(v)
    return len({koren(x) for x in range(1, n + 1)})


def stabla_grubom_silom(n, grane):
    return sum(komponente(n, izbor) == 1 for izbor in combinations(grane, n - 1))


def setnje_grubom_silom(A, i, j, k):
    if k == 0:
        return int(i == j)
    return sum(A[i][s] * setnje_grubom_silom(A, s, j, k - 1) for s in range(len(A)))


def svi_grafovi(n):
    par = kompletan(n)
    for maska in range(1 << len(par)):
        yield [par[b] for b in range(len(par)) if maska >> b & 1]


def provera_svih(do=6):
    broj = 0
    for n in range(1, do + 1):
        for g in svi_grafovi(n):
            L, A = laplasova(n, g), susedstvo(n, g)
            if g:
                M = incidencija(n, g, usmeren=True)
                assert proizvod(M, transponovana(M)) == L == laplasova_usmerenog(n, g)
            v = sopstvene_vrednosti(L)
            assert all(sum(red) == 0 for red in L) and v[0] > -1e-8
            assert sum(abs(x) < 1e-8 for x in v) == komponente(n, g)
            assert abs(sum(v) - 2 * len(g)) < 1e-8 and v[-1] <= n + 1e-8
            t = broj_stabala(n, g) if n > 1 else 1
            assert t == stabla_grubom_silom(n, g)
            assert abs(preko_spektra(n, g) - t) < 1e-6 if n > 1 else True
            assert povezan(A) == (komponente(n, g) == 1)
            if n <= 4:
                P = stepen(A, 4)
                assert all(P[i][j] == setnje_grubom_silom(A, i, j, 4)
                           for i in range(n) for j in range(n))
            broj += 1
    return broj


def provera_formula(do=12):
    for n in range(3, do + 1):
        slucajevi = [("K", kompletan(n), 0), ("S", zvezda(n), 0),
                     ("C", kontura(n), 0), ("P", put(n), 0)]
        slucajevi += [("B", bipartitan(p, n - p), p) for p in range(1, n)]
        for vrsta, g, p in slucajevi:
            v = sopstvene_vrednosti(laplasova(n, g))
            assert all(abs(a - b) < 1e-8 for a, b in zip(v, formula(vrsta, n, p)))
        assert broj_stabala(n, kompletan(n)) == n ** (n - 2)
        assert broj_stabala(n, kontura(n)) == n
        for p in range(1, n):
            q = n - p
            assert broj_stabala(n, bipartitan(p, q)) == p ** (q - 1) * q ** (p - 1)


def kospektralni_par(n=6):
    """Dva neizomorfna grafa sa n čvorova i istim Laplasovim spektrom."""
    klase, vidjeni = {}, set()
    for g in svi_grafovi(n):
        kljuc = min(tuple(sorted(tuple(sorted((p[u - 1], p[v - 1]))) for u, v in g))
                    for p in permutations(range(1, n + 1)))
        if kljuc in vidjeni:
            continue
        vidjeni.add(kljuc)
        s = tuple(round(x, 6) + 0.0 for x in sopstvene_vrednosti(laplasova(n, g)))
        klase.setdefault(s, []).append(g)
    return [(s, gs) for s, gs in klase.items() if len(gs) > 1]


if __name__ == "__main__":
    print("provereno grafova:", provera_svih())
    provera_formula()
    print("formule za spektre i broj stabala: u redu")
    for s, gs in kospektralni_par():
        print(s, gs)
