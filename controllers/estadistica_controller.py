
from functools import reduce
from core.mixins import LogMixin

class EstadisticaController(LogMixin):

    def __init__(self, empleados: list, permisos: list, tipos: list):
        self.empleados = empleados
        self.permisos = permisos
        self.tipos = tipos

    def _get_tipo(self, permiso: dict) -> dict:
        return next(
            (t for t in self.tipos if t["id_tipo"] == permiso["id_tipo_permiso"]),
            {"remunerado": "S"}
        )

    def show(self):

        total_empleados = len(self.empleados)

        total_permisos = len(self.permisos)

        permisos_remunerados = list(
            filter(
                lambda p: self._get_tipo(p)["remunerado"] == "S",
                self.permisos
            )
        )
        total_remunerados = len(permisos_remunerados)

        permisos_no_remunerados = list(
            filter(
                lambda p: self._get_tipo(p)["remunerado"] == "N",
                self.permisos
            )
        )
        total_no_remunerados = len(permisos_no_remunerados)

        total_tiempo = sum(
            map(lambda p: p["tiempo"], self.permisos)
        ) if self.permisos else 0

        total_descuentos = reduce(
            lambda acumulado, permiso: acumulado + permiso["descuento"],
            self.permisos,
            0.0
        ) if self.permisos else 0.0

        print("\n")
        print("  ========================================")
        print("       ESTADÍSTICAS DE PERMISOS")
        print("  ========================================")
        print(f"  Total empleados:           {total_empleados}")
        print(f"  Total permisos:            {total_permisos}")
        print("  ----------------------------------------")
        print(f"  Permisos remunerados:      {total_remunerados}")
        print(f"  Permisos no remunerados:   {total_no_remunerados}")
        print("  ----------------------------------------")
        print(f"  Total tiempo solicitado:   {total_tiempo}")
        print(f"  Monto total descontado:    ${total_descuentos:.2f}")
        print("  ========================================")
