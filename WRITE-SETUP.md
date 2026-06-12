# Modo completo — que Claude EDITE las planillas (una vez, lo hacés vos)

Para escribir en una Google Sheet hace falta acceso autenticado. Usamos una **service account** (cuenta de servicio): se crea una vez, la misma llave sirve en las 7 PCs, sin login con navegador.

## A) En Google Cloud (una sola vez para todo el proyecto)
1. Entrá a https://console.cloud.google.com → creá un proyecto (ej. "Kinelab IA") o usá uno.
2. **Habilitá** la **Google Sheets API** (APIs y servicios → Biblioteca → buscar "Google Sheets API" → Habilitar). (También habilitá "Google Drive API".)
3. **Creá la service account:** APIs y servicios → Credenciales → Crear credenciales → **Cuenta de servicio**. Nombre: "kinelab-ia". Crear.
4. **Generá la llave:** entrá a la cuenta de servicio recién creada → pestaña **Claves** → Agregar clave → Crear clave nueva → **JSON** → se descarga un archivo `.json`.
5. **Copiá el email** de la cuenta de servicio (algo tipo `kinelab-ia@xxxxx.iam.gserviceaccount.com`).

## B) Compartir las planillas con la service account (una vez)
- En Google Drive, andá a la **carpeta** que tiene todas las planillas → **Compartir** → pegá el **email de la service account** → permiso **Editor** → Enviar.
- (Al compartir la carpeta, todas las planillas de adentro heredan el acceso.)

## C) En cada PC
1. Copiá el JSON descargado a la carpeta del proyecto y renombralo **`service-account.json`**:
   `~/kinelab-ia/service-account.json`  (es secreto — ya está en `.gitignore`, NO se sube)
2. Instalá la librería:
   ```
   python3 -m pip install --user gspread
   ```

## D) Probar
Una vez hecho A–C, el comando `/cerrar-semana <alumno>` va a poder **escribir** el bloque en la hoja (tras tu aprobación), en vez de que lo pegues a mano.

> Seguridad: `service-account.json` es una llave secreta. Nunca la subas a un repo público (ya está ignorada). Si se filtra, borrá la clave desde Google Cloud y generá otra.
