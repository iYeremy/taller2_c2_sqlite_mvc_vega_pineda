
  # Gestor de Estudiantes MVC – Plan de Trabajo

  Este documento resume el plan para reorganizar el proyecto
  `gestor_estudiantes` en una arquitectura MVC alineada con los principios
  SOLID y las nuevas funcionalidades SQL solicitadas.

  ## Objetivos

  - Reorganizar el código en la carpeta `gestor_estudiantes_mvc/` siguiendo
  una separación clara de responsabilidades.
  - Mantener la persistencia en SQLite con operaciones CRUD extendidas
  (INSERT, SELECT, UPDATE, DELETE, ORDER BY, LIKE).
  - Desarrollar un menú de consola interactivo que utilice el controlador como
  única puerta de acceso a la lógica de negocio.
  - Documentar la comunicación entre capas y agregar docstrings/comentarios
  que describan cada sentencia SQL crítica.

  ## modelo/database.py
    - **Helpers centralizados**: funciones como `execute_non_query` y `fetch_all`
  encapsulan las llamadas a `sqlite3` para que el resto del modelo sólo exprese
  la intención (INSERT, SELECT, etc.) sin duplicar código de conexión ni gestión
  de transacciones.

  - **Context manager (`@contextmanager`)**: se usa para abrir la conexión a
  SQLite dentro de un bloque `with`, garantizando que se ejecute `commit()`
  cuando no hay errores y `rollback()` si ocurre alguna excepción antes de
  cerrar. Así, el control de la transacción queda encapsulado y el resto del
  modelo no necesita repetir este patrón.
  - **`yield conn`**: cede temporalmente la conexión al repositorio para que
  ejecute la sentencia SQL. Al regresar al context manager, se decide si se
  confirma o revierte la transacción según el resultado, manteniendo el flujo
  de control claro.
  - **Parámetro `db_path`**: permite inyectar una ruta alternativa a la base
  de datos (por ejemplo, una base de pruebas en memoria) sin modificar la
  implementación interna del helper, favoreciendo el principio de inversión de
  dependencias.
  - **`DatabaseError`**: clase propia que envuelve cualquier `sqlite3.Error`
  para que controladores y vistas dependan de una excepción del dominio en vez
  de la librería subyacente, facilitando pruebas y manejo uniforme de errores.
  - **`raise DatabaseError(...) from exc`**: re-lanza la excepción original
  preservando la traza (`from exc`) pero traducida a `DatabaseError`, lo que
  simplifica los mensajes hacia la capa de presentación y mantiene la
  información técnica disponible para depuración cuando sea necesario.
