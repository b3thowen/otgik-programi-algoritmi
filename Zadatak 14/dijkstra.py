# Dijkstrin algoritam (najkraci putevi, tezine grana nisu negativne)
import heapq
from graf import CVOROVI, GRANE, lista_suseda

def dijkstra(susedi, s):
    d = {v: float("inf") for v in susedi}
    prethodnik = {v: None for v in susedi}
    d[s] = 0
    red = [(0, s)]
    obradjeni = set()
    redosled = []
    while red:
        rastojanje, u = heapq.heappop(red)
        if u in obradjeni:
            continue
        obradjeni.add(u)
        redosled.append(u)
        for v, w in susedi[u]:
            if v not in obradjeni and d[u] + w < d[v]:
                d[v] = d[u] + w
                prethodnik[v] = u
                heapq.heappush(red, (d[v], v))
    return d, prethodnik, redosled

def put(prethodnik, t):
    p = []
    while t is not None:
        p.append(t)
        t = prethodnik[t]
    return p[::-1]

if __name__ == "__main__":
    d, pr, redosled = dijkstra(lista_suseda(CVOROVI, GRANE), "A")
    print("Redosled obrade:", " ".join(redosled))
    for v in CVOROVI:
        print(v, d[v], " -> ".join(put(pr, v)))
