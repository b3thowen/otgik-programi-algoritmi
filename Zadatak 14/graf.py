# Zajednicki primer grafa iz rada (isti graf koristi i aplikacija GraphScope 84)
CVOROVI = "ABCDEFGH"
GRANE = [("A","B",4),("A","C",2),("B","C",1),("B","E",7),("B","D",5),("C","D",8),
         ("C","F",10),("D","E",3),("D","F",2),("D","G",6),("E","G",2),("F","H",5),
         ("G","H",1),("F","G",4)]

def lista_suseda(cvorovi, grane):
    susedi = {v: [] for v in cvorovi}
    for u, v, w in grane:
        susedi[u].append((v, w))
        susedi[v].append((u, w))
    return susedi
