def nums_que_comencen_per(llista_noms):
    comptador = 0
    for nom in llista_noms:
        if nom[0].lower() == "a":
            comptador += 1
    return comptador


noms = ["Anna", "Pere", "albert", "Maria", "Antoni"]
resultat = nums_que_comencen_per(noms)
print("Noms que comencen per 'a':", resultat)
