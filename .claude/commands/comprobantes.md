---
description: Busca comprobantes de pago nuevos en el grupo de WhatsApp de Kinelab, los lee y (tras tu OK) los anota en la planilla
---

Registrá los comprobantes de pago de Mercado Pago que los empleados mandaron al grupo de WhatsApp.

⭐ **Regla de oro:** la plata es sensible. **NUNCA** escribas un comprobante en la planilla sin mostrarlo y que el kine confirme. Vos proponés, el kine decide.

1. **Verificá que esté configurado.** Si falta `whatsapp-group.txt`, `node_modules/` o `service-account.json`, avisá qué falta y mandá a `WHATSAPP-SETUP.md`. Frená ahí.

2. **Bajá los comprobantes nuevos:**
   ```
   node whatsapp_fetch.js
   ```
   - Si muestra un **QR** (primera vez o sesión vencida), avisale a Tiago que lo escanee desde su WhatsApp (Ajustes → Dispositivos vinculados) y volvé a correrlo.
   - Si dice `0 comprobante(s) nuevo(s)`, avisá que no llegó nada nuevo y terminá.

3. **Leé los pendientes:** abrí `comprobantes/index.json` y tomá las entradas con `"procesado": false`. Para cada una, **abrí la imagen** (`comprobantes/<archivo>`) y sacá:
   - **Fecha del pago** (la del comprobante, con la hora si está — no la del mensaje).
   - **De**: el nombre que figura como quien paga/transfiere ("De").
   - **Para**: el nombre que figura como quien recibe ("Para").
   - **Monto.**
   - **Motivo** (lo que dice el comprobante, ej. "Varios").
   - **N° de operación** (el "Número de operación de Mercado Pago").

4. **Cruzá y FRENÁ donde corresponda** — mostralo, no lo resuelvas solo:
   - **Monto ilegible o dudoso** → preguntá, no lo inventes.
   - **Posible duplicado**: mismo N° de operación que uno ya en `index.json` (procesado) o que repetís en esta misma tanda → avisá antes de escribir.
   - **No parece un comprobante de pago** (foto cualquiera, captura de otra cosa) → marcalo aparte, no lo anotes.
   - Si **De o Para quedan ilegibles** → mostralo y preguntá, no inventes el nombre.

5. **Proponé la tabla** — una fila por comprobante, lista para revisar:

   | Fecha del pago | De | Para | Monto | Motivo | N° de operación | Enviado por |
   |---|---|---|---|---|---|---|

   ("Enviado por" = el `remitente` del WhatsApp, de `index.json`.) Marcá con ⚠️ las filas con alguna duda del punto 4. Esperá el OK del kine (puede corregir montos/nombres antes de confirmar).

6. **Tras la confirmación, escribí** (agregá la fecha de hoy como "Registrado"):
   ```
   python3 comprobantes_write.py '<filas json>'
   ```
   Cada fila = `[fecha_pago, de, para, monto, motivo, nro_operacion, enviado_por, registrado]`.

7. **Marcá como procesados:** poné `"procesado": true` en `comprobantes/index.json` a las entradas que se escribieron (así no se repiten la próxima vez). No marques las que quedaron en duda sin escribir.

8. **Resumen:** cuántos comprobantes anotaste y cuáles quedaron pendientes de aclarar.
