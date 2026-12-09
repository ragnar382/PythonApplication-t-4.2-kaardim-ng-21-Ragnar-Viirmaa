# Hinne 4 Kaardimäng 21

import random  # Impordib juhuslike arvude mooduli

nimi = input("Sisesta nimi: ")  # Küsib mängija nime
print("Tere, " + nimi)  # Tervitab mängijat

# 
# kaardipaki


mylist = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
          "Poiss", "Emand", "Kuningas", "Äss"] * 4

random.shuffle(mylist)  # Segab kaardipaki

mangija = []  # Loob mängija kaartide jaoks tühja listi
arvuti = []  # Loob arvuti kaartide jaoks tühja listi

summa = 0  # Mängija algne punktisumma
arvuti_summa = 0  # Arvuti algne punktisumma

mangija_assad = 0  # Loendab mängija 11-punktilisi ässasid
arvuti_assad = 0  # Loendab arvuti 11-punktilisi ässasid

# Mängija

while summa < 21:  # Kordab tegevust, kuni summa on alla 21
    kaart = mylist.pop()  # Võtab ja eemaldab kaardi pakist
    mangija.append(kaart)  # Lisab kaardi mängija listi

    if kaart == "Poiss":  # Kontrollib, kas kaart on poiss
        väärtus = 10  # Annab poisile väärtuse 10
    elif kaart == "Emand":  # Kontrollib, kas kaart on emand
        väärtus = 10  # Annab emandale väärtuse 10
    elif kaart == "Kuningas":  # Kontrollib, kas kaart on kuningas
        väärtus = 10  # Annab kuningale väärtuse 10
    elif kaart == "Äss":  # Kontrollib, kas kaart on äss
        väärtus = 11  # Annab ässale esialgu väärtuse 11
        mangija_assad = mangija_assad + 1  # Suurendab ässade arvu
    else:  # Kui kaart on numbrikaart
        väärtus = int(kaart)  # Muudab sõne täisarvuks

    summa = summa + väärtus  # Liidab kaardi väärtuse summale

    while summa > 21 and mangija_assad > 0:  # Kontrollib, kas ässa väärtust saab vähendada+
        summa = summa - 10  # Muudab ässa väärtuse 11-lt 1-le
        mangija_assad = mangija_assad - 1  # Vähendab 11-punktiliste ässade arvu

    print("Kaart:", kaart)  # Kuvab võetud kaardi
    print("Mängija kaardid:", mangija)  # Kuvab kõik mängija kaardid
    print("Summa:", summa)  # Kuvab mängija punktisumma

    if summa < 21:  # Kontrollib, kas summa on alla 21
        vastus = input("Kas soovid uut kaarti? jah/ei: ")  # Küsib mängija soovi

        if vastus == "ei":  # Kontrollib, kas mängija vastas ei
            break  # Lõpetab tsükli

# Arvuti

while arvuti_summa < 17:  # Arvuti võtab kaarte, kuni summa on vähemalt 17
    kaart = mylist.pop()  # Võtab ja eemaldab kaardi pakist
    arvuti.append(kaart)  # Lisab kaardi arvuti listi

    if kaart == "Poiss":  # Kontrollib, kas kaart on poiss
        väärtus = 10  # Annab poisile väärtuse 10
    elif kaart == "Emand":  # Kontrollib, kas kaart on emand
        väärtus = 10  # Annab emandale väärtuse 10
    elif kaart == "Kuningas":  # Kontrollib, kas kaart on kuningas
        väärtus = 10  # Annab kuningale väärtuse 10
    elif kaart == "Äss":  # Kontrollib, kas kaart on äss
        väärtus = 11  # Annab ässale esialgu väärtuse 11
        arvuti_assad = arvuti_assad + 1  # Suurendab ässade arvu
    else:  # Kui kaart on numbrikaart
        väärtus = int(kaart)  # Muudab sõne täisarvuks

    arvuti_summa = arvuti_summa + väärtus  # Liidab kaardi väärtuse arvuti summale

    while arvuti_summa > 21 and arvuti_assad > 0:  # Kontrollib, kas ässa väärtust saab vähendada
        arvuti_summa = arvuti_summa - 10  # Muudab ässa väärtuse 11-lt 1-le
        arvuti_assad = arvuti_assad - 1  # Vähendab 11-punktiliste ässade arvu

print("Arvuti kaardid:", arvuti)  # Kuvab arvuti kaardid
print("Arvuti summa:", arvuti_summa)  # Kuvab arvuti punktisumma

# mängu lõpp

if summa > 21:  # Kontrollib, kas mängija summa ületab 21
    print("arvuti võitis!")  # Mängija kaotab
elif arvuti_summa > 21:  # Kontrollib, kas arvuti summa ületab 21
    print(nimi + " võitis!")  # Mängija võidab
elif summa > arvuti_summa:  # Kontrollib, kas mängijal on rohkem punkte
    print(nimi + "võitsid!")  # Mängija võidab
elif summa < arvuti_summa:  # Kontrollib, kas arvutil on rohkem punkte
    print("Arvuti võitis!")  # Mängija kaotab
else:  # Kui mõlemal on võrdne punktisumma
    print("Viik!")  # Mäng jääb viiki