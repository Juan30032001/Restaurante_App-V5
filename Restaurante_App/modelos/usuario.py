from __future__ import annotations


class Usuario:
    def __init__(self, identificacion: str, nombre: str, correo: str) -> None:
        self.identificacion = identificacion.strip()
        self.nombre = nombre.strip()
        self.correo = correo.strip()

        if not self.identificacion:
            raise ValueError("La identificación del usuario es obligatoria.")
        if not self.nombre:
            raise ValueError("El nombre del usuario es obligatorio.")
        if not self.correo:
            raise ValueError("El correo del usuario es obligatorio.")

    def mostrar_informacion(self) -> str:
        return (
            f"Usuario: {self.nombre} | Identificación: {self.identificacion} | "
            f"Correo: {self.correo}"
        )
