---
description: Lee la planilla de un alumno y arma el bloque semanal para "Datos de las sesiones"
---

El kine quiere cerrar la semana del alumno: **$ARGUMENTS**

Seguí estos pasos (las reglas de formato están en `CLAUDE.md`):

1. Buscá a "$ARGUMENTS" en `alumnos.md` y tomá la URL de su Google Sheet. Si no está en la lista, pedile la URL al kine.
2. Bajá una copia (sin tocar el original): sacá el ID de la URL y corré
   `curl -sL "https://docs.google.com/spreadsheets/d/<ID>/export?format=xlsx" -o /tmp/alumno.xlsx`
3. Leé con python + openpyxl las 2 tabs: **Planificación** (el plan + los pesos/RPE que cargó el alumno) y **Datos de las sesiones** (el historial).
4. Armá el **bloque semanal nuevo** siguiendo el formato de Kinelab (filas Dr/Tr/Dc/Em, los 2 principales por patrón en `A//B`, carga `SxR//SxR`, rango de fecha de esta semana, nota en Datos varios).
5. **ANTES de cerrar nada**, listá todo lo que dudás o falta (RPE 9-10, peso faltante, "PEDI CORRECCIÓN", orden del `//`, datos fuera de lugar) y preguntale al kine.
6. Mostrá el bloque como **tabla** y pedí aprobación. Cuando el kine apruebe:
   - **Si existe `service-account.json`** (modo completo): escribilo directo en la planilla corriendo
     `python3 sheets_write.py <SHEET_ID> '<filas_json>'`
     donde `<SHEET_ID>` sale de la URL del alumno (la parte entre `/d/` y `/edit`) y `<filas_json>` es la lista de filas `[[fecha,patron,peso,carga,datos], ...]`. Confirmá que escribió OK.
   - **Si NO existe** `service-account.json` (modo asistido): mostralo **listo para que el kine lo pegue** a mano.

Recordá la **regla de oro**: vos proponés, el kine decide.
