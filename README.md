
Gestor de Estudiantes MVC
=========================

Proyecto académico que reestructura la guía 11 en una arquitectura **MVC** alineada con los principios **SOLID** y con operaciones SQL ampliadas.

Respondiendo preguntas del Taller
-------------------
1. **Que ventajas encontraste al aplicar el patron MVC en tu proyecto?**
-Separar Logicas y aumentar la claridad
2. **Que dificultades surgieron al separar las responsabilidades entre MVC?**
-Se me dificulto mucho la arquitectura tanto de vieew como de controller, el controller no fue tan dificil pero si me tomo bastante tiempo pensar como funcionaria 
este puente entre view y controller
3. **Que aprediste sobre la ejecucion de sentencias SQL y su relacion con la estructura del codigo?**
-Aprendimos la importancia de un DB, y sobretodo lo util que son las sentencias de SQL ya que podemos tanto definir, modificar, leer y es muy util para gestionar datos, tambien se pueden importar datos de un archivo con una estrutura de dato, como un .csv! y sirve bastante para tener un gestionamiento de multiples  tuplas
4. **Que mejorarias si tuvieras que ampliar el sistema?**
-Separaria la logica entre la base de datos y la logica interna de el negocio

Objetivos cumplidos 
-------------------
- MVC completo bajo la carpeta `gestor_estudiantes_mvc/` (`modelo/`, `controlador/`, `vista/`).
- Persistencia en SQLite con CRUD extendido: `INSERT`, `SELECT`, `UPDATE`, `DELETE`, `ORDER BY`, `LIKE`.
- Menú de consola que dirige todas las acciones al controlador, con mensajes claros para cada resultado.
- Documentación de flujo, responsabilidades y sentencias SQL; código modular que respeta SRP, OCP, DIP e ISP.

Estructura del proyecto
-----------------------
```
gestor_estudiantes_mvc/
├── main.py
├── README.md
├── src/
│   ├── estudiantes.db
│   └── gestor_estudiantes/
│       ├── controller/
│       │   └── student_controller.py
│       ├── models/
│       │   ├── database.py
│       │   ├── importers.py
│       │   ├── student.py
│       │   └── student_repository.py
│       └── view/
│           └── console_view.py
└── utils/
    └── createCSV.py
```

Capas y responsabilidades
-------------------------
**Modelo**
- `database.py`: helpers con `@contextmanager` que aseguran `commit()`/`rollback()`, permiten inyectar rutas alternativas (`db_path`) y encapsulan `sqlite3` tras la excepción `DatabaseError`.
- `student.py`: entidad `Student` (dataclass) que evita manipular tuplas crudas y centraliza el modelo de datos.
- `student_repository.py`: sentencias SQL documentadas (`INSERT`, `SELECT`, `ORDER BY`, `UPDATE`, `DELETE`, `LIKE`), retornando objetos `Student`. Cumple SRP y facilita extensión (OCP) al exponer una API estable.
- `importers.py`: `load_csv_to_db()` limpia entradas, delega las inserciones al repositorio y contabiliza los registros importados, listo para ampliar a otros formatos.

**Controlador**
- `student_controller.py`: `StudentController` recibe el repositorio por inyección de dependencias (DIP). Valida entradas (nombre, correo, nota), captura `DatabaseError` y expone métodos alineados con el menú: agregar, listar, ordenar, actualizar, eliminar por umbral, buscar por nombre e importar CSV. Cada método retorna un dict con `ok`, `message` y `data`, manteniendo la vista aislada de los detalles de persistencia.

**Vista**
- `console_view.py`: interfaz de consola que presenta el menú, solicita datos al usuario (opciones 0–7) y muestra respuestas legibles según el resultado. Respeta ISP al depender sólo de los métodos del controlador.

Utilidades
----------
- `utils/createCSV.py`: genera un CSV base (`estudiantes.csv`) con tres registros de prueba. Combinado con `importers.load_csv_to_db()` permite poblar la base desde la vista.

Funcionalidades disponibles
---------------------------
1. Agregar estudiante (`INSERT`).
2. Listar estudiantes (`SELECT`).
3. Actualizar nota (`UPDATE estudiantes SET nota = ? WHERE nombre = ?`).
4. Eliminar registros por umbral (`DELETE FROM estudiantes WHERE nota < ?`).
5. Buscar por nombre parcial (`LIKE '%fragmento%'`).
6. Importar estudiantes desde CSV.
7. Listar estudiantes ordenados por nota descendente (`ORDER BY nota DESC`).
0. Salir.

Todas las operaciones muestran mensajes claros: éxito, validaciones fallidas o ausencia de resultados. Los cambios en la base (`estudiantes.db`) persisten entre ejecuciones.

Flujo de ejecución
------------------
1. `python main.py` llama a `ConsoleView().run()`.
2. La vista inicializa el controlador (`StudentController`), crea la tabla si es necesario y presenta el menú.
3. El usuario elige una opción; la vista captura entradas y llama al método correspondiente del controlador.
4. El controlador valida, coordina con el repositorio/modelo y devuelve un dict con estado y datos.
5. La vista imprime mensajes o listas, sin tocar directamente la base.
6. Al salir, la base permanece almacenada en `src/estudiantes.db`.

Cómo ejecutar y probar
----------------------
1. (Opcional) Generar datos de prueba: `python utils/createCSV.py`.
2. Ejecutar la app: `python main.py`.
3. Probar cada opción del menú: insertar, listar, actualizar, eliminar, buscar, ordenar e importar CSV.
4. Reiniciar el programa y verificar que los cambios persisten en `src/estudiantes.db`.

Notas de diseño
---------------
- Documentación en docstrings y README describe el propósito de cada sentencia SQL.
- Organización modular permite extender funcionalidades (por ejemplo, nuevos reportes) sin tocar las clases base.
- `.gitignore` excluye bases y CSV generados durante las pruebas.

Arquitectura MVC en detalle
---------------------------
- **Modelo (Model)**: concentra los datos y la persistencia. `database.py` administra conexiones y transacciones; `student_repository.py` encapsula las consultas SQL y devuelve objetos `Student`; `importers.py` se encarga de poblar la base desde fuentes externas. Esta capa cumple *Responsabilidad Única* porque sólo se preocupa por almacenar y recuperar información.
- **Controlador (Controller)**: `StudentController` actúa como intérprete entre la vista y el modelo. Valida entradas, coordina operaciones y devuelve respuestas estructuradas sin exponer detalles de SQLite. Gracias a la inyección de dependencias (DIP) puede intercambiarse el repositorio sin modificar la clase principal, y nuevos casos de uso pueden añadirse extendiendo el controlador (OCP).
- **Vista (View)**: `ConsoleView` representa la interfaz de usuario. Presenta el menú, captura entradas y muestra mensajes. No conoce la estructura de la base ni las sentencias SQL; sólo invoca métodos del controlador, cumpliendo la *Segregación de Interfaces* al depender de una API mínima.

El flujo MVC evita dependencias cruzadas: la vista llama al controlador, el controlador interactúa con el modelo, y el modelo no necesita conocer a las capas superiores. Así se facilita el mantenimiento, las pruebas por separado y la futura extensión (por ejemplo, reemplazar la vista por una GUI o API sin modificar el núcleo de datos).

Capturas de ejemplo
-------------------
![Menú interactivo en la consola](docs/images/menu_cli.png)
![SQLite Viewer mostrando la tabla estudiantes](docs/images/sqlite_viewer.png)
