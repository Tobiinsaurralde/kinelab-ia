"""
Bridge de Telegram: baja los comprobantes nuevos del grupo de Kinelab.

Qué hace:
 - Se conecta al bot de Telegram (token en telegram-bot.txt — lo da @BotFather, una vez).
 - Lee los mensajes NUEVOS del grupo (si telegram-group.txt existe, filtra por ese título).
 - Baja las imágenes / PDF a la carpeta comprobantes/.
 - Anota cada uno en comprobantes/index.json con remitente, fecha y texto, marcado "procesado: false".

NO interpreta ni escribe nada en planillas: solo baja y lista. Eso lo hace después el
comando /comprobantes (Claude lee las imágenes, te propone, confirmás, y recién ahí se escribe).

Ventaja sobre WhatsApp: API OFICIAL de Telegram, gratis, SIN QR y SIN riesgo de ban.
Corre on-demand (no necesita servidor prendido 24/7).

Uso:  python3 telegram_fetch.py
Requiere: requests, telegram-bot.txt. Ver TELEGRAM-SETUP.md.
"""
import os
import sys
import json
import datetime
import requests

DIR = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(DIR, "comprobantes")
INDEX = os.path.join(OUT, "index.json")
OFFSET_FILE = os.path.join(OUT, ".tg-offset.json")
TOKEN_FILE = os.path.join(DIR, "telegram-bot.txt")
GROUP_FILE = os.path.join(DIR, "telegram-group.txt")

API = "https://api.telegram.org"


def load_json(path, default):
    try:
        with open(path) as f:
            return json.load(f)
    except Exception:
        return default


def save_json(path, obj):
    with open(path, "w") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)


def read_token():
    if not os.path.exists(TOKEN_FILE):
        print("ERROR: falta telegram-bot.txt con el token del bot. Ver TELEGRAM-SETUP.md.")
        sys.exit(2)
    token = open(TOKEN_FILE).read().strip()
    if not token:
        print("ERROR: telegram-bot.txt está vacío. Pegá el token que te dio @BotFather.")
        sys.exit(2)
    return token


def read_group_filter():
    if os.path.exists(GROUP_FILE):
        name = open(GROUP_FILE).read().strip()
        return name or None
    return None


def get_updates(token, offset):
    url = f"{API}/bot{token}/getUpdates"
    params = {"timeout": 0, "allowed_updates": json.dumps(["message"])}
    if offset is not None:
        params["offset"] = offset
    r = requests.get(url, params=params, timeout=30)
    data = r.json()
    if not data.get("ok"):
        print(f"ERROR de Telegram: {data.get('description', data)}")
        sys.exit(1)
    return data["result"]


def pick_media(msg):
    """Devuelve (file_id, ext, mimetype) si el mensaje trae una imagen o PDF; si no, None."""
    if "photo" in msg and msg["photo"]:
        biggest = max(msg["photo"], key=lambda p: p.get("file_size", 0))
        return biggest["file_id"], "jpg", "image/jpeg"
    if "document" in msg:
        doc = msg["document"]
        mime = doc.get("mime_type", "")
        if mime.startswith("image/") or mime == "application/pdf":
            ext = "pdf" if mime == "application/pdf" else (mime.split("/")[1] or "bin")
            return doc["file_id"], ext, mime
    return None


def download_file(token, file_id, dest):
    info = requests.get(f"{API}/bot{token}/getFile", params={"file_id": file_id}, timeout=30).json()
    if not info.get("ok"):
        return False
    file_path = info["result"]["file_path"]
    content = requests.get(f"{API}/file/bot{token}/{file_path}", timeout=60).content
    with open(dest, "wb") as f:
        f.write(content)
    return True


def sender_name(frm):
    parts = [frm.get("first_name", ""), frm.get("last_name", "")]
    name = " ".join(p for p in parts if p).strip()
    return name or frm.get("username") or str(frm.get("id", "desconocido"))


def main():
    token = read_token()
    group_filter = read_group_filter()
    os.makedirs(OUT, exist_ok=True)

    index = load_json(INDEX, [])
    known = {e.get("id") for e in index}
    offset = load_json(OFFSET_FILE, {}).get("offset")

    nuevos = 0
    last_update_id = None

    # getUpdates entrega de a tandas; vamos avanzando el offset hasta que no quede nada.
    while True:
        updates = get_updates(token, offset)
        if not updates:
            break
        for up in updates:
            last_update_id = up["update_id"]
            offset = last_update_id + 1
            msg = up.get("message")
            if not msg:
                continue
            chat = msg.get("chat", {})
            if chat.get("type") not in ("group", "supergroup"):
                continue  # ignoramos privados / canales
            if group_filter and chat.get("title") != group_filter:
                continue  # no es el grupo de comprobantes

            media = pick_media(msg)
            if not media:
                continue
            file_id, ext, mime = media

            uid = f"tg_{chat.get('id')}_{msg.get('message_id')}"
            if uid in known:
                continue

            frm = msg.get("from", {})
            remitente = sender_name(frm)
            ts = msg.get("date", 0)
            safe = "".join(c for c in remitente if c.isalnum()) or "desconocido"
            fname = f"{ts}_{safe}_{msg.get('message_id')}.{ext}"

            if not download_file(token, file_id, os.path.join(OUT, fname)):
                continue

            index.append({
                "id": uid,
                "archivo": fname,
                "remitente": remitente,
                "telefono": frm.get("username", ""),
                "fechaMsg": datetime.datetime.utcfromtimestamp(ts).isoformat() if ts else "",
                "texto": msg.get("caption", ""),
                "procesado": False,
                "origen": "telegram",
            })
            known.add(uid)
            nuevos += 1

    save_json(INDEX, index)
    if offset is not None:
        save_json(OFFSET_FILE, {"offset": offset})

    pendientes = sum(1 for e in index if not e.get("procesado"))
    print(f"OK: {nuevos} comprobante(s) nuevo(s) bajado(s) a comprobantes/. Sin procesar en total: {pendientes}.")


if __name__ == "__main__":
    main()
