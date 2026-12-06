"""Algoritmi nad grafovima uz Zadatak 8 (povezanost).
Graf: n čvorova 0..n-1, lista suseda adj[v]. Prost graf, neusmeren."""
from collections import deque
from itertools import combinations

def bfs(adj, s):
    """Vraća (d, p): d[v] = rastojanje od s (None ako v nije dostižan), p[v] = prethodnik."""
    n = len(adj)
    d = [None] * n
    p = [None] * n
    d[s] = 0
    Q = deque([s])
    while Q:
        u = Q.popleft()
        for v in adj[u]:
            if d[v] is None:
                d[v] = d[u] + 1
                p[v] = u
                Q.append(v)
    return d, p

def components(adj):
    """Vraća listu komponenti (liste čvorova); len(rezultata) = omega(G)."""
    n = len(adj)
    seen = [False] * n
    comps = []
    for s in range(n):
        if not seen[s]:
            d, _ = bfs(adj, s)
            C = [v for v in range(n) if d[v] is not None]
            for v in C:
                seen[v] = True
            comps.append(C)
    return comps

def is_connected(adj):
    return len(adj) > 0 and all(x is not None for x in bfs(adj, 0)[0])

class DSU:
    """Union-Find; self.k = trenutni broj komponenti."""
    def __init__(self, n):
        self.par = list(range(n)); self.size = [1] * n; self.k = n
    def find(self, x):
        while self.par[x] != x:
            self.par[x] = self.par[self.par[x]]
            x = self.par[x]
        return x
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a == b:
            return False          # grana zatvara konturu
        if self.size[a] < self.size[b]:
            a, b = b, a
        self.par[b] = a; self.size[a] += self.size[b]; self.k -= 1
        return True

def bridges(adj):
    """Mostovi prostog grafa (Tarjan 1972), O(n+m). Rekurzivno, za male grafove."""
    n = len(adj)
    disc = [None] * n; low = [0] * n; t = [0]; res = []
    def dfs(u, parent):
        disc[u] = low[u] = t[0]; t[0] += 1
        for v in adj[u]:
            if v == parent:
                continue
            if disc[v] is None:
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]:
                    res.append((u, v))
            else:
                low[u] = min(low[u], disc[v])
    for s in range(n):
        if disc[s] is None:
            dfs(s, None)
    return res

def spanning_forest(n, edges):
    """Grane koje DSU prihvata čine razapinjuću šumu (stablo ako je graf povezan)."""
    D = DSU(n)
    return [(a, b) for a, b in edges if D.union(a, b)], D.k

# ---------- provera na svim prostim grafovima sa n <= 6 čvorova ----------
def mk(n, edges):
    adj = [[] for _ in range(n)]
    for a, b in edges:
        adj[a].append(b); adj[b].append(a)
    return adj

def brute_dist(n, edges):
    INF = 10**9
    D = [[INF]*n for _ in range(n)]
    for i in range(n): D[i][i] = 0
    for a, b in edges: D[a][b] = D[b][a] = 1
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if D[i][k] + D[k][j] < D[i][j]: D[i][j] = D[i][k] + D[k][j]
    return D, INF

def count_comp_brute(n, D, INF):
    classes = set()
    for i in range(n):
        classes.add(frozenset(j for j in range(n) if D[i][j] < INF))
    return classes

if __name__ == "__main__":
    total = 0
    connected_counts = {}
    for n in range(1, 7):
        allpairs = list(combinations(range(n), 2))
        conn = 0
        for mask in range(1 << len(allpairs)):
            edges = [allpairs[i] for i in range(len(allpairs)) if mask >> i & 1]
            adj = mk(n, edges)
            D, INF = brute_dist(n, edges)
            cl = count_comp_brute(n, D, INF)
            comps = components(adj)
            assert {frozenset(c) for c in comps} == cl
            assert is_connected(adj) == (len(cl) == 1)
            conn += len(cl) == 1
            # rastojanja iz BFS
            for s in range(n):
                d, _ = bfs(adj, s)
                for v in range(n):
                    assert (d[v] if d[v] is not None else INF) == D[s][v]
            # Teorema 5 / Posledica 7
            assert len(edges) >= n - len(cl)
            # DSU
            sf, k = spanning_forest(n, edges)
            assert k == len(cl) and len(sf) == n - k
            # mostovi: brisanjem grane raste broj komponenti (def. mosta)
            exp = set()
            for e in edges:
                rest = [x for x in edges if x != e]
                D2, I2 = brute_dist(n, rest)
                if len(count_comp_brute(n, D2, I2)) > len(cl):
                    exp.add(frozenset(e))
            got = {frozenset(e) for e in bridges(adj)}
            assert got == exp, (n, edges, got, exp)
            total += 1
        connected_counts[n] = (1 << len(allpairs), conn)
    print("provereno grafova:", total)
    print(connected_counts)
