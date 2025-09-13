from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Literal


class TipoAtencion(str, Enum):
    LIMPIEZA = "Limpieza"
    CALZAS = "Calzas"
    EXTRACCION = "Extracción"
    DIAGNOSTICO = "Diagnóstico"


Prioridad = Literal["Normal", "Urgente"]


@dataclass(frozen=True)
class Cliente:
    cedula: str
    nombre: str


@dataclass(frozen=True)
class Solicitud:
    cliente: Cliente
    atencion: TipoAtencion
    prioridad: Prioridad
    fecha: datetime

    def es_urgente_extraccion(self) -> bool:
        return self.atencion == TipoAtencion.EXTRACCION and self.prioridad == "Urgente"

    def to_row(self) -> tuple[str, str, str, str, str]:
        return (
            self.cliente.cedula,
            self.cliente.nombre,
            self.atencion.value,
            self.prioridad,
            self.fecha.strftime("%Y-%m-%d %H:%M"),
        )
