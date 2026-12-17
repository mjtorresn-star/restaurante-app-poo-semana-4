# ==========================================================
# CLASE: Cliente
# ----------------------------------------------------------
# Esta clase representa a un cliente dentro de un restaurante.
#
# Cada objeto creado a partir de esta clase almacenará la
# información básica de una persona que visita el restaurante.
#
# Atributos:
# - nombre : Nombre completo del  cliente.
# - correo : Correo electrónico del cliente.
# ==========================================================

class Cliente:

    def __init__(self, nombre, correo):
        """
        Constructor de la clase Cliente.

        Este método se ejecuta automáticamente cuando se crea
        un nuevo objeto Cliente.
        """

        # Almacena el nombre del cliente.
        self.nombre = nombre

        # Almacena el correo electrónico del cliente.
        self.correo = correo

    def mostrar_informacion(self):
        """
        Devuelve una cadena de texto con la información
        principal del cliente.
        """
        return f"{self.nombre} ({self.correo})"

    def __str__(self):
        """
        Define cómo se mostrará el objeto cuando se utilice
        la función print().
        """
        return self.nombre
