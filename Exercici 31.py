any_actual = int(input("Introdueix l'any actual: "))
persones = []


for i in range(4):
    print(f"\n--- Persona {i + 1} ---")
    nom = input("Nom: ")
    any_naixement = int(input("Any de naixement: "))
    edat = any_actual - any_naixement
    persones.append([nom, any_naixement, edat])


print(f"\nAny actual {any_actual}")
print("Nom\t\tData naixement\tAnys que farà aquest any")

for p in persones:
    print(f"{p[0]}\t\t{p[1]}\t\t{p[2]}")
