
class TipoPermiso:

    def __init__(self, id_tipo: int, descripcion: str, remunerado: str):
        self.id_tipo = id_tipo
        self.descripcion = descripcion
        self.remunerado = remunerado.strip().upper()

    def to_dict(self) -> dict:
        return {
            "id_tipo": self.id_tipo,
            "descripcion": self.descripcion,
            "remunerado": self.remunerado
        }

    @staticmethod
    def from_dict(data: dict) -> "TipoPermiso":
        return TipoPermiso(
            data["id_tipo"],
            data["descripcion"],
            data["remunerado"]
        )

    @property
    def estado_remuneracion(self) -> str:
        return "Remunerado" if self.remunerado == "S" else "No remunerado"

    @property
    def display_name(self) -> str:
        return f"  [{self.id_tipo}] {self.descripcion} → {self.estado_remuneracion}"
