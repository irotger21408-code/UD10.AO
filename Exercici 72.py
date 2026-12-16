import os

# 1. Creem el directori Prova dins de /home/cicles/AO i ens hi movem
ruta = "/home/cicles/AO/Prova"
os.makedirs(ruta, exist_ok=True)
os.chdir(ruta)

# 2. Creem el fitxer Ex12.txt, escrivim els companys i el tanquem
companys = ["Pere\n", "Maria\n", "Anna\n", "Joan\n"]
fitxer = open("Ex12.txt", "w", encoding="utf-8")
fitxer.writelines(companys)
fitxer.close()

# 3. L'obrim per afegir els professors al final i el tanquem
professors = ["Carles\n", "Laura\n"]
fitxer = open("Ex12.txt", "a", encoding="utf-8")
fitxer.writelines(professors)
fitxer.close()

# 4. L'obrim per llegir-lo i passem tot el contingut a una llista de noms neta
fitxer = open("Ex12.txt", "r", encoding="utf-8")
llista_noms = [linia.strip() for linia in fitxer.readlines()]
fitxer.close()

print("Llista completa de noms:", llista_noms)
