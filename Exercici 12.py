def comprovar_edat(edad):
if edad <18
    return("Ets menor d'edad")
elif edad == 18
    return("Tens exactament 18 anys")
else:
    return("Ets major d'edad")

edat_usuari = int(input("Introdueix la teva edad: "))

resultat = comprovar_edad(edat_usuari)
print(resultat)