
def handle_errors(function):
    def wrapper(*args, **kwargs):
        try:
            return function(*args, **kwargs)
        except ValueError as error:
            print(f"\n  ✗ Error: {error}")
        except Exception as error:
            print(f"\n  ✗ Error inesperado: {error}")

    return wrapper

def confirm_action(message: str = "¿Confirmar acción? (S/N): "):
    def decorator(function):
        def wrapper(*args, **kwargs):
            respuesta = input(message).strip().upper()
            if respuesta != "S":
                print("\n  → Acción cancelada.")
                return None
            return function(*args, **kwargs)
        return wrapper
    return decorator

def log_action(action_name: str):
    def decorator(function):
        def wrapper(*args, **kwargs):
            print(f"\n  → Ejecutando: {action_name}...")
            result = function(*args, **kwargs)
            print(f"  ✓ Completado: {action_name}")
            return result
        return wrapper
    return decorator
