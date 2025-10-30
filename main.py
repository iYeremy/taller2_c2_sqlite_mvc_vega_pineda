from __future__ import annotations

from src.gestor_estudiantes.view.console_view import ConsoleView


def main() -> None:
    """Punto de entrada de la aplicación gestor_estudiantes."""
    ConsoleView().run()


if __name__ == "__main__":
    main()
