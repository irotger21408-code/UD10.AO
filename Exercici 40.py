capital = float(input("Introdueix la quantitat a sol·licitar (50000€ - 800000€): "))
while capital < 50000 or capital > 800000:
    print("Error: La quantitat ha d'estar entre 50000€ i 800000€.")
    capital = float(input("Torna a introduir la quantitat: "))

interes = float(input("Introdueix l'interès (0.5% - 13%): "))
while interes < 0.5 or interes > 13:
    print("Error: L'interès ha d'estar entre 0.5% i 13%.")
    interes = float(input("Torna a introduir l'interès: "))

anys = int(input("Introdueix el número d'anys (3 - 40): "))
while anys < 3 or anys > 40:
    print("Error: Els anys han d'estar entre 3 i 40.")
    anys = int(input("Torna a introduir els anys: "))

capital_final = capital * (1 + interes / 100) ** anys

print(f"El capital final al cap de {anys} anys serà de {capital_final:.2f}€")
