class Circulo:
    PI = 3.14159

    def __init__(self, raio):
        self.raio = raio

    def calcular_area(self):
        area = Circulo.PI * (self.raio ** 2)
        return area

circulo1 = Circulo(5)

print(f'{circulo1.calcular_area():.2f}')