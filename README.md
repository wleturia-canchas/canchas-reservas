# Reserva de Canchas

Un complejo de 4 canchas de fútbol 7 toma las reservas por teléfono y las anota en un cuaderno. Hay cruces de horario y reservas que nadie paga. Esta API permite consultar, reservar y cancelar canchas sin cruces. Todos los datos son ficticios.

Backlog: espacio de Jira con clave `CAN`.

## Cómo correrlo

- Requisitos: Python 3.11 o superior
- Crear el entorno: `python -m venv .venv` y activarlo con `source .venv/bin/activate` (en Windows, `.venv\Scripts\activate`)
- Instalar dependencias: `python -m pip install -r requirements.txt`
- Ejecutar: `python -m uvicorn app.main:app --reload` y abrir http://127.0.0.1:8000/docs
- Ejecutar los tests: `python -m pytest`

Las reservas se guardan en memoria: se pierden al reiniciar la aplicación.

## Funciones disponibles

- Consultar las canchas libres por fecha y hora: `GET /canchas/libres?fecha=2027-01-10&hora=19` (CAN-4)
- Reservar una cancha por una hora: `POST /reservas` con `cancha`, `fecha`, `hora` y `cliente` (CAN-5)
- Cancelar una reserva hasta 2 horas antes: `POST /reservas/{id}/cancelacion` (CAN-6)

## Convenciones

- Cada cambio sale de una rama creada desde `main`: `CAN-<n>-<descripcion-corta>`.
- Cada commit empieza con la clave de su historia: `CAN-<n> <Verbo en presente> ...`.
- Título del PR: `CAN-<n> <título de la historia>`.
- Nada entra a `main` sin un PR aprobado por un revisor. Después del merge, la rama se borra.
- Los datos de ejemplo son ficticios.
- Tests: se ejecutan en cada PR con GitHub Actions (workflow `CI`, job `tests`).
- Workflow, Definition of Done y métricas: [acuerdos de trabajo](docs/acuerdos-de-trabajo.md).
