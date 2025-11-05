"""Írj egy programot, amely a felhasználótól bekér 3 szót, ezeket egy listában tárolja, és egy eljárás segítségével meghatározza, és a képernyőre kiírja, melyik a legrövidebb szó!
"""

def legrovidebb(szavak_listaja):
    if len(szo1) > len(szo2) and len(szo1) > len(szo3):
        print('A leghosszabb szó a(z) ' + szo1)
    elif len(szo2) > len(szo1) and len(szo2) > len(szo3):
        print('A leghosszabb szó a(z) ' + szo2)
    elif len(szo3) > len(szo1) and len(szo3) > len(szo2):
        print('A leghosszabb szó a(z) ' + szo3)

    

szo1 = input('Írd le egy szót:')
szo2 = input('Írd le egy szót:')
szo3 = input('Írd le egy szót:')

szavak=[]
legrovidebb(szavak)
szavak.append(szo1)
szavak.append(szo2)
szavak.append(szo3)