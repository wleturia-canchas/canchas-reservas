# Requerimientos — Reserva de Canchas (CAN)

## A. El proyecto

**Problema de negocio.** Un complejo de 4 canchas de fútbol 7 toma las reservas por teléfono y las anota en un cuaderno. Los cruces de horario y las reservas que nadie paga dejan horas de cancha sin cobrar y obligan a la recepcionista a resolver reclamos.

**Usuarios**

- Cliente que reserva: necesita saber qué cancha está libre y asegurarla.
- Recepcionista: necesita ver las reservas del día y registrar los adelantos.
- Administrador del complejo: necesita saber cuánto ingresó por adelantos.

**Módulos:** Reservas · Pagos y adelantos

**Fuera de alcance:** pagos en línea reales, aplicación móvil nativa, inicio de sesión de usuarios.

**Datos ficticios:** sí, ningún dato real.

## B. Requerimientos

| ID | Requerimiento | Tipo | Usuario o categoría | Módulo | Historia |
|---|---|---|---|---|---|
| RF-01 | El sistema muestra las canchas libres para una fecha y hora | RF | Cliente que reserva | Reservas | CAN-4 |
| RF-02 | El sistema permite reservar una cancha por una hora | RF | Cliente que reserva | Reservas | CAN-5 |
| RF-03 | El sistema permite cancelar una reserva | RF | Cliente que reserva | Reservas | CAN-6 |
| RF-04 | El sistema permite registrar el adelanto de una reserva | RF | Recepcionista | Pagos y adelantos | CAN-7 |
| RF-05 | El sistema muestra las reservas de un día | RF | Recepcionista | Reservas | CAN-8 |
| RF-06 | El sistema muestra las reservas sin adelanto | RF | Recepcionista | Pagos y adelantos | CAN-9 |
| RF-07 | El sistema permite liberar una reserva con el adelanto vencido | RF | Recepcionista | Pagos y adelantos | CAN-10 |
| RF-08 | El sistema muestra los ingresos por adelantos de un día | RF | Administrador del complejo | Pagos y adelantos | CAN-11 |
| RNF-01 | La consulta de canchas libres responde en menos de 2 segundos con 50 reservas cargadas | RNF | Rendimiento | Reservas | |
| RNF-02 | Una misma cancha no admite dos reservas activas en la misma fecha y hora | RNF | Integridad | Reservas | |
| RNF-03 | Todo rechazo muestra un mensaje en español que dice el motivo | RNF | Usabilidad | Ambos | |
| RNF-04 | Cada criterio de aceptación de una historia terminada tiene al menos un test | RNF | Mantenibilidad | Ambos | |
