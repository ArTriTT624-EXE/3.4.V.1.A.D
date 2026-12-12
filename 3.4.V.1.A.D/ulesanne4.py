arv = input("Sisesta naturaalarv: ")

paaris = 0
paaritud = 0

for mark in arv:
    number = int(mark)
    if number % 2 == 0:
        paaris = paaris + 1
    else:
        paaritud = paaritud + 1

print("Arvus on " + str(paaris) + " paarisnumbrit ja " + str(paaritud) + " paaritut numbrit.")