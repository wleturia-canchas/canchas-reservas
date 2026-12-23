from datetime import datetime

import pytest

from app import reservas

RESERVA = {"cancha": 2, "fecha": "2027-01-10", "hora": 19, "cliente": "Equipo A"}


@pytest.fixture
def reserva_id(cliente):
    return cliente.post("/reservas", json=RESERVA).json()["id"]


def fijar_hora(monkeypatch, hora):
    monkeypatch.setattr(reservas, "ahora", lambda: datetime(2027, 1, 10, hora))


def test_rechaza_cancelar_con_menos_de_2_horas(cliente, reserva_id, monkeypatch):
    fijar_hora(monkeypatch, 18)

    respuesta = cliente.post(f"/reservas/{reserva_id}/cancelacion")

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "Solo se puede cancelar hasta 2 horas antes"
    assert reservas.reservas[0].estado == "activa"


def test_cancela_con_anticipacion_y_libera_la_cancha(cliente, reserva_id, monkeypatch):
    fijar_hora(monkeypatch, 16)

    respuesta = cliente.post(f"/reservas/{reserva_id}/cancelacion")

    assert respuesta.status_code == 200
    assert respuesta.json()["estado"] == "cancelada"
    libres = cliente.get(
        "/canchas/libres", params={"fecha": "2027-01-10", "hora": 19}
    ).json()["canchas_libres"]
    assert libres == [1, 2, 3, 4]


def test_no_cancela_dos_veces(cliente, reserva_id, monkeypatch):
    fijar_hora(monkeypatch, 10)
    cliente.post(f"/reservas/{reserva_id}/cancelacion")

    respuesta = cliente.post(f"/reservas/{reserva_id}/cancelacion")

    assert respuesta.status_code == 409


def test_responde_404_si_la_reserva_no_existe(cliente):
    assert cliente.post("/reservas/99/cancelacion").status_code == 404
