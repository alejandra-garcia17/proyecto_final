
import json
import os
from core.interfaces import CrudInterface
from core.mixins import ValidationMixin, LogMixin
from core.decorators import handle_errors
from models import Permiso

ARCHIVO = os.path.join(os.path.dirname(__file__), "..", "data", "permisos.json")

class PermisoController(CrudInterface, ValidationMixin, LogMixin):

    def __init__(self, empleados: list, tipos: list):
        self.permisos: list[dict] = []
        self._current_id: int = 1
        self.empleados = empleados
        self.tipos     = tipos
        self._cargar()

    def _guardar(self):
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(self.permisos, archivo, indent=4, ensure_ascii=False)

    def _cargar(self):
        if not os.path.exists(ARCHIVO):
            return
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            self.permisos = json.load(archivo)
        if self.permisos:
            self._current_id = max(p["id_permiso"] for p in self.permisos) + 1

    def _buscar_empleado(self, id_empleado: int) -> dict | None:
        return next(
            filter(lambda e: e["id_empleado"] == id_empleado, self.empleados),
            None
        )

    def _buscar_tipo(self, id_tipo: int) -> dict | None:
        return next(
            filter(lambda t: t["id_tipo"] == id_tipo, self.tipos),
            None
        )

    def _validar_id_empleado(self, value: str) -> int:
        try:
            id_val = int(value)
        except ValueError:
            raise ValueError("El ID debe ser un número entero.")
        if not self._buscar_empleado(id_val):
            raise ValueError(f"No existe un empleado con ID {id_val}.")
        return id_val

    def _validar_id_tipo(self, value: str) -> int:
        try:
            id_val = int(value)
        except ValueError:
            raise ValueError("El ID debe ser un número entero.")
        if not self._buscar_tipo(id_val):
            raise ValueError(f"No existe un tipo de permiso con ID {id_val}.")
        return id_val

    @handle_errors
    def create(self):
        if not self.empleados:
            self.log_error("No hay empleados registrados. Registre un empleado primero.")
            return
        if not self.tipos:
            self.log_error("No hay tipos de permiso registrados. Registre un tipo primero.")
            return

        print("\n")
        print("  ========================================")
        print("         REGISTRO DE PERMISO")
        print("  ========================================")
        print(f"  ID: [GENERADO AUTOMÁTICAMENTE → {self._current_id}]")
        print("  ID Empleado:       ____________")
        print("  ID Tipo Permiso:   ____________")
        print("  Fecha desde:       (DD/MM/YYYY)")
        print("  Fecha hasta:       (DD/MM/YYYY)")
        print("  Tipo:              D = Días  |  H = Horas")
        print("  Tiempo:            ____________")
        print("  ----------------------------------------")
        print("  Resumen:")
        print("  ¿Remunerado?:      ____________")
        print("  Descuento:         $ ____________")
        print("  ========================================")

        id_empleado = self.pedir_dato("\n  ID Empleado: ", self._validar_id_empleado)
        empleado    = self._buscar_empleado(id_empleado)

        id_tipo = self.pedir_dato("  ID Tipo Permiso: ", self._validar_id_tipo)
        tipo    = self._buscar_tipo(id_tipo)

        fecha_desde = self.pedir_dato("  Fecha desde (DD/MM/YYYY): ", self.validate_date)
        fecha_hasta = self.pedir_dato("  Fecha hasta (DD/MM/YYYY): ", self.validate_date)
        unit_tipo   = self.pedir_dato("  Tipo (D=Días / H=Horas): ", self.validate_unit_type)
        tiempo      = self.pedir_dato("  Tiempo (cantidad): ", self.validate_positive_number)

        remunerado = tipo["remunerado"]
        valor_hora = empleado["valor_hora"]

        permiso_obj = Permiso(
            self._current_id,
            id_empleado,
            id_tipo,
            fecha_desde,
            fecha_hasta,
            unit_tipo,
            tiempo,
            valor_hora,
            remunerado
        )

        unidad    = "días" if unit_tipo == "D" else "horas"
        estado    = "Sí (remunerado)" if remunerado == "S" else "No (no remunerado)"

        print("\n  ── Resumen ──────────────────────────────")
        print(f"  Empleado:          {empleado['nombre']}")
        print(f"  Tipo permiso:      {tipo['descripcion']}")
        print(f"  Período:           {fecha_desde} → {fecha_hasta}")
        print(f"  Tiempo:            {tiempo} {unidad}")
        print(f"  ¿Remunerado?:      {estado}")
        print(f"  Descuento:         ${permiso_obj.descuento:.2f}")
        print("  ----------------------------------------")
        print("  ¿Confirmar?")
        print("  1. Sí")
        print("  2. No")

        opcion = input("\n  Opción: ").strip()
        if opcion == "1":
            self.permisos.append(permiso_obj.to_dict())
            self._current_id += 1
            self._guardar()
            self.log_success("Permiso registrado correctamente.")
        else:
            self.log_info("Registro cancelado.")

    def read(self):
        print("\n")
        print("  ========================================")
        print("          LISTA DE PERMISOS")
        print("  ========================================")

        if not self.permisos:
            print("  (No hay permisos registrados)")
        else:
            for dato in self.permisos:
                p = Permiso.from_dict(dato)
                print(p.display_name)

        print("  ========================================")

    @handle_errors
    def delete(self):
        self.read()
        if not self.permisos:
            return

        id_eliminar = int(input("\n  ID del permiso a eliminar: "))

        existe = any(p["id_permiso"] == id_eliminar for p in self.permisos)
        if not existe:
            raise ValueError(f"No existe un permiso con ID {id_eliminar}.")

        self.permisos = list(
            filter(lambda p: p["id_permiso"] != id_eliminar, self.permisos)
        )
        self._guardar()
        self.log_success(f"Permiso ID {id_eliminar} eliminado.")

    def update(self):
        self.log_info("La actualización de permisos no está habilitada.")
