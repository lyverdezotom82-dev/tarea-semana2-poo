# Tarea semana 2 - POO
# Lisbeth Verdezoto
# Clase planta de un vivero

class Planta:

    def __init__(self, nombre, especie, altura, agua):
        self.nombre = nombre
        self.especie = especie
        self.altura = altura
        self.agua = agua   # nivel de agua en porcentaje

    # metodo para regar la planta
    def regar(self, cantidad):
        self.agua = self.agua + cantidad
        if self.agua > 100:
            self.agua = 100
        print("Regaste la", self.nombre, "y ahora tiene", self.agua, "% de agua")

    # la planta crece solo si tiene agua
    def crecer(self, cm):
        if self.agua >= 30:
            self.altura = self.altura + cm
            self.agua = self.agua - 20
            print("La", self.nombre, "crecio", cm, "cm, ahora mide", self.altura, "cm")
        else:
            print("La", self.nombre, "no puede crecer porque le falta agua")

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Especie:", self.especie)
        print("Altura:", self.altura, "cm")
        print("Agua:", self.agua, "%")
        print()


# creo los objetos
planta1 = Planta("Guayusa", "Ilex guayusa", 40, 50)
planta2 = Planta("Orquidea", "Cattleya maxima", 15, 10)

print("PLANTAS DEL VIVERO")
print()
planta1.mostrar_datos()
planta2.mostrar_datos()

planta1.crecer(5)
planta2.crecer(3)
planta2.regar(40)
planta2.crecer(3)

print()
print("DATOS FINALES")
print()
planta1.mostrar_datos()
planta2.mostrar_datos()