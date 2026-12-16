numero = int(input("Introdueix un número (mínim 1 i màxim 20): "))

while numero < 1 or numero > 20:
    print("Error: El número ha d'estar entre 1 i 20.")
    numero = int(input("Torna a introduir el número: "))

print(f"\nTaula de multiplicar del {numero}:")
for i in range(1, 11):
    print(f"{numero} x {i} = {numero * i}")
