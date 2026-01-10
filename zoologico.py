class Animal:
    def comer(self):
        return f'el animal come'
    
class Mamifero(Animal):
    def amamantar(self):
        return f'el animal amamanta'
    
class Ave(Animal):
    def volar(self):
        return f'el animal vuela'
    
class Murcielago(Mamifero, Ave):
    pass
    
murcielago = Murcielago()

print(murcielago.amamantar())
print(murcielago.comer())
print(murcielago.volar())