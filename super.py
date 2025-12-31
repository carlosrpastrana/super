
class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def obtener_info(self):
        return f"{self.nombre.capitalize()}: ${self.precio:.2f}"


def mostrar_catalogo(lista_productos):
    print("\n--- CATÁLOGO DISPONIBLE ---")

    for prod in lista_productos:
        print(prod.obtener_info())
    print("---------------------------")


def buscar_producto(nombre_buscado, lista_productos):
    for prod in lista_productos:

        if prod.nombre.lower() == nombre_buscado.lower():
            return prod
    return None


def main():
    inventario = [
        Producto("manzana", 150.50),
        Producto("leche", 1200.00),
        Producto("pan", 850.00),
        Producto("arroz", 900.25)
    ]

    carrito = []
    total_compra = 0.0
    continuar = True

    print("¡Bienvenido al Supermercado Python!")


    while continuar:
        print("\n1. Ver productos")
        print("2. Agregar producto al carrito")
        print("3. Finalizar compra")
        print("4. Salir")


        opcion = input("Elige una opción: ")

        if opcion == "1":
            mostrar_catalogo(inventario)

        elif opcion == "2":
            nombre_prod = input("Escribe el nombre del producto: ")
            producto_encontrado = buscar_producto(nombre_prod, inventario)

            if producto_encontrado:
                carrito.append(producto_encontrado)
                total_compra += producto_encontrado.precio
                print(f"Agregaste {producto_encontrado.nombre} al carrito.")
            else:
                print("Error: Producto no encontrado.")

        elif opcion == "3":
            if len(carrito) > 0:
                print("\n--- TICKET DE COMPRA ---")
                for item in carrito:
                    print(item.obtener_info())
                print("------------------------")
                print(f"TOTAL A PAGAR: ${total_compra:.2f}")
                print("Gracias por su compra!")
                continuar = False
            else:
                print("El carrito está vacío.")

        elif opcion == "4":
            print("Saliendo del sistema...")
            continuar = False

        else:
            print("Opción no válida, intenta de nuevo.")

if __name__ == "__main__":
    main()