#En Poo
#Clase: Es la plantilla o molde. Define como sera el objeto.
#Objeto/Instancia: Es una copia real creada desde la clase.
#Atributo: Son las caracteristicias o datos que guarda un objeto.
#Constructor:Metodo especial que se ejecuta al crear el objeto.
#Metodo: Son las acciones que puede realizar un objeto

class Robot:
    #el metodo constructor es un metodo especial y debe tener el nombre __init__

    def __init__(self, nombre, tarea, creador):
        self.nombre = nombre
        self.tarea = tarea
        self.activo = True
        self.creador= creador

    
    def saludar(self):
        print(f"Hola, soy {self.nombre} y mi mision es: {self.tarea} y fui creado por:{self.creador}")

    
    def apagar(self):
        self.activo = False
        print(f"❌{self.nombre} fue apagado.❌")
    
    def estado(self):
        txt_estado = "✅Activo" if self.activo else "Apagado"
        print(f"{txt_estado} - {self.nombre} - Tarea:{self.tarea}")

# Instancias (Objetos): Una instancia es un objeto concreto creado a partir de una clase

# _Skynet = Robot("Skynet", "Exterminar a la humanidad", "Miles Dyson")
# _C3P0 =Robot("C3P0", "Traducir Idiomas","Anakin Skywalker")
# _Jarvis=Robot("Jarvis", "Ayudar a los vengadores" , "Tony Stark")

# _Skynet.apagar()
# _Skynet.estado()

# _C3P0.saludar()

# _Jarvis.saludar()
# _Jarvis.estado()