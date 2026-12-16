num1 = int(input("Introdueix el primer número: "))
num2 = int(input("Introdueix el segon número: "))

inici = min(num1, num2)
final = max(num1, num2)

suma = 0
for numero in range(inici, final + 1):
    suma += numero

print(f"La suma de tots els números entre {inici} i {final} és: {suma}")
