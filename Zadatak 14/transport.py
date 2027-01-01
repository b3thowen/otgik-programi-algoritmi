# Transportni problem: severozapadni ugao, Vogelova metoda i metoda potencijala (MODI)
# Model mora biti zatvoren: zbir ponude jednak zbiru traznje.
PONUDA = [30, 40, 20]
TRAZNJA = [20, 30, 25, 15]
CENE = [[8, 6, 10, 9],
        [9, 12, 13, 7],
        [14, 9, 16, 5]]

def trosak(X, C):
    return sum(q * C[i][j] for (i, j), q in X.items())

def severozapadni_ugao(a, b):
    a, b, X, i, j = a[:], b[:], {}, 0, 0
    while i < len(a) and j < len(b):
        q = min(a[i], b[j])
        X[i, j] = q
        a[i] -= q
        b[j] -= q
        if a[i] == 0 and i < len(a) - 1:
            i += 1
        else:
            j += 1
    return X

def vogel(a, b, C):
    a, b, X = a[:], b[:], {}
    redovi, kolone = set(range(len(a))), set(range(len(b)))
    def razlika(cene):
        c = sorted(cene)
        return c[1] - c[0] if len(c) > 1 else c[0]
    while redovi and kolone:
        kandidati = [(razlika([C[i][j] for j in kolone]), "red", i) for i in sorted(redovi)]
        kandidati += [(razlika([C[i][j] for i in redovi]), "kolona", j) for j in sorted(kolone)]
        _, vrsta, k = max(kandidati, key=lambda x: x[0])
        if vrsta == "red":
            i, j = k, min(sorted(kolone), key=lambda j: C[k][j])
        else:
            i, j = min(sorted(redovi), key=lambda i: C[i][k]), k
        q = min(a[i], b[j])
        X[i, j] = q
        a[i] -= q
        b[j] -= q
        if a[i] == 0 and len(redovi) > 1:
            redovi.remove(i)
        else:
            kolone.remove(j)
    return X

def dopuni_bazu(X, m, n):
    """Degeneracija: dodaje nulte alokacije dok baza nema m+n-1 polja bez ciklusa."""
    X = dict(X)
    rod = list(range(m + n))
    def nadji(x):
        while rod[x] != x:
            x = rod[x]
        return x
    for i, j in X:
        rod[nadji(i)] = nadji(m + j)
    for i in range(m):
        for j in range(n):
            if len(X) < m + n - 1 and nadji(i) != nadji(m + j):
                X[i, j] = 0
                rod[nadji(i)] = nadji(m + j)
    return X

def modi(X, C):
    m, n = len(C), len(C[0])
    X = dopuni_bazu(X, m, n)
    koraci = []
    while True:
        u, v = {0: 0}, {}
        while len(u) + len(v) < m + n:
            for i, j in X:
                if i in u and j not in v:
                    v[j] = C[i][j] - u[i]
                elif j in v and i not in u:
                    u[i] = C[i][j] - v[j]
        D = {(i, j): C[i][j] - u[i] - v[j] for i in range(m) for j in range(n) if (i, j) not in X}
        ulaz = min(D, key=D.get) if D else None
        koraci.append(([u[i] for i in range(m)], [v[j] for j in range(n)], D, trosak(X, C)))
        if ulaz is None or D[ulaz] >= 0:
            return X, koraci
        def putanja(red, kolona, poseceni):     # put u bazi od reda do kolone
            for (i, j) in X:
                if i == red and (i, j) not in poseceni:
                    if j == kolona:
                        return [(i, j)]
                    for (k, l) in X:
                        if l == j and k != i and (k, l) not in poseceni:
                            r = putanja(k, kolona, poseceni | {(i, j), (k, l)})
                            if r:
                                return [(i, j), (k, l)] + r
            return None
        ciklus = putanja(ulaz[0], ulaz[1], set())
        minusi = ciklus[0::2]
        q = min(X[p] for p in minusi)
        izlaz = next(p for p in minusi if X[p] == q)
        for k, p in enumerate(ciklus):
            X[p] += -q if k % 2 == 0 else q
        del X[izlaz]
        X[ulaz] = q

if __name__ == "__main__":
    for ime, X in [("Severozapadni ugao", severozapadni_ugao(PONUDA, TRAZNJA)),
                   ("Vogel", vogel(PONUDA, TRAZNJA, CENE))]:
        print(ime, X, trosak(X, CENE))
    X, koraci = modi(vogel(PONUDA, TRAZNJA, CENE), CENE)
    for k in koraci:
        print("u =", k[0], "v =", k[1], "min razlika =", min(k[2].values()), "trosak =", k[3])
    print("Optimalno:", X, trosak(X, CENE))
