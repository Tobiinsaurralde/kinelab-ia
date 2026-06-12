# Guía Google Cloud — para que Claude pueda EDITAR las planillas

> Esta es la parte que más confunde. Leéla con calma; se hace **una sola vez** para todo el proyecto.

## La idea (la analogía del robot 🤖)
Claude no puede escribir en una planilla "de la nada" — Google necesita saber **quién** escribe y que tenga permiso. Entonces:

1. Creamos un **"empleado robot"** (se llama *cuenta de servicio*) que tiene su propio email.
2. Le damos una **llave** (un archivo `.json`).
3. Le **compartimos las planillas** (igual que a un compañero de trabajo), con permiso de **Editor**.

Después Claude usa la **llave del robot** para escribir como él. El robot **solo puede tocar lo que le compartiste** — nada más.

---

## Paso 1 — Crear el proyecto (la "caja")
Google Cloud organiza todo en *proyectos* (es solo un contenedor).
1. Entrá a **https://console.cloud.google.com** (logueate con tu Google).
2. Arriba, al lado de "Google Cloud", clic en el **selector de proyecto**.
3. **"Proyecto nuevo"** → Nombre: `Kinelab IA` → **Crear**.
4. Volvé al selector y **elegí "Kinelab IA"** (que quede seleccionado arriba).

## Paso 2 — Encender la conexión con Sheets (las APIs)
Un proyecto nuevo viene "apagado". Hay que prender el permiso para hablar con Google Sheets.
1. En el buscador de arriba, escribí **`Google Sheets API`** → entrá → **Habilitar**.
2. Lo mismo con **`Google Drive API`** (la de nombre exacto, no la de "MCP" ni "Labels") → **Habilitar**.

## Paso 3 — Crear el robot (cuenta de servicio)
1. Buscá **`Credenciales`** → entrá a **APIs y servicios → Credenciales**.
2. **"+ Crear credenciales"** → **"Cuenta de servicio"**.
3. Nombre: `kinelab-ia` → **Crear y continuar**.
4. El paso de "roles" es **opcional → Continuar** y después **Listo**.
5. Queda creada, con un email tipo `kinelab-ia@kinelab-ia-xxxxx.iam.gserviceaccount.com`.

## Paso 4 — Darle la llave al robot (JSON) y copiar su email
1. En la lista de cuentas de servicio, **clic en el email** del robot.
2. Pestaña **"Claves"** → **"Agregar clave"** → **"Crear clave nueva"** → **JSON** → **Crear**.
3. Se **descarga un archivo `.json`** → es la llave **secreta** (guardala bien, no la subas a ningún lado público).
4. **Copiá el email** del robot (lo vas a usar en el paso 5).

## Paso 5 — Compartir las planillas con el robot (¡el paso clave!)
Acá es donde le das permiso real, igual que compartir un doc con un colega.
1. En **Google Drive**, andá a la **carpeta de planillas** (¡solo esa, no todo el negocio!).
2. **Clic derecho → Compartir**.
3. Pegá el **email del robot** en "Agregar personas".
4. Permiso: **Editor**.
5. **Desmarcá** "Notificar a las personas" (el robot no tiene casilla de mail).
6. **Compartir**.

> Si Google avisa "este correo no está asociado a una cuenta de Google", ignoralo — las cuentas de servicio funcionan igual.

---

## En cada PC (lo que sigue después)
1. Poné la llave descargada como **`service-account.json`** dentro de `~/kinelab-ia/` (es secreta, ya está en `.gitignore`).
2. Instalá: `python3 -m pip install --user gspread`
3. Listo: `/cerrar-semana <alumno>` ahora **escribe** en la hoja tras tu aprobación.

## Seguridad (importante)
- El robot **solo toca lo que le compartiste** (Paso 5). El resto del Drive le es invisible.
- La llave `service-account.json` es **secreta**: nunca la subas a un repo público (ya está ignorada). Si se filtra, borrá la clave desde Google Cloud y generá otra.
- El skill **solo agrega** filas al final (nunca borra) y **solo tras tu aprobación**.
