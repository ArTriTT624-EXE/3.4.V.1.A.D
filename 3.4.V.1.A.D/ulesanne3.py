import random

n = random.randint(1, 15)
positiivseid = 0

for i in range(n):
    arv = random.randint(-20, 20)
    if arv > 0:
        positiivseid = positiivseid + 1

print("Juhuslikke arve oli kokku " + str(n) + " ja positiivseid arve oli " + str(positiivseid) + ".")