# Sistema de Gestion de Restaurante

**Nombre completo:** Joel Guanoluisa

## Descripcion

Este proyecto corresponde a la Semana 4 de Programacion Orientada a Objetos. Implementa un sistema basico de gestion de restaurante mediante clases, objetos, constructores, atributos, metodos, importaciones y el metodo especial `__str__()`.

El programa define productos disponibles, clientes registrados y una clase de servicio que administra ambos tipos de informacion.

## Estructura del proyecto

```text
parcial 1/
└── semana 4/
    └── restaurante_app/
        ├── modelos/
        │   ├── producto.py
        │   └── cliente.py
        ├── servicios/
        │   └── restaurante.py
        └── main.py
```

- `modelos/producto.py` representa los platos y bebidas del restaurante.
- `modelos/cliente.py` representa las personas que realizan pedidos o consumen en el restaurante.
- `servicios/restaurante.py` administra los productos y clientes registrados.
- `main.py` crea los objetos y demuestra el funcionamiento del sistema.

## Ejecucion

Desde la raiz del repositorio, ejecutar:

```bash
python "parcial 1/semana 4/restaurante_app/main.py"
```

## Reflexion

Modularizar el software permite dividir el programa segun las responsabilidades de cada componente. Esta organizacion facilita su lectura, mantenimiento y reutilizacion, ademas de evitar que una clase o archivo contenga demasiadas funciones diferentes.