numero = int(input("Introdueix un número menor de 100: "))

if numero >= 100:
    print("Error: El número ha de ser menor de 100.")
else:
    suma = 0
    for i in range(numero - 4, 0, -4):
        suma += i ** 2
    print("La suma dels quadrats és:", suma)
