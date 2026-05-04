
class ValidationMixin:

    def pedir_dato(self, mensaje: str, validador) -> object:
        while True:
            try:
                dato = input(mensaje)
                return validador(dato)
            except ValueError as error:
                print(f"  ✗ {error}  Intente de nuevo.")

    def validate_name(self, valor: str) -> str:
        valor = valor.strip()

        if not valor:
            raise ValueError("El nombre no puede estar vacío.")

        for caracter in valor:
            if not caracter.isalpha() and not caracter.isspace():
                raise ValueError("El nombre solo debe contener letras y espacios.")

        return valor

    def validate_cedula(self, valor: str) -> str:
        valor = valor.strip()

        if not valor.isdigit():
            raise ValueError("La cédula debe contener solo números.")
        if len(valor) != 10:
            raise ValueError("La cédula debe tener exactamente 10 dígitos.")

        provincia = int(valor[:2])
        if provincia < 1 or provincia > 24:
            raise ValueError(f"Provincia inválida: {provincia}. Debe estar entre 01 y 24.")

        if int(valor[2]) >= 6:
            raise ValueError("El tercer dígito debe ser menor a 6 (persona natural).")

        coeficientes = [2, 1, 2, 1, 2, 1, 2, 1, 2]
        suma_total   = 0

        for i in range(9):
            resultado = int(valor[i]) * coeficientes[i]
            if resultado >= 10:
                resultado = resultado - 9
            suma_total = suma_total + resultado

        digito_esperado = (10 - (suma_total % 10)) % 10

        if digito_esperado != int(valor[9]):
            raise ValueError("La cédula no es válida (dígito verificador incorrecto).")

        return valor

    def validate_sueldo(self, valor: str) -> float:
        try:
            sueldo = float(valor)
        except ValueError:
            raise ValueError("El sueldo debe ser un valor numérico.")

        if sueldo <= 0:
            raise ValueError("El sueldo debe ser mayor a 0.")

        return sueldo

    def validate_numero_positivo(self, valor: str) -> float:
        try:
            numero = float(valor)
        except ValueError:
            raise ValueError("Debe ingresar un número válido.")

        if numero <= 0:
            raise ValueError("El valor debe ser mayor a 0.")

        return numero

    def validate_si_no(self, valor: str) -> str:
        valor = valor.strip().upper()

        if valor not in ("S", "N"):
            raise ValueError("Debe ingresar S o N.")

        return valor

    def validate_tipo_unidad(self, valor: str) -> str:
        valor = valor.strip().upper()

        if valor not in ("D", "H"):
            raise ValueError("Debe ingresar D para días o H para horas.")

        return valor

    def validate_fecha(self, valor: str) -> str:
        from datetime import datetime

        valor = valor.strip()
        try:
            datetime.strptime(valor, "%d/%m/%Y")
        except ValueError:
            raise ValueError("Formato inválido. Use DD/MM/YYYY  (ejemplo: 05/05/2026).")

        return valor

    validate_salary          = validate_sueldo
    validate_yes_no          = validate_si_no
    validate_unit_type       = validate_tipo_unidad
    validate_date            = validate_fecha
    validate_positive_number = validate_numero_positivo

class LogMixin:

    def log_success(self, mensaje: str) -> None:
        print(f"\n  ✓ {mensaje}")

    def log_error(self, mensaje: str) -> None:
        print(f"\n  ✗ {mensaje}")

    def log_info(self, mensaje: str) -> None:
        print(f"\n  → {mensaje}")
