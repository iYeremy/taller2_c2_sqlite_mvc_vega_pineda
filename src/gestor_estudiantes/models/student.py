from dataclasses import dataclass
from typing import Optional

@dataclass() 
class Student:
    """Representa un registro en la tabla estudiantes"""
    id: Optional[int]  # crear un estudiante -> id es None hasta que SQLite lo asigna
    nombre: str 
    correo: str
    nota: float