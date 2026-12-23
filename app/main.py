"""API de reservas de un complejo de canchas de fútbol 7."""

from datetime import date
from typing import Annotated, Literal

from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field

from app import reservas

app = FastAPI(title="Reserva de Canchas")


class NuevaReserva(BaseModel):
    cancha: Literal[1, 2, 3, 4]
    fecha: date
    hora: int = Field(ge=0, le=23)
    cliente: str = Field(min_length=1)


@app.get("/health")
def health():
    return {"estado": "OK"}


@app.get("/canchas/libres")
def consultar_canchas_libres(fecha: date, hora: Annotated[int, Query(ge=0, le=23)]):
    return {
        "fecha": fecha,
        "hora": hora,
        "canchas_libres": reservas.canchas_libres(fecha, hora),
    }


@app.post("/reservas", status_code=201)
def reservar_cancha(nueva: NuevaReserva):
    try:
        return reservas.reservar(nueva.cancha, nueva.fecha, nueva.hora, nueva.cliente)
    except reservas.CanchaOcupada as error:
        raise HTTPException(status_code=409, detail=str(error)) from error


@app.post("/reservas/{reserva_id}/cancelacion")
def cancelar_reserva(reserva_id: int):
    try:
        return reservas.cancelar(reserva_id)
    except reservas.ReservaNoEncontrada as error:
        raise HTTPException(status_code=404, detail=str(error)) from error
    except reservas.CancelacionRechazada as error:
        raise HTTPException(status_code=409, detail=str(error)) from error
