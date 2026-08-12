from __future__ import annotations

from typing import Dict, List, Optional, Set, Tuple

from modelos.producto import Producto
from modelos.usuario import Usuario


class Restaurante:
    MENÚ_PRINCIPAL: Tuple[str, ...] = (
        "1. Registrar producto",
        "2. Buscar producto",
        "3. Actualizar producto",
        "4. Eliminar producto",
        "5. Listar productos",
        "6. Registrar usuario",
        "7. Listar usuarios",
        "8. Mostrar categorías",
        "9. Salir",
    )

    def __init__(self) -> None:
        self.productos: List[Producto] = []
        self.usuarios: List[Usuario] = []
        self._acciones_menu: Dict[str, str] = {
            "1": "registrar_producto",
            "2": "buscar_producto",
            "3": "actualizar_producto",
            "4": "eliminar_producto",
            "5": "listar_productos",
            "6": "registrar_usuario",
            "7": "listar_usuarios",
            "8": "mostrar_categorias",
            "9": "salir",
        }

    def registrar_producto(self, producto: Producto) -> None:
        if self._existe_codigo_producto(producto.codigo):
            raise ValueError(f"El código de producto {producto.codigo} ya está registrado.")
        self.productos.append(producto)

    def buscar_producto(self, codigo: str) -> Optional[Producto]:
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def actualizar_producto(self, codigo: str, nombre: str, categoria: str, precio: float) -> Producto:
        producto = self.buscar_producto(codigo)
        if producto is None:
            raise ValueError(f"El producto con código {codigo} no existe.")

        producto.nombre = nombre.strip() or producto.nombre
        producto.categoria = categoria.strip() or producto.categoria
        producto.precio = precio
        return producto

    def eliminar_producto(self, codigo: str) -> bool:
        producto = self.buscar_producto(codigo)
        if producto is None:
            raise ValueError(f"El producto con código {codigo} no existe.")

        self.productos = [item for item in self.productos if item.codigo != codigo]
        return True

    def listar_productos(self) -> List[Producto]:
        return self.productos

    def registrar_usuario(self, usuario: Usuario) -> None:
        if self._existe_identificacion_usuario(usuario.identificacion):
            raise ValueError(f"La identificación {usuario.identificacion} ya está registrada.")
        self.usuarios.append(usuario)

    def listar_usuarios(self) -> List[Usuario]:
        return self.usuarios

    def obtener_categorias_productos(self) -> Set[str]:
        return {producto.categoria for producto in self.productos}

    def obtener_accion_menu(self, opcion: str) -> Optional[str]:
        return self._acciones_menu.get(opcion)

    def _existe_codigo_producto(self, codigo: str) -> bool:
        return any(producto.codigo == codigo for producto in self.productos)

    def _existe_identificacion_usuario(self, identificacion: str) -> bool:
        return any(usuario.identificacion == identificacion for usuario in self.usuarios)
