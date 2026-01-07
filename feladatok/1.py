"""A mellékelt fájl néhány ismert programozási nyelv adatát tartalmazza. 
Olvasd be a fájl tartalmát és tárold el 
a, egy listában, melynek elemei szótárak,
b, egy kétdimenziós listában!
mind a két esetben az évszám int típusként kerüljön rögzítésre!

(Fájl letöltése: kattints a "Forrásfájl" feliratú gombra az egér jobb gombjával, és a felugró menüből válaszd a "Link mentése másként..." opciót!)"""
pnyelvek = []
with open('adatok/prognyelv.csv', 'r', encoding='utf-8') as forrasfajl:
    next(forrasfajl)
    next(forrasfajl)
    for sor in forrasfajl:
        adatok = sor.strip().split(';')
        pnyelv = {'ev': int(adatok[0]), 'nev': adatok[1], 'feltalalo': adatok[2]}
        pnyelvek.append(pnyelv)
print(pnyelvek)


#legfiatalabb nyelv

legfiatalabb_nyelv = pnyelvek[0]
legfiatalabb_nyelv_kor = pnyelvek[0]['ev']

for pnyelv in pnyelvek:
    if pnyelv['ev'] < legfiatalabb_nyelv_kor:
        legfiatalabb_nyelv_kor = pnyelv['ev']
        legfiatalabb_nyelv = pnyelv
print(legfiatalabb_nyelv_kor)
print(legfiatalabb_nyelv)



#legidosebb kor

legidosebb_nyelv = pnyelvek[0]
legidosebb_nyelv_kor = pnyelvek[0]['ev']

for pnyelv in pnyelvek:
    if pnyelv['ev'] > legidosebb_nyelv_kor:
        legidosebb_nyelv_kor = pnyelv['ev']
        legidosebb_nyelv = pnyelv
print(legidosebb_nyelv_kor)
print(legidosebb_nyelv)
