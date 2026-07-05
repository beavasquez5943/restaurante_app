class Restaurante:
    """
    Clase encargada de administrar los productos del restaurante.
    """

    def __init__(self):
        self.productos = []

    # Agregar un producto a la lista
    def agregar_producto(self, producto):
        self.productos.append(producto)

    # Mostrar todos los productos registrados
    def mostrar_productos(self):

        print("=" * 50)
        print("      PRODUCTOS DEL RESTAURANTE")
        print("=" * 50)

        for producto in self.productos:
            print(producto.mostrar_informacion())
            print("-" * 50)