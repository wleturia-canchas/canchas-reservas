from app.reservas import reservas

RESERVA = {"cancha": 2, "fecha": "2027-01-10", "hora": 19, "cliente": "Equipo A"}


def test_reserva_una_cancha_libre(cliente):
    respuesta = cliente.post("/reservas", json=RESERVA)

    assert respuesta.status_code == 201
    assert respuesta.json()["estado"] == "activa"
    libres = cliente.get(
        "/canchas/libres", params={"fecha": "2027-01-10", "hora": 19}
    ).json()["canchas_libres"]
    assert libres == [1, 3, 4]


def test_rechaza_una_cancha_ocupada(cliente):
    cliente.post("/reservas", json=RESERVA)

    respuesta = cliente.post("/reservas", json=RESERVA | {"cliente": "Equipo B"})

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "Cancha ocupada en ese horario"
    assert len(reservas) == 1
