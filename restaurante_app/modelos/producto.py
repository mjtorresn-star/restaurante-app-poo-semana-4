# ==========================================================
# CLASE: Producto
# ----------------------------------------------------------
# Esta clase representa un producto dentro de un restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información correspondiente a un plato o bebida.
#
# Atributos:
# - nombre    : Nombre del producto.
# - precio    : Precio del producto.
# - categoria : Categoría del producto.
# ==========================================================

class Producto:

    def __init__(self, nombre, precio, categoria):
        """
        Constructor de la clase Producto.

         Este método se ejecuta automáticamente cuando se crea
         un nuevo objeto Producto.
         """

        # Almacena el nombre del producto.
        self.nombre = nombre

        # Almacena el precio del producto.
        self.precio = precio

        # Almacena la categoría del producto.
        self.categoria = categoria

    def mostrar_informacion(self):
        """
         Devuelve una cadena de texto con la información
         principal del producto.
        """
        return f"Producto: {self.nombre} | Precio: {self.precio} | Categoría: {self.categoria}"
    
    def __str__(self):
        """
         Define cómo se mostrará el objeto cuando se utilice
        la función print().
         """
        return f"{self.nombre} - ${self.precio}"
