numero = input("Introdueix un número: ")

print("Els dígits parells són:")
for digit in numero:
    if int(digit) % 2 == 0:
        print(digit)
