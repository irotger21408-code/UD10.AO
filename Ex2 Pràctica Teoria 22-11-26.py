l= list()
for i in range(5):
    a = input("Introdueix un valor: ")
    l.append(a)

print(", ".join(l))


l= list()
for i in range(5):
    a = input("Introdueix un nom: ")
    l.append(a)
for e in l:
    if "a" not in e:
        print(e)