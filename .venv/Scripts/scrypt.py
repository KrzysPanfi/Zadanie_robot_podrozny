plansza = []
roboty = []
f = open("plansza.txt", "r")
for line in f.readlines():
    string = [item.strip() for item in line.split(" ")]
    plansza.append(string)
f.close()
f1 = open("robot.txt", "r")
for line in f1.readlines():
    roboty.append(line)
f1.close()
z = 0

maxpunktow = 0
numergracza = 0
numergraczamax = 0
maxciagwe = 0
gracze_z_maxwe = []
for i in roboty:
    punkty = 0
    poz = 0
    k = 0
    numergracza += 1
    ciagwe = 0
    for j in i:
        punkty += int(plansza[poz][k])
        if punkty > maxpunktow:
            maxpunktow = punkty
            numergraczamax = numergracza
        if j == "N":
            poz -= 1
        elif j == "S":
            poz += 1
        elif j == "W":
            k -= 1
        elif j == "E":
            k += 1
        if poz < 0 or poz > 19 or k < 0 or k > 19:
            z += 1
            break
    for g in i:
        if g == "W" or g == "E":
            ciagwe += 1
        elif g == "N" or g == "S":
            ciagwe = 0
        if ciagwe == maxciagwe:
            gracze_z_maxwe.append(numergracza)
        elif ciagwe > maxciagwe:
            gracze_z_maxwe.clear()
            maxciagwe = ciagwe
            gracze_z_maxwe.append(numergracza)
print("Liczba zdyskwalifikowanych: " + str(z))
print("Najwięcej punktów: " + str(maxpunktow))
print("Numer gracza: " + str(numergraczamax))
print("Zad 4.3 gracze: " + str(gracze_z_maxwe))
print("Zad 4.3 największy ciąg WE: " + str(maxciagwe))
