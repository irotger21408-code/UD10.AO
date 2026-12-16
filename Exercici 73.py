from abc import ABC, abstractmethod

# 1. Classe base abstracta Animal
class Animal(ABC):
    def __init__(self, especie, edat):
        self.especie = especie
        self.edat = edat

    @abstractmethod
    def xerrar(self):
        pass

    @abstractmethod
    def mourem(self):
        pass

    def quisoc(self):
        print(f"Sóc un animal de l'espècie {self.especie} i tinc {self.edat} anys.")

# 2. Subclasses d'Animal
class Cavall(Animal):
    def xerrar(self):
        print("Hiiii! (Renill)")

    def mourem(self):
        print("Em moc galopant.")

class Dofi(Animal):
    def xerrar(self):
        print("Clic-clic-xiulet!")

    def mourem(self):
        print("Em moc nedant.")

class Abella(Animal):
    def xerrar(self):
        print("Bzzzzzz!")

    def mourem(self):
        print("Em moc volant.")

    def picar(self):
        print("Cuidado! Et picaré amb el fibló.")

class Huma(Animal):
    def __init__(self, especie, edat, nom):
        super().__init__(especie, edat)
        self.nom = nom

    def xerrar(self):
        print(f"Hola, em dic {self.nom} i estic parlant.")

    def mourem(self):
        print("Em moc caminant.")

# 3. Subclasse d'Humà (herència multinivell)
class Fiet(Huma):
    def __init__(self, especie, edat, nom, pares):
        super().__init__(especie, edat, nom)
        self.pares = pares

    def xerrar(self):
        print(f"Gugu-tata! Sóc en/na {self.nom}.")

    def nompares(self):
        print(f"Els meus pares són: {', '.join(self.pares)}")

# 4. Subclasse amb herència múltiple (Cavall i Humà)
class Centaure(Cavall, Huma):
    def __init__(self, especie, edat, nom):
        Huma.__init__(self, especie, edat, nom)

    def xerrar(self):
        print(f"Hola, sóc el centaure {self.nom} i puc parlar i renillar.")

    def mourem(self):
        print("Em moc galopant a quatre potes.")

# 5. Classe independent sense herència (Duck Typing)
class Xou:
    def xerrar(self):
        print("Benvinguts al xou! Comença l'espectacle.")

    def mourem(self):
        print("Em moc per l'escenari.")

    def quisoc(self):
        print("Sóc un Xou, no sóc cap animal!")

# --- PROVA DEL PROGRAMA ---
elements = [
    Cavall("Equí", 5),
    Dofi("Cetaci", 8),
    Abella("Insecte", 1),
    Huma("Humà", 30, "Pere"),
    Fiet("Humà", 2, "Marc", ["Pere", "Maria"]),
    Centaure("Mitològic", 120, "Quiró"),
    Xou()
]

for element in elements:
    print("-" * 35)
    element.quisoc()
    element.xerrar()
    element.mourem()
    
    # Cridem els mètodes específics si l'objecte els té
    if isinstance(element, Abella):
        element.picar()
    if isinstance(element, Fiet):
        element.nompares()
