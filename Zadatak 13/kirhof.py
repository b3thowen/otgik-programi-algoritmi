"""Broj pokrivajućih stabala po Kirhofovoj teoremi (tačno, sa razlomcima)."""
from fractions import Fraction
from matrice import laplasova
from spektar import kompletan, sopstvene_vrednosti


def determinanta(X):
    """Gausova eliminacija nad racionalnim brojevima."""
    A = [[Fraction(x) for x in red] for red in X]
    n, det = len(A), Fraction(1)
    for k in range(n):
        p = next((i for i in range(k, n) if A[i][k] != 0), None)
        if p is None:
            return 0
        if p != k:
            A[k], A[p] = A[p], A[k]
            det = -det
        det *= A[k][k]
        for i in range(k + 1, n):
            f = A[i][k] / A[k][k]
            for j in range(k, n):
                A[i][j] -= f * A[k][j]
    return int(det)


def broj_stabala(n, grane, r=1):
    """Kofaktor L^{rr}: determinanta L bez vrste r i kolone r."""
    L = laplasova(n, grane)
    R = [[L[i][j] for j in range(n) if j != r - 1] for i in range(n) if i != r - 1]
    return determinanta(R)


def preko_spektra(n, grane):
    p = 1.0
    for x in sopstvene_vrednosti(laplasova(n, grane))[1:]:
        p *= x
    return p / n


if __name__ == "__main__":
    for n in range(2, 9):
        print(n, broj_stabala(n, kompletan(n)), n ** (n - 2))
