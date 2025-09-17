
class Animal:
    def __init__(self, especie):
        self.especie = especie

class AnimalMarinho():
    def __init__(self, habitat):
        self.habitat = habitat

class Baleia(Animal, AnimalMarinho):
    def __init__(self, especie, habitat, regiao):
        super().__init__(especie)
        AnimalMarinho.__init__(self, habitat)
        self.regiao = regiao