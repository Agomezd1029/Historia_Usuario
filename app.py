print("#"* 60)
print("Bienvenido al sistema basico de un inventario \n")
print("#"* 60)
print("")
producto_lista = []
def agregar_producto():
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio: "))
    cantidad = int(input("Cantidad: "))
    
    producto = {"nombre": nombre, "precio": precio, "cantidad": cantidad}
    producto_lista.append(producto)
    print("Producto agregado.\n")

def mostrar_inventario():
    if len(producto_lista) == 0:
        print("Inventario vacío.\n")
    else:
        print("=== Inventario ===")
        for producto in producto_lista:
            print(f"Producto: {producto['nombre']} | Precio: {producto['precio']} | Cantidad: {producto['cantidad']}")
        print()
    
def calcular_estadisticas():
    if len(producto_lista) == 0:
        print("No hay productos.\n")
    else:
        valor_total = 0
        cantidad_total = 0
        producto_1 = 0
        for producto in producto_lista:
            valor_total = valor_total + (producto["precio"] * producto["cantidad"])
            cantidad_total = cantidad_total + producto["cantidad"]
            producto_1 += 1 

        print("=== Estadísticas ===")
        print(f"Valor total del inventario: {valor_total}")
        print(f"Cantidad total de productos: {producto_1}")
        print(f"Cantidad total de unidades de productos: {cantidad_total}\n")


opcion = ""
while opcion != "4": 
    print("=== Menú ===")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Calcular estadísticas")
    print("4. Salir")

    opcion = input("Elija una opción: ")

    if opcion == "1":
        agregar_producto()
    elif opcion == "2":
        mostrar_inventario()
    elif opcion == "3":
        calcular_estadisticas()
    elif opcion == "4":
        print("Saliendo del sistema...")
    else:

        print("Opción inválida.\n")