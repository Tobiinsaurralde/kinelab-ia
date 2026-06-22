# Comprobantes por Telegram — instalación (una vez)

La idea: los empleados mandan el comprobante de Mercado Pago a un **grupo de Telegram**.
Cuando le pedís a Claude **`/comprobantes`**, él baja los nuevos, los lee, te propone una tabla y
—tras tu OK— los anota en una planilla. Nadie hace nada por comprobante.

> ✅ Esto usa la **API oficial de Telegram para bots**: gratis, sin QR y **sin riesgo de ban**.
> El bot corre on-demand (no hace falta un servidor prendido 24/7). La notebook tiene que estar
> prendida y con internet **en el momento** en que pedís `/comprobantes`, nada más.

## A) Crear el bot (una vez)
1. En Telegram, abrí un chat con **@BotFather**.
2. Mandá `/newbot` y seguí los pasos (nombre + un username que termine en `bot`).
3. Te va a dar un **token** tipo `123456789:AAH...`. Copialo.
4. **Desactivá el modo privacidad** para que el bot pueda leer todos los mensajes del grupo
   (no solo los que lo mencionan): en @BotFather mandá `/setprivacy`, elegí tu bot y poné **Disable**.

## B) Crear el grupo (una vez)
1. Creá un grupo de Telegram, ej. **"Comprobantes Kinelab"**, y meté a los empleados.
2. **Agregá el bot al grupo** y hacelo **administrador** (así recibe todos los mensajes seguro,
   sin depender del modo privacidad).
3. Pediles a los empleados que manden ahí cada comprobante (foto o PDF). Nada más cambia para ellos.

## C) La planilla de comprobantes (una vez)
1. Creá una Google Sheet, ej. **"Comprobantes Kinelab"**.
2. Compartila con el email de la service account (`...@...iam.gserviceaccount.com`), permiso **Editor**.
   (Es la misma cuenta de `WRITE-SETUP.md`; si ya compartiste la carpeta donde está, alcanza.)
3. Copiá el **ID** (entre `/d/` y `/edit` en la URL) a `comprobantes-sheet.txt` (local, NO se sube).
   La tab "Comprobantes" se crea sola la primera vez que se escribe.

## D) Configurar en la notebook (una vez)
1. Guardá el token en `telegram-bot.txt`:
   ```
   echo "123456789:AAH..." > telegram-bot.txt
   ```
   (Es local, NO se sube — ya está en `.gitignore`.)
2. (Opcional pero recomendado) Guardá el nombre EXACTO del grupo en `telegram-group.txt` para que
   el bot solo lea de ese grupo:
   ```
   echo "Comprobantes Kinelab" > telegram-group.txt
   ```
   Si no lo ponés, el bot lee de cualquier grupo en el que esté.
3. Asegurate de tener `requests` y `gspread`:
   ```
   python3 -m pip install --user requests gspread
   ```
4. Tené `service-account.json` en la carpeta (ver `WRITE-SETUP.md`).

## E) Usarlo (siempre)
- Pedile a Claude: **`/comprobantes`**.
- Él corre `python3 telegram_fetch.py`, baja lo nuevo, lee cada comprobante, te muestra una tabla
  y, tras tu OK, lo escribe en la planilla.
- Si un monto está ilegible, parece repetido o no parece un comprobante, **frena y te pregunta**.

## Qué es secreto (ya está en `.gitignore`, nunca se sube)
- `comprobantes/` → las imágenes de los comprobantes (datos de pago) y el offset del bot.
- `telegram-bot.txt`, `telegram-group.txt`, `comprobantes-sheet.txt`, `service-account.json` → config y llaves.

## Nota sobre el "offset"
Telegram entrega los mensajes una sola vez por `getUpdates`. El script lleva la cuenta de hasta
dónde leyó en `comprobantes/.tg-offset.json`, así no repite ni se saltea. No lo borres.
