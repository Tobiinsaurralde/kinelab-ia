# Setup — dejar una PC lista (lo hacés VOS, una vez por máquina)

Tiempo estimado: ~15-20 min por PC. Hacé 1-2 PCs antes del taller para el demo; el resto se puede configurar con calma.

## ⚠️ El equipo está en Windows → usamos WSL
Claude Code corre uniforme sobre **WSL (Ubuntu)** dentro de Windows, y ahí el pipeline de este proyecto (curl + python) funciona tal cual. Instalar WSL es el paso con MÁS fricción — pero **la hacés VOS, una vez por PC. El equipo nunca toca esto**: solo abre un acceso directo (paso 6).

En cada PC, una sola vez:
1. Abrí **PowerShell como administrador** → `wsl --install` (instala Ubuntu). Reiniciá si lo pide.
2. Abrí **Ubuntu** (queda en el menú inicio) y creá usuario/clave la primera vez.
3. **Todo lo que sigue (pasos 1-6) se hace DENTRO de Ubuntu**, no en PowerShell.

> Si una PC no banca WSL, el plan B es Claude Code nativo de Windows — pero los comandos cambian. Mejor WSL para que las 7 PCs sean idénticas.

## 1. Instalar Claude Code
- Instalá Claude Code y logueate con la cuenta de **Claude Max** del estudio.
- Verificá que abre: en una terminal, `claude` y que responde.

## 2. Dependencias para leer las planillas
Las planillas se leen bajando una copia (xlsx). Necesitás python + openpyxl:
```bash
python3 --version        # si no está, instalá Python 3
python3 -m pip install --user openpyxl
```
(`curl` ya viene en Mac y en WSL.)

## 3. Copiar la carpeta del proyecto
Copiá toda la carpeta `kinelab-claude/` a la PC (pendrive, Drive, o `git clone` si la subís a un repo). Adentro está el "cerebro" (CLAUDE.md + los comandos).

## 4. Cargar los alumnos
Abrí `alumnos.md` y pegá la lista **nombre → URL** de los alumnos que maneja ese kine. (La URL se copia desde Google Drive → botón derecho en la planilla → "Obtener vínculo".)

## 5. Probar
```bash
cd kinelab-claude
claude
```
Adentro de Claude, escribí:
```
/cerrar-semana Sandra Gonzalez
```
Tiene que leer la planilla, proponer el bloque semanal y preguntarte las dudas. ✅

## 6. Acceso directo para el equipo (clave para que sea fácil)
El kine NO debería escribir comandos de WSL. Creale un acceso directo en el escritorio de Windows que abra Claude ya parado en la carpeta:
- Click derecho en el escritorio → Nuevo → Acceso directo.
- Destino: `wsl.exe -e bash -lc "cd ~/kinelab-claude && claude"`
- Nombralo **"Kinelab IA"**.
- Doble click → se abre Claude listo. El kine solo escribe `/cerrar-semana <alumno>`.

## 7. (Opcional, modo completo) Que Claude escriba solo en la Sheet
Hasta acá Claude **propone** y el kine **pega** (modo asistido, anda sin nada extra). Para que Claude **escriba directo** en "Datos de las sesiones", hay que instalar un **MCP de Google Sheets** con una cuenta con permiso de edición. Esto lo dejamos para después del taller (es el paso con más setup). Tobías lo configura.

---
## ⏱️ Realidad del finde (importante)
Montar WSL + Claude + python en **7 PCs** en un fin de semana es mucho. Plan realista:
- Dejá **2-3 PCs 100% listas** antes del taller.
- El **taller a los 7 se hace sobre esas máquinas compartidas** (igual aprenden a usarlo).
- El resto de las PCs las terminás de configurar **la semana siguiente**, con calma.

Así cumplís "taller a los 7" sin depender de 7 instalaciones perfectas para el sábado.

**Regla:** todo se prueba primero en una PC con un alumno real antes de soltarlo al equipo.
