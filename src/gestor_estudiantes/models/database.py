import sqlite3 as sql
from contextlib import contextmanager
from pathlib import Path
from typing import Generator, Iterable, Optional

DB_PATH = Path(__file__).resolve().parent.parent.parent / "estudiantes.db"

# Helpers, pequenias funciones sobre SQL para que controlador no se preocupe por ellas
class DatabaseError(RuntimeError):
    """Envuelve errores de SQLite"""


@contextmanager
def get_connection(db_path: Path = DB_PATH) -> Generator[sql.Connection, None, None]:
    conn = sql.connect(db_path)
    try:
        yield conn
        conn.commit()
    except sql.Error as exc:
        conn.rollback()
        raise DatabaseError(str(exc)) from exc
    finally:
        conn.close()


def execute_non_query(statement: str, params: Iterable = ()) -> int:
    """si se hace I/U/D se devuelve filas afectadas"""
    with get_connection() as conn:
        cursor = conn.execute(statement, tuple(params))
        return cursor.rowcount


def initialize_db() -> None:
    """Crea la tabla estudiantes si no exite"""
    create_sql = """
        CREATE TABLE IF NOT EXISTS estudiantes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nombre TEXT NOT NULL,
        correo TEXT NOT NULL UNIQUE,
        nota REAL NOT NULL CHECK(nota BETWEEN 0 AND 5)
        )
    """
    execute_non_query(create_sql)


def fetch_all(statement: str, params: Iterable = ()):
    """SELECT que retorna todas las filas que se encontraron"""
    with get_connection() as conn:
        cursor = conn.execute(statement, tuple(params))
        return cursor.fetchall()


def fetch_one(statement: str, params: Iterable = ()) -> Optional[tuple]:
    """SELECT que retorna una unica fila o ninguna"""
    with get_connection() as conn:
        cursor = conn.execute(statement, tuple(params))
        return cursor.fetchone()
