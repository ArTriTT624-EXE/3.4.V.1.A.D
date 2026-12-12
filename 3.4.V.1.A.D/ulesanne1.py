n = int(input("Mitu kuuske soovid ekraanile (1-9)? "))

rida1 = "   /V\\   "
rida2 = "  / V \\  "
rida3 = " / V V \\ "
rida4 = "/VV V VV\\"

for i in range(n):
    print(rida1 + " ", end="")
print()

for i in range(n):
    print(rida2 + " ", end="")
print()

for i in range(n):
    print(rida3 + " ", end="")
print()

for i in range(n):
    print(rida4 + " ", end="")
print()