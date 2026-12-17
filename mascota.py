
import random

class Mascota:

    def __init__(self, nombre):
        self.nombre = nombre
        self.energia = 50
        self.hambre = 50

    def comer(self):
        cantidad = random.randint(10, 25)
        self.hambre = self.hambre - cantidad

        if self.hambre < 0:
            self.hambre = 0

        print(self.nombre, "ha comido.")

        self.ladrar()

    def jugar(self):
        if self.energia >= 20:
            self.energia = self.energia - 20
            self.hambre = self.hambre + 15
            print(self.nombre, "está jugando.")

            self.maullar()

        else:
            print(self.nombre, "está muy cansada para jugar.")

    def ladrar(self):
        print("¡Guau, guau!")

    def maullar(self):
        print("¡Miau, miau!")

    def dormir(self):
        print(self.nombre, "está durmiendo.")

    def estado(self):
        print("Nombre:", self.nombre)
        print("Energía:", self.energia)
        print("Hambre:", self.hambre)


nombre = input("Introduce el nombre de tu mascota: ")

mi_mascota = Mascota(nombre)

while True:
    print("\n1. Comer")
    print("2. Jugar")
    print("3. Ver estado")
    print("4. Salir")

    opcion = input("Elige una opción: ")

    if opcion == "1":
        mi_mascota.comer()

    elif opcion == "2":
        mi_mascota.jugar()

    elif opcion == "3":
        mi_mascota.estado()

    elif opcion == "4":
        print("Adiós")
        break

    else:
        print("Opción incorrecta")
