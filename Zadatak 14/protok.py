# Maksimalni protok (Edmonds-Karp) i protok minimalne cene
# Pretpostavka: u mrezi ne postoje istovremeno lukovi (u,v) i (v,u).

def maksimalni_protok(lukovi, s, t):
    ostatak, susedi = {}, {}
    for u, v, c in lukovi:
        ostatak[u, v], ostatak[v, u] = c, 0
        susedi.setdefault(u, []).append(v)
        susedi.setdefault(v, []).append(u)
    protok, putevi = 0, []
    while True:
        pr, red = {s: None}, [s]
        for u in red:                      # pretraga u sirinu
            for v in susedi[u]:
                if v not in pr and ostatak[u, v] > 0:
                    pr[v] = u
                    red.append(v)
        if t not in pr:
            return protok, putevi, set(pr)  # poslednji skup je minimalni rez
        p = [t]
        while p[-1] != s:
            p.append(pr[p[-1]])
        p.reverse()
        delta = min(ostatak[u, v] for u, v in zip(p, p[1:]))
        for u, v in zip(p, p[1:]):
            ostatak[u, v] -= delta
            ostatak[v, u] += delta
        protok += delta
        putevi.append((p, delta))

def protok_min_cene(lukovi, s, t, trazeno):
    """lukovi: (u, v, kapacitet, cena). Uzastopno najjeftiniji put."""
    ostatak, cena, cvorovi = {}, {}, set()
    for u, v, c, a in lukovi:
        ostatak[u, v], ostatak[v, u] = c, 0
        cena[u, v], cena[v, u] = a, -a
        cvorovi |= {u, v}
    protok, ukupno, putevi = 0, 0, []
    while protok < trazeno:
        d, pr = {v: float("inf") for v in cvorovi}, {}
        d[s] = 0
        for _ in range(len(cvorovi) - 1):   # Belman-Ford u rezidualnoj mrezi
            for (u, v), r in ostatak.items():
                if r > 0 and d[u] + cena[u, v] < d[v]:
                    d[v], pr[v] = d[u] + cena[u, v], u
        if t not in pr:
            return None                     # trazeni protok nije moguc
        p = [t]
        while p[-1] != s:
            p.append(pr[p[-1]])
        p.reverse()
        delta = min(trazeno - protok, min(ostatak[u, v] for u, v in zip(p, p[1:])))
        for u, v in zip(p, p[1:]):
            ostatak[u, v] -= delta
            ostatak[v, u] += delta
        protok += delta
        ukupno += delta * d[t]
        putevi.append((p, delta, d[t]))
    return ukupno, putevi

MREZA = [("s","a",10),("s","b",8),("a","b",3),("a","c",7),("b","d",9),
         ("d","c",4),("c","t",12),("d","t",6)]
MREZA_CENE = [("s","a",4,1),("s","b",3,4),("a","b",2,1),("a","t",2,6),("b","t",5,2)]

if __name__ == "__main__":
    print(maksimalni_protok(MREZA, "s", "t"))
    print(protok_min_cene(MREZA_CENE, "s", "t", 6))
