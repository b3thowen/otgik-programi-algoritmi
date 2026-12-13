"""Priferov kod oznacenog stabla sa cvorovima 1..n: kodiranje i dekodiranje."""
import heapq


def kodiraj(n, grane):
    """Vraca Priferov niz (duzine n-2) i listu koraka (list, sused)."""
    s = {v: set() for v in range(1, n + 1)}
    for u, v in grane:
        s[u].add(v)
        s[v].add(u)
    listovi = [v for v in s if len(s[v]) == 1]
    heapq.heapify(listovi)
    koraci = []
    for _ in range(n - 2):
        u = heapq.heappop(listovi)      # najmanji list
        v = s[u].pop()                  # njegov jedini sused
        s[v].remove(u)
        koraci.append((u, v))
        if len(s[v]) == 1:
            heapq.heappush(listovi, v)
    return [v for _, v in koraci], koraci


def dekodiraj(niz):
    """Vraca grane stabla ciji je Priferov niz zadat."""
    n = len(niz) + 2
    if any(not 1 <= x <= n for x in niz):
        raise ValueError("elementi niza moraju biti iz skupa 1..n")
    stepen = {v: 1 for v in range(1, n + 1)}
    for x in niz:
        stepen[x] += 1
    listovi = [v for v in stepen if stepen[v] == 1]
    heapq.heapify(listovi)
    grane = []
    for x in niz:
        u = heapq.heappop(listovi)
        grane.append((u, x))
        stepen[x] -= 1
        if stepen[x] == 1:
            heapq.heappush(listovi, x)
    grane.append((heapq.heappop(listovi), heapq.heappop(listovi)))
    return grane


if __name__ == "__main__":
    stablo = [(1, 4), (2, 4), (4, 6), (3, 6), (6, 7), (5, 7), (7, 8), (7, 9)]
    niz, koraci = kodiraj(9, stablo)
    print("Priferov niz:", niz)
    for i, (u, v) in enumerate(koraci, 1):
        print(f"  korak {i}: brisemo list {u}, zapisujemo {v}")
    print("Stablo za niz (5,1,1,4,5,1):", dekodiraj([5, 1, 1, 4, 5, 1]))
