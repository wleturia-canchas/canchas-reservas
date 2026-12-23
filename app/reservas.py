"""Reglas de negocio de las reservas. Los datos viven en memoria."""

from dataclasses import dataclass
from datetime import date, datetime, time, timedelta, timezone

CANCHAS = (1, 2, 3, 4)
ANTICIPACION_MINIMA = timedelta(hours=2)
HORA_PERU = timezone(timedelta(hours=-5))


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


class ReservaNoEncontrada(Exception):
    pass


class CancelacionRechazada(Exception):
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


def ahora() -> datetime:
    return datetime.now(HORA_PERU).replace(tzinfo=None)


def cancelar(reserva_id: int) -> Reserva:
    reserva = next((r for r in reservas if r.id == reserva_id), None)
    if reserva is None:
        raise ReservaNoEncontrada("La reserva no existe")
    if reserva.estado != "activa":
        raise CancelacionRechazada("La reserva ya está cancelada")
    inicio = datetime.combine(reserva.fecha, time(reserva.hora))
    if inicio - ahora() < ANTICIPACION_MINIMA:
        raise CancelacionRechazada("Solo se puede cancelar hasta 2 horas antes")
    reserva.estado = "cancelada"
    return reserva
