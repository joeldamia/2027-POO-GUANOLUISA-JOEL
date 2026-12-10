# Semana 3: gestión de mascotas

Este ejercicio registra y muestra el nombre, la especie y la edad de una
mascota con dos enfoques: programación tradicional y programación orientada
a objetos (POO).

## Estructura

```text
semana 3/
├── README.md
├── programacion_tradicional/
│   └── tradicional.py
└── programacion_poo/
    ├── main.py
    └── mascota.py
```

## Programa tradicional

`programacion_tradicional/tradicional.py` solicita los datos por teclado y
utiliza funciones y variables para registrar y mostrar una mascota. No define
clases.

Desde esta carpeta, ejecútalo con:

```bash
python programacion_tradicional/tradicional.py
```

## Programa orientado a objetos

`programacion_poo/mascota.py` define la clase `Mascota`, sus atributos
`nombre`, `especie` y `edad`, y los métodos `mostrar_informacion()` y
`hacer_sonido()`. `programacion_poo/main.py` crea dos objetos y llama a sus
métodos.

Desde esta carpeta, ejecútalo con:

```bash
python programacion_poo/main.py
```

El uso de la clase permite ocultar los detalles internos del comportamiento
detrás de métodos simples, demostrando abstracción.
