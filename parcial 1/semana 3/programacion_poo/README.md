# Gestión de mascotas con programación orientada a objetos

Este programa registra y presenta información básica de mascotas mediante
una clase de Python. Sirve como ejemplo de clases, objetos, atributos, métodos
y abstracción.

## Archivos

- `mascota.py`: define la clase `Mascota`.
- `main.py`: crea dos mascotas y ejecuta sus métodos.

## Clase `Mascota`

Cada instancia representa una mascota y almacena tres atributos:

- `nombre`: nombre de la mascota.
- `especie`: especie, por ejemplo, gato o perro.
- `edad`: edad en años.

La clase ofrece estos métodos:

- `mostrar_informacion()`: muestra el nombre, la especie y la edad.
- `hacer_sonido()`: muestra un sonido asociado a la especie. Reconoce perro,
  gato y ave; para otras especies, indica que hacen un sonido propio.

En `main.py` se crean los objetos `mascota1` (Luna) y `mascota2` (Max).
El programa llama a ambos métodos para cada objeto.

## Abstracción

La clase reúne los datos y comportamientos relacionados con una mascota.
Desde `main.py` basta con crear un objeto y llamar a sus métodos, sin tener
que implementar allí cómo se muestran los datos o se determina el sonido.

## Cómo ejecutar

Abre una terminal en esta carpeta y ejecuta:

```bash
python main.py
```

Se mostrará la información de Luna y Max, junto con el sonido de cada uno.
