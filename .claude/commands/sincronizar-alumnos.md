---
description: Lee la carpeta de Drive de Kinelab y carga TODOS los alumnos en alumnos.md de una
---

Sincronizá la lista de alumnos leyendo la carpeta de Google Drive donde están todas las planillas.

1. **Conseguí la URL de la carpeta:**
   - Si existe el archivo `drive-folder.txt`, leé la URL de ahí.
   - Si no existe, pedile al kine que pegue la URL de la carpeta de Drive (la que tiene todas las planillas) y guardala en `drive-folder.txt`. (Ese archivo es local, NO se sube al repo — por privacidad.)

2. **Verificá gdown:** si `python3 -c "import gdown"` falla, avisá que hay que instalarlo con `python3 -m pip install --user gdown` y frená.

3. **Enumerá la carpeta** (gdown lista cada archivo con su ID aunque no pueda bajar las Google Sheets nativas — eso es justo lo que necesitamos):
   ```
   timeout 120 gdown --folder "<URL>" -O /tmp/kinelab_sync --remaining-ok 2>&1 | tee /tmp/kinelab_sync.log
   ```
   Ignorá los errores de descarga ("Failed to retrieve..."). Solo nos importan las líneas de enumeración.

4. **Parseá el log:** de cada línea `Processing file <ID> <nombre>`, tomá el ID y el nombre. Limpiá el nombre quitando prefijos (`PDE - `, `PDE: `, `PDE -`, `PDR - `) y notas (`NUEVO`, `DESCARGA`, `MESETA`, `(adaptación)`) para quedarte con el nombre del alumno. Usá las líneas `Retrieving folder ... <nombre>` para saber el grupo (ONLINE / PRESENCIALES ACTIVOS / INACTIVOS).

5. **Reescribí `alumnos.md`** con una fila por alumno: `| <Nombre> | https://docs.google.com/spreadsheets/d/<ID>/edit |`. Si querés, agrupá por carpeta.

6. **Mostrá un resumen:** cuántos alumnos cargaste y de qué grupos.

Después de esto, `/cerrar-semana <nombre>` y `/progreso <nombre>` funcionan para cualquiera, sin pegar URLs.
