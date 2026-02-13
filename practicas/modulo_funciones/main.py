import time


# Decorador de reintentos
def reintentar(intentos):
    def decorador(funcion):
        def wrapper():
            for intento in range(1, intentos + 1):
                try:
                    return funcion()
                except Exception:
                    print(f"Intento {intento} fallido")
                    time.sleep(intento)
            print("Todos los intentos fallaron")

        return wrapper

    return decorador


@reintentar(3)
def funcion_inestable():
    print("Ejecutando función...")
    raise Exception("Error simulado")


# Generador por lotes
def generar_lotes(datos, tamaño):
    for i in range(0, len(datos), tamaño):
        yield datos[i : i + tamaño]


# Context manager de temporización
class Temporizador:
    def __enter__(self):
        self.inicio = time.time()
        return self

    def __exit__(self, tipo, valor, traceback):
        fin = time.time()
        print(f"Tiempo de ejecución: {fin - self.inicio:.2f} segundos")


# MAIN
def main():
    # Probar decorador
    funcion_inestable()

    # Probar generador
    datos = [1, 2, 3, 4, 5, 6]
    for lote in generar_lotes(datos, 2):
        print("Lote:", lote)

    # Probar context manager
    with Temporizador():
        time.sleep(2)


if __name__ == "__main__":
    main()
