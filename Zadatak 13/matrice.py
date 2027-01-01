"""Matrice susedstva, incidencije, stepena čvorova i Laplasova matrica.

Čvorovi su brojevi 1..n. Grana je par (u, v); kod usmerenog grafa
grana ide od u ka v. Ponovljeni parovi su paralelne grane. Petlje nisu dozvoljene.
"""


def _proveri(n, grane):
    for u, v in grane:
        if u == v or not (1 <= u <= n and 1 <= v <= n):
            raise ValueError(f"neispravna grana ({u}, {v})")


def susedstvo(n, grane, usmeren=False):
    _proveri(n, grane)
    A = [[0] * n for _ in range(n)]
    for u, v in grane:
        A[u - 1][v - 1] += 1
        if not usmeren:
            A[v - 1][u - 1] += 1
    return A


def incidencija(n, grane, usmeren=False):
    """Matrica n x m. Kod usmerenog grafa: -1 na početku, +1 na kraju grane."""
    _proveri(n, grane)
    M = [[0] * len(grane) for _ in range(n)]
    for e, (u, v) in enumerate(grane):
        M[u - 1][e] = -1 if usmeren else 1
        M[v - 1][e] = 1
    return M


def stepeni(n, grane):
    d = [0] * n
    for u, v in grane:
        d[u - 1] += 1
        d[v - 1] += 1
    return d


def matrica_stepena(n, grane):
    d = stepeni(n, grane)
    return [[d[i] if i == j else 0 for j in range(n)] for i in range(n)]


def laplasova(n, grane):
    """L = D - A neusmerenog (multi)grafa."""
    D, A = matrica_stepena(n, grane), susedstvo(n, grane)
    return [[D[i][j] - A[i][j] for j in range(n)] for i in range(n)]


def laplasova_usmerenog(n, grane):
    """L = D - (A + A^T), gde je A matrica susedstva usmerenog grafa."""
    A, D = susedstvo(n, grane, usmeren=True), matrica_stepena(n, grane)
    return [[D[i][j] - A[i][j] - A[j][i] for j in range(n)] for i in range(n)]


def transponovana(X):
    return [list(k) for k in zip(*X)]


def proizvod(X, Y):
    kolone = transponovana(Y)
    return [[sum(a * b for a, b in zip(red, kol)) for kol in kolone] for red in X]


def ispisi(naziv, X):
    print(naziv, "=")
    for red in X:
        print("   ", " ".join(f"{x:4d}" for x in red))


if __name__ == "__main__":
    grane = [(1, 2), (1, 3), (2, 3), (3, 4), (4, 5)]
    ispisi("A", susedstvo(5, grane))
    ispisi("M", incidencija(5, grane))
    ispisi("D", matrica_stepena(5, grane))
    ispisi("L", laplasova(5, grane))
