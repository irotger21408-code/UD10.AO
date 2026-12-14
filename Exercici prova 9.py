#Llegir 10 noms i juntar-los de 2 en dos i llavors imprimir-los
l = list
for i in range(10):
    l.append(input("Nom: "))
r = list
for i in range(0, 10, 2):
    r.append(l[i]+" "+l[i+1])
print(r)
r2 = list
for i in range(5):
#Vol dir que el que hi ha tabulat ho fa 5 vegades
    r2.append(l[i]+" "+l[-(i+1)])
print(r2)

#Aquest programa llegeix els nombres imparells del 1 al 9 
l = list()
for a in range(1, 10, 2):
    print(a)

l = list()
for i in range(0, 10, 2):
    b.append(l[i+1]+" "+l[i])
print(b)

l = list()
for i in range(10):
    l.append(int(input("Nombre: ")))
r = list()
for i in range(10):
    r.append(l[i]**2)
print(r)
for i in range(10):
    print(l[i],r[i])