# Acuerdos de trabajo — Reserva de Canchas (CAN)

## 1. Workflow del tablero

| Estado | Qué significa | Quién mueve la tarjeta y cuándo |
|---|---|---|
| To Do | Historia con criterios y puntos, lista para tomarse | Queda aquí al crearse |
| In Progress | Hay una rama abierta y alguien trabaja en ella | Quien la toma, al crear la rama y antes del primer commit |
| Done | Cumple la Definition of Done y está en `main` | El flujo de Jira al fusionar el PR; si no la mueve, el responsable, a mano |

No hay un estado "In Review": esa etapa ya se ve en el PR.

Automatizaciones activas:

- `CAN – Bug entra priorizado`: al crear un bug, le pone prioridad High y la etiqueta `reportado-cliente`.
- `CAN – Tomar historia`: al pasar una historia a In Progress, la asigna a quien la movió y comenta la rama sugerida. No actúa sobre tasks ni bugs: esos se asignan a mano.
- `CAN – PR fusionado → Done`: al fusionar un PR, pasa la tarjeta a Done si no le quedan PR abiertos.

En el Sprint 1 el último flujo movió CAN-6, pero no CAN-4, CAN-5 ni CAN-13: evaluó la condición cuando Jira todavía contaba el PR como abierto. Por eso, después de cada merge se revisa la tarjeta.

## 2. Definition of Done

Una historia está en Done solo cuando:

- [ ] Cada criterio de aceptación tiene al menos un test.
- [ ] El check `tests` está en verde en el PR.
- [ ] Al menos un colaborador aprobó el PR.
- [ ] El PR está fusionado a `main`.
- [ ] El README tiene su línea en "Funciones disponibles".

| Criterio | Quién lo hace cumplir |
|---|---|
| Check en verde y 1 aprobación | GitHub: la protección de `main` bloquea el merge, también a los administradores |
| Paso a Done al fusionar | Jira: flujo `CAN – PR fusionado → Done` |
| Un test por criterio y README al día | El autor, y quien revisa el PR lo comprueba |

Si una historia no cumple la DoD, no se da por terminada: al cerrar el sprint vuelve al backlog y sus puntos no cuentan.

## 3. Convenciones de nombres

- Rama: `CAN-<n>-<descripcion-corta>`, por ejemplo `CAN-6-cancelar-reserva`.
- Commit: `CAN-<n> <Verbo en presente> ...`, por ejemplo `CAN-6 Implementa la cancelación con 2 horas de anticipación`.
- Título del PR: `CAN-<n> <título de la historia>`.
- La rama se borra después del merge.
- Smart commits: no se usan. El flujo ya mueve la tarjeta al fusionar, y un cambio de estado escrito en un commit podría darla por terminada antes de la revisión.

## 4. Backlog

- Quién lo mantiene y lo prioriza: Walter Leturia, como Product Owner. Se ordena por valor para el negocio.
- Cómo se escribe una historia: "Como <rol>, quiero <acción>, para <beneficio>", con criterios de aceptación en escenarios Dado / Cuando / Entonces.
- Qué se estima y con qué escala: solo las historias, con story points 1, 2, 3, 5 u 8. Una historia de 8 se parte en dos. Las tasks y los bugs no llevan puntos.

## 5. Lectura de las métricas del Sprint 1

El sprint duró unas 3 horas (23-dic-2026, de 15:20 a 18:19).

| Historia | Lead time | Cycle time |
|---|---|---|
| CAN-4 | 2 h 04 min | 16 min |
| CAN-5 | 2 h 59 min | 57 min |
| CAN-6 | 3 h 06 min | 7 min |

- Velocity: 6 puntos comprometidos y 6 completados. Se terminó todo lo comprometido.
- Burndown: plano en 6 puntos casi dos horas y luego tres escalones de 2 puntos (17:15, 18:10 y 18:17). El trabajo se cerró en la última hora.
- Lead time y cycle time: casi todo el lead time fue espera en To Do. En CAN-5, el PR tuvo su primera aprobación a las 17:23 y se fusionó a las 18:09: 45 de sus 57 minutos fueron espera con el PR ya aprobado.
- Conclusión accionable para el Sprint 2: comprometer 6 puntos como máximo, fusionar cada PR apenas tenga aprobación y check en verde, y no tomar otra historia mientras haya un PR aprobado sin fusionar.
- Límite de esta lectura: es un solo sprint, de horas y con 3 historias, así que no hay tendencia. Además, las tarjetas pasaron a In Progress casi al abrir el PR, por lo que el cycle time mide revisión y merge, no el desarrollo. Desde el Sprint 2 la tarjeta se mueve al crear la rama.
