
import json
import os
from core.interfaces import CrudInterface
from core.mixins import ValidationMixin, LogMixin
from core.decorators import handle_errors
from models import TipoPermiso

ARCHIVO = os.path.join(os.path.dirname(__file__), "..", "data", "tipos_permiso.json")

class TipoPermisoController(CrudInterface, ValidationMixin, LogMixin):

    def __init__(self):
        self.tipos: list[dict] = []
        self._current_id: int = 1
        self._cargar()

    def _guardar(self):
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(self.tipos, archivo, indent=4, ensure_ascii=False)

    def _cargar(self):
        if not os.path.exists(ARCHIVO):
            return
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            self.tipos = json.load(archivo)
        if self.tipos:
            self._current_id = max(t["id_tipo"] for t in self.tipos) + 1

    def _validate_descripcion(self, value: str) -> str:
        value = value.strip()
        if not value:
            raise ValueError("La descripción no puede estar vacía.")
        return value

    @handle_errors
    def create(self):
        print("\n")
        print("  ========================================")
        print("          TIPO DE PERMISO")
        print("  ========================================")
        print(f"  ID: [GENERADO AUTOMÁTICAMENTE → {self._current_id}]")
        print("  Descripción:     ____________")
        print("  ¿Remunerado?:    (S/N)")
        print("  ========================================")

        descripcion = self.pedir_dato("\n  Descripción: ", self._validate_descripcion)
        remunerado  = self.pedir_dato("  ¿Remunerado? (S/N): ", self.validate_yes_no)

        tipo = TipoPermiso(self._current_id, descripcion, remunerado)

        print("\n  ── Resumen ──────────────────────────────")
        print(f"  Descripción:     {tipo.descripcion}")
        print(f"  Remunerado:      {tipo.estado_remuneracion}")
        print("  ----------------------------------------")
        print("  ¿Guardar?")
        print("  1. Sí")
        print("  2. No")

        opcion = input("\n  Opción: ").strip()
        if opcion == "1":
            self.tipos.append(tipo.to_dict())
            self._current_id += 1
            self._guardar()
            self.log_success(f"Tipo de permiso '{descripcion}' registrado.")
        else:
            self.log_info("Registro cancelado.")

    def read(self):
        print("\n")
        print("  ========================================")
        print("        LISTA DE TIPOS DE PERMISO")
        print("  ========================================")

        if not self.tipos:
            print("  (No hay tipos de permiso registrados)")
        else:
            for dato in self.tipos:
                tp = TipoPermiso.from_dict(dato)
                print(tp.display_name)

        print("  ========================================")

    @handle_errors
    def delete(self):
        self.read()
        if not self.tipos:
            return

        id_eliminar = int(input("\n  ID del tipo a eliminar: "))

        existe = any(t["id_tipo"] == id_eliminar for t in self.tipos)
        if not existe:
            raise ValueError(f"No existe un tipo con ID {id_eliminar}.")

        self.tipos = list(
            filter(lambda t: t["id_tipo"] != id_eliminar, self.tipos)
        )
        self._guardar()
        self.log_success(f"Tipo de permiso ID {id_eliminar} eliminado.")

    def update(self):
        self.log_info("La actualización de tipos no está habilitada.")
