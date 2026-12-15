class Mascota:
    """Representa una mascota con sus datos y comportamientos básicos."""

    def __init__(self, nombre, especie, edad):
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra la información de esta mascota."""
        print(f"Nombre: {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad: {self.edad} años")
        
    def hacer_sonido(self):
        """Describe el sonido que hace la mascota según su especie."""
        sonidos = {
            "perro": "guau",
            "gato": "miau",
            "ave": "pio",
        }
        sonido = sonidos.get(self.especie.lower(), "un sonido propio de su especie")
        print(f"{self.nombre} hace: {sonido}.")
