# Restaurante App

## Autor

Bernardo Antonio Vasquez Maza



## Descripción

Este proyecto fue desarrollado para la asignatura Programación Orientada a Objetos.

El sistema representa un restaurante utilizando Programación Orientada a Objetos en Python, aplicando los principios de:

- Herencia
- Encapsulación
- Polimorfismo



## Estructura


restaurante_app/
-modelos/

---producto.py
---platillo.py
---bebida.py
-servicios/
---restaurante.py
-main.py
-README.md


## Herencia

La clase **Producto** funciona como clase padre.

De ella heredan:

- Platillo
- Bebida

Ambas reutilizan los atributos comunes mediante `super()`.

---

## Encapsulación

El atributo **precio** está encapsulado mediante:

python
__precio

Su acceso se realiza únicamente mediante:

- obtener_precio()
- cambiar_precio()

Este último valida que el precio sea mayor que cero.


## Polimorfismo

Las clases Platillo y Bebida sobrescriben el método:

python
mostrar_informacion()


Cuando el restaurante recorre la lista de productos ejecuta el mismo método sobre objetos distintos obteniendo resultados diferentes.


## Reflexión

La Programación Orientada a Objetos permite desarrollar aplicaciones organizadas, reutilizables y fáciles de mantener. Misma estructura que la tarea de la semana 04 y 05
pero en otro repositorio para no perder archivo de tareas a fin de reutilzacion en un futuro

Gracias a la herencia se evita repetir código; mediante la encapsulación se protege la información importante y con el polimorfismo diferentes objetos pueden responder de manera distinta utilizando el mismo método.