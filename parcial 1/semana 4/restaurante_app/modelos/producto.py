class Producto:
    """Representa un plato o bebida disponible en el restaurante."""

    def __init__(self, codigo, nombre, precio, categoria):
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria

    def __str__(self):
        return f"[{self.codigo}] {self.nombre} - ${self.precio:.2f} ({self.categoria})"
