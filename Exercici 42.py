numero = int(input("Introdueix un número (mínim 1 i màxim 900000): "))

while numero < 1 or numero > 900000:
    print("Error: El número ha d'estar entre 1 i 900000.")
    numero = int(input("Torna a introduir el número: "))

digits = len(str(numero))
print(f"El número {numero} té {digits} dígits.")
