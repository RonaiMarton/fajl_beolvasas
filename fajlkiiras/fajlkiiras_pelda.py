with open('./adatok/gyumolcs.txt', 'r', encoding='utf-8') as forrasfajl, \
     open('./adatok/gyumolcs_masolat.txt', 'w', encoding='utf-8') as celfajl:
        for sor in forrasfajl:
            print(sor.strip(), file=celfajl)

print("A művelet sikeresen végrahajtva")