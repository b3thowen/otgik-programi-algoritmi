# Belman-Fordov i Flojd-Varsalov algoritam
INF = float("inf")

def belman_ford(cvorovi, grane, s):
    """grane su usmerene: (u, v, w). Vraca None ako postoji negativan ciklus."""
    d = {v: INF for v in cvorovi}
    d[s] = 0
    for _ in range(len(cvorovi) - 1):
        for u, v, w in grane:
            if d[u] + w < d[v]:
                d[v] = d[u] + w
    for u, v, w in grane:
        if d[u] + w < d[v]:
            return None
    return d

def flojd_varsal(cvorovi, grane):
    D = {u: {v: (0 if u == v else INF) for v in cvorovi} for u in cvorovi}
    for u, v, w in grane:
        D[u][v] = min(D[u][v], w)
    for k in cvorovi:
        for i in cvorovi:
            for j in cvorovi:
                if D[i][k] + D[k][j] < D[i][j]:
                    D[i][j] = D[i][k] + D[k][j]
    return D

PRIMER = [("1","2",4),("1","3",5),("3","2",-3),("2","4",2),("4","1",6),("3","4",7)]

if __name__ == "__main__":
    print(belman_ford("1234", PRIMER, "1"))
    for red in flojd_varsal("1234", PRIMER).values():
        print(list(red.values()))
