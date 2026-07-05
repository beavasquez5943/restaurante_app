from modelos.producto import Producto


class Bebida(Producto):

    def __init__(self, nombre, precio, disponible, volumen):

        super().__init__(nombre, precio, disponible)

        self.volumen = volumen

    # Polimorfismo
    def mostrar_informacion(self):

        return (
            "===== BEBIDA =====\n"
            f"{super().mostrar_informacion()}\n"
            f"Volumen: {self.volumen} ml\n"
        )