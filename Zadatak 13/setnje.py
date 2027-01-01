"""Brojanje šetnji stepenovanjem matrice susedstva, rastojanje i povezanost."""
from matrice import susedstvo, proizvod


def jedinicna(n):
    return [[int(i == j) for j in range(n)] for i in range(n)]


def stepen(A, k):
    """A na stepen k, uzastopnim kvadriranjem (k >= 0)."""
    R, B = jedinicna(len(A)), [red[:] for red in A]
    while k > 0:
        if k % 2 == 1:
            R = proizvod(R, B)
        k //= 2
        if k:
            B = proizvod(B, B)
    return R


def broj_setnji(A, i, j, k):
    return stepen(A, k)[i - 1][j - 1]


def rastojanje(A, i, j):
    """Najmanje k za koje je element (i, j) matrice A^k različit od nule."""
    P = jedinicna(len(A))
    for k in range(len(A)):
        if P[i - 1][j - 1]:
            return k
        P = proizvod(P, A)
    return None


def povezan(A):
    n = len(A)
    S, P = jedinicna(n), jedinicna(n)
    for _ in range(n - 1):
        P = proizvod(P, A)
        S = [[S[i][j] + P[i][j] for j in range(n)] for i in range(n)]
    return all(x != 0 for red in S for x in red)


if __name__ == "__main__":
    # P4: v2 - v3 šetnje dužine 7
    A = susedstvo(4, [(1, 2), (2, 3), (3, 4)])
    print(broj_setnji(A, 2, 3, 7))
    # P3: šetnje dužine 2024
    A = susedstvo(3, [(1, 2), (2, 3)])
    print(broj_setnji(A, 1, 2, 2024), broj_setnji(A, 1, 3, 2024) == 2 ** 1011)
