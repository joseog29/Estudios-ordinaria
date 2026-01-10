class Person:
    def detalles(self):
        self.name = 'Jise'
        self.age = 20

    def dispay_self(self):
        print("hola soy yo")

    def saludar(self):
        print('hola, soy yo', self)



P1 = Person() #Instancia
p2 = Person()

P1.dispay_self()
Person.saludar(p2)