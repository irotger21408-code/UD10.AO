def filtrar_per_lletra(llista, lletra):
    return list(filter(lambda paraula: paraula[0].lower() == lletra.lower(), llista))

# Prova de la funció
paraules = ["maria", "manta", "peu", "mà"]
print(filtrar_per_lletra(paraules, "p"))
