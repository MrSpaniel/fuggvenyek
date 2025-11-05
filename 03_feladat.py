"""Írj eljárást, amely paraméterül kapott 2 számot összehasonlít, és a képernyőre kiírja, melyik a nagyobb szám! Kezeld azt az esetet is, ha a két szám egyenlő!"""

def osszehasonlitando(szam1, szam2):
    if szam1 > szam2:
        print(f'A nagyobb szám {szam1}.')
    elif szam2 > szam1:
        print(f'A nagyobb szám {szam2}.')
    elif szam1 == szam2:
        print("A két szám egyenlő.")

num1 =int(input("Adj meg egy számot:"))    
num2 =int(input("Adj meg mégegy számot:"))
osszehasonlitando(num1, num2)