from __future__ import annotations

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


def mostrar_menu() -> None:
    print("=" * 40)
    print("        SISTEMA DE RESTAURANTE")
    print("=" * 40)
    for opcion in Restaurante.MENÚ_PRINCIPAL:
        print(opcion)
    print("-" * 40)


def registrar_producto(restaurante: Restaurante) -> None:
    try:
        codigo = input("Ingrese el código del producto: ").strip()
        nombre = input("Ingrese el nombre del producto: ").strip()
        categoria = input("Ingrese la categoría del producto: ").strip()
        precio = float(input("Ingrese el precio del producto: ").strip())

        producto = Producto(codigo, nombre, categoria, precio)
        restaurante.registrar_producto(producto)
        print("Producto registrado correctamente.")
    except ValueError as error:
        print(f"Error: {error}")
    except Exception:
        print("El valor del precio no es válido. Intente nuevamente.")


def buscar_producto(restaurante: Restaurante) -> None:
    codigo = input("Ingrese el código del producto a buscar: ").strip()
    producto = restaurante.buscar_producto(codigo)
    if producto is None:
        print("No se encontró ningún producto con ese código.")
        return
    print(producto.mostrar_informacion())


def actualizar_producto(restaurante: Restaurante) -> None:
    try:
        codigo = input("Ingrese el código del producto a actualizar: ").strip()
        nombre = input("Ingrese el nuevo nombre: ").strip()
        categoria = input("Ingrese la nueva categoría: ").strip()
        precio = float(input("Ingrese el nuevo precio: ").strip())

        producto = restaurante.actualizar_producto(codigo, nombre, categoria, precio)
        print(f"Producto actualizado correctamente: {producto.mostrar_informacion()}")
    except ValueError as error:
        print(f"Error: {error}")
    except Exception:
        print("La información ingresada no es válida. Intente nuevamente.")


def eliminar_producto(restaurante: Restaurante) -> None:
    try:
        codigo = input("Ingrese el código del producto a eliminar: ").strip()
        restaurante.eliminar_producto(codigo)
        print(f"El producto con código {codigo} fue eliminado correctamente.")
    except ValueError as error:
        print(f"Error: {error}")


def listar_productos(restaurante: Restaurante) -> None:
    productos = restaurante.listar_productos()
    if not productos:
        print("No hay productos registrados.")
        return

    print("\nProductos registrados:")
    for producto in productos:
        print(producto.mostrar_informacion())


def registrar_usuario(restaurante: Restaurante) -> None:
    try:
        identificacion = input("Ingrese la identificación del usuario: ").strip()
        nombre = input("Ingrese el nombre del usuario: ").strip()
        correo = input("Ingrese el correo del usuario: ").strip()

        usuario = Usuario(identificacion, nombre, correo)
        restaurante.registrar_usuario(usuario)
        print("Usuario registrado correctamente.")
    except ValueError as error:
        print(f"Error: {error}")


def listar_usuarios(restaurante: Restaurante) -> None:
    usuarios = restaurante.listar_usuarios()
    if not usuarios:
        print("No hay usuarios registrados.")
        return

    print("\nUsuarios registrados:")
    for usuario in usuarios:
        print(usuario.mostrar_informacion())


def mostrar_categorias(restaurante: Restaurante) -> None:
    categorias = sorted(restaurante.obtener_categorias_productos())
    if not categorias:
        print("No hay categorías registradas.")
        return

    print("\nCategorías disponibles:")
    for categoria in categorias:
        print(f"- {categoria}")


def main() -> None:
    restaurante = Restaurante()

    while True:
        try:
            mostrar_menu()
            opcion = input("Seleccione una opción: ").strip()

            if opcion == "1":
                registrar_producto(restaurante)
            elif opcion == "2":
                buscar_producto(restaurante)
            elif opcion == "3":
                actualizar_producto(restaurante)
            elif opcion == "4":
                eliminar_producto(restaurante)
            elif opcion == "5":
                listar_productos(restaurante)
            elif opcion == "6":
                registrar_usuario(restaurante)
            elif opcion == "7":
                listar_usuarios(restaurante)
            elif opcion == "8":
                mostrar_categorias(restaurante)
            elif opcion == "9":
                print("Gracias por usar el sistema de restaurante.")
                break
            else:
                print("Opción inválida. Intente nuevamente.")

            try:
                input("\nPresione Enter para continuar...")
            except EOFError:
                print("\nSe cerró la entrada de datos. Saliendo del sistema...")
                break
        except EOFError:
            print("\nSe detectó el cierre de la consola. Saliendo del sistema...")
            break
        except KeyboardInterrupt:
            print("\nOperación interrumpida por el usuario. Saliendo del sistema...")
            break
        except Exception as error:
            print(f"Error inesperado: {error}")


if __name__ == "__main__":
    main()
