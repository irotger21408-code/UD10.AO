"""
Escriure un programa on donats l’any actual, i l’any de naixement i
el nom de 4 persones, calculi els anys que farà cada un d’ells l’any
actual i imprimeixi totes les dades tabulades per pantalla.
"""

def llegir(anya):
    # Prec: Donada la data actual en format dd/mm/aaaa
    # Post: Retorna una llista amb nom, data naixement i edat
    l = list()
    nom = "a"
    while nom != "":
        e = list()
        nom = input("Nom: ")
        if nom != "":
            e.append(nom)
            anyn = input("Format dd/mm/aaaa: ")
            e.append(anyn)
            edat = int(anya[len(anya)-4:]) - int(anyn[len(anyn)-4:])
            mes = int(anya[3:5]) - int(anyn[3:5])
            if mes < 0:
                edat = edat - 1
            elif mes == 0: # IMPORTANT: Només mirem el dia si estem al mateix mes!
                dia = int(anya[:2]) - int(anyn[:2])
                if dia < 0:
                    edat = edat - 1
            e.append(edat)
            l.append(e)
    return l

# Programa principal
anya = input("Data actual (Format dd/mm/aaaa): ")
l = llegir(anya)
print("Nom \t Data naixement \t Anys que té")
for e in l:
    print("{} \t {} \t\t {}".format(e[0], e[1], e[2]))
