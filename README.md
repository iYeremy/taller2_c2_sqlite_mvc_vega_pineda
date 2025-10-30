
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

  ## modelo/

  - **database.py**: helpers de conexión basados en `@contextmanager` que
  garantizan `commit()`/`rollback()` automáticos. El `yield conn` cede la
  conexión al repositorio y al volver decide si confirmar o revertir; el
  parámetro `db_path` habilita rutas alternativas (p.ej. pruebas) y
  `DatabaseError` reenvuelve `sqlite3.Error` para aislar dependencias. Las
  funciones `execute_non_query`, `fetch_all`, `fetch_one` e `initialize_db`
  encapsulan la interacción con SQLite.
  - **student.py**: declara el objeto de dominio `Student` como `dataclass`
  tipada (`id`, `nombre`, `correo`, `nota`), evitando manejar tuplas crudas y
  dejando clara la estructura que el controlador y la vista reciben.
  - **student_repository.py**: concentra las sentencias SQL documentadas
  (INSERT, SELECT, ORDER BY, UPDATE, DELETE, LIKE). Cada operación crea
  instancias `Student`, mantiene responsabilidad única en el acceso a datos y
  facilita cumplir DIP al exponer una API estable al controlador.
  - **importers.py**: `load_csv_to_db` limpia valores vacíos, convierte la nota
  a `float` y delega cada fila al repositorio, devolviendo la cantidad de
  estudiantes insertados. Sirve como punto de extensión para otros formatos de
  importación sin mezclar lógica de persistencia con lectura de archivos.

  ## controlador/

  - **student_controller.py**: `StudentController` recibe el repositorio por
  inyección de dependencias (DIP) y expone métodos para cada acción del menú:
  agregar estudiantes, listar (con y sin orden), actualizar notas, eliminar por
  umbral, buscar por nombre e importar desde CSV. Cada operación valida entradas
  (nombre, correo, nota), captura `DatabaseError` y devuelve respuestas
  estructuradas (`ok`, `message`, `data`) para que la vista decida cómo informar
  al usuario sin conocer detalles de la persistencia.

  ## vista/

  - **console_view.py**: implementa el menú interactivo por consola. Muestra las
  opciones (agregar, listar, actualizar, eliminar, buscar, importar CSV,
  ordenar) y delega en `StudentController`. Sólo se encarga de capturar entradas,
  validar formato básico (p.ej. números) y presentar los mensajes/resultados que
  entrega el controlador, manteniéndose independiente del modelo.

  ## utils/

  - **createCSV.py**: genera un CSV de ejemplo con tres estudiantes y
  encabezados estándar. Se usa junto con `modelo/importers.py`: primero se
  ejecuta `genCSV()` para crear el archivo y luego se invoca `load_csv_to_db`
  desde el menú/controlador, manteniendo el flujo dentro de la arquitectura MVC.
