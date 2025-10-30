from __future__ import annotations

from typing import Any, Callable

from src.gestor_estudiantes.controller.student_controller import StudentController


class ConsoleView:
    """Interfaz de línea de comandos que orquesta el menú del gestor."""

    MENU_OPTIONS = {
        "1": "Agregar estudiante",
        "2": "Listar estudiantes",
        "3": "Actualizar nota",
        "4": "Eliminar registros por nota mínima",
        "5": "Buscar por nombre",
        "6": "Importar estudiantes desde CSV",
        "7": "Listar estudiantes ordenados por nota",
        "0": "Salir",
    }

    def __init__(self, controller: StudentController | None = None) -> None:
        self.controller = controller or StudentController()

    # ------------------------------------------------------------------ #
    def run(self) -> None:
        """Ejecuta el bucle principal del menú."""
        self.controller.initialize_database()
        while True:
            self._print_menu()
            option = input("Selecciona una opción: ").strip()

            if option == "0":
                print("Hasta luego.")
                break

            handler = self._get_handler(option)
            if handler is None:
                print("Opción inválida. Intenta nuevamente.")
                continue

            handler()

    # ------------------------------------------------------------------ #
    def _handle_add_student(self) -> None:
        nombre = input("Nombre: ").strip()
        correo = input("Correo: ").strip()
        nota_raw = input("Nota (0.0 - 5.0): ").strip()
        try:
            nota = float(nota_raw)
        except ValueError:
            print("La nota debe ser numérica.")
            return

        result = self.controller.add_student(nombre, correo, nota)
        self._print_response(result)

    def _handle_list_students(self) -> None:
        result = self.controller.get_students()
        self._print_students(result)

    def _handle_list_sorted(self) -> None:
        result = self.controller.get_students_sorted()
        self._print_students(result)

    def _handle_update_grade(self) -> None:
        nombre = input("Nombre del estudiante: ").strip()
        nota_raw = input("Nueva nota: ").strip()
        try:
            nueva_nota = float(nota_raw)
        except ValueError:
            print("La nueva nota debe ser numérica.")
            return

        result = self.controller.change_student_grade(nombre, nueva_nota)
        self._print_response(result)

    def _handle_delete_below_grade(self) -> None:
        umbral_raw = input("Eliminar estudiantes con nota menor a: ").strip()
        try:
            umbral = float(umbral_raw)
        except ValueError:
            print("El umbral debe ser numérico.")
            return

        result = self.controller.remove_low_scores(umbral)
        self._print_response(result)

    def _handle_search_by_name(self) -> None:
        fragmento = input("Fragmento del nombre a buscar: ").strip()
        result = self.controller.find_students_by_name(fragmento)
        self._print_students(result)

    def _handle_import_csv(self) -> None:
        ruta = input("Ruta del archivo CSV: ").strip()
        result = self.controller.import_from_csv(ruta)
        self._print_response(result)

    # ------------------------------------------------------------------ #
    def _print_menu(self) -> None:
        print("\nGestor de Estudiantes\n")
        for key, label in self.MENU_OPTIONS.items():
            print(f"{key}. {label}")

    def _get_handler(self, option: str) -> Callable[[], None] | None:
        return {
            "1": self._handle_add_student,
            "2": self._handle_list_students,
            "3": self._handle_update_grade,
            "4": self._handle_delete_below_grade,
            "5": self._handle_search_by_name,
            "6": self._handle_import_csv,
            "7": self._handle_list_sorted,
        }.get(option)

    def _print_response(self, result: dict[str, Any]) -> None:
        message = result.get("message", "")
        if message:
            print(message)

    def _print_students(self, result: dict[str, Any]) -> None:
        if not result.get("ok", False):
            self._print_response(result)
            return

        estudiantes = result.get("data", [])
        if not estudiantes:
            print("No hay estudiantes registrados.")
            return

        print("\nID | Nombre | Correo | Nota")
        for student in estudiantes:
            print(f"{student.id} | {student.nombre} | {student.correo} | {student.nota:.2f}")
