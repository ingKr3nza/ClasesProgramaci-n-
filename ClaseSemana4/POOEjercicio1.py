print("Ejercicio 1> Sistema de Comunidad universitaria")

class Persona:
    def __init__(self, nombre: str, cedula: str, email: str):
        self.nombre = nombre
        self.cedula = cedula
        self._email = ""
        self.establecer_email(email)

    #Encapsulamiento
    def obtener_email(self) -> str:
        return self._email

    def establecer_email(self, nuevo_email: str): 
        if "@" in nuevo_email and "." in nuevo_email:
            self._email = nuevo_email 
        else:
            print(f"ERROR DE ENCAPSULAMIENTO: EMAIL '{nuevo_email}' inválido para el usuario {self.nombre}")
            self._email = "null"
    
    #Polimorfismo
    def hacer_actividades(self) -> str:
        return f"{self.nombre} esta haciendo actividades dentro del campus universitario"

#Herencia Clase hija 1
class Estudiante(Persona):
    def __init__(self, nombre: str, cedula: str, email: str, carrera: str, promedio_notas: float):
        super().__init__(nombre, cedula, email)
        self.carrera = carrera
        self.promedio_notas = promedio_notas

    #Polimorfismo
    def hacer_actividades(self) -> str:
        return f"El Estudiante {self.nombre} de la carrera {self.carrera} tiene un promedio de {self.promedio_notas}"

#Herencia Clase hija 2    
class Profe(Persona):
    def __init__(self, nombre: str, cedula: str, email: str, materia: str, n_secciones: int):
        super().__init__(nombre, cedula, email)
        self.materia = materia
        self.n_secciones = n_secciones

    def hacer_actividades(self) -> str:
        return f"El Docente {self.nombre} se le asignó la materia {self.materia} para dictar a {self.n_secciones} secciones"

comunidad = [
    Estudiante("Nathalie Montenegro", "90734889423", "nat@gmail.com", "Ing de Software", 4.5),
    Estudiante("Thomas Betacourt", "907234239423", "thomas@gmail.com", "Ing de Software", 4.8),
    Profe("Ing Karen Leon", "83490183", "kasjdlka@mail.com", "Programacion 0", 3)
]

print("Demostracion Polimorfica y de encapsulamiento")
for persona in comunidad:
    print(f"Email validado: {persona.obtener_email()}")
    print(f"{persona.hacer_actividades()}")
print()