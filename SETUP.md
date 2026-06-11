# Setup — dejar una PC lista (lo hacés VOS, una vez por máquina)

Esto es **tu checklist** para instalar en cada PC del equipo (Windows). Los kines nunca ven esto — ellos solo abren un acceso directo y escriben `/cerrar-semana`.

> Probado en la laptop de Tiago (2026-06-11). Tardó ~1h la primera por los problemas de abajo; con este checklist las próximas salen en ~15 min.

---

## ⚠️ Gotchas que YA nos pasaron (leé esto primero)
1. **TIPEÁ los comandos a mano, NO los pegues.** La terminal de WSL parte los comandos largos al pegar (mete saltos de línea en el medio) y todo falla raro. Son cortos, escribilos.
2. **WSL recién instalado a veces no tiene internet.** Se arregla (ver Paso 2).
3. **Cuidado con el dominio `inst.sh`**: es un sitio real con un script peligroso que reinstala el SO. NO uses `inst.sh` como nombre de archivo ni lo bajes. Usá `cc.sh` u otro nombre.
4. Claude Code **rechaza Windows nativo** (PowerShell) — por eso usamos WSL/Ubuntu.

---

## Paso 1 — Instalar Ubuntu (WSL)
1. **PowerShell como administrador** → `wsl --install` → reiniciá si lo pide.
2. Abrí **Ubuntu**, creá usuario + contraseña de Linux (anotala; no se ve mientras la tipeás).
3. **De acá en más, TODO va dentro de Ubuntu**, no PowerShell.

## Paso 2 — Verificar/arreglar la red de WSL
Probá (tipeando): `curl -I https://www.google.com`
- **Si muestra `HTTP/...`** → red OK, seguí al Paso 3.
- **Si se cuelga** → arreglalo así:
  1. En **PowerShell**: `wsl --shutdown`. Reabrí Ubuntu y reintentá el curl.
  2. Si sigue colgado, en **Ubuntu**: `sudo rm /etc/resolv.conf` y después `echo "nameserver 8.8.8.8" | sudo tee /etc/resolv.conf`. Reintentá el curl.

## Paso 3 — Instalar Claude Code
Tipeá (a mano):
```
curl -fsSL https://claude.ai/install.sh | bash
```
> El `|` (pipe) en teclado español: **AltGr + tecla a la izquierda del 1**.
>
> **Si no te sale el `|`**, hacelo en 2 pasos (tipeando cada línea, una por vez):
> ```
> curl -fsSL https://claude.ai/install.sh -o cc.sh
> bash cc.sh
> ```
> (Antes de correr `bash cc.sh`, verificá con `head -3 cc.sh` que arranca con `#!/bin/bash` y NO dice "minlearn"/"WIPE".)

La descarga del binario puede tardar y quedar en **línea en blanco un rato** — es normal, esperá ~1-2 min. Si se cuelga del todo, `Ctrl+C` y reintentá `bash cc.sh` (suele entrar a la 2da).

## Paso 4 — Verificar y loguear
```
source ~/.bashrc
```
```
claude --version
```
(Tiene que dar un número, ej. 2.1.173.) Después:
```
claude
```
La 1ª vez te da un link → abrilo (o copialo al navegador de Windows) → logueá con la cuenta **Pro**.

## Paso 5 — Dependencia para leer planillas
```
python3 -m pip install --user openpyxl
```

## Paso 6 — Bajar el skill (el repo)
```
git clone https://github.com/Tobiinsaurralde/kinelab-ia.git
```
```
cd kinelab-ia
```

## Paso 7 — Cargar alumnos y probar
- Dentro de Claude (`claude`), usá `/agregar-alumno` y pegá la URL de cada planilla (o editá `alumnos.md`).
- Probá: `/cerrar-semana <alumno>` → tiene que proponer el bloque semanal.

## Paso 8 — Acceso directo para el equipo (que sea fácil)
El kine no debería escribir comandos de WSL. Creale un acceso directo en el escritorio de Windows:
- Click derecho → Nuevo → Acceso directo.
- Destino: `wsl.exe -e bash -lc "cd ~/kinelab-ia && claude"`
- Nombre: **"Kinelab IA"**. Doble click → abre Claude listo.

---

## ⏱️ Plan realista del finde
Montar esto en **7 PCs** en un fin de semana es mucho. Hacé:
- **2-3 PCs 100% listas** antes del taller.
- El **taller a los 7** sobre esas máquinas compartidas.
- El resto de las PCs, la **semana siguiente**, con calma.

## Paso 9 — (Opcional, después) Modo completo: MCP de Google Sheets
Hasta acá Claude **propone** y el kine **pega**. Para que Claude **escriba directo** en "Datos de las sesiones", se instala un MCP de Google Sheets con una cuenta con permiso de edición. Es el paso con más setup — dejalo para después del taller. (Tobías lo configura.)
