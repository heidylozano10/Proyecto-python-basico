# Proyecto Final - Lozano Porta Heidy

import sqlite3
NOMBRE_DB = "inventario.db"

# Crear la base de datos
def inicializar_base():
    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()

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

    conn.commit()
    conn.close()

# Registrar Producto
def registrar_producto():
    print("\nAlta de Producto\n")

    nombre = input("Nombre: ")
    descripcion = input("Descripción: ")
    cantidad = input("Cantidad: ")
    precio = input("Precio: ")
    categoria = input("Categoria: ")

    if nombre == "" or cantidad == "" or precio == "":
        print("Ningún campo obligatorio puede estar vacío")
        return

    try:
        cantidad = int(cantidad)
        precio = float(precio)
    except ValueError:
        print("Cantidad y precio deben ser números")
        return

    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria)
        VALUES (?, ?, ?, ?, ?)
    """, (nombre, descripcion, cantidad, precio, categoria))

    conn.commit()
    conn.close()

    print("Producto registrado correctamente\n")

# Listar todos los productos
def listar_productos():
    print("\nListado de productos\n")

    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()

    cursor.execute("SELECT id, nombre, descripcion, cantidad, precio, categoria FROM productos")
    productos = cursor.fetchall()

    conn.close()

    if len(productos) == 0:
        print("No hay productos registrados\n")
        return

    for p in productos:
        print("ID:", p[0])
        print("Nombre:", p[1])
        print("Descripción:", p[2])
        print("Cantidad:", p[3])
        print("Precio:", p[4])
        print("Categoría:", p[5])
        print("")

# Actualizar precio y cantidad por ID
def actualizar_producto():
    print("\nActualización de Producto\n")

    listar_productos()

    try:
        producto_id = int(input("Ingrese el ID del producto a actualizar: "))
    except ValueError:
        print("Debe ingresar un número válido")
        return

    nueva_cantidad = input("Nueva cantidad: ")
    nuevo_precio = input("Nuevo precio: ")

    try:
        nueva_cantidad = int(nueva_cantidad)
        nuevo_precio = float(nuevo_precio)
    except ValueError:
        print("Cantidad y precio deben ser números")
        return

    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE productos
        SET cantidad = ?, precio = ?
        WHERE id = ?
    """, (nueva_cantidad, nuevo_precio, producto_id))

    conn.commit()
    conn.close()

    print("Producto actualizado correctamente\n")

# Eliminar un producto por ID
def eliminar_producto():
    print("\nBaja de Producto\n")

    listar_productos()

    try:
        producto_id = int(input("Ingrese el ID del producto a eliminar: "))
    except ValueError:
        print("Debe ingresar un número válido")
        return

    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM productos WHERE id = ?", (producto_id,))
    conn.commit()
    conn.close()

    print("Producto eliminado (si existía)\n")

# Buscar un producto por su ID
def buscar_producto():
    print("\nBúsqueda de Producto\n")

    try:
        producto_id = int(input("Ingrese el ID del producto a buscar: "))
    except ValueError:
        print("Debe ingresar un número válido")
        return

    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM productos WHERE id = ?", (producto_id,))
    producto = cursor.fetchone()
    conn.close()

    if producto:
        print("ID:", producto[0])
        print("Nombre:", producto[1])
        print("Descripción:", producto[2])
        print("Cantidad:", producto[3])
        print("Precio:", producto[4])
        print("Categoría:", producto[5])
    else:
        print("No se encontró el producto\n")

# Reporte de productos con bajo stock
def reporte_bajo_stock():
    print("\nReporte Bajo Stock\n")

    try:
        minimo = int(input("Ingrese el stock mínimo esperado: "))
    except ValueError:
        print("Debe ingresar un número válido")
        return
    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, cantidad FROM productos WHERE cantidad <= ?", (minimo,))
    productos = cursor.fetchall()
    conn.close()

    if len(productos) == 0:
        print("No hay productos con bajo stock\n")
    else:
        for p in productos:
            print(f"ID {p[0]} - {p[1]} - {p[2]} unidades")

# Menu Principal
def menu_principal():
    print("\nSistema de Gestión de Productos\n")
    print("1. Registrar producto")
    print("2. Mostrar productos")
    print("3. Actualizar producto")
    print("4. Eliminar producto")
    print("5. Buscar producto")
    print("6. Reporte bajo stock")
    print("7. Salir\n")

# Programa Principal
inicializar_base()
menu_principal()
opcion = input("Ingrese la opción deseada: ")
while opcion != "7":
    if opcion == "1":
        registrar_producto()
    elif opcion == "2":
        listar_productos()
    elif opcion == "3":
        actualizar_producto()
    elif opcion == "4":
        eliminar_producto()
    elif opcion == "5":
        buscar_producto()
    elif opcion == "6":
        reporte_bajo_stock()
    else:
        print("Opción incorrecta")
    menu_principal()
    opcion = input("Ingrese la opción deseada: ")

print("Gracias por usar la aplicación")
