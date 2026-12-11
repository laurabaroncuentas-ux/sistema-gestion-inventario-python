# Sistema de Gestión de Inventario

Proyecto desarrollado como Trabajo Final Integrador del curso de Iniciación a la Programación con Python (80 horas), correspondiente a la carrera de Test Engineer del programa Talento Tech, Ministerio de Educación de la Ciudad de Buenos Aires.

## Objetivo

Desarrollar una aplicación de consola que permita gestionar un inventario de productos, aplicando los fundamentos de programación en Python y el almacenamiento persistente de información mediante una base de datos relacional.

## Funcionalidades

- Alta, consulta, actualización y eliminación de productos (CRUD).
- Búsqueda de productos por ID, nombre o categoría.
- Generación de reportes de bajo stock.
- Registro de movimientos con fecha y hora.
- Validación de datos ingresados por el usuario.
- Manejo de errores y excepciones.
- Almacenamiento persistente mediante SQLite.
- Interfaz de consola interactiva con colores.

## Tecnologías utilizadas

- Python 3: lenguaje de programación.
- SQLite: base de datos relacional.
- SQL: consultas y operaciones sobre la base de datos.
- Colorama: personalización de la interfaz de consola.
- Datetime: gestión de fechas y horas.
- Git y GitHub: control de versiones y publicación.

## Estructura del proyecto

| Archivo | Descripción |
| --- | --- |
| Inventario.py | Código fuente del programa |
| requirements.txt | Dependencias externas |
| README.md | Documentación del proyecto |
| .gitignore | Configuración de archivos excluidos |

## Instalación y ejecución

### Requisitos

- Python 3.
- pip.

### Instalación de dependencias

Descargar el repositorio, abrir una terminal en la carpeta del proyecto y ejecutar:

```bash
python -m pip install -r requirements.txt
```

### Ejecutar el programa

```bash
python Inventario.py
```

La base de datos inventario.db se crea automáticamente al iniciar el programa. El archivo movimientos.txt se genera al registrar operaciones de alta, actualización o eliminación.

## Menú principal

1. Agregar producto.
2. Visualizar productos.
3. Buscar producto por ID.
4. Actualizar producto.
5. Eliminar producto.
6. Reporte de bajo stock.
7. Buscar por nombre o categoría.
8. Historial de movimientos.
9. Salir.

## Conocimientos aplicados

- Programación estructurada y modular.
- Funciones y estructuras de control.
- Validación de entradas.
- Manejo de excepciones.
- Consultas SQL parametrizadas.
- Gestión de bases de datos relacionales.
- Lectura y escritura de archivos.
- Registro y trazabilidad de operaciones.

## Autora

Laura Camila Baron Romero

Trabajo Final Integrador – Talento Tech  
Carrera: Test Engineer  
Diciembre de 2026.


# Base de datos local
inventario.db

# Registro de movimientos
movimientos.txt

