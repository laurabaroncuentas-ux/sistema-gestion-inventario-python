
# TRABAJO FINAL INTEGRADOR - PYTHON INICIAL
# SISTEMA DE GESTIÓN DE INVENTARIO

# Importación de módulos

import sqlite3
import datetime
from colorama import Fore, init

init(autoreset=True)


# BASE DE DATOS

def crear_tabla(conexion):
    """Crea la tabla de productos si todavía no existe."""

    cursor = conexion.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            cantidad INTEGER NOT NULL,
            precio REAL NOT NULL,
            categoria TEXT
        )
    """)

    conexion.commit()


# REGISTRO DE MOVIMIENTOS

def registrar_movimiento(accion, nombre):
    """Registra una operación con su fecha y hora."""

    fecha = datetime.datetime.now()
    fecha_texto = fecha.strftime("%d/%m/%Y %H:%M:%S")

    try:
        with open("movimientos.txt", "a", encoding="utf-8") as archivo:
            archivo.write(f"{fecha_texto} | {accion} | {nombre}\n")

    except OSError:
        print(Fore.RED + "Error: no se pudo guardar el movimiento.")


def visualizar_movimientos():
    """Muestra el historial de movimientos."""

    print(Fore.CYAN + "\n--- HISTORIAL DE MOVIMIENTOS ---")

    try:
        with open("movimientos.txt", "r", encoding="utf-8") as archivo:

            for linea in archivo:
                print(linea.strip())

    except FileNotFoundError:
        print(Fore.YELLOW + "Todavía no hay movimientos registrados.")

    except OSError:
        print(Fore.RED + "Error: no se pudo leer el archivo.")


# FUNCIONES DE VALIDACIÓN

def validar_texto(mensaje):
    """Solicita un texto que no esté vacío."""

    texto = input(mensaje).strip()

    while texto == "":
        print(Fore.RED + "Error: el campo no puede estar vacío.")
        texto = input(mensaje).strip()

    return texto


def validar_entero(mensaje, minimo):
    """Solicita un número entero igual o superior al mínimo."""

    while True:

        try:
            numero = int(input(mensaje))

            if numero >= minimo:
                return numero

            else:
                print(Fore.RED + f"Error: ingresá un número igual o mayor que {minimo}.")

        except ValueError:
            print(Fore.RED + "Error: ingresá un número entero válido.")


def validar_precio():
    """Solicita un precio numérico mayor que cero."""

    while True:

        try:
            precio = float(input("Ingresá el precio: "))

            if precio > 0 and precio < float("inf"):
                return precio

            else:
                print(Fore.RED + "Error: ingresá un precio válido mayor que cero.")

        except ValueError:
            print(Fore.RED + "Error: ingresá un valor numérico válido.")


def ingresar_datos():
    """Solicita y devuelve los datos de un producto."""

    nombre = validar_texto("Ingresá el nombre del producto: ")

    descripcion = input("Ingresá la descripción: ").strip()

    cantidad = validar_entero("Ingresá la cantidad disponible: ", 0)

    precio = validar_precio()

    categoria = validar_texto("Ingresá la categoría: ")

    return nombre, descripcion, cantidad, precio, categoria


# FUNCIONES PARA MOSTRAR PRODUCTOS

def mostrar_producto(producto):
    """Muestra los datos de un producto."""

    print("----------------------------")
    print(f"ID: {producto[0]}")
    print(f"Nombre: {producto[1]}")
    print(f"Descripción: {producto[2]}")
    print(f"Cantidad: {producto[3]}")
    print(f"Precio: ${producto[4]:.2f}")
    print(f"Categoría: {producto[5]}")
    print("----------------------------")


def consultar_por_id(conexion, id_producto):
    """Busca un producto por su ID y devuelve el registro."""

    cursor = conexion.cursor()

    cursor.execute(
        "SELECT * FROM productos WHERE id = ?",
        (id_producto,)
    )

    producto = cursor.fetchone()

    return producto


# OPCIÓN 1: REGISTRAR PRODUCTO

def agregar_producto(conexion):
    """Registra un nuevo producto en la base de datos."""

    print(Fore.CYAN + "\n--- AGREGAR PRODUCTO ---")

    nombre, descripcion, cantidad, precio, categoria = ingresar_datos()

    cursor = conexion.cursor()

    cursor.execute("""
        INSERT INTO productos
        (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))

    conexion.commit()

    registrar_movimiento("ALTA", nombre)

    print(Fore.GREEN + "\nProducto registrado correctamente.")


# OPCIÓN 2: VISUALIZAR PRODUCTOS

def visualizar_productos(conexion):
    """Muestra todos los productos registrados."""

    print(Fore.CYAN + "\n--- LISTA DE PRODUCTOS ---")

    cursor = conexion.cursor()

    cursor.execute("SELECT * FROM productos")

    productos = cursor.fetchall()

    if len(productos) == 0:
        print(Fore.YELLOW + "No hay productos registrados.")

    else:
        for producto in productos:
            mostrar_producto(producto)

        print(f"Total de productos registrados: {len(productos)}")


# OPCIÓN 3: BUSCAR PRODUCTO POR ID

def buscar_producto(conexion):
    """Busca y muestra un producto mediante su ID."""

    print(Fore.CYAN + "\n--- BUSCAR PRODUCTO POR ID ---")

    id_producto = validar_entero("Ingresá el ID del producto: ", 1)

    producto = consultar_por_id(conexion, id_producto)

    if producto is None:
        print(Fore.YELLOW + "No se encontró un producto con ese ID.")

        return False

    else:
        print(Fore.GREEN + "\nProducto encontrado:")

        mostrar_producto(producto)

        return True


# OPCIÓN 4: ACTUALIZAR PRODUCTO

def actualizar_producto(conexion):
    """Actualiza los datos de un producto mediante su ID."""

    print(Fore.CYAN + "\n--- ACTUALIZAR PRODUCTO ---")

    id_producto = validar_entero("Ingresá el ID del producto: ", 1)

    producto = consultar_por_id(conexion, id_producto)

    if producto is None:
        print(Fore.YELLOW + "No se encontró un producto con ese ID.")

        return False

    print("\nDatos actuales:")

    mostrar_producto(producto)

    print("\nIngresá los nuevos datos del producto:")

    nombre, descripcion, cantidad, precio, categoria = ingresar_datos()

    cursor = conexion.cursor()

    cursor.execute("""
        UPDATE productos
        SET nombre = ?,
            descripcion = ?,
            cantidad = ?,
            precio = ?,
            categoria = ?
        WHERE id = ?
    """, (nombre, descripcion, cantidad, precio, categoria, id_producto))

    conexion.commit()

    registrar_movimiento("ACTUALIZACIÓN", nombre)

    print(Fore.GREEN + "\nProducto actualizado correctamente.")

    return True


# OPCIÓN 5: ELIMINAR PRODUCTO

def eliminar_producto(conexion):
    """Elimina un producto mediante su ID, previa confirmación."""

    print(Fore.CYAN + "\n--- ELIMINAR PRODUCTO ---")

    id_producto = validar_entero("Ingresá el ID del producto: ", 1)

    producto = consultar_por_id(conexion, id_producto)

    if producto is None:
        print(Fore.YELLOW + "No se encontró un producto con ese ID.")

        return False

    mostrar_producto(producto)

    confirmacion = input("\n¿Confirmás la eliminación? (S/N): ").strip().lower()

    if confirmacion == "s":

        cursor = conexion.cursor()

        cursor.execute(
            "DELETE FROM productos WHERE id = ?",
            (id_producto,)
        )

        conexion.commit()

        registrar_movimiento("BAJA", producto[1])

        print(Fore.GREEN + f"\nProducto eliminado correctamente: {producto[1]}")

        return True

    else:
        print(Fore.YELLOW + "Eliminación cancelada.")

        return False


# OPCIÓN 6: REPORTE DE BAJO STOCK

def reporte_bajo_stock(conexion):
    """Muestra productos cuya cantidad es igual o inferior al límite."""

    print(Fore.CYAN + "\n--- REPORTE DE BAJO STOCK ---")

    limite = validar_entero("Ingresá el límite de stock: ", 0)

    cursor = conexion.cursor()

    cursor.execute("""
        SELECT * FROM productos
        WHERE cantidad <= ?
        ORDER BY cantidad
    """, (limite,))

    productos = cursor.fetchall()

    if len(productos) == 0:
        print(Fore.GREEN + "No hay productos con ese nivel de stock.")

    else:
        print(Fore.YELLOW + "\nProductos con bajo stock:")

        for producto in productos:
            mostrar_producto(producto)

        print(f"Total de productos con bajo stock: {len(productos)}")


# OPCIÓN 7: BUSCAR POR NOMBRE O CATEGORÍA

def buscar_por_nombre_categoria(conexion):
    """Busca coincidencias parciales por nombre o categoría."""

    print(Fore.CYAN + "\n--- BUSCAR POR NOMBRE O CATEGORÍA ---")

    busqueda = validar_texto("Ingresá el nombre o categoría a buscar: ")

    cursor = conexion.cursor()

    texto = "%" + busqueda + "%"

    cursor.execute("""
        SELECT * FROM productos
        WHERE nombre LIKE ? OR categoria LIKE ?
    """, (texto, texto))

    productos = cursor.fetchall()

    if len(productos) == 0:
        print(Fore.YELLOW + "No se encontraron coincidencias.")

    else:
        for producto in productos:
            mostrar_producto(producto)

        print(f"Total de coincidencias: {len(productos)}")


# MENÚ PRINCIPAL

def mostrar_bienvenida():
    """Muestra el encabezado del sistema."""

    print(Fore.CYAN + "\n====================================")
    print(Fore.CYAN + "SISTEMA DE GESTIÓN DE INVENTARIO")
    print(Fore.CYAN + "====================================")

    fecha = datetime.datetime.now()

    print(fecha.strftime("%d/%m/%Y %H:%M:%S"))


def mostrar_menu():
    """Muestra el menú y devuelve la opción seleccionada."""

    mostrar_bienvenida()

    print("1. Agregar producto")
    print("2. Visualizar productos")
    print("3. Buscar producto por ID")
    print("4. Actualizar producto")
    print("5. Eliminar producto")
    print("6. Reporte de bajo stock")
    print("7. Buscar por nombre o categoría")
    print("8. Historial de movimientos")
    print("9. Salir")

    opcion = input("\nSeleccioná una opción: ").strip()

    return opcion


# EJECUCIÓN DEL PROGRAMA

def main():
    """Conecta la base de datos y ejecuta el menú principal."""

    try:
        conexion = sqlite3.connect("inventario.db")

    except sqlite3.Error:
        print(Fore.RED + "Error: no se pudo conectar con la base de datos.")

        return

    try:
        crear_tabla(conexion)

        opcion = ""

        while opcion != "9":

            opcion = mostrar_menu()

            try:

                if opcion == "1":
                    agregar_producto(conexion)

                elif opcion == "2":
                    visualizar_productos(conexion)

                elif opcion == "3":
                    buscar_producto(conexion)

                elif opcion == "4":
                    actualizar_producto(conexion)

                elif opcion == "5":
                    eliminar_producto(conexion)

                elif opcion == "6":
                    reporte_bajo_stock(conexion)

                elif opcion == "7":
                    buscar_por_nombre_categoria(conexion)

                elif opcion == "8":
                    visualizar_movimientos()

                elif opcion == "9":
                    print(Fore.GREEN + "\nGracias, ten un buen día.")
                    print("Programa finalizado.")

                else:
                    print(Fore.RED + "Opción incorrecta. Seleccioná un número del 1 al 9.")

            except sqlite3.Error as error:
                conexion.rollback()

                print(Fore.RED + f"Error en la base de datos: {error}")

    except sqlite3.Error as error:
        print(Fore.RED + f"Error al crear la tabla: {error}")

    finally:
        conexion.close()


# Iniciar el programa

main()
