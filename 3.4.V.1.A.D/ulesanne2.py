r = int(input("Sisesta arv R: "))

korrutis = 1
on_paaritu = False

if r >= 0:
    for arv in range(0, r + 1):
        if arv % 2 == 1:
            korrutis = korrutis * arv
            on_paaritu = True
else:
    for arv in range(0, r - 1, -1):
        if arv % 2 != 0:
            korrutis = korrutis * arv
            on_paaritu = True

if on_paaritu:
    print("Paaritute arvude korrutis on " + str(korrutis) + ".")
else:
    print("Selles vahemikus ei ole ühtegi paaritut arvu.")