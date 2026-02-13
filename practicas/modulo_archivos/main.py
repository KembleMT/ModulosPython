from pathlib import Path
import csv
import logging
import json
from datetime import datetime

# Configuracion del logging
logging.basicConfig(
    level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s"
)


"""Funcion que recibe la ruta de un archivo 
CSV y devuelve una lista de diccionarios con la info"""


def leer_csv(ruta: Path) -> list[dict]:
    # Lista vacia donde guardaremos las personas
    personas = []

    try:
        """Abrimos el archivo CSV en modo lectura y despues
        with se encarga de cerrarlo automaticamente al terminar"""
        with ruta.open(mode="r", encoding="utf-8") as archivo:

            # DictReader lee el CSV y convierte cada fila en un diccionario
            lector = csv.DictReader(archivo)

            # Recorre cada fila del archivo
            for fila in lector:
                """Vamos a convertir las edades a numero porque cuando
                se lee CSV entra como texto y para calculos no nos srive a menos de que sea numero
                """
                fila["edad"] = int(fila["edad"])
                personas.append(fila)

        # Si es correcto, registramos un mensaje informativo
        logging.info("Archivo CSV leído correctamente")

    except FileNotFoundError:
        # Si el archivo no existe, registramos un error
        logging.error("No de encontro el archivo CSV")

    except Exception as e:
        # Captura otro error inesperado
        logging.error(f"Error al leer el CSV: {e}")

    return personas


def calcular_metricas(personas: list[dict]) -> dict:
    total_personas = len(personas)
    # Sumamos todas las edades
    suma_edades = sum(persona["edad"] for persona in personas)

    # Calculamos el promedio
    promedio_edad = suma_edades / total_personas if total_personas > 0 else 0

    # Creamos un diccironario con las métricas
    metricas = {"total_personas": total_personas, "promedio_edad": promedio_edad}

    logging.info("Métricas calculadas correctamente")
    return metricas


def guardar_json(ruta: Path, datos: dict) -> None:
    # Abrimos (o creamos) el archivo JSON en modo escritura
    with ruta.open(mode="w", encoding="utf-8") as archivo:
        json.dump(datos, archivo, indent=4, ensure_ascii=False)

    logging.info("Archivo JSON creado correctamente ")


def main() -> None:
    # Obtenemos la carpeta donde esta este archivo main.py
    base_path = Path(__file__).parent

    # Rutas a carpetas
    output_path = base_path / "output"
    logs_path = base_path / "logs"

    # Creamos carpetas si no existen
    output_path.mkdir(exist_ok=True)
    logs_path.mkdir(exist_ok=True)

    # Construimos la ruta al archivo CSV usando pathlib
    ruta_csv = base_path / "data" / "personas.csv"

    # Llamamso a la función para leer el CSV
    personas = leer_csv(ruta_csv)

    # Calculamos métricas
    metricas = calcular_metricas(personas)

    resumen = {
        "fecha_procesamiento": datetime.now().isoformat(),
        "metricas": metricas,
        "personas": personas,
    }

    # Guardamos el JSON
    ruta_json = output_path / "resumen.json"
    guardar_json(ruta_json, resumen)

    # Mostramos en consola lo que se leyo del archivo
    print(personas)


"""Condición asegura que main()solo se ejecute 
cuando el archivo se corre directamente"""
if __name__ == "__main__":
    main()
