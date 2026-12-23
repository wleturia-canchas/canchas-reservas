"""Reglas de negocio de las reservas. Los datos viven en memoria."""

from dataclasses import dataclass
from datetime import date

CANCHAS = (1, 2, 3, 4)


@dataclass
class Reserva:
    id: int
    cancha: int
    fecha: date
    hora: int
    cliente: str
    estado: str = "activa"


reservas: list[Reserva] = []


def canchas_libres(fecha: date, hora: int) -> list[int]:
    ocupadas = {
        reserva.cancha
        for reserva in reservas
        if reserva.estado == "activa"
        and reserva.fecha == fecha
        and reserva.hora == hora
    }
    return [cancha for cancha in CANCHAS if cancha not in ocupadas]
