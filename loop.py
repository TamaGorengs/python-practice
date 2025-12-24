import random

numberPhone = ""

for i in range(0, 8):
    x = random.randint(0,9)
    numberPhone += str(x)

print(f"01{numberPhone}")