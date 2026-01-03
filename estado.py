class Estado:

    def __init__(self, nestado):
        self.nestado = "i - " + nestado
        self.producciones = []
        self.aceptado = False
        self.va_a = []
    
