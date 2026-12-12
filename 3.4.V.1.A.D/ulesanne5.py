a = int(input("Sisesta algusarv A: "))
b = int(input("Sisesta lõpparv B: "))

summa = 0

if a <= b:
    for arv in range(a, b + 1):
        summa = summa + arv
else:
    for arv in range(a, b - 1, -1):
        summa = summa + arv

print("Arvude summa vahemikus " + str(a) + " kuni " + str(b) + " on " + str(summa) + ".")