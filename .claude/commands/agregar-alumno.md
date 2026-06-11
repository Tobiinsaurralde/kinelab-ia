---
description: Registra un alumno nuevo (nombre + URL de su planilla) para poder usarlo con los otros comandos
---

El kine quiere agregar un alumno al sistema. Dato recibido (puede venir vacío): **$ARGUMENTS**

1. Si en $ARGUMENTS hay una **URL de Google Sheets**, usala. Si no, pedile al kine que pegue la URL de la planilla del alumno.
2. Sacá el ID y bajá una copia (`export` a xlsx) para confirmar que la planilla existe y se puede leer.
3. Averiguá el **nombre del alumno**: miralo en el título de la planilla; si no queda claro, preguntale al kine cómo lo quiere llamar.
4. Mostrale lo que vas a registrar (**Nombre → URL**) y pedí confirmación.
5. Con el OK, agregá **una fila nueva** a la tabla de `alumnos.md`. **No borres ni toques las filas que ya están.**
6. Confirmá: *"Listo, ya podés usar `/cerrar-semana <nombre>` y `/progreso <nombre>`."*

Si el alumno ya estaba en la lista, avisá y no lo dupliques.
