def hi_ha_duplicats(llista):
    if len(llista) != len(set(llista)):
        return True
    else:
        return False

# Proves de la funció
llista1 = [1, 2, 3, 4, 2]
llista2 = ["Hola", "Ramis", "IES"]

print(hi_ha_duplicats(llista1))  # True (el 2 està repetit)
print(hi_ha_duplicats(llista2))  # False (no n'hi ha cap de repetit)
print("Llista original intacta:", llista1)
