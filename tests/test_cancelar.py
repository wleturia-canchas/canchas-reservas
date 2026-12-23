from datetime import datetime

import pytest

from app import reservas

RESERVA = {"cancha": 2, "fecha": "2027-01-10", "hora": 19, "cliente": "Equipo A"}


@pytest.fixture
def reserva_id(cliente):
    return cliente.post("/reservas", json=RESERVA).json()["id"]


def fijar_hora(monkeypatch, hora):
    monkeypatch.setattr(
        reservas, "ahora", lambda: datetime(2027, 1, 10, hora), raising=False
    )


def test_rechaza_cancelar_con_menos_de_2_horas(cliente, reserva_id, monkeypatch):
    fijar_hora(monkeypatch, 18)

    respuesta = cliente.post(f"/reservas/{reserva_id}/cancelacion")

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "Solo se puede cancelar hasta 2 horas antes"
    assert reservas.reservas[0].estado == "activa"
