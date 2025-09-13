from __future__ import annotations

from datetime import datetime
from typing import Iterable

from cola import Cola
from models import Solicitud
from pila import Pila


def construir_pila_urgentes_extraccion(solicitudes: Iterable[Solicitud]) -> Pila[Solicitud]:
    filtradas = [s for s in solicitudes if s.es_urgente_extraccion()]
    filtradas.sort(key=lambda s: s.fecha)  # más cercana primero
    pila = Pila[Solicitud]()
    for s in filtradas:
        pila.push(s)  # el tope queda siendo la más cercana
    return pila


def construir_cola_agenda(solicitudes: Iterable[Solicitud]) -> Cola[Solicitud]:
    ordenadas = sorted(solicitudes, key=lambda s: s.fecha)
    return Cola(ordenadas)


def parse_fecha(fecha_str: str) -> datetime:
    fecha_str = fecha_str.strip()
    fmts = ("%Y-%m-%d %H:%M", "%Y-%m-%d")
    for fmt in fmts:
        try:
            dt = datetime.strptime(fecha_str, fmt)
            if fmt == "%Y-%m-%d":
                return dt.replace(hour=0, minute=0)
            return dt
        except ValueError:
            continue
    raise ValueError("Fecha inválida. Use 'YYYY-MM-DD HH:MM'")
