import unittest

from modelos.producto import Producto
from modelos.usuario import Usuario
from servicios.restaurante import Restaurante


class RestauranteTests(unittest.TestCase):
    def test_registrar_y_listar_productos(self) -> None:
        restaurante = Restaurante()
        producto = Producto("P001", "Pizza", "Comida", 15.00)

        restaurante.registrar_producto(producto)
        productos = restaurante.listar_productos()

        self.assertEqual(len(productos), 1)
        self.assertEqual(productos[0].codigo, "P001")
        self.assertEqual(productos[0].nombre, "Pizza")

    def test_validar_codigos_duplicados(self) -> None:
        restaurante = Restaurante()
        restaurante.registrar_producto(Producto("P001", "Pizza", "Comida", 15.00))

        with self.assertRaises(ValueError):
            restaurante.registrar_producto(Producto("P001", "Burger", "Comida", 18.00))

    def test_registrar_y_listar_usuarios(self) -> None:
        restaurante = Restaurante()
        usuario = Usuario("C001", "Ana García", "ana@restaurante.com")

        restaurante.registrar_usuario(usuario)
        usuarios = restaurante.listar_usuarios()

        self.assertEqual(len(usuarios), 1)
        self.assertEqual(usuarios[0].identificacion, "C001")
        self.assertEqual(usuarios[0].nombre, "Ana García")

    def test_evitar_identificaciones_duplicadas_y_obtener_categorias_unicas(self) -> None:
        restaurante = Restaurante()
        restaurante.registrar_producto(Producto("P001", "Pizza", "Comida", 15.00))
        restaurante.registrar_producto(Producto("P002", "Ensalada", "Comida", 12.00))
        restaurante.registrar_producto(Producto("P003", "Coca Cola", "Bebida", 4.50))

        with self.assertRaises(ValueError):
            restaurante.registrar_usuario(Usuario("C001", "Luis", "luis@restaurante.com"))
            restaurante.registrar_usuario(Usuario("C001", "Pedro", "pedro@restaurante.com"))

        categorias = restaurante.obtener_categorias_productos()
        self.assertEqual(categorias, {"Comida", "Bebida"})


if __name__ == "__main__":
    unittest.main()
