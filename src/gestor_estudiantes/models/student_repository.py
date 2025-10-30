""" usar el objeto estudiante en este repositorio, cuando se obtenga
resultados de la base, se convierte cad afila en una instancia"""
from typing import Iterable, Optional

from src.gestor_estudiantes.models.student import Student
from src.gestor_estudiantes.models.database import (
    execute_non_query,
    fetch_all,
    fetch_one,
    initialize_db,
)

# Inicializacion para que main o controlador creen la tabla al arrancar
def setup_database() -> None:
    """CREATE TABLE IF NOT EXISTS estudiantes (...)."""
    initialize_db()

# INSERT
def insert_student(nombre: str, correo: str, nota: float) -> int:
      """
      INSERT INTO estudiantes (nombre, correo, nota)
      VALUES (?, ?, ?).
      Devuelve 1 si se insertó el registro.
      """
      statement = """
          INSERT INTO estudiantes (nombre, correo, nota)
          VALUES (?, ?, ?)
      """
      return execute_non_query(statement, (nombre, correo, nota))

# SELECT (listar)
def list_students() -> list[Student]:
    """
      SELECT id, nombre, correo, nota FROM estudiantes.
      Retorna estudiantes sin ordenar.
    """
    statement = """
          SELECT id, nombre, correo, nota
          FROM estudiantes
    """
    rows = fetch_all(statement)
    return [Student(*row) for row in rows] #???

# ORDER BY
def list_students_by_grade_desc() -> list[Student]:
    """
    SELECT ... ORDER BY nota DESC.
    Permite mostrar ranking de notas
    """
    statement = """
        SELECT id, nombre, correo, nota
        FROM estudiantes
        ORDER BY nota DESC
    """
    rows = fetch_all(statement)
    return [Student(*row) for row in rows]

# UPDATE (actualiza nota de x estudiante)
def update_grade(nombre: str, new_note: float) -> int:
    """ 
        UPDATE estudiantes SET nota = ? WHERE nombre = ?.
        Devuelve numero de filas modificadas
    """
    statement = """
        UPDATE estudiantes
        SET nota = ?
        WHERE nombre = ?
    """
    return execute_non_query(statement, (new_note, nombre))

# DELETE (elimina por umbral)
def delete_below_grade(umbral: float) -> int:
    """ 
    DELETE FROM estudiantes WHERE nota < ?.
    Util para limpiar notas bajas automaticamente
    """
    statement = """
        DELETE FROM estudiantes
        WHERE nota < ?
    """
    return execute_non_query(statement, (umbral,))

# LIKE (buscar por nombre)
def search_by_name(fragment: str) -> list[Student]:
    """ 
    SELECT ... WHERE nombre LIKE ? (notacion como %fragment%)
    """
    statement = """
        SELECT id, nombre, correo, nota
        FROM estudiantes
        WHERE nombre LIKE ?
    """
    rows = fetch_all(statement, (f"%{fragment}%",))
    return [Student(*row) for row in rows]

#---------------------#

def find_by_id(estudiante_id: int) -> Optional[Student]:
    """
    SELECT ... WHERE id = ?.
    Retorna un Student o None si no existe.
    """
    statement = """
          SELECT id, nombre, correo, nota
          FROM estudiantes
          WHERE id = ?
    """
    row = fetch_one(statement, (estudiante_id,))
    return Student(*row) if row else None