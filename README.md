# Restaurante App

Desarrollado por: [Juan Mendoza]

Aplicación de consola desarrollada en Python con Programación Orientada a Objetos para administrar productos y usuarios de un restaurante. El sistema centraliza la gestión de colecciones de objetos y presenta un menú interactivo que permite registrar, buscar, actualizar, eliminar y listar información de forma ordenada.

## Estructura del proyecto

- modelos/: contiene las entidades del dominio. Aquí se definen las clases Producto y Usuario.
- servicios/: contiene la clase Restaurante, encargada de administrar la lógica de negocio y las colecciones internas del sistema.
- main.py: punto de entrada del programa; coordina al usuario con el menú interactivo y las operaciones del servicio.
- README.md: documentación del proyecto y de la utilización de las estructuras de datos.

## Responsabilidad por archivo

- modelos/producto.py: representa cada producto del restaurante con información como código, nombre, categoría y precio.
- modelos/usuario.py: representa a una persona registrada con identificación, nombre y correo.
- servicios/restaurante.py: gestiona listas, búsquedas, validaciones y reglas del sistema.
- main.py: solicita información por consola, crea objetos y utiliza los métodos del servicio.

## Uso de estructuras de datos

### list
La clase Restaurante usa listas para guardar dinámicamente los productos y usuarios registrados. Esto permite agregar, consultar y recorrer los elementos sin perder el orden de ingreso.

### tuple
Se usa una tupla para mantener fija la información del menú principal del sistema. La estructura protege la referencia de las opciones disponibles y evita que se modifique durante la ejecución.

### dict
Se utiliza un diccionario para relacionar cada opción del menú con la acción que debe ejecutarse. Esta asociación permite resolver la elección del usuario de manera clara y organizada.

### set
El conjunto se usa para obtener las categorías únicas de los productos registrados, evitando duplicados y permitiendo una presentación ordenada de los valores distintos.

## Funcionalidades principales

- Registrar productos.
- Buscar productos por código.
- Actualizar productos existentes.
- Eliminar productos.
- Listar productos.
- Registrar usuarios.
- Listar usuarios.
- Mostrar categorías únicas de productos.
- Validar códigos y identificaciones duplicadas.

## Ejecución

Ejecute el siguiente comando desde la raíz del proyecto:

```bash
python main.py
```



Seleccionar la estructura de datos correcta es clave para resolver un problema de forma eficiente y clara. Las listas permiten manejar colecciones dinámicas, las tuplas ayudan a conservar información estable, los diccionarios conectan claves con acciones y los conjuntos eliminan duplicados al momento de obtener información única. Usar cada una de ellas con sentido mejora tanto la organización del código como la mantenibilidad del sistema.
```
