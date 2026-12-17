# Restaurante App - Programación Orientada a Objetos en Python

## Autora

**Mayerli Jamilet Torres Nicola**

**Asignatura:** Programación Orientada a Objetos  
**Paralelo:** E  
**Actividad:** Semana 4

## 1. Descripción del Proyecto

Restaurante App es un proyecto desarrollado en Python mediante el paradigma de Programación Orientada a Objetos (POO).

Su propósito es representar un sistema básico de gestión de restaurante que permite registrar productos y clientes, almacenar sus datos y mostrar la información en consola.

El proyecto está organizado en módulos para distribuir el código y asignar responsabilidades a cada componente.

## 2. Estructura del Proyecto

```text
restaurante-app-poo-semana-4/
│
├── restaurante_app/
│   │
│   ├── modelos/
│   │   ├── producto.py
│   │   └── cliente.py
│   │
│   ├── servicios/
│   │   └── restaurante.py
│   │
│   └── main.py
│
└── README.md
```

### Descripción de los archivos

| Archivo o carpeta | Función |
|---|---|
| `modelos/` | Contiene las clases que representan los elementos del restaurante. |
| `producto.py` | Define la clase Producto y sus características. |
| `cliente.py` | Define la clase Cliente y sus datos. |
| `servicios/` | Contiene la lógica de gestión del sistema. |
| `restaurante.py` | Administra los productos y clientes registrados. |
| `main.py` | Importa las clases, crea los objetos y ejecuta el programa. |

## 3. Clases Implementadas

### Clase Producto

Representa los artículos disponibles en el restaurante, como platos y bebidas.

**Atributos:**
- `nombre`: identifica el producto.
- `precio`: almacena su valor.
- `categoria`: indica el tipo de producto.

**Métodos:**
- `mostrar_informacion()`: presenta los datos del producto.
- `__str__()`: devuelve una representación textual del objeto.

### Clase Cliente

Representa a las personas registradas en el sistema y almacena sus datos de identificación y contacto.

**Atributos:**
- `nombre`: almacena el nombre del cliente.
- `correo`: registra su dirección de correo electrónico.

**Métodos:**
- `mostrar_informacion()`: presenta los datos del cliente.
- `__str__()`: devuelve el nombre del cliente como representación textual.

### Clase Restaurante

Administra los productos y clientes registrados mediante listas que almacenan los objetos creados a partir de las clases correspondientes.

**Atributos:**
- `productos`: almacena los productos registrados.
- `clientes`: almacena los clientes registrados.

**Métodos:**
- `agregar_producto()`: incorpora un producto al registro.
- `agregar_cliente()`: incorpora un cliente al registro.
- `mostrar_productos()`: muestra los productos almacenados.
- `mostrar_clientes()`: muestra los clientes registrados.

## 4. Funcionamiento General

El programa realiza las siguientes acciones:

1. Importa las clases desde sus respectivos módulos.
2. Crea objetos de tipo `Producto` y `Cliente`.
3. Crea una instancia de la clase `Restaurante`.
4. Registra los productos y clientes mediante los métodos correspondientes.
5. Muestra la información almacenada en consola.

## 5. Ejecución del Programa

Para ejecutar el programa, se debe ingresar a la carpeta `restaurante_app` y utilizar el siguiente comando:

```bash
python main.py
```

## 6. Salida Esperada

Al ejecutar el programa, se obtiene la siguiente salida en consola:

```text
=== PRODUCTOS DEL RESTAURANTE ===
Pizza familiar - $20.0
Jugo natural - $1.50

=== CLIENTES REGISTRADOS ===
Erika
```

## 7. Reflexión sobre la Modularización

El desarrollo de este proyecto me permitió reconocer cómo la organización de un programa en módulos facilita la distribución del código y permite identificar las responsabilidades de cada componente. En el sistema desarrollado, las clases `Producto` y `Cliente` representan los elementos del restaurante, mientras que `Restaurante` se encarga de gestionar sus registros y `main.py` integra estos componentes para ejecutar el programa.

Esta actividad me permitió valorar la importancia de mantener un código organizado y sencillo de modificar. La separación de responsabilidades también favorece el mantenimiento del sistema y permite incorporar nuevas funcionalidades sin necesidad de modificar todo el programa.

## 8. Tecnologías Utilizadas

- Python 3.
- Visual Studio Code.
- GitHub.
- Programación Orientada a Objetos (POO).
