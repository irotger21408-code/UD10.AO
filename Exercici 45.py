numero = input("Introdueix un número: ")
suma = 0

for digit in numero:
    suma += int(digit)

print(f"La suma dels dígits és: {suma}")

if suma % 2 == 0:
    print("La suma és parell.")
else:
    print("La suma és senar.")
