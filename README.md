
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
