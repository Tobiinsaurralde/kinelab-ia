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
   - **Fecha del pago** (la del comprobante, no la del mensaje).
   - **Monto.**
   - **Medio** (transferencia, dinero en cuenta, débito, etc.).
   - **N° de operación / referencia.**
   - **Nombre** que figura en el comprobante (quién pagó / titular).

4. **Cruzá y FRENÁ donde corresponda** — mostralo, no lo resuelvas solo:
   - **Monto ilegible o dudoso** → preguntá, no lo inventes.
   - **Posible duplicado**: mismo N° de operación que uno ya en `index.json` (procesado) o que repetís en esta misma tanda → avisá antes de escribir.
   - **El remitente de WhatsApp no coincide** con el nombre del comprobante → mostralo (puede ser que reenvió el de otro).
   - **No parece un comprobante de pago** (foto cualquiera, captura de otra cosa) → marcalo aparte, no lo anotes.

5. **Proponé la tabla** — una fila por comprobante, lista para revisar:

   | Fecha del pago | Empleado | Monto | Medio | N° de operación | Nota |
   |---|---|---|---|---|---|

   Marcá con ⚠️ las filas con alguna duda del punto 4. Esperá el OK del kine (puede corregir montos/nombres antes de confirmar).

6. **Tras la confirmación, escribí** (agregá la fecha de hoy como "Registrado"):
   ```
   python3 comprobantes_write.py '<filas json>'
   ```
   Cada fila = `[fecha_pago, empleado, monto, medio, nro_operacion, registrado, nota]`.

7. **Marcá como procesados:** poné `"procesado": true` en `comprobantes/index.json` a las entradas que se escribieron (así no se repiten la próxima vez). No marques las que quedaron en duda sin escribir.

8. **Resumen:** cuántos comprobantes anotaste y cuáles quedaron pendientes de aclarar.
