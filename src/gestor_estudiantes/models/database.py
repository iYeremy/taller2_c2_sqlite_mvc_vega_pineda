import sqlite3 as sql
from pathlib import Path
from contextlib import contextmanager

# Helpers, pequenias funciones utilitarias que centrelicen todo lo
# relacionado con la conexion y ejecucuon de SQL, ni el modelo ni
# el controlador tengan que proecuparse por esos detalles

DB_PATH = Path(__file__).resolve().parent.parent.parent / "estudiantes.db"

class DatabaseError(RuntimeError):
    """Envuelve errores de SQLite"""

    @contextmanager
    def get_connetion(db_path: Path = DB_PATH):
        conn = sql.connect(DB_PATH)
        try:
            yield conn
            conn.commit()
        except sql.Error as exc:
            conn.rollback()
            raise DatabaseError(str(exc)) from exc
        finally:
            conn.close

    #DML
    def execute_non_query(statement: str, params: tuple = ()) -> int:
        """si se hace I/U/D se devuelve filas afectadas"""
        with get_connetion() as conn:
            cursor = conn.execute(statement, params)
            return cursor.rowcount
        
    #DDL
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

    #DQL
    def feath_all(statement: str, params: tuple = ()):
        """SELECT que retorna todas las filas que se encontraron"""
        with get_connetion() as conn:
            cursor = conn.execute(statement, params)
            return cursor.fetchall()

    def feath_one(statement: str, params: tuple = ()):
        """SELECT que retorna una unica fila o ninguna"""
        with get_connetion() as conn:
            cursor = conn.execute(statement, params)
            return cursor.fetchone()

