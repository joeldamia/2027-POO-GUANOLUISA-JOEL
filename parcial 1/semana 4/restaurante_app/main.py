from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


def main():
    # Se crea el objeto principal del sistema.
    restaurante = Restaurante("Sabores Andinos")

    # Se crean objetos de los modelos y se registran en el servicio.
    producto1 = Producto("P001", "Locro de papa", 4.50, "Plato fuerte")
    producto2 = Producto("B001", "Jugo natural", 2.25, "Bebida")
    cliente1 = Cliente("1800123456", "Ana Torres", "0991112233")
    cliente2 = Cliente("1800654321", "Luis Pérez", "0987654321")

    restaurante.agregar_producto(producto1)
    restaurante.agregar_producto(producto2)
    restaurante.agregar_cliente(cliente1)
    restaurante.agregar_cliente(cliente2)

    print(restaurante)
    restaurante.mostrar_productos()
    restaurante.mostrar_clientes()


if __name__ == "__main__":
    main()
