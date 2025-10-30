import csv
from pathlib import Path
from typing import Iterable

from src.gestor_estudiantes.models.student_repository import insert_student


def load_csv_to_db(file_path: str) -> int:
    """
    Lee un archivo CSV y delega la inserción de cada fila al repositorio.

    Parameters
    ----------
    file_path
        Ruta al archivo CSV con columnas 'nombre', 'correo' y 'nota'.

    Returns
    -------
    int
        Número de estudiantes insertados correctamente.
    """
    inserted = 0
    with open(Path(file_path), newline="", encoding="utf-8") as csvfile:
        reader: Iterable[dict[str, str]] = csv.DictReader(csvfile)
        for row in reader:
            nombre = row.get("nombre", "").strip()
            correo = row.get("correo", "").strip()
            nota = row.get("nota", "").strip()

            if not nombre or not correo or not nota:
                continue

            insert_student(nombre, correo, float(nota))
            inserted += 1

    return inserted
