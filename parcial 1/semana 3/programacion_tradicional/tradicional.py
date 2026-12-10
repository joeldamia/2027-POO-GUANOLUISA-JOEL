def registrar_mascota():
    """Solicita los datos de una mascota y los devuelve por separado."""
    print("Registro de mascota")
    nombre = input("Nombre: ")
    especie = input("Especie: ")
    edad = int(input("Edad: "))
    return nombre, especie, edad


def mostrar_mascota(nombre, especie, edad):
    """Muestra de forma ordenada los datos registrados."""
    print("\n--- Información de la mascota ---")
    print(f"Nombre:  {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad:    {edad} años")


# El programa tradicional utiliza variables y funciones, sin clases.
nombre_mascota, especie_mascota, edad_mascota = registrar_mascota()
mostrar_mascota(nombre_mascota, especie_mascota, edad_mascota)
