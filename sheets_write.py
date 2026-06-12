"""
Escribe un bloque semanal en la tab de datos de un alumno (modo completo).
Usa una service account (service-account.json) con permiso de edición en las planillas.

Uso:
  python3 sheets_write.py <SHEET_ID> '<filas en JSON>'

donde <filas en JSON> es una lista de filas, cada fila = [fecha, patron, peso, carga, datos]
Ej:  python3 sheets_write.py 1V6r... '[["8 al 12 de jun","Dr","30kg//12kg","3x6//3x12","Semana al 80%"],["","Tr","20kg//PC","4x5//3x6",""]]'

Requisito: service-account.json en esta carpeta + la carpeta de Drive compartida
con el email de la service account (permiso Editor). Ver WRITE-SETUP.md.
"""
import sys, json, os
import gspread

KEY = "service-account.json"

def find_data_ws(sh):
    for ws in sh.worksheets():
        t = ws.title.lower()
        if "dato" in t or "sesion" in t or "sesión" in t:
            return ws
    return None

def main():
    if not os.path.exists(KEY):
        print(f"ERROR: falta {KEY} (modo escritura no configurado). Ver WRITE-SETUP.md.")
        sys.exit(2)
    if len(sys.argv) < 3:
        print("ERROR: uso: python3 sheets_write.py <SHEET_ID> '<filas json>'")
        sys.exit(1)
    sheet_id = sys.argv[1]
    rows = json.loads(sys.argv[2])
    gc = gspread.service_account(filename=KEY)
    sh = gc.open_by_key(sheet_id)
    ws = find_data_ws(sh)
    if ws is None:
        print("ERROR: no encontré la tab de datos en esa planilla")
        sys.exit(1)
    ws.append_rows(rows, value_input_option="USER_ENTERED")
    print(f"OK: escribí {len(rows)} fila(s) en la tab '{ws.title}'")

if __name__ == "__main__":
    main()
