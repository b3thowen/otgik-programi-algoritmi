"""Priferovo kodiranje i dekodiranje oznacenih stabala (cvorovi 1..n)."""
import heapq


def dekodiraj(kod):
    """Niz (p_1, ..., p_{n-2}) -> lista grana stabla sa n = len(kod) + 2 cvora."""
    n = len(kod) + 2
    if any(not 1 <= p <= n for p in kod):
        raise ValueError("clanovi niza moraju biti iz skupa 1..n")
    stepen = [1] * (n + 1)
    for p in kod:
        stepen[p] += 1
    listovi = [v for v in range(1, n + 1) if stepen[v] == 1]
    heapq.heapify(listovi)
    grane = []
    for p in kod:
        u = heapq.heappop(listovi)
        grane.append((u, p))
        stepen[p] -= 1
        if stepen[p] == 1:
            heapq.heappush(listovi, p)
    a = heapq.heappop(listovi)
    b = heapq.heappop(listovi)
    grane.append((a, b))
    return grane


def kodiraj(grane):
    """Lista grana stabla -> Priferov kod."""
    n = len(grane) + 1
    sused = {v: set() for v in range(1, n + 1)}
    for u, v in grane:
        sused[u].add(v)
        sused[v].add(u)
    listovi = [v for v in sused if len(sused[v]) == 1]
    heapq.heapify(listovi)
    kod = []
    for _ in range(n - 2):
        u = heapq.heappop(listovi)
        (v,) = sused[u]
        kod.append(v)
        sused[v].discard(u)
        sused[u].clear()
        if len(sused[v]) == 1:
            heapq.heappush(listovi, v)
    return kod


if __name__ == "__main__":
    kod = [4, 4, 2, 5, 5, 2]
    grane = dekodiraj(kod)
    print("kod:", kod)
    print("grane:", grane)
    print("ponovo kodirano:", kodiraj(grane))
