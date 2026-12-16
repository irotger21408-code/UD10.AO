def comptar_vocals(paraula):
    a = 0
    e = 0
    i = 0
    o = 0
    u = 0

    for lletra in paraula.lower():
        if lletra == "a":
            a += 1
        elif lletra == "e":
            e += 1
        elif lletra == "i":
            i += 1
        elif lletra == "o":
            o += 1
        elif lletra == "u":
            u += 1

    return f"Hi ha {a} a's, {e} e's, {i} i's, {o} o's i {u} u's."

print(comptar_vocals("Ratapinyada"))
