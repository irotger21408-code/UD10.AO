def nums_que_comencen_per(llista_noms, lletra):
    comptador = 0
    for nom in llista_noms:
        if nom[0].lower() == lletra.lower():
            comptador += 1
    return comptador

noms = ["Anna", "Pere", "albert", "Maria", "Antoni", "Pau"]
lletra_usuari = input("Introdueix la lletra per la qual vols cercar: ")

resultat = nums_que_comencen_per(noms, lletra_usuari)
print(f"Noms que comencen per '{lletra_usuari}': {resultat}")
