#hinne 4 Kaardimäng 21
nimi = input("Sisesta nimi: ")
print("Tere, " + nimi)

import random
mylist = ["1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Poiss" ,"Emand", "kuningas", "äss"]
random.shuffle(mylist)

summa = 0
kaart = mylist.pop()

if kaart == "Poiss":
    väärtus = 10
elif kaart == "Emand":
    väärtus = 10
elif kaart == "Kuningas":
    väärtus = 10
elif kaart == "Äss":
    if summa + 11 > 21:
        väärtus = 1
    else:
        vaartus = 11
else:
    väärtus = int(kaart)
    summa = summa + väärtus
print("Kaart:", kaart)
print("Summa:", summa)

mangija = []
arvuti = []
mangija.append(kaart)
print("Mängija kaardid:", mangija)
vastus = input("Kas soovid  kaarti? jah/ei: ")

