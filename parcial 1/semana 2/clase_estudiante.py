class Estudiante:
    def __init__(self, nombre, edad, carrera):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera

    def presentarse(self):
        print(
            f"Hola, soy {self.nombre}, tengo {self.edad} años "
            f"y estudio {self.carrera}."
        )

    def estudiar(self, asignatura):
        print(f"{self.nombre} está estudiando {asignatura}.")


estudiante1 = Estudiante("Ana", 20, "Ingeniería en Sistemas")
estudiante2 = Estudiante("Luis", 22, "Diseño Gráfico")

estudiante1.presentarse()
estudiante1.estudiar("Programación")

estudiante2.presentarse()
estudiante2.estudiar("Diseño digital")
