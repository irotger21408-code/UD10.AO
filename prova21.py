a = list()
for i in range(10):
    a.append(int(input("Introdueix un nombre: ")))

b =list()  
for e in a:
    if e%2 == 1:
        b.append(e)

print(a)
print(b)






a = list()
i=0
while i<10:
    a.append(int(input("Introdueix un nombre: ")))
i=i+1
b =list()  
i = 0
while i<10:
    if a[i]%2 == 1:
        b.append(a[i])
    i=i+1

print(a)
print(b)