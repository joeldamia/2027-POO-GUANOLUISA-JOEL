from modelos.producto import Producto
from modelos.cliente import Cliente


class Restaurante:
    """Administra los productos y clientes registrados."""

    def __init__(self, nombre):
        self.nombre = nombre
        self.productos = []
        self.clientes = []

    def agregar_producto(self, producto):
        if not isinstance(producto, Producto):
            raise TypeError("Solo se pueden agregar objetos de tipo Producto.")
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        if not isinstance(cliente, Cliente):
            raise TypeError("Solo se pueden agregar objetos de tipo Cliente.")
        self.clientes.append(cliente)

    def mostrar_productos(self):
        print("\nProductos disponibles:")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"- {producto}")

    def mostrar_clientes(self):
        print("\nClientes registrados:")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"- {cliente}")

    def __str__(self):
        return f"Restaurante {self.nombre}"
