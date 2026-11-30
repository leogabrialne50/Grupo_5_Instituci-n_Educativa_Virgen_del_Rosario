import json
from datetime import datetime

ARCHIVO = "estudiantes.json"


# CARGAR ESTUDIANTES
def cargar_estudiantes():
    try:
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            return json.load(archivo)
    except:
        return []


# GUARDAR ESTUDIANTES
def guardar_estudiantes(estudiantes):
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        json.dump(estudiantes, archivo, indent=4)


# VALIDAR TEXTO
def pedir_texto(mensaje):
    while True:
        dato = input(mensaje).strip()

        if dato != "":
            return dato

        print("Este campo es obligatorio.")


# VALIDAR DNI
def pedir_dni():
    while True:
        dni = input("DNI (8 digitos): ").strip()

        if dni.isdigit() and len(dni) == 8:
            return dni

        print("El DNI debe tener 8 digitos.")


# VALIDAR NUMEROS
def pedir_entero(mensaje, minimo, maximo):
    while True:
        try:
            numero = int(input(mensaje))

            if numero >= minimo and numero <= maximo:
                return numero

        except ValueError:
            print("Ingrese un numero valido.")

        print("Ingrese un numero entre", minimo, "y", maximo)


# VALIDAR FECHA
def pedir_fecha():
    while True:
        fecha = input("Fecha de nacimiento (DD/MM/AAAA): ")

        try:
            fecha_validada = datetime.strptime(fecha, "%d/%m/%Y")

            if fecha_validada.date() <= datetime.now().date():
                return fecha

            print("La fecha no puede ser futura.")

        except ValueError:
            print("Fecha incorrecta.")


# VALIDAR NOTA
def pedir_nota():
    while True:
        try:
            nota = float(input("Nota (0 a 20): "))

            if nota >= 0 and nota <= 20:
                return nota

        except ValueError:
            print("Ingrese una nota valida.")

        print("La nota debe estar entre 0 y 20.")


# BUSCAR ESTUDIANTE POR RECURSIVIDAD
def buscar_recursivo(estudiantes, dni, indice=0):

    if indice >= len(estudiantes):
        return None

    if estudiantes[indice][0] == dni:
        return estudiantes[indice]

    return buscar_recursivo(estudiantes, dni, indice + 1)


# MATRICULAR ESTUDIANTE
def matricular():
    estudiantes = cargar_estudiantes()

    print("\nMATRICULA DE ESTUDIANTES")

    dni = pedir_dni()

    if buscar_recursivo(estudiantes, dni) is not None:
        print("Ese DNI ya esta registrado.")
        return

    nombres = pedir_texto("Nombres: ").title()
    apellidos = pedir_texto("Apellidos: ").title()
    nacimiento = pedir_fecha()

    grado = pedir_entero("Grado (1 a 5): ", 1, 5)
    seccion = pedir_texto("Seccion: ").upper()
    anio = pedir_entero("Anio academico: ", 2020, 2100)

    apoderado = pedir_texto("Nombre del apoderado: ").title()

    while True:
        telefono = input("Telefono del apoderado: ").strip()

        if telefono.isdigit() and len(telefono) == 9 and telefono[0] == "9":
            break

        print("Ingrese 9 digitos y empiece con 9.")

    estudiante = [
        dni,
        nombres,
        apellidos,
        nacimiento,
        grado,
        seccion,
        anio,
        apoderado,
        telefono,
        "Matriculado",
        [],
        []
    ]

    estudiantes.append(estudiante)
    guardar_estudiantes(estudiantes)

    print("Matricula registrada correctamente.")
    print("Estudiante:", nombres, apellidos)


# REGISTRAR NOTAS
def registrar_nota():
    estudiantes = cargar_estudiantes()

    print("\nREGISTRO DE NOTAS")

    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return

    dni = pedir_dni()
    estudiante = buscar_recursivo(estudiantes, dni)

    if estudiante is None:
        print("No se encontro al estudiante.")
        return

    if estudiante[9] != "Matriculado":
        print("El estudiante no esta matriculado.")
        return

    print("Estudiante:", estudiante[1], estudiante[2])

    curso = pedir_texto("Nombre del curso: ").title()
    bimestre = pedir_entero("Bimestre (1 a 4): ", 1, 4)

    for nota_guardada in estudiante[10]:

        if nota_guardada[0].lower() == curso.lower() and nota_guardada[1] == bimestre:
            print("Ya existe una nota para ese curso y bimestre.")
            return

    nota = pedir_nota()

    registro = [curso, bimestre, nota]

    estudiante[10].append(registro)

    guardar_estudiantes(estudiantes)

    print("Nota registrada correctamente.")


# TRASLADAR ESTUDIANTE
def trasladar():
    estudiantes = cargar_estudiantes()

    print("\nTRASLADO DE ESTUDIANTES")

    if len(estudiantes) == 0:
        print("No hay estudiantes registrados.")
        return

    dni = pedir_dni()
    estudiante = buscar_recursivo(estudiantes, dni)

    if estudiante is None:
        print("No se encontro al estudiante.")
        return

    if estudiante[9] != "Matriculado":
        print("El estudiante no esta matriculado.")
        return

    print("Estudiante:", estudiante[1], estudiante[2])
    print("Grado:", estudiante[4])
    print("Seccion:", estudiante[5])

    destino = pedir_texto("Institucion de destino: ").title()

    fecha = datetime.now().strftime("%d/%m/%Y")

    registro = [
        fecha,
        destino,
        estudiante[9],
        "Trasladado"
    ]

    estudiante[11].append(registro)

    estudiante[9] = "Trasladado"

    guardar_estudiantes(estudiantes)

    print("Traslado registrado correctamente.")
    print("Destino:", destino)
    print("Estado actualizado: Trasladado")
