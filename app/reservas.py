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


class CanchaOcupada(Exception):
    pass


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


def reservar(cancha: int, fecha: date, hora: int, cliente: str) -> Reserva:
    if cancha not in canchas_libres(fecha, hora):
        raise CanchaOcupada("Cancha ocupada en ese horario")
    reserva = Reserva(
        id=len(reservas) + 1, cancha=cancha, fecha=fecha, hora=hora, cliente=cliente
    )
    reservas.append(reserva)
    return reserva
