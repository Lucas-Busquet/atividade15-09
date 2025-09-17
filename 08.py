class Planeta:
    total = 0
    
    def __init__(self, name):
        self.name = name

    def get_name(self):
        return self.name

    @classmethod
    def planeta_terra(cls):
        return cls('Terra')
    
    @staticmethod
    def info():
        return "Planeta do sistema solar"
    
    def __str__(self):
        return f"Planeta: {self.name}"

    def __repr__(self):
        return f"Planeta({self.name})"

planeta1 = Planeta('Marte')
print(planeta1)
print(repr(planeta1))

# planeta1 = Planeta('Marte')
# print(planeta1.name)
# print(Planeta.planeta_terra().name)
# print(Planeta.info())
