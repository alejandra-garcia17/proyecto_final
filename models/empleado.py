
class Empleado:

    def __init__(self, id_empleado: int, nombre: str, cedula: str, sueldo: float):
        self.id_empleado = id_empleado
        self.nombre = nombre
        self.cedula = cedula
        self.sueldo = sueldo
        self.valor_hora = round(sueldo / 240, 4)

    def to_dict(self) -> dict:
        return {
            "id_empleado": self.id_empleado,
            "nombre": self.nombre,
            "cedula": self.cedula,
            "sueldo": self.sueldo,
            "valor_hora": self.valor_hora
        }

    @staticmethod
    def from_dict(data: dict) -> "Empleado":
        return Empleado(
            data["id_empleado"],
            data["nombre"],
            data["cedula"],
            data["sueldo"]
        )

    @property
    def display_name(self) -> str:
        return (
            f"  [{self.id_empleado}] {self.nombre} | "
            f"Cédula: {self.cedula} | "
            f"Sueldo: ${self.sueldo:.2f} | "
            f"Valor/hora: ${self.valor_hora:.4f}"
        )
