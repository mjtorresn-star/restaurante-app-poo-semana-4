# ==========================================================
# ARCHIVO PRINCIPAL (main.py)
# ----------------------------------------------------------
# Este archivo representa el punto de inicio del programa.
#
# Su función es:
# 1. Importar las clases necesarias.
# 2. Crear objetos Producto y Cliente.
# 3. Crear una instancia de Restaurante.
# 4. Registrar los productos y clientes.
# 5. Mostrar la información almacenada.
# ==========================================================


# ----------------------------------------------------------
# IMPORTACIÓN DE CLASES
# ----------------------------------------------------------

from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante


# ==========================================================
# CREACIÓN DE OBJETOS PRODUCTO
# ==========================================================

producto1 = Producto(
    "Pizza familiar",
    20.00,
    "Plato principal"
)

producto2 = Producto(
    "Jugo natural",
    1.50,
    "Bebida"
)


# ==========================================================
# CREACIÓN DE OBJETO CLIENTE
# ==========================================================

cliente1 = Cliente(
    "Erika",
    "erika@gmail.com"
)


# ==========================================================
# CREACIÓN DEL RESTAURANTE
# ==========================================================

restaurante = Restaurante()


# ==========================================================
# REGISTRO DE PRODUCTOS
# ==========================================================

restaurante.agregar_producto(producto1)
restaurante.agregar_producto(producto2)


# ==========================================================
# REGISTRO DE CLIENTES
# ==========================================================

restaurante.agregar_cliente(cliente1)


# ==========================================================
# VISUALIZACIÓN DE INFORMACIÓN
# ==========================================================

print("=== PRODUCTOS DEL RESTAURANTE ===")
restaurante.mostrar_productos()

print("\n=== CLIENTES REGISTRADOS ===")
restaurante.mostrar_clientes()
