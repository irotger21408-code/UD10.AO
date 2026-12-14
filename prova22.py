l = list()
i = 0
while i < 10:
    l.append(int(input("Enter a number: ")))
    if l[i] > 10:
        i = i + 1
        print("El nombre ès major que 10")
    i = i + 1
