from datetime import date

from app.reservas import Reserva, reservas

FECHA = date(2027, 1, 10)


def reservar(*canchas):
    for cancha in canchas:
        reservas.append(
            Reserva(id=cancha, cancha=cancha, fecha=FECHA, hora=19, cliente="Equipo A")
        )


def consultar(cliente, hora=19):
    respuesta = cliente.get(
        "/canchas/libres", params={"fecha": "2027-01-10", "hora": hora}
    )
    assert respuesta.status_code == 200
    return respuesta.json()["canchas_libres"]


def test_no_muestra_la_cancha_reservada(cliente):
    reservar(1)

    assert consultar(cliente) == [2, 3, 4]


def test_lista_vacia_si_no_queda_ninguna_libre(cliente):
    reservar(1, 2, 3, 4)

    assert consultar(cliente) == []


def test_una_reserva_no_ocupa_otra_hora(cliente):
    reservar(1)

    assert consultar(cliente, hora=20) == [1, 2, 3, 4]
