
class Permiso:

    def __init__(
        self,
        id_permiso: int,
        id_empleado: int,
        id_tipo_permiso: int,
        fecha_desde: str,
        fecha_hasta: str,
        tipo: str,
        tiempo: float,
        valor_hora: float,
        remunerado: str
    ):
        self.id_permiso = id_permiso
        self.id_empleado = id_empleado
        self.id_tipo_permiso = id_tipo_permiso
        self.fecha_desde = fecha_desde
        self.fecha_hasta = fecha_hasta
        self.tipo = tipo.strip().upper()
        self.tiempo = tiempo
        self.valor_hora = valor_hora
        self.remunerado = remunerado.strip().upper()

        self.descuento = self._calcular_descuento()

    def _calcular_descuento(self) -> float:
        if self.remunerado == "N":
            return round(self.tiempo * self.valor_hora, 2)
        return 0.0

    def to_dict(self) -> dict:
        return {
            "id_permiso": self.id_permiso,
            "id_empleado": self.id_empleado,
            "id_tipo_permiso": self.id_tipo_permiso,
            "fecha_desde": self.fecha_desde,
            "fecha_hasta": self.fecha_hasta,
            "tipo": self.tipo,
            "tiempo": self.tiempo,
            "valor_hora": self.valor_hora,
            "remunerado": self.remunerado,
            "descuento": self.descuento
        }

    @staticmethod
    def from_dict(data: dict) -> "Permiso":
        return Permiso(
            data["id_permiso"],
            data["id_empleado"],
            data["id_tipo_permiso"],
            data["fecha_desde"],
            data["fecha_hasta"],
            data["tipo"],
            data["tiempo"],
            data.get("valor_hora", 0.0),
            data.get("remunerado", "S")
        )

    @property
    def display_name(self) -> str:
        unidad = "días" if self.tipo == "D" else "horas"
        estado = "Remunerado" if self.remunerado == "S" else "No remunerado"
        return (
            f"  [{self.id_permiso}] Empleado ID: {self.id_empleado} | "
            f"Tipo: {self.id_tipo_permiso} | "
            f"{self.fecha_desde} → {self.fecha_hasta} | "
            f"{self.tiempo} {unidad} | {estado} | "
            f"Descuento: ${self.descuento:.2f}"
        )
