# Comprobantes por WhatsApp — instalación (una vez, en la notebook de Tiago)

La idea: los empleados mandan el comprobante de Mercado Pago a un grupo de WhatsApp (como ya hacen).
Cuando le pedís a Claude **`/comprobantes`**, él baja los nuevos, los lee, te propone una tabla y
—tras tu OK— los anota en una planilla. Tiago no hace nada por comprobante: solo el enganche del QR, **una vez**.

> ⚠️ Esto usa WhatsApp Web por debajo (vía no oficial). Para un uso chico y propio anda bien.
> Riesgo bajo de que WhatsApp corte la sesión; si pasa, se vuelve a escanear el QR (paso D).
> La notebook tiene que estar **prendida y con internet** en el momento en que pedís `/comprobantes`
> (no hace falta que esté prendida siempre).

## A) El grupo de WhatsApp (una vez)
1. Creá un grupo de WhatsApp, ej. **"Comprobantes Kinelab"**, y meté a los empleados.
2. Pediles que manden ahí cada comprobante de pago (imagen o PDF). Nada más cambia para ellos.

## B) La planilla de comprobantes (una vez)
1. Creá una Google Sheet nueva, ej. **"Comprobantes Kinelab"**.
2. **Compartila con el email de la service account** (el `...@...iam.gserviceaccount.com` del modo escritura),
   permiso **Editor**. (Es la misma cuenta de `WRITE-SETUP.md`; si ya compartiste la carpeta donde está, alcanza.)
3. Copiá el **ID** de la planilla (lo que está entre `/d/` y `/edit` en la URL) y guardalo en un archivo
   `comprobantes-sheet.txt` en la carpeta del proyecto. (Es local, NO se sube — ya está en `.gitignore`.)
   - La tab "Comprobantes" con los encabezados se crea sola la primera vez que se escribe.

## C) Instalar el bridge en la notebook (una vez)
1. Necesitás **Node.js** (verificá con `node --version`; si no está, instalalo de https://nodejs.org — versión LTS).
2. En la carpeta del proyecto:
   ```
   npm install
   ```
   (Baja `whatsapp-web.js` y su navegador interno. Puede tardar un rato la primera vez.)
3. Guardá el nombre EXACTO del grupo en `whatsapp-group.txt`:
   ```
   echo "Comprobantes Kinelab" > whatsapp-group.txt
   ```
   (Tiene que coincidir letra por letra con el nombre del grupo. Es local, NO se sube.)
4. Asegurate de tener `service-account.json` y `gspread` instalados (ver `WRITE-SETUP.md`).

## D) Enganchar el WhatsApp (una vez — el QR)
1. Corré:
   ```
   node whatsapp_fetch.js
   ```
2. Aparece un **QR** en la terminal. En el celular de Tiago: WhatsApp → **Ajustes → Dispositivos vinculados
   → Vincular un dispositivo** → escaneá el QR.
3. Cuando dice `OK: ... comprobante(s) ...`, quedó enlazado. La sesión se guarda en `.wwebjs_auth/`
   (local, NO se sube). No hace falta volver a escanear, salvo que WhatsApp corte la sesión.

## E) Usarlo (siempre)
- Cuando quieras registrar lo que llegó, pedile a Claude: **`/comprobantes`**.
- Él baja lo nuevo, lee cada comprobante, te muestra una tabla y, tras tu OK, lo escribe en la planilla.
- Si algún monto está ilegible, parece repetido o el remitente no coincide con el comprobante, **frena y te pregunta**.

## Qué es secreto (ya está en `.gitignore`, nunca se sube)
- `.wwebjs_auth/`, `.wwebjs_cache/` → la sesión de WhatsApp de Tiago.
- `comprobantes/` → las imágenes de los comprobantes (datos de pago).
- `whatsapp-group.txt`, `comprobantes-sheet.txt`, `service-account.json` → config y llaves.
