"""Sopstvene vrednosti simetrične matrice Jakobijevom metodom rotacija."""
from math import sqrt, cos, pi
from matrice import laplasova, susedstvo


def sopstvene_vrednosti(X, tol=1e-12, max_prolaza=100):
    """Rastuće poređane sopstvene vrednosti simetrične matrice X."""
    A = [[float(x) for x in red] for red in X]
    n = len(A)
    for _ in range(max_prolaza):
        if sqrt(sum(A[i][j] ** 2 for i in range(n) for j in range(n) if i != j)) < tol:
            break
        for p in range(n - 1):
            for q in range(p + 1, n):
                if abs(A[p][q]) < 1e-15:
                    continue
                th = (A[q][q] - A[p][p]) / (2 * A[p][q])
                t = (1 if th >= 0 else -1) / (abs(th) + sqrt(th * th + 1))
                c = 1 / sqrt(t * t + 1)
                s = t * c
                for k in range(n):
                    a, b = A[k][p], A[k][q]
                    A[k][p], A[k][q] = c * a - s * b, s * a + c * b
                for k in range(n):
                    a, b = A[p][k], A[q][k]
                    A[p][k], A[q][k] = c * a - s * b, s * a + c * b
    return sorted(A[i][i] for i in range(n))


def kompletan(n):
    return [(i, j) for i in range(1, n + 1) for j in range(i + 1, n + 1)]


def zvezda(n):
    return [(1, j) for j in range(2, n + 1)]


def put(n):
    return [(i, i + 1) for i in range(1, n)]


def kontura(n):
    return put(n) + [(n, 1)]


def bipartitan(p, q):
    return [(i, p + j) for i in range(1, p + 1) for j in range(1, q + 1)]


def formula(vrsta, n, p=0):
    """Laplasov spektar po formulama iz rada."""
    if vrsta == "K":
        v = [0] + [n] * (n - 1)
    elif vrsta == "S":
        v = [0] + [1] * (n - 2) + [n]
    elif vrsta == "C":
        v = [2 - 2 * cos(2 * pi * k / n) for k in range(n)]
    elif vrsta == "P":
        v = [2 - 2 * cos(pi * k / n) for k in range(n)]
    else:  # K_{p, n-p}
        q = n - p
        v = [0] + [q] * (p - 1) + [p] * (q - 1) + [n]
    return sorted(v)


if __name__ == "__main__":
    for ime, n, grane in [("K5", 5, kompletan(5)), ("S5", 5, zvezda(5)),
                          ("C5", 5, kontura(5)), ("P4", 4, put(4))]:
        print(ime, [round(x, 4) for x in sopstvene_vrednosti(laplasova(n, grane))])
