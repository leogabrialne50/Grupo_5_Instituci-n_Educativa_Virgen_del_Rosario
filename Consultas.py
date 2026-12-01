
from Almacenamiento import cargar_estudiantes, guardar_estudiantes
from Validaciones import pedir_dni


def buscar_recursivo(estudiantes, dni, indice=0):
    """Busca un estudiante por DNI mediante recursividad."""

    if indice >= len(estudiantes):
        return None

    if estudiantes[indice][0] == dni:
        return estudiantes[indice]

    return buscar_recursivo(estudiantes, dni, indice + 1)


def promedio_curso(estudiante, curso):
    notas = [
        nota[2] for nota in estudiante[10]
        if nota[0].casefold() == curso.casefold()
    ]

    return sum(notas) / len(notas) if notas else None


def promedio_general(estudiante):
    notas = [nota[2] for nota in estudiante[10]]

    return sum(notas) / len(notas) if notas else None


def obtener_estudiante(estudiantes=None):
    if estudiantes is None:
        estudiantes = cargar_estudiantes()

    if not estudiantes:
        print("No hay estudiantes registrados.")
        return None

    dni = pedir_dni()
    estudiante = buscar_recursivo(estudiantes, dni)

    if estudiante is None:
        print("No se encontro al estudiante.")

    return estudiante


def mostrar_estudiante(estudiante):
    print("\n--- DATOS DEL ESTUDIANTE ---")
    print(f"DNI: {estudiante[0]}")
    print(f"Nombres: {estudiante[1]} {estudiante[2]}")
    print(f"Nacimiento: {estudiante[3]}")
    print(f"Grado y seccion: {estudiante[4]} - {estudiante[5]}")
    print(f"Año academico: {estudiante[6]}")
    print(f"Apoderado: {estudiante[7]} | Telefono: {estudiante[8]}")
    print(f"Estado: {estudiante[9]}")

    promedio = promedio_general(estudiante)

    print(
        "Promedio general:",
        f"{promedio:.2f}" if promedio is not None else "Sin notas"
    )


def buscar():
    estudiante = obtener_estudiante()

    if estudiante:
        mostrar_estudiante(estudiante)


def ver_notas():
    estudiante = obtener_estudiante()

    if estudiante is None:
        return

    if not estudiante[10]:
        print("El estudiante aun no tiene notas.")
        return

    cursos = []

    for nota in estudiante[10]:
        if nota[0].casefold() not in [
            curso.casefold() for curso in cursos
        ]:
            cursos.append(nota[0])

    print(f"\nNOTAS: {estudiante[1]} {estudiante[2]}")

    for curso in cursos:
        print(f"\n{curso}")

        for nota in estudiante[10]:
            if nota[0].casefold() == curso.casefold():
                print(f"  Bimestre {nota[1]}: {nota[2]:g}")

        promedio = promedio_curso(estudiante, curso)
        print(f"  Promedio del curso: {promedio:.2f}")

    print(
        f"PROMEDIO GENERAL: {promedio_general(estudiante):.2f} / 20"
    )


def listar():
    estudiantes = cargar_estudiantes()

    if not estudiantes:
        print("No hay estudiantes.")
        return

    for estudiante in estudiantes:
        resultado = promedio_general(estudiante)

        promedio = (
            f"{resultado:.2f}"
            if resultado is not None else "Sin notas"
        )

        print(
            f"{estudiante[0]} | {estudiante[2]}, "
            f"{estudiante[1]} | Grado {estudiante[4]}"
            f"{estudiante[5]} | {estudiante[9]} | "
            f"Promedio: {promedio}"
        )


def ordenar():
    estudiantes = cargar_estudiantes()

    if not estudiantes:
        print("No hay estudiantes.")
        return

    print("1. Apellidos  2. Grado  3. Promedio")
    opcion = input("Criterio: ").strip()

    if opcion == "1":
        estudiantes.sort(key=lambda e: e[2].casefold())

    elif opcion == "2":
        estudiantes.sort(key=lambda e: (e[4], e[5].casefold()))

    elif opcion == "3":
        estudiantes.sort(
            key=lambda e: (
                promedio_general(e) is None,
                -(promedio_general(e) or 0)
            )
        )

    else:
        print("Opcion no valida.")
        return

    guardar_estudiantes(estudiantes)

    print("Listado ordenado:")

    for estudiante in estudiantes:
        resultado = promedio_general(estudiante)

        promedio = (
            f"{resultado:.2f}"
            if resultado is not None else "Sin notas"
        )

        print(
            f"{estudiante[0]} | {estudiante[2]}, "
            f"{estudiante[1]} | Grado {estudiante[4]} "
            f"{estudiante[5]} | {estudiante[9]} | "
            f"Promedio: {promedio}"
        )


def resumen():
    estudiantes = cargar_estudiantes()

    if not estudiantes:
        print("No hay datos.")
        return

    matriculados = sum(
        1 for e in estudiantes if e[9] == "Matriculado"
    )

    trasladados = sum(
        1 for e in estudiantes if e[9] == "Trasladado"
    )

    print(
        f"Total: {len(estudiantes)} | "
        f"Matriculados: {matriculados} | "
        f"Trasladados: {trasladados}"
    )

    # Arreglos paralelos: cada indice relaciona DNI,
    # nombre y promedio.

    dnis, nombres, promedios = [], [], []

    for estudiante in estudiantes:
        dnis.append(estudiante[0])
        nombres.append(estudiante[1] + " " + estudiante[2])
        promedios.append(promedio_general(estudiante))

    for indice in range(len(dnis)):
        promedio = (
            f"{promedios[indice]:.2f}"
            if promedios[indice] is not None else "Sin notas"
        )

        print(
            f"{dnis[indice]} | {nombres[indice]} | {promedio}"
        )

