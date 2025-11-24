import sqlite3

NOMBRE_DB = "inventario.db"

def inicializar_base():
    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()
    cursor.execute("CREATE TABLE IF NOT EXISTS productos (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT NOT NULL, descripcion TEXT, cantidad INTEGER NOT NULL, precio REAL NOT NULL, categoria TEXT)")
    conn.commit()
    conn.close()

def registrar_producto():
    print("\nAlta de Producto\n")
    nombre = input("Nombre: ")
    descripcion = input("Descripción: ")
    cantidad = input("Cantidad: ")
    precio = input("Precio: ")
    categoria = input("Categoría: ")

    if nombre == "" or cantidad == "" or precio == "":
        print("Faltan datos obligatorios")
        return
    try:
        cantidad = int(cantidad)
        precio = float(precio)
    except:
        print("Cantidad y precio deben ser números")
        return

    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO productos (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)", (nombre, descripcion, cantidad, precio, categoria))
    conn.commit()
    conn.close()
    print("Producto guardado")

def mostrar_productos():
    print("\nListado de productos\n")
    conn = sqlite3.connect(NOMBRE_DB)
    cursor = conn.cursor()
    cursor.execute("SELECT id, nombre, descripcion, cantidad, precio, categoria FROM productos")
    productos = cursor.fetchall()
    conn.close()
    if len(productos) == 0:
        print("No hay productos")
    else:
        for p in productos:
            print("ID:", p[0])
            print("Nombre:", p[1])
            print("Descripción:", p[2])
            print("Cantidad:", p[3])
            print("Precio:", p[4])
            print("Categoría:", p[5])
            print("")

def actualizar_producto():
    # Todavía no implementado
    pass

def eliminar_producto():
    # Todavía no implementado
    pass

def buscar_producto():
    # Todavía no implementado
    pass

def reporte_bajo_stock():
    # Todavía no implementado
    pass

def menu_principal():
    while True:
        print("\n--- Menú ---")
        print("1. Registrar producto")
        print("2. Mostrar productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Reporte bajo stock")
        print("0. Salir")
        opcion = input("Opción: ")

        if opcion == "1":
            registrar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            actualizar_producto()
        elif opcion == "4":
            eliminar_producto()
        elif opcion == "5":
            buscar_producto()
        elif opcion == "6":
            reporte_bajo_stock()
        elif opcion == "0":
            print("Chau!")
            break
        else:
            print("Opción incorrecta")

if __name__ == "__main__":
    inicializar_base()
    menu_principal()
