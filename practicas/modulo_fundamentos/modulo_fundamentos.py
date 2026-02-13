import json
import re


# Función para leer un archivo JSON
def cargar_datos(ruta):
    datos = []

    try:
        archivo = open(ruta, "r", encoding="utf-8")
        datos = json.load(archivo)
        archivo.close()
    except FileNotFoundError:
        print("Error: no se encontró el archivo")
    except json.JSONDecodeError:
        print("Error: el archivo no tiene formato JSON válido")

    return datos


# Función para procesar la lista de personas
def procesar_personas(personas):
    mayores_de_edad = []
    roles = set()

    for persona in personas:
        try:
            nombre = persona["nombre"]
            edad = int(persona["edad"])
            rol = persona["rol"]

            # Validar si es mayor de edad
            if edad >= 18:
                mayores_de_edad.append(nombre)

            # Guardar roles encontrados
            roles.add(rol)

            # Validar rol
            if rol == "admin":
                print(nombre, "es administrador")
            elif rol == "user":
                print(nombre, "es usuario")
            else:
                print(nombre, "tiene un rol desconocido")

        except KeyError:
            print("Error: faltan datos en el registro", persona)
        except ValueError:
            print("Error: la edad no es un número", persona)

    print("\nResumen:")
    print("Personas mayores de edad:", mayores_de_edad)
    print("Roles encontrados:", roles)


# Función para buscar nombres usando expresiones regulares
def buscar_por_regex(personas, patron):
    print("\nBúsqueda de nombres:")

    for persona in personas:
        nombre = persona.get("nombre", "")
        if re.search(patron, nombre):
            print(nombre)


def main():
    ruta = "Practicas/modulo_fundamentos/datos.json"

    personas = cargar_datos(ruta)

    if len(personas) == 0:
        print("No hay datos para procesar")
        return

    procesar_personas(personas)

    # Buscar nombres que empiezan con la letra A
    buscar_por_regex(personas, "^A")


main()
