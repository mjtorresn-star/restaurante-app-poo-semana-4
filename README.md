#  Restaurante App - Programación Orientada a Objetos en Python

##  Autora

**Mayerli Jamilet Torres Nicola**

**Asignatura:** Programación Orientada a Objetos  
**Paralelo:** E  
**Actividad:** Semana 4

---

##  Descripción del Proyecto

Restaurante App es un proyecto desarrollado en Python utilizando el paradigma de Programación Orientada a Objetos (POO).

Su objetivo es representar un sistema básico de gestión de restaurante mediante clases y objetos. Permite registrar productos y clientes, almacenar su información y mostrar los datos en consola.

El proyecto utiliza una organización modular para separar las responsabilidades y facilitar la comprensión del código.

##  Estructura del Proyecto

```text
restaurante_app/
│
├── modelos/
│   ├── producto.py
│   └── cliente.py
│
├── servicios/
│   └── restaurante.py
│
└── main.py
```

##  Descripción de los archivos

- **producto.py:** contiene la clase `Producto`, que almacena el nombre, precio y categoría de cada producto.
- **cliente.py:** contiene la clase `Cliente`, que almacena el nombre y correo del cliente.
- **restaurante.py:** contiene la clase `Restaurante`, encargada de administrar los productos y clientes registrados.
- **main.py:** importa las clases, crea los objetos y ejecuta el programa.

##  Funcionamiento General

El programa realiza las siguientes acciones:

1. Crea objetos de tipo `Producto` y `Cliente`.
2. Crea una instancia de `Restaurante`.
3. Registra los productos y clientes.
4. Muestra la información almacenada en consola.

##  Ejecución del Programa

Para ejecutar el programa desde la carpeta principal `restaurante_app`, utilizar el siguiente comando:

```bash
python main.py
```

##  Conceptos de POO Aplicados

- **Clases y objetos:** representan los elementos del restaurante.
- **Atributos:** almacenan la información de productos y clientes.
- **Métodos:** permiten realizar acciones dentro de las clases.
- **Constructor `__init__()`:** inicializa los atributos de los objetos.
- **Método `__str__()`:** permite representar los objetos como texto.
- **Modularización:** organiza el programa en diferentes archivos, asignando una responsabilidad a cada uno.

##  Reflexión sobre la modularización

El desarrollo de este proyecto me permitió comprender la importancia de organizar un programa mediante módulos, ya que esta práctica facilita la estructuración del código y delimita con claridad la responsabilidad de cada componente. En el sistema implementado, las clases Producto y Cliente modelan las entidades principales del restaurante, mientras que la clase Restaurante gestiona sus registros y main.py integra estos módulos para ejecutar la aplicación.

A través de esta experiencia, comprobé que separar las responsabilidades vuelve el código más ordenado, comprensible y fácil de escalar. Asimismo, entendí que la modularización no solo agiliza el desarrollo inicial, sino que simplifica el mantenimiento y permite incorporar nuevas funcionalidades sin afectar el funcionamiento de los demás componentes.
