"""
Ovo je višeredni komentar
"""

# Ovo je jednolinijski komentar

# 1. Tipovi podataka

broj = 10 # int (integer) - Cijeli broj
tekst = "Ovo je rečenica." # string (tekst) - Niz znakova
znak = 'a' # char (character) - Znak

# -*- coding: utf-8 -*-
cijena = 1.5 # float - Decimalni broj
istina= True # bool (Boolean) - True/False


# Grananje (if/elif/else)
"""
if broj > 5:
    print("Broj je veći od 5")
elif broj == 5:
    print("Broj je jednak 5.")
else:
    print("Broj je manji od 5.")

if not istina:
    print("False")
else:
    print("True")
"""
#print("Unesi trenutnu temperaturu")
#temperatura = input()
#temperatura = int(temperatura)
"""
temperatura = int(input("Upiši trenutnu temperaturu:"))

if temperatura <= 0:
    print("Ledenica")
elif temperatura > 0 and temperatura <= 15:
    print("Hladno")
elif temperatura > 16 and temperatura <= 25:
    print("Ugodno")
else:
    print("Vruće")
"""
# PETLJE
for i in range (2, 23):
    if i%2==0:
        print (f"{i} je paran broj.")
    else:
        print (f"{i} je neparan broj.")