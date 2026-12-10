from mascota import Mascota


def main():
    # Cada objeto se crea con los atributos definidos por la clase Mascota.
    mascota1 = Mascota("Luna", "gato", 2)
    mascota2 = Mascota("Max", "perro", 4)

    # Se usan los métodos de cada objeto sin exponer cómo están implementados.
    for mascota in (mascota1, mascota2):
        print("\n--- Información de la mascota ---")
        mascota.mostrar_informacion()
        mascota.hacer_sonido()


if __name__ == "__main__":
    main()
