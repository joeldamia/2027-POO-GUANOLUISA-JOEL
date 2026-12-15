class Cliente:
    """Representa a una persona que consume en el restaurante."""

    def __init__(self, identificacion, nombre, telefono):
        self.identificacion = identificacion
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self):
        return f"{self.nombre} (ID: {self.identificacion}, Tel.: {self.telefono})"
