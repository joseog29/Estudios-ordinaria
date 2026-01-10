class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def presentarse(self):
        return f'Hola, mi nombre es {self.nombre}, mi edad es {self.edad}'
    
class Estudiante(Persona):
    def __init__(self, nombre, edad, grado):
        super().__init__(nombre, edad)
        self.grado = grado

    def grado(self):
        return f'mi grado es {self.grado}'