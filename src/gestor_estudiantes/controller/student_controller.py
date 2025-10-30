from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import Protocol, Any

from src.gestor_estudiantes.models import importers, student_repository
from src.gestor_estudiantes.models.database import DatabaseError
from src.gestor_estudiantes.models.student import Student


class StudentRepositoryPort(Protocol):
    """Interfaz mínima requerida por el controlador (DIP)."""

    def insert_student(self, nombre: str, correo: str, nota: float) -> int: ...

    def list_students(self) -> list[Student]: ...

    def list_students_by_grade_desc(self) -> list[Student]: ...

    def update_grade(self, nombre: str, new_note: float) -> int: ...

    def delete_below_grade(self, umbral: float) -> int: ...

    def search_by_name(self, fragment: str) -> list[Student]: ...


Response = dict[str, Any]


@dataclass
class StudentController:
    """Coordina la lógica de negocio entre modelo y vista."""

    repo: StudentRepositoryPort = student_repository

    # ---- Métodos públicos -------------------------------------------------
    def initialize_database(self) -> None:
        """Crea la tabla si aún no existe."""
        student_repository.setup_database()

    def add_student(self, nombre: str, correo: str, nota: float) -> Response:
        try:
            clean_name = self._validate_nombre(nombre)
            clean_mail = self._validate_correo(correo)
            clean_grade = self._validate_nota(nota)

            inserted = self.repo.insert_student(clean_name, clean_mail, clean_grade)
            ok = inserted == 1
            message = "Estudiante agregado." if ok else "No se pudo registrar el estudiante."
            return {"ok": ok, "message": message}
        except (ValueError, DatabaseError) as exc:
            return {"ok": False, "message": str(exc)}

    def get_students(self) -> Response:
        try:
            data = self.repo.list_students()
            return {"ok": True, "data": data}
        except DatabaseError as exc:
            return {"ok": False, "message": str(exc), "data": []}

    def get_students_sorted(self) -> Response:
        try:
            data = self.repo.list_students_by_grade_desc()
            return {"ok": True, "data": data}
        except DatabaseError as exc:
            return {"ok": False, "message": str(exc), "data": []}

    def change_student_grade(self, nombre: str, nueva_nota: float) -> Response:
        try:
            clean_name = self._validate_nombre(nombre)
            clean_grade = self._validate_nota(nueva_nota)
            updated = self.repo.update_grade(clean_name, clean_grade)
            if updated == 0:
                return {"ok": False, "message": "No se encontró el estudiante solicitado."}
            return {"ok": True, "message": "Nota actualizada."}
        except (ValueError, DatabaseError) as exc:
            return {"ok": False, "message": str(exc)}

    def remove_low_scores(self, umbral: float = 3.0) -> Response:
        try:
            clean_threshold = self._validate_nota(umbral)
            deleted = self.repo.delete_below_grade(clean_threshold)
            return {"ok": True, "message": f"{deleted} estudiantes eliminados."}
        except (ValueError, DatabaseError) as exc:
            return {"ok": False, "message": str(exc)}

    def find_students_by_name(self, fragmento: str) -> Response:
        if not fragmento or not fragmento.strip():
            return {"ok": False, "message": "Debes ingresar un fragmento de nombre.", "data": []}
        try:
            data = self.repo.search_by_name(fragmento.strip())
            return {"ok": True, "data": data}
        except DatabaseError as exc:
            return {"ok": False, "message": str(exc), "data": []}

    def import_from_csv(self, path: str) -> Response:
        cleaned_path = Path(path).expanduser()
        if not cleaned_path.exists():
            return {"ok": False, "message": "Archivo CSV no encontrado."}
        try:
            count = importers.load_csv_to_db(str(cleaned_path))
            return {"ok": True, "message": f"{count} estudiantes importados."}
        except (ValueError, DatabaseError) as exc:
            return {"ok": False, "message": str(exc)}

    # ---- Helpers internos -------------------------------------------------
    @staticmethod
    def _validate_nombre(nombre: str) -> str:
        if not nombre or len(nombre.strip()) < 2:
            raise ValueError("El nombre debe tener al menos 2 caracteres.")
        return nombre.strip()

    @staticmethod
    def _validate_correo(correo: str) -> str:
        clean_mail = correo.strip()
        if "@" not in clean_mail or len(clean_mail) < 5:
            raise ValueError("Correo inválido.")
        return clean_mail

    @staticmethod
    def _validate_nota(nota: float) -> float:
        try:
            value = float(nota)
        except (TypeError, ValueError) as exc:
            raise ValueError("La nota debe ser un número.") from exc
        if not 0.0 <= value <= 5.0:
            raise ValueError("La nota debe estar entre 0.0 y 5.0.")
        return value
