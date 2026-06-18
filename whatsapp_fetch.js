/*
 * Bridge de WhatsApp: baja los comprobantes nuevos del grupo de Kinelab.
 *
 * Qué hace:
 *  - Se conecta a WhatsApp Web con la sesión ya enlazada (LocalAuth: el QR se escanea UNA vez).
 *  - Busca el grupo cuyo nombre está en whatsapp-group.txt (ej. "Comprobantes Kinelab").
 *  - Baja las imágenes / PDF NUEVOS (desde el último que ya vimos) a la carpeta comprobantes/.
 *  - Anota cada uno en comprobantes/index.json con remitente, fecha y texto, marcado "procesado: false".
 *
 * NO interpreta ni escribe nada en planillas: solo baja y lista. Eso lo hace después el
 * comando /comprobantes (Claude lee las imágenes, te propone, confirmás, y recién ahí se escribe).
 *
 * Uso:  node whatsapp_fetch.js
 * Primera vez: muestra un QR en la terminal -> escanealo desde el WhatsApp de Tiago
 *   (Ajustes -> Dispositivos vinculados -> Vincular un dispositivo).
 *
 * Ver WHATSAPP-SETUP.md.
 */
const fs = require('fs');
const path = require('path');
const { Client, LocalAuth } = require('whatsapp-web.js');
const qrcode = require('qrcode-terminal');

const DIR = __dirname;
const OUT = path.join(DIR, 'comprobantes');
const INDEX = path.join(OUT, 'index.json');
const STATE = path.join(OUT, '.last-seen.json');
const GROUP_FILE = path.join(DIR, 'whatsapp-group.txt');

function readGroupName() {
  if (!fs.existsSync(GROUP_FILE)) {
    console.error('ERROR: falta whatsapp-group.txt con el nombre del grupo. Ver WHATSAPP-SETUP.md.');
    process.exit(2);
  }
  return fs.readFileSync(GROUP_FILE, 'utf8').trim();
}

function loadJson(p, def) {
  try { return JSON.parse(fs.readFileSync(p, 'utf8')); } catch (e) { return def; }
}

function saveJson(p, obj) {
  fs.writeFileSync(p, JSON.stringify(obj, null, 2));
}

function extFor(mimetype) {
  if (!mimetype) return 'bin';
  if (mimetype.includes('jpeg')) return 'jpg';
  if (mimetype.includes('png')) return 'png';
  if (mimetype.includes('pdf')) return 'pdf';
  if (mimetype.includes('webp')) return 'webp';
  return (mimetype.split('/')[1] || 'bin').split(';')[0];
}

async function main() {
  const groupName = readGroupName();
  if (!fs.existsSync(OUT)) fs.mkdirSync(OUT, { recursive: true });

  const client = new Client({
    authStrategy: new LocalAuth({ dataPath: path.join(DIR, '.wwebjs_auth') }),
    puppeteer: { args: ['--no-sandbox', '--disable-setuid-sandbox'] },
  });

  client.on('qr', (qr) => {
    console.log('\n== PRIMERA VEZ: escaneá este QR desde el WhatsApp de Tiago ==');
    console.log('(Ajustes -> Dispositivos vinculados -> Vincular un dispositivo)\n');
    qrcode.generate(qr, { small: true });
  });

  client.on('auth_failure', (m) => {
    console.error('ERROR de autenticación:', m);
    process.exit(1);
  });

  client.on('ready', async () => {
    try {
      const chats = await client.getChats();
      const chat = chats.find((c) => c.isGroup && c.name === groupName)
                || chats.find((c) => c.name === groupName);
      if (!chat) {
        console.error(`ERROR: no encontré el grupo "${groupName}". ¿Está bien escrito en whatsapp-group.txt y Tiago es parte del grupo?`);
        await client.destroy();
        process.exit(3);
      }

      const state = loadJson(STATE, { lastTs: 0 });
      const index = loadJson(INDEX, []);
      const known = new Set(index.map((e) => e.id));

      const messages = await chat.fetchMessages({ limit: 100 });
      let nuevos = 0;
      let maxTs = state.lastTs;

      for (const msg of messages) {
        if (msg.timestamp > maxTs) maxTs = msg.timestamp;
        if (msg.timestamp <= state.lastTs) continue;
        if (!msg.hasMedia) continue;
        if (known.has(msg.id._serialized)) continue;

        let media;
        try { media = await msg.downloadMedia(); } catch (e) { media = null; }
        if (!media || !media.data) continue;
        if (!/^image\/|application\/pdf/.test(media.mimetype || '')) continue; // solo imágenes / PDF

        let contact = null;
        try { contact = await msg.getContact(); } catch (e) { contact = null; }
        const remitente = (contact && (contact.pushname || contact.name || contact.number))
                       || msg.author || 'desconocido';

        const ext = extFor(media.mimetype);
        const safeName = String(remitente).replace(/[^a-zA-Z0-9]/g, '');
        const fname = `${msg.timestamp}_${safeName}_${msg.id._serialized.slice(-6)}.${ext}`;
        fs.writeFileSync(path.join(OUT, fname), Buffer.from(media.data, 'base64'));

        index.push({
          id: msg.id._serialized,
          archivo: fname,
          remitente,
          telefono: (contact && contact.number) || String(msg.author || '').replace(/@.*/, ''),
          fechaMsg: new Date(msg.timestamp * 1000).toISOString(),
          texto: msg.body || '',
          procesado: false,
        });
        nuevos++;
      }

      saveJson(INDEX, index);
      saveJson(STATE, { lastTs: maxTs });

      const pendientes = index.filter((e) => !e.procesado).length;
      console.log(`OK: ${nuevos} comprobante(s) nuevo(s) bajado(s) a comprobantes/. Sin procesar en total: ${pendientes}.`);
      await client.destroy();
      process.exit(0);
    } catch (e) {
      console.error('ERROR leyendo el grupo:', e && e.message ? e.message : e);
      try { await client.destroy(); } catch (_) {}
      process.exit(1);
    }
  });

  client.initialize();
}

main();
