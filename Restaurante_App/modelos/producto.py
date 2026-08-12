from __future__ import annotations


class Producto:
    def __init__(self, codigo: str, nombre: str, categoria: str, precio: float) -> None:
        self.codigo = codigo
        self.nombre = nombre
        self.categoria = categoria
        self.precio = precio

    def mostrar_informacion(self) -> str:
        return (
            f"Producto: {self.nombre} | Código: {self.codigo} | "
            f"Categoría: {self.categoria} | Precio: USD ${self.precio:.2f}"
        )
