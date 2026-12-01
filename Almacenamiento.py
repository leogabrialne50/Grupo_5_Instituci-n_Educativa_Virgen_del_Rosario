import json
import os

ARCHIVO = "estudiantes.json"


def cargar_estudiantes():
    """Devuelve la lista de estudiantes guardada en el archivo JSON."""
    if not ARCHIVO.exists():
        return []

    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            datos = json.load(archivo)

         if type(datos) != list:
            print("Error: el archivo no contiene una lista válida.")
            return []

        return datos
        
    except:
        print("Error al leer el archivo estudiantes.json")
        return []

def guardar_estudiantes(estudiantes):
    """Guarda la lista completa usando un archivo temporal."""
    if type(estudiantes) != list:
        print("Error: se esperaba una lista de estudiantes.")
        return

    archivo_temporal=ARCHIVO + ".tmp"

    try:
        with open(archivo_temporal, "w", encoding="utf-8") as archivo:
            json.dump(estudiantes, archivo, ensure_ascii=False, indent=4)

        if os.path.exists(ARCHIVO):
            os.replace(archivo_temporal, ARCHIVO) 
        else:
            os.rename(archivo_temporal, ARCHIVO)
            
    except OSError:
        print("Error al guardar los estudiantes.")
        if os.path.exists(archivo_temporal):
            os.remove(archivo_temporal)
    
