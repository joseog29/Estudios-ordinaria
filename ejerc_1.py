class Localidad:
    def __init__(self, nombre, poblacion, municipio):
        self.nombre = nombre
        self.poblacion = poblacion
        self.municipio = municipio

    def __str__(self):
        return f"Localidad {self.nombre}, Población: {self.poblacion}, Municipio: {self.municipio}"

    def __eq__(self, otherlocalidad):
        return self.nombre == otherlocalidad.nombre and \
               self.municipio == otherlocalidad.municipio

class Municipio:
    def __init__(self, nombre, poblacion):
        self.nombre = nombre
        self.poblacion = poblacion
        self.lista_de_localidades = []

    def __str__(self):
        return f"Municipio {self.nombre}, Población total: {self.obtener_poblacion()}"

    def anadir_localidad(self, localidad):
        self.lista_de_localidades.append(localidad)

    def obtener_poblacion(self):
        total = self.poblacion
        for loc in self.lista_de_localidades:
            total += loc.poblacion
        return total

class Comarca:
    def __init__(self, nombre):
        self.nombre = nombre
        self.lista_de_municipios = []

    def __str__(self):
        return f"Comarca {self.nombre}, Población total: {self.obtener_poblacion()}"

    def anadir_municipio(self, municipio):
        self.lista_de_municipios.append(municipio)

    def obtener_poblacion(self):
        total = 0
        for mun in self.lista_de_municipios:
            total += mun.obtener_poblacion()
        return total

    def generar_diccionario(self):
        diccionario = {}
        for mun in self.lista_de_municipios:
            diccionario[mun.nombre] = []
            for loc in mun.lista_de_localidades:
                diccionario[mun.nombre].append(loc.nombre)
        return diccionario
    

Localidad1 = Localidad("Localidad1", 1000, "Municipio1")
Localidad2 = Localidad("Localidad2", 2000, "Municipio1")
Localidad3 = Localidad("Localidad3", 1500, "Municipio2")
Localidad4 = Localidad("Localidad4", 2500, "Municipio2")

Muncipio1 = Municipio("Municipio1", 1000)
Muncipio1.anadir_localidad(Localidad1)
Muncipio1.anadir_localidad(Localidad2)  

Muncipio2 = Municipio("Municipio2", 1500)
Muncipio2.anadir_localidad(Localidad3)
Muncipio2.anadir_localidad(Localidad4)  

Comarca1 = Comarca("Comarca de prueba")
Comarca1.anadir_municipio(Muncipio1)
Comarca1.anadir_municipio(Muncipio2)

print("Nombre de la comarca:", Comarca1.nombre)
print("Población total de la comarca:", Comarca1.obtener_poblacion())
print("Diccionario municipios-localidades:", Comarca1.generar_diccionario())

    