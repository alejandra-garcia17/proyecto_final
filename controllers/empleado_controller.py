
import json
import os
from core.interfaces import CrudInterface
from core.mixins import ValidationMixin, LogMixin
from core.decorators import handle_errors
from models import Empleado

ARCHIVO = os.path.join(os.path.dirname(__file__), "..", "data", "empleados.json")

class EmpleadoController(CrudInterface, ValidationMixin, LogMixin):

    def __init__(self):
        self.empleados: list[dict] = []
        self._current_id: int = 1
        self._cargar()

    def _guardar(self):
        with open(ARCHIVO, "w", encoding="utf-8") as archivo:
            json.dump(self.empleados, archivo, indent=4, ensure_ascii=False)

    def _cargar(self):
        if not os.path.exists(ARCHIVO):
            return
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            self.empleados = json.load(archivo)
        if self.empleados:
            self._current_id = max(e["id_empleado"] for e in self.empleados) + 1

    @handle_errors
    def create(self):
        print("\n")
        print("  ========================================")
        print("          REGISTRO DE EMPLEADO")
        print("  ========================================")
        print(f"  ID: [GENERADO AUTOMÁTICAMENTE → {self._current_id}]")
        print("  Nombre:  ____________")
        print("  Cédula:  ____________")
        print("  Sueldo:  ____________")
        print("  ----------------------------------------")
        print("  Valor hora calculado: $ ____________")
        print("  ========================================")

        nombre = self.pedir_dato("\n  Nombre: ", self.validate_name)
        cedula = self.pedir_dato("  Cédula: ", self.validate_cedula)
        sueldo = self.pedir_dato("  Sueldo: $", self.validate_salary)

        empleado = Empleado(self._current_id, nombre, cedula, sueldo)

        print("\n  ── Resumen ──────────────────────────────")
        print(f"  Nombre:            {empleado.nombre}")
        print(f"  Cédula:            {empleado.cedula}")
        print(f"  Sueldo:            ${empleado.sueldo:.2f}")
        print(f"  Valor hora:        ${empleado.valor_hora:.4f}")
        print("  ----------------------------------------")
        print("  ¿Desea guardar?")
        print("  1. Sí")
        print("  2. No")

        opcion = input("\n  Opción: ").strip()
        if opcion == "1":
            self.empleados.append(empleado.to_dict())
            self._current_id += 1
            self._guardar()
            self.log_success(f"Empleado '{nombre}' registrado correctamente.")
        else:
            self.log_info("Registro cancelado.")

    def read(self):
        print("\n")
        print("  ========================================")
        print("          LISTA DE EMPLEADOS")
        print("  ========================================")

        if not self.empleados:
            print("  (No hay empleados registrados)")
        else:
            for dato in self.empleados:
                emp = Empleado.from_dict(dato)
                print(emp.display_name)

        print("  ========================================")

    @handle_errors
    def delete(self):
        self.read()
        if not self.empleados:
            return

        id_eliminar = int(input("\n  ID del empleado a eliminar: "))

        existe = any(e["id_empleado"] == id_eliminar for e in self.empleados)
        if not existe:
            raise ValueError(f"No existe un empleado con ID {id_eliminar}.")

        self.empleados = list(
            filter(lambda e: e["id_empleado"] != id_eliminar, self.empleados)
        )
        self._guardar()
        self.log_success(f"Empleado ID {id_eliminar} eliminado.")

    def update(self):
        self.log_info("La actualización de empleados no está habilitada.")
