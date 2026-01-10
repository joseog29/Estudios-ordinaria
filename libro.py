class Libro:
    def __init__(self, titulo, autor, paginas = 'int', isbn, prestado = 'bool'):
        self.titulo = titulo
        self.autor = autor
        self.paginas = 0
        self.isbn = isbn
        self.prestado = False

    def __str__(self):
        return f'el nombre es {self.titulo}, tiene {self.paginas} paginas'

    def prestar(self):
        self.prestado = True

    def devolver(self):
        self.prestado = False

class Estanteria:
    def __init__(self, codigo):
        self.codigo = codigo
        self.libros = []

    def __str__(self):
        return f'el codigo es {self.codigo}, cantidad = {len.self.libros}'
    
    def anadir_libro(self, libro):
        if self.libro not in self.libros:
            self.libros.append(self.libro)
        else:
            return f'ese libro ya esta'
        
    def paginas_totales(self):
        for libro in libros:
            return sum(self.paginas)
        
    def buscar_isbn(self, isbn):
        if isbn == self.buscar_isbn:
            return f'el libro esta'
        else:
            'libro no esta'







        
        

        
