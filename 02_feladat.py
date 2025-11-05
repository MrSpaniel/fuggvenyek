"""Írj eljárást, amely paraméterül kapott számról eldönti, és a képernyőre kiírja, hogy negatív, pozitív vagy nulla-e!
"""

def uj_szam(szam):
    if szam > 0:
        print(f'A szám pozitív.')
    elif szam < 0:
        print(f'A szám negatív.')
    else:
        print("A szám 0.")

felhasznalo_szam = int(input("Kérlek adj meg egy számot:"))
uj_szam(felhasznalo_szam)