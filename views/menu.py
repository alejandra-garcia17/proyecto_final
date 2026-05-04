
from controllers import (
    EmpleadoController,
    TipoPermisoController,
    PermisoController,
    EstadisticaController
)

class Menu:

    def __init__(self):
        self._empleado_ctrl = EmpleadoController()
        self._tipo_ctrl = TipoPermisoController()

        self._permiso_ctrl = PermisoController(
            self._empleado_ctrl.empleados,
            self._tipo_ctrl.tipos
        )

    def _separador(self):
        print("\n  ========================================")

    def main_menu(self):
        while True:
            print("\n")
            print("  ========================================")
            print("     SISTEMA DE PERMISOS DEL PERSONAL")
            print("  ========================================")
            print("  1. Gestión de Empleados")
            print("  2. Gestión de Tipos de Permiso")
            print("  3. Gestión de Permisos")
            print("  4. Estadísticas")
            print("  0. Salir")
            print("  ========================================")

            opcion = input("\n  Seleccione una opción: ").strip()

            if opcion == "1":
                self._menu_empleados()
            elif opcion == "2":
                self._menu_tipos()
            elif opcion == "3":
                self._menu_permisos()
            elif opcion == "4":
                self._mostrar_estadisticas()
            elif opcion == "0":
                print("\n  Hasta luego.\n")
                break
            else:
                print("\n  ✗ Opción no válida. Intente de nuevo.")

    def _menu_empleados(self):
        while True:
            print("\n")
            print("  ========================================")
            print("          GESTIÓN DE EMPLEADOS")
            print("  ========================================")
            print("  1. Registrar empleado")
            print("  2. Consultar empleados")
            print("  3. Eliminar empleado")
            print("  0. Volver")
            print("  ========================================")

            opcion = input("\n  Seleccione una opción: ").strip()

            if opcion == "1":
                self._empleado_ctrl.create()
            elif opcion == "2":
                self._empleado_ctrl.read()
            elif opcion == "3":
                self._empleado_ctrl.delete()
            elif opcion == "0":
                break
            else:
                print("\n  ✗ Opción no válida.")

    def _menu_tipos(self):
        while True:
            print("\n")
            print("  ========================================")
            print("       GESTIÓN DE TIPOS DE PERMISO")
            print("  ========================================")
            print("  1. Registrar tipo de permiso")
            print("  2. Consultar tipos de permiso")
            print("  3. Eliminar tipo de permiso")
            print("  0. Volver")
            print("  ========================================")

            opcion = input("\n  Seleccione una opción: ").strip()

            if opcion == "1":
                self._tipo_ctrl.create()
            elif opcion == "2":
                self._tipo_ctrl.read()
            elif opcion == "3":
                self._tipo_ctrl.delete()
            elif opcion == "0":
                break
            else:
                print("\n  ✗ Opción no válida.")

    def _menu_permisos(self):
        while True:
            print("\n")
            print("  ========================================")
            print("          GESTIÓN DE PERMISOS")
            print("  ========================================")
            print("  1. Registrar permiso")
            print("  2. Consultar permisos")
            print("  3. Eliminar permiso")
            print("  0. Volver")
            print("  ========================================")

            opcion = input("\n  Seleccione una opción: ").strip()

            if opcion == "1":
                self._permiso_ctrl.create()
            elif opcion == "2":
                self._permiso_ctrl.read()
            elif opcion == "3":
                self._permiso_ctrl.delete()
            elif opcion == "0":
                break
            else:
                print("\n  ✗ Opción no válida.")

    def _mostrar_estadisticas(self):
        stats = EstadisticaController(
            self._empleado_ctrl.empleados,
            self._permiso_ctrl.permisos,
            self._tipo_ctrl.tipos
        )
        stats.show()
        input("\n  Presione Enter para continuar...")
