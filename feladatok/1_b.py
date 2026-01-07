"""A mellékelt fájl néhány ismert programozási nyelv adatát tartalmazza. 
Olvasd be a fájl tartalmát és tárold el 
a, egy listában, melynek elemei szótárak,
b, egy kétdimenziós listában!
mind a két esetben az évszám int típusként kerüljön rögzítésre!
"""
pnyelvek = []
with open('adatok/prognyelv.csv', 'r', encoding='utf-8') as forrasfajl:
    next(forrasfajl)
    next(forrasfajl)
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        ev = int(adatok[0])
        pnyelv = adatok[1]
        veznev = adatok[2]
        kernev = adatok[3]
        pnyelvek.append([ev, pnyelv, veznev, kernev])

#legidosebb programozasi nyelv
legidosebb_pnyelv_ev = pnyelvek[0][0]
legidosebb_pnyelv = pnyelvek[0]

for i in pnyelvek:
    if i[0] < legidosebb_pnyelv_ev:
        legidosebb_pnyelv_ev = i[0]
        legidosebb_pnyelv = i
print(f"{legidosebb_pnyelv_ev}")
print(f"{legidosebb_pnyelv}")

#legfiatalabb programozasi nyelv
legfiatalabb_pnyelv_ev = pnyelvek[0][0]
legfiatalabb_pnyelv = pnyelvek[0]

for i in pnyelvek:
    if i[0] > legfiatalabb_pnyelv_ev:
        legfiatalabb_pnyelv_ev = i[0]
        legfiatalabb_pnyelv = i
print(legfiatalabb_pnyelv_ev)
print(legfiatalabb_pnyelv)