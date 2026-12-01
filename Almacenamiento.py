
import json
import os
from pathlib import Path

ARCHIVO = Path("estudiantes.json")


def cargar_estudiantes():
    """Devuelve la lista de estudiantes guardada en el archivo JSON."""

    if not ARCHIVO.exists():
        return []

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

        if not isinstance(datos, list):
            print("Error: el archivo no contiene una lista válida.")
            return []

        return datos

    except json.JSONDecodeError as error:
        print("Error al leer el archivo estudiantes.json")
        raise ValueError("El archivo JSON está dañado.") from error

    except OSError:
        print("Error al acceder al archivo estudiantes.json")
        return []


def guardar_estudiantes(estudiantes):
    """Guarda la lista completa usando un archivo temporal."""

    if not isinstance(estudiantes, list):
        print("Error: se esperaba una lista de estudiantes.")
        return

    archivo_temporal = ARCHIVO.with_suffix(ARCHIVO.suffix + ".tmp")

    try:
        with open(archivo_temporal, "w", encoding="utf-8") as archivo:
            json.dump(estudiantes, archivo, ensure_ascii=False, indent=4)

        os.replace(archivo_temporal, ARCHIVO)

    except OSError:
        print("Error al guardar los estudiantes.")

        if archivo_temporal.exists():
            archivo_temporal.unlink()
