
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import Almacenamiento
from Consultas import (
    buscar_recursivo,
    promedio_curso,
    promedio_general
)


class PruebasSistema(unittest.TestCase):

    def setUp(self):
        self.directorio = tempfile.TemporaryDirectory()
        self.archivo = Path(self.directorio.name) / "estudiantes.json"

        self.patch_archivo = patch.object(
            Almacenamiento, "ARCHIVO", self.archivo
        )

        self.patch_archivo.start()

    def tearDown(self):
        self.patch_archivo.stop()
        self.directorio.cleanup()

    def estudiante_ejemplo(self):
        return [
            "12345678",
            "Ana",
            "Perez",
            "2008-05-10",
            "3",
            "A",
            2026,
            "Carlos Perez",
            "987654321",
            "Matriculado",
            [
                ["Matematica", 1, 18],
                ["Matematica", 2, 16],
                ["Comunicacion", 1, 14]
            ]
        ]

    def test_archivo_inexistente_devuelve_lista_vacia(self):
        self.assertEqual(Almacenamiento.cargar_estudiantes(), [])

    def test_guardar_y_cargar_estudiantes(self):
        datos = [self.estudiante_ejemplo()]

        Almacenamiento.guardar_estudiantes(datos)

        self.assertEqual(
            Almacenamiento.cargar_estudiantes(), datos
        )

    def test_busqueda_recursiva_encuentra_dni(self):
        datos = [self.estudiante_ejemplo()]

        encontrado = buscar_recursivo(datos, "12345678")

        self.assertEqual(encontrado[1], "Ana")

    def test_busqueda_recursiva_no_encuentra_dni(self):
        self.assertIsNone(
            buscar_recursivo([], "00000000")
        )

    def test_promedios(self):
        estudiante = self.estudiante_ejemplo()

        self.assertEqual(
            promedio_curso(estudiante, "Matematica"), 17
        )

        self.assertEqual(
            promedio_general(estudiante), 16
        )

    def test_json_danado_informa_error(self):
        self.archivo.write_text(
            "{ archivo incorrecto",
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            Almacenamiento.cargar_estudiantes()


if __name__ == "__main__":
    unittest.main(verbosity=2)
