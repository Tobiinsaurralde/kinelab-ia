"""
Escribe filas de comprobantes de pago en la planilla de comprobantes de Kinelab (modo completo).

Uso:
  python3 comprobantes_write.py '<filas en JSON>'

donde <filas en JSON> es una lista de filas, cada fila =
  [fecha_pago, de, para, monto, motivo, nro_operacion, enviado_por, registrado]
Ej:  python3 comprobantes_write.py '[["13 jun 2026 23:09","Tobias Agustin Insaurralde","Mariano Billordo","600","Varios","164044683540","Mariano","18 jun 2026"]]'

El ID de la planilla se lee de comprobantes-sheet.txt (local, NO se sube al repo).
Escribe en la tab "Comprobantes" (la crea con encabezados si no existe).
Requiere service-account.json (el mismo del modo escritura). Ver TELEGRAM-SETUP.md / WRITE-SETUP.md.
"""
import sys, json, os
import gspread

KEY = "service-account.json"
SHEET_FILE = "comprobantes-sheet.txt"
TAB = "Comprobantes"
HEADER = ["Fecha del pago", "De", "Para", "Monto", "Motivo", "N° de operación", "Enviado por", "Registrado"]

def main():
    if not os.path.exists(KEY):
        print(f"ERROR: falta {KEY} (modo escritura no configurado). Ver WRITE-SETUP.md.")
        sys.exit(2)
    if not os.path.exists(SHEET_FILE):
        print(f"ERROR: falta {SHEET_FILE} con el ID de la planilla de comprobantes. Ver TELEGRAM-SETUP.md.")
        sys.exit(2)
    if len(sys.argv) < 2:
        print("ERROR: uso: python3 comprobantes_write.py '<filas json>'")
        sys.exit(1)

    sheet_id = open(SHEET_FILE).read().strip()
    rows = json.loads(sys.argv[1])

    gc = gspread.service_account(filename=KEY)
    sh = gc.open_by_key(sheet_id)
    try:
        ws = sh.worksheet(TAB)
    except gspread.WorksheetNotFound:
        ws = sh.add_worksheet(title=TAB, rows=1000, cols=len(HEADER))
        ws.append_row(HEADER, value_input_option="USER_ENTERED")

    ws.append_rows(rows, value_input_option="USER_ENTERED")
    print(f"OK: escribí {len(rows)} comprobante(s) en la tab '{TAB}'.")

if __name__ == "__main__":
    main()
