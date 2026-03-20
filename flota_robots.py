from robot import Robot

class FlotaDeRobots:
    #* creamos el metodo constructor
    def __init__(self, nombre_empresa):
        self.nombre_empresa = nombre_empresa
        self.robots = [] #apped()
        
    #* creamos el resto de los metodos
    def agregar_robot(self, nombre, tareas, creador):
        # 1. crear un Robot, de la clase Robot.
        nuevo_robot = Robot(nombre, tareas, creador)
        # 2. ese Robot creado lo vamos a agrear a la lista de robots
        self.robots.append(nuevo_robot)
        print('Un nuevo 🤖 se a creado y a agreado a la flota!!')
    
    def saludar_todos_activos(self):
        activos = [r for r in self.robots if r.activo]
        print(f'La empresa {self.nombre_empresa} tiene {len(activos)} robots ACTIVOS ✅')
        for r in activos:
            r.saludar()   
    
    def mostrar_estado(self):
        print(f'Estados de los robots de La empresa {self.nombre_empresa}')
        print('---'*80)
        for r in self.robots:
            r.estado() 
        print('---'*80)
    
    def apagar_por_nombre(self, nombre):
        for r in self.robots:
            if r.nombre == nombre: 
                r.apagar()
                return 
        print(f' ❌ No se encontro ningun Robot con el nombre {nombre}')
        
    def resumen(self):
        total = len(self.robots)
        activos = sum(1 for r in self.robots if r.activo)
        print(f'RESUMEN DE LA FLOTA  {self.nombre_empresa} tiene {total} Robots de los cuales {activos}')

print('🤖➕INICIANDO EL PROGRAMA!')
flota = FlotaDeRobots('TechBots Inc.')
flota.agregar_robot("Skynet", "Exterminar a la humanidad", "Miles Dyson")
flota.agregar_robot("C3P0", "Traducir Idiomas","Anakin Skywalker")
flota.agregar_robot("Jarvis", "Ayudar a los vengadores" , "Tony Stark")
flota.agregar_robot("Eva", "Programa y anda" , "Tony Stark")

flota.saludar_todos_activos()

flota.apagar_por_nombre('Eva')

flota.saludar_todos_activos()

