# ==========================================================
# CLASE: Restaurante
# ----------------------------------------------------------
# Esta clase representa un restaurante encargado de
# administrar los productos y clientes registrados.
#
# Atributos:
# - productos : Lista de productos del restaurante.
# - clientes  : Lista de clientes registrados.
# ==========================================================

class Restaurante:

    def __init__(self):
        """
        Constructor de la clase Restaurante.

        Inicializa las listas donde se almacenarán
        los productos y clientes.
        """

        # Lista para almacenar los productos.
        self.productos = []

        # Lista para almacenar los clientes.
        self.clientes = []

    def agregar_producto(self, producto):
        """
        Agrega un producto a la lista del restaurante.
        """
        self.productos.append(producto)

    def agregar_cliente(self, cliente):
        """
        Registra un cliente en el restaurante.
        """
        self.clientes.append(cliente)

    def mostrar_productos(self):
        """
        Muestra todos los productos registrados.
        """
        for producto in self.productos:
            print(producto)

    def mostrar_clientes(self):
        """
        Muestra todos los clientes registrados.
        """
        for cliente in self.clientes:
            print(cliente)
