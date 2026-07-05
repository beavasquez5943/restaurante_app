from modelos.platillo import Platillo
from modelos.bebida import Bebida
from servicios.restaurante import Restaurante


def main():

    # Crear el restaurante
    restaurante = Restaurante()

    # Crear platillos
    platillo1 = Platillo(
        "Pollo a la Plancha",
        8.50,
        True,
        650
    )

    platillo2 = Platillo(
        "Encebollado",
        5.00,
        True,
        520
    )

    # Crear bebidas
    bebida1 = Bebida(
        "Jugo de Naranja",
        2.50,
        True,
        500
    )

    bebida2 = Bebida(
        "Gaseosa",
        1.75,
        True,
        355
    )

    # Agregar productos al restaurante
    restaurante.agregar_producto(platillo1)
    restaurante.agregar_producto(platillo2)
    restaurante.agregar_producto(bebida1)
    restaurante.agregar_producto(bebida2)

    # Demostración de encapsulación
    print("Precio original del jugo:")
    print(bebida1.obtener_precio())

    bebida1.cambiar_precio(3.00)

    print("\nNuevo precio del jugo:")
    print(bebida1.obtener_precio())

    # Validación
    print("\nIntentando asignar un precio inválido...")
    bebida1.cambiar_precio(-5)

    print()

    # Mostrar todos los productos
    restaurante.mostrar_productos()


if __name__ == "__main__":
    main()