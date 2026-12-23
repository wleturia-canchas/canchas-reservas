"""API de reservas de un complejo de canchas de fútbol 7."""

from fastapi import FastAPI

app = FastAPI(title="Reserva de Canchas")


@app.get("/health")
def health():
    return {"estado": "OK"}
