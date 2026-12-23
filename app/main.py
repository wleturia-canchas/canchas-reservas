"""API de reservas de un complejo de canchas de fútbol 7."""

from datetime import date
from typing import Annotated

from fastapi import FastAPI, Query

from app import reservas

app = FastAPI(title="Reserva de Canchas")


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
