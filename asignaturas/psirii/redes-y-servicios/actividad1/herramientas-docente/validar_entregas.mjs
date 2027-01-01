// Ejecutar con Node 24+:
//   node validar_entregas.mjs <carpeta_entregas_aules> [--salida <carpeta>]
//
// Valida automáticamente las entregas de la Actividad 1 de PSIRII (2.º Bachillerato):
//   servidor-a1-ia-ofimatica.json, servidor-a2-ia-tecnica.json,
//   perfil-b-ofimatica.json, perfil-c-tecnico.json, informe_hardware_ia.odt/.pdf
//   (también soporta entregas comprimidas en .zip).
// Reutiliza el motor oficial de pcbuildsimulator3d compartido con Digitalización.
// Genera resultado_validacion.md (con retroalimentación para Aules y preguntas orales)
// y resultado_validacion.csv (UTF-8 BOM, separado por ';').
import { existsSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { inflateRawSync } from 'node:zlib';

const here = path.dirname(fileURLToPath(import.meta.url));
const motorDir = path.resolve(
  here,
  '..', '..', '..', '..',
  'digitalizacion', 'equipos-informaticos', 'actividad1', 'herramientas-docente', 'simulador-motor'
);

const { parseBuildFile } = await import(new URL(`file:///${path.join(motorDir, 'build-file.js').replace(/\\/g, '/')}`));
const { checkBuild, estimatePower, totalPrice } = await import(new URL(`file:///${path.join(motorDir, 'compat.js').replace(/\\/g, '/')}`));
const { powerOn } = await import(new URL(`file:///${path.join(motorDir, 'power.js').replace(/\\/g, '/')}`));
const { BY_ID } = await import(new URL(`file:///${path.join(motorDir, 'data', 'catalog.js').replace(/\\/g, '/')}`));

// ---------------------------------------------------------------------------
// Utilidades ZIP / XML / texto
// ---------------------------------------------------------------------------
function readZipEntries(buf) {
  const entries = new Map();
  let eocdOffset = -1;
  for (let i = buf.length - 22; i >= Math.max(0, buf.length - 65558); i--) {
    if (buf.readUInt32LE(i) === 0x06054b50) { eocdOffset = i; break; }
  }
  if (eocdOffset < 0) return entries;
  const total = buf.readUInt16LE(eocdOffset + 10);
  let pos = buf.readUInt32LE(eocdOffset + 16);
  for (let i = 0; i < total; i++) {
    if (pos + 46 > buf.length || buf.readUInt32LE(pos) !== 0x02014b50) break;
    const method = buf.readUInt16LE(pos + 10);
    const compSize = buf.readUInt32LE(pos + 20);
    const nameLen = buf.readUInt16LE(pos + 28);
    const extraLen = buf.readUInt16LE(pos + 30);
    const commentLen = buf.readUInt16LE(pos + 32);
    const localOffset = buf.readUInt32LE(pos + 42);
    const name = buf.subarray(pos + 46, pos + 46 + nameLen).toString('utf8');
    pos += 46 + nameLen + extraLen + commentLen;
    if (name.endsWith('/')) continue;
    if (localOffset + 30 > buf.length || buf.readUInt32LE(localOffset) !== 0x04034b50) continue;
    const lNameLen = buf.readUInt16LE(localOffset + 26);
    const lExtraLen = buf.readUInt16LE(localOffset + 28);
    const dataStart = localOffset + 30 + lNameLen + lExtraLen;
    const comp = buf.subarray(dataStart, dataStart + compSize);
    try {
      const data = method === 0 ? comp : method === 8 ? inflateRawSync(comp) : null;
      if (data) entries.set(name, data);
    } catch { /* ignorar entrada dañada */ }
  }
  return entries;
}

function stripXml(xml) {
  return xml
    .replace(/<[^>]+>/g, ' ')
    .replace(/&lt;/g, '<')
    .replace(/&gt;/g, '>')
    .replace(/&amp;/g, '&')
    .replace(/&quot;/g, '"')
    .replace(/&apos;/g, "'")
    .replace(/\s+/g, ' ')
    .trim();
}

function normalize(str) {
  return String(str || '')
    .toLowerCase()
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, ' ')
    .trim();
}

function fmtNum(n) {
  return String(Math.round(n * 100) / 100).replace('.', ',');
}

function csvEsc(val) {
  return String(val ?? '').replace(/;/g, ',').replace(/\r?\n/g, ' ').trim();
}

function compsOf(build, cat) {
  return build.items.map(i => BY_ID[i.compId]).filter(c => c && c.cat === cat);
}

function parseLanGbps(lanStr) {
  if (!lanStr) return 0;
  const m = String(lanStr).replace(',', '.').match(/([\d.]+)\s*gbps/i);
  return m ? parseFloat(m[1]) : 0;
}

function hasRaid1Info(compat) {
  return compat.issues.some(i => i.level === 'info' && /raid\s*1/i.test(i.title));
}

function isDigitalPort(port) {
  return port === 'HDMI' || port === 'DisplayPort';
}

function buildSignature(build) {
  const ids = build.items.map(i => i.compId).sort().join(',');
  return `${ids}|${build.video?.source || ''}|${build.video?.port || ''}`;
}

// ---------------------------------------------------------------------------
// Recolección de archivos (sueltos y dentro de .zip)
// ---------------------------------------------------------------------------
function collectFiles(dir) {
  const result = { jsons: [], odts: [], pdfs: [] };
  const walk = (d) => {
    for (const entry of readdirSync(d)) {
      const full = path.join(d, entry);
      const st = statSync(full);
      if (st.isDirectory()) { walk(full); continue; }
      const lower = entry.toLowerCase();
      if (lower.endsWith('.json')) {
        result.jsons.push({ name: entry, base: entry, buf: readFileSync(full) });
      } else if (lower.endsWith('.odt')) {
        result.odts.push({ name: entry, base: entry, buf: readFileSync(full) });
      } else if (lower.endsWith('.pdf')) {
        result.pdfs.push({ name: entry, base: entry, buf: readFileSync(full) });
      } else if (lower.endsWith('.zip')) {
        const z = readZipEntries(readFileSync(full));
        for (const [zName, zBuf] of z.entries()) {
          const base = path.basename(zName);
          const zl = base.toLowerCase();
          if (zl.endsWith('.json')) result.jsons.push({ name: `${entry}!${base}`, base, buf: zBuf });
          else if (zl.endsWith('.odt')) result.odts.push({ name: `${entry}!${base}`, base, buf: zBuf });
          else if (zl.endsWith('.pdf')) result.pdfs.push({ name: `${entry}!${base}`, base, buf: zBuf });
        }
      }
    }
  };
  walk(dir);
  return result;
}

// ---------------------------------------------------------------------------
// Clasificación de los 4 JSON en slots: a1, a2, b, c
// ---------------------------------------------------------------------------
function classifyJsons(parsedJsons) {
  const slots = { a1: null, a2: null, b: null, c: null };
  const slotAlerts = [];
  const used = new Set();

  const tryAssign = (slot, regex) => {
    const match = parsedJsons.find(j => !used.has(j) && regex.test(normalize(j.base)));
    if (match) { slots[slot] = match; used.add(match); }
  };

  // 1) Por nombre de archivo (prioritario)
  tryAssign('a1', /servidor a1|\ba1\b|ia ofimatica/);
  tryAssign('a2', /servidor a2|\ba2\b|ia tecnica/);
  tryAssign('b', /perfil b|\bofimatica\b/);
  tryAssign('c', /perfil c|\btecnico\b/);

  // 2) Heurística por características para nombres no estándar
  const remaining = parsedJsons.filter(j => !used.has(j));
  if (remaining.length) {
    const describe = (j) => {
      const gpu = compsOf(j.build, 'gpu')[0];
      const os = compsOf(j.build, 'os')[0];
      const rams = compsOf(j.build, 'ram');
      const ramGb = rams.reduce((a, r) => a + (r.specs?.moduleGb || 0), 0);
      const nvmeMax = Math.max(0, ...compsOf(j.build, 'storage').filter(s => s.specs?.kind === 'nvme').map(s => s.specs?.capacityGb || 0));
      const compat = checkBuild(j.build);
      return {
        j,
        vram: gpu?.specs?.vramGb || 0,
        hasGpu: !!gpu,
        isLinux: os?.specs?.family === 'Linux',
        raid1: hasRaid1Info(compat),
        ramGb,
        nvmeMax
      };
    };
    const info = remaining.map(describe);

    const pick = (slot, predicate) => {
      if (slots[slot]) return;
      const idx = info.findIndex(predicate);
      if (idx >= 0) {
        const chosen = info.splice(idx, 1)[0].j;
        slots[slot] = chosen;
        used.add(chosen);
        slotAlerts.push(`Nombre no estándar para ${slot.toUpperCase()}: se ha asignado «${chosen.name}» por sus características.`);
      }
    };

    pick('a2', d => d.isLinux && d.raid1 && d.vram >= 24);
    pick('a1', d => d.isLinux && d.raid1 && d.vram >= 12 && d.vram <= 20);
    pick('a2', d => d.vram >= 24);
    pick('a1', d => d.vram >= 12);
    pick('b', d => !d.hasGpu && d.ramGb >= 8 && d.nvmeMax <= 600);
    pick('c', d => d.ramGb >= 16 && d.nvmeMax >= 900);
    pick('b', () => true);
    pick('c', () => true);
  }

  return { slots, slotAlerts };
}

// ---------------------------------------------------------------------------
// Evaluación detallada de cada equipo
// ---------------------------------------------------------------------------
const SLOT_META = {
  a1: { label: 'Servidor A1', expectedFile: 'servidor-a1-ia-ofimatica.json', maxPrice: 2600, maxHwPrice: 2600 },
  a2: { label: 'Servidor A2', expectedFile: 'servidor-a2-ia-tecnica.json', maxPrice: 5500, maxHwPrice: 5500 },
  b:  { label: 'Perfil B',    expectedFile: 'perfil-b-ofimatica.json',       maxPrice: 1100, maxHwPrice: 950 },
  c:  { label: 'Perfil C',    expectedFile: 'perfil-c-tecnico.json',         maxPrice: 1750, maxHwPrice: 1500 }
};

function evaluateSlot(slot, entry) {
  const meta = SLOT_META[slot];
  if (!entry) {
    return {
      found: false,
      slot,
      label: meta.label,
      expectedFile: meta.expectedFile,
      reqFails: [`Falta el archivo ${meta.expectedFile}`],
      notesOk: false,
      notesLen: 0,
      price: 0
    };
  }

  const { name, base, build } = entry;
  const compat = checkBuild(build);
  const pwr = powerOn(build);
  const est = estimatePower(build);
  const price = totalPrice(build);

  const cpu = compsOf(build, 'cpu')[0] || null;
  const mb = compsOf(build, 'motherboard')[0] || null;
  const gpu = compsOf(build, 'gpu')[0] || null;
  const psu = compsOf(build, 'psu')[0] || null;
  const rams = compsOf(build, 'ram');
  const storages = compsOf(build, 'storage');
  const exps = compsOf(build, 'expansion');
  const monitor = compsOf(build, 'monitor')[0] || null;
  const os = compsOf(build, 'os')[0] || null;

  const ramGb = rams.reduce((a, r) => a + (r.specs?.moduleGb || 0), 0);
  const dualChannel = rams.length >= 2 && rams.length % 2 === 0;
  const nvmeMax = Math.max(0, ...storages.filter(s => s.specs?.kind === 'nvme').map(s => s.specs?.capacityGb || 0));
  const raid1 = hasRaid1Info(compat);
  const mbLan = parseLanGbps(mb?.specs?.lan);
  const expLan25 = exps.some(e => e.id === 'exp-lan25');
  const lanGbps = Math.max(mbLan, expLan25 ? 2.5 : 0);
  const vramGb = gpu?.specs?.vramGb || 0;
  const psuCert = psu?.specs?.efficiency || '';
  const notesText = `${build.notes?.purpose || ''} ${build.notes?.reasoning || ''} ${build.notes?.correction || ''}`.trim();
  const notesOk = (build.notes?.purpose || '').trim().length >= 15 && (build.notes?.reasoning || '').trim().length >= 30;

  const reqFails = [];
  const infoNotes = [];

  // Reglas comunes
  if (compat.errors > 0) reqFails.push(`${compat.errors} error(es) de compatibilidad`);
  if (compat.warnings > 0) reqFails.push(`${compat.warnings} aviso(s) de compatibilidad`);
  if (pwr.id !== 'ok') reqFails.push(`No arranca correctamente (${pwr.title})`);
  if (!os) reqFails.push('Sin sistema operativo instalado');
  if (!monitor || !isDigitalPort(build.video?.port)) reqFails.push('Sin monitor conectado por cable digital (HDMI/DisplayPort)');
  if (build.checks.length === 0) reqFails.push('Sin historial de comprobación (no se pulsó Comprobar antes de exportar)');
  if (!notesOk) reqFails.push('«Mis decisiones» vacío o incompleto (purpose/reasoning)');

  // Reglas específicas por perfil (imprescindibles vs. observaciones orientativas para criterio docente)
  if (slot === 'a1') {
    if (!gpu || vramGb < 12) reqFails.push(`GPU insuficiente para A1 (${vramGb} GB VRAM; mínimo 12 GB)`);
    if (gpu && build.video?.source !== 'gpu') reqFails.push('Monitor no conectado a la GPU dedicada');
    if (!dualChannel) reqFails.push(`RAM sin doble canal (${ramGb} GB, ${rams.length} mód.)`);
    else if (ramGb < 32) infoNotes.push(`RAM de ${ramGb} GB en A1 (revisar si justifica < 32 GB para Docker + IA).`);
    if (!cpu || cpu.specs.cores < 6) infoNotes.push(`CPU de ${cpu?.specs?.cores || 0} núcleos en A1 (revisar si es suficiente para Docker + IA).`);
    if (nvmeMax === 0) reqFails.push('Falta SSD NVMe para SO/contenedores/modelos');
    else if (nvmeMax < 1000) infoNotes.push(`NVMe máximo de ${nvmeMax} GB en A1 (revisar capacidad para Docker + modelos).`);
    if (!raid1) reqFails.push('Sin pareja de discos idénticos apta para RAID 1');
    if (!psu || psuCert === 'Sin certificar') reqFails.push(`Fuente no certificada 80 Plus (${psuCert || 'sin PSU'})`);
    if (os?.specs?.family !== 'Linux') reqFails.push(`SO debe ser Linux en servidor (actual: ${os?.name || 'ninguno'})`);
  } else if (slot === 'a2') {
    if (!gpu || vramGb < 24) reqFails.push(`GPU insuficiente para A2 (${vramGb} GB VRAM; mínimo 24 GB)`);
    if (gpu && build.video?.source !== 'gpu') reqFails.push('Monitor no conectado a la GPU dedicada');
    if (!dualChannel) reqFails.push(`RAM sin doble canal (${ramGb} GB, ${rams.length} mód.)`);
    else if (ramGb < 64) infoNotes.push(`RAM de ${ramGb} GB en A2 (revisar si justifica < 64 GB para Docker + RAG).`);
    if (!cpu || cpu.specs.cores < 8) infoNotes.push(`CPU de ${cpu?.specs?.cores || 0} núcleos en A2 (revisar si es suficiente para carga técnica + RAG).`);
    if (nvmeMax === 0) reqFails.push('Falta SSD NVMe para SO/contenedores/modelos');
    else if (nvmeMax < 2000) infoNotes.push(`NVMe máximo de ${nvmeMax} GB en A2 (revisar capacidad para varios modelos + RAG).`);
    if (!raid1) reqFails.push('Sin pareja de discos idénticos apta para RAID 1');
    if (!psu || psuCert === 'Sin certificar') reqFails.push(`Fuente no certificada 80 Plus (${psuCert || 'sin PSU'})`);
    else if (!/gold/i.test(psuCert)) infoNotes.push(`Fuente ${psuCert} en A2 (valorar si justifica no usar 80 PLUS Gold en 24/7).`);
    if (lanGbps < 2.5) infoNotes.push(`Ethernet de ${lanGbps || 0} Gbps en A2 (se pide red local de alta velocidad, p. ej. 2,5 Gbps).`);
    if (os?.specs?.family !== 'Linux') reqFails.push(`SO debe ser Linux en servidor (actual: ${os?.name || 'ninguno'})`);
  } else if (slot === 'b') {
    if (gpu) reqFails.push(`Incluye GPU dedicada innecesaria (${gpu.name})`);
    if (!cpu || !cpu.specs.igpu) reqFails.push('CPU sin gráfica integrada (iGPU)');
    if (ramGb < 16 || !dualChannel) reqFails.push(`RAM insuficiente o sin doble canal (${ramGb} GB, ${rams.length} mód.; mín. 16 GB)`);
    if (nvmeMax === 0 && !storages.some(s => s.specs?.kind === 'sata-ssd')) reqFails.push('Falta SSD para el sistema operativo');
    else if (nvmeMax > 0 && nvmeMax < 500) infoNotes.push(`NVMe de ${nvmeMax} GB en Perfil B (revisar capacidad).`);
    if (!psu || psuCert === 'Sin certificar') reqFails.push(`Fuente no certificada 80 Plus (${psuCert || 'sin PSU'})`);
    if (!monitor || monitor.specs.inches < 24) infoNotes.push(`Monitor de ${monitor?.specs?.inches || 0}" en Perfil B (revisar ergonomía de oficina).`);
  } else if (slot === 'c') {
    if (!cpu || cpu.specs.cores < 6) infoNotes.push(`CPU de ${cpu?.specs?.cores || 0} núcleos en Perfil C (revisar si basta para desarrollo/VMs).`);
    if (ramGb < 16 || !dualChannel) reqFails.push(`RAM insuficiente o sin doble canal (${ramGb} GB, ${rams.length} mód.; mín. 16 GB)`);
    if (nvmeMax === 0) reqFails.push('Falta SSD NVMe para desarrollo/VMs');
    else if (nvmeMax < 1000) infoNotes.push(`NVMe de ${nvmeMax} GB en Perfil C (revisar capacidad para Docker/VMs).`);
    if (!psu || psuCert === 'Sin certificar') reqFails.push(`Fuente no certificada 80 Plus (${psuCert || 'sin PSU'})`);
    if (!monitor || monitor.specs.inches < 24) infoNotes.push(`Monitor de ${monitor?.specs?.inches || 0}" en Perfil C (revisar ergonomía para programar).`);
  }

  const hwPrice = price - (os?.price || 0);
  if (slot === 'a1' || slot === 'a2') {
    if (price > meta.maxPrice) reqFails.push(`Supera el presupuesto máximo de ${meta.maxPrice} € (actual: ${price} €)`);
  } else {
    if (hwPrice > meta.maxHwPrice) reqFails.push(`Hardware + monitor (${hwPrice} €) supera el máximo de ${meta.maxHwPrice} €`);
    else if (price > meta.maxPrice) reqFails.push(`Precio total con licencia (${price} €) supera el máximo de ${meta.maxPrice} €`);
  }
  if (base !== meta.expectedFile) infoNotes.push(`Archivo renombrado como «${base}» (esperado: ${meta.expectedFile}).`);

  return {
    found: true,
    slot,
    label: meta.label,
    fileName: name,
    price,
    compat,
    pwr,
    est,
    cpu, mb, gpu, psu, monitor, os,
    ramGb,
    ramType: rams[0]?.specs?.memType || '',
    dualChannel,
    nvmeMax,
    raid1,
    lanGbps,
    vramGb,
    psuCert,
    checksCount: build.checks.length,
    notesOk,
    notesLen: notesText.length,
    notes: build.notes,
    signature: buildSignature(build),
    reqFails,
    infoNotes
  };
}

function suggestOralQuestions(slots) {
  const qs = [];
  if (slots.a2?.found && slots.a2.gpu) {
    const g = slots.a2.gpu;
    if (g.specs.videoPorts?.length === 1 && g.specs.videoPorts[0] === 'DisplayPort') {
      qs.push(`En el Servidor A2 elegiste ${g.name} (solo salida DisplayPort): ¿qué pasaría si conectaras un monitor solo HDMI sin adaptador?`);
    } else {
      qs.push(`En el Servidor A2 elegiste ${g.name} (${g.specs.vramGb} GB VRAM, ${g.specs.tdp} W TDP): ¿cómo justifica esa VRAM el tamaño y KV Cache de tu modelo técnico?`);
    }
  }
  if (slots.a1?.found && slots.a1.psu && slots.a1.est) {
    qs.push(`En el Servidor A1 (${slots.a1.ramType || 'RAM'}, consumo pico estimado ${slots.a1.est.total} W, fuente ${slots.a1.psu.specs.watts} W ${slots.a1.psuCert}): ¿por qué usaste potencia media y no los ${slots.a1.psu.specs.watts} W de la fuente en el cálculo eléctrico?`);
  }
  if (slots.b?.found && slots.b.os) {
    qs.push(`En el Perfil B elegiste ${slots.b.os.name} (${slots.b.os.price} €): ¿cuánto cambiaría el presupuesto total de los 6 puestos si usaras Windows 11 Pro OEM frente a Retail?`);
  } else if (slots.c?.found && slots.c.monitor?.specs?.inches === 27) {
    qs.push(`En el Perfil C pusiste monitor de 27" (solo DisplayPort): ¿qué cable elegiste y a qué componente lo conectaste?`);
  }
  return qs.slice(0, 3);
}

// ---------------------------------------------------------------------------
// Ejecución principal
// ---------------------------------------------------------------------------
const args = process.argv.slice(2);
const getArg = (flag, fallback) => {
  const i = args.indexOf(flag);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
};

const entregasDir = args.find((a, idx) => !a.startsWith('--') && !['--salida'].includes(args[idx - 1]));
if (!entregasDir) {
  console.error('Uso: node validar_entregas.mjs <carpeta_entregas_aules> [--salida <carpeta>]');
  process.exit(2);
}
if (!existsSync(entregasDir)) {
  console.error('No existe la carpeta de entregas: ' + entregasDir);
  process.exit(1);
}

const salidaDir = path.resolve(getArg('--salida', entregasDir));
mkdirSync(salidaDir, { recursive: true });

const entregasDirAbs = path.resolve(entregasDir);
const studentDirs = readdirSync(entregasDirAbs)
  .map(name => ({ name, full: path.join(entregasDirAbs, name) }))
  .filter(d => statSync(d.full).isDirectory() && path.resolve(d.full) !== salidaDir)
  .sort((a, b) => a.name.localeCompare(b.name, 'es'));

const reports = [];
const sigIndex = { a1: new Map(), a2: new Map(), b: new Map(), c: new Map() };
const notesIndex = new Map();
const odtIndex = new Map();

for (const sd of studentDirs) {
  const files = collectFiles(sd.full);
  const parsedJsons = [];
  const parseErrors = [];

  for (const jf of files.jsons) {
    try {
      const build = parseBuildFile(jf.buf.toString('utf8'));
      parsedJsons.push({ name: jf.name, base: jf.base, build });
    } catch (e) {
      parseErrors.push(`${jf.name}: ${e.message}`);
    }
  }

  const { slots: rawSlots, slotAlerts } = classifyJsons(parsedJsons);
  const ev = {
    a1: evaluateSlot('a1', rawSlots.a1),
    a2: evaluateSlot('a2', rawSlots.a2),
    b:  evaluateSlot('b',  rawSlots.b),
    c:  evaluateSlot('c',  rawSlots.c)
  };

  // Extraer texto del .odt
  let odtText = '';
  for (const o of files.odts) {
    const z = readZipEntries(o.buf);
    if (z.has('content.xml')) odtText += ' ' + stripXml(z.get('content.xml').toString('utf8'));
  }
  const odtNorm = normalize(odtText);
  const odtWords = odtText ? odtText.split(/\s+/).filter(Boolean).length : 0;

  // Índices anti-copia
  for (const k of ['a1', 'a2', 'b', 'c']) {
    if (ev[k].found) {
      const list = sigIndex[k].get(ev[k].signature) || [];
      list.push(sd.name);
      sigIndex[k].set(ev[k].signature, list);

      const nReason = normalize(ev[k].notes?.reasoning || '');
      if (nReason.length >= 45) {
        const owners = notesIndex.get(nReason) || [];
        owners.push(`${sd.name} (${k.toUpperCase()})`);
        notesIndex.set(nReason, owners);
      }
    }
  }
  if (odtWords >= 100) {
    const owners = odtIndex.get(odtNorm) || [];
    owners.push(sd.name);
    odtIndex.set(odtNorm, owners);
  }

  // Presupuestos totales calculados desde los JSON
  const op1 = (ev.a1.found ? ev.a1.price : 0) + 4 * (ev.b.found ? ev.b.price : 0) + 2 * (ev.c.found ? ev.c.price : 0);
  const op2 = (ev.a2.found ? ev.a2.price : 0) + 4 * (ev.b.found ? ev.b.price : 0) + 2 * (ev.c.found ? ev.c.price : 0);

  // --- Puntuación orientativa según rúbrica reequilibrada (2+3+2+2+1 = 10) ---
  // C1* (máx. 2): Modelos de IA local y cálculo de VRAM (orientativo, REVISIÓN MANUAL)
  const hasVram = /(vram|kv\s*cache|kvcache)/.test(odtNorm);
  const hasQuant = /(gguf|q4_k_m|q4km|q5_k_m|q5km|cuantiz)/.test(odtNorm);
  const hasSource = /(ollama|hugging\s*face|huggingface|artificial\s*analysis|leaderboard)/.test(odtNorm);
  const hasAlt = /(descart|alternativ|frente a)/.test(odtNorm);
  let c1 = 0;
  if (hasVram && hasQuant && hasSource && hasAlt && odtWords >= 200) c1 = 2;
  else if (hasVram && (hasQuant || hasSource)) c1 = 1;
  else if (hasVram || hasQuant || hasSource) c1 = 0.5;

  // C2 (máx. 3): Servidores A1 y A2 (automático)
  const evalServerScore = (s) => {
    if (!s.found) return 0;
    const hardFails = s.reqFails.filter(f => !/Mis decisiones|historial|aviso\(s\)/.test(f));
    const fatal = s.compat.errors > 0 || s.pwr.id !== 'ok' || s.vramGb < (s.slot === 'a2' ? 24 : 12);
    if (fatal) return 0;
    if (s.reqFails.length === 0) return 1.5;
    if (hardFails.length <= 2) return 1;
    return 0.5;
  };
  const sA1 = evalServerScore(ev.a1);
  const sA2 = evalServerScore(ev.a2);
  let c2 = 0;
  if (sA1 === 1.5 && sA2 === 1.5) c2 = 3;
  else if (ev.a1.found && ev.a2.found && sA1 >= 1 && sA2 >= 1) c2 = 2;
  else if (sA1 > 0 || sA2 > 0) c2 = 1;

  // C3 (máx. 2): Puestos de trabajo B y C y presupuestos (automático)
  const evalClientScore = (s) => {
    if (!s.found) return 0;
    if (s.compat.errors > 0 || s.pwr.id !== 'ok') return 0;
    if (s.reqFails.length === 0) return 1;
    if (s.reqFails.length <= 2) return 0.5;
    return 0.25;
  };
  const sB = evalClientScore(ev.b);
  const sC = evalClientScore(ev.c);
  let c3 = 0;
  if (sB === 1 && sC === 1) c3 = 2;
  else if (ev.b.found && ev.c.found && sB >= 0.5 && sC >= 0.5) c3 = 1;
  else if (sB > 0 || sC > 0) c3 = 0.5;

  // C4* (máx. 1,5): Licencias de SO, eficiencia energética y sostenibilidad (orientativo, REVISIÓN MANUAL)
  const hasLic = /(oem|retail|licencia)/.test(odtNorm) && /linux/.test(odtNorm);
  const hasEff = /(keep alive|keepalive|80 plus|suspensi|apagado)/.test(odtNorm);
  const hasSust = /(ampliab|raee|borrado seguro|punto limpio)/.test(odtNorm);
  let c4 = 0;
  if (hasLic && hasEff && hasSust) c4 = 1.5;
  else if ((hasLic && hasEff) || (hasLic && hasSust) || (hasEff && hasSust)) c4 = 1;
  else if (hasLic || hasEff || hasSust) c4 = 0.5;

  // C5* (máx. 1,5): Contraste con mercado real, informe técnico (.odt y .pdf) y visión de conjunto (orientativo, REVISIÓN MANUAL)
  const hasOdt = files.odts.length > 0;
  const hasPdf = files.pdfs.length > 0;
  const allFound = ev.a1.found && ev.a2.found && ev.b.found && ev.c.found;
  const allChecks = allFound && ev.a1.checksCount > 0 && ev.a2.checksCount > 0 && ev.b.checksCount > 0 && ev.c.checksCount > 0;
  const hasVision = /(docker|open webui|openwebui|multi gpu|multigpu|memoria unificada)/.test(odtNorm);
  const hasMarket = /(pccomponentes|coolmod|ldlc|neobyte|pcpartpicker|tienda real|mercado real|descatalogad|desviacion)/.test(odtNorm);
  let c5 = 0;
  if (hasOdt && hasPdf && allChecks && hasVision && hasMarket && odtWords >= 250) c5 = 1.5;
  else if (hasOdt && hasPdf && allFound && (hasVision || hasMarket)) c5 = 1;
  else if (hasOdt || hasPdf || allFound) c5 = 0.5;

  const partialTotal = Math.round((c1 + c2 + c3 + c4 + c5) * 100) / 100;
  const alerts = [...parseErrors, ...slotAlerts];
  const needsReview = parseErrors.length > 0 || !hasOdt || !hasPdf || !allFound;

  // Retroalimentación en segunda persona para Aules
  const fb = [];
  for (const k of ['a1', 'a2', 'b', 'c']) {
    const s = ev[k];
    if (!s.found) { fb.push(`Falta ${s.label} (${s.expectedFile}).`); continue; }
    if (s.reqFails.length === 0) fb.push(`${s.label}: correcto (${s.price} €, 0 errores, 0 avisos, arranca).`);
    else fb.push(`${s.label} (${s.price} €): revisa ${s.reqFails.join(', ')}.`);
  }
  const missingDoc = [];
  if (!hasOdt) missingDoc.push('informe_hardware_ia.odt');
  if (!hasPdf) missingDoc.push('informe_hardware_ia.pdf');
  if (missingDoc.length) fb.push(`Documentación pendiente: ${missingDoc.join(', ')}.`);
  if (!hasVram || !hasQuant || !hasAlt) fb.push('Revisa en el informe la documentación completa de modelos IA (VRAM/KV Cache, cuantización GGUF y alternativa descartada).');
  if (!hasLic || !hasEff || !hasSust) fb.push('Revisa en el informe la comparativa de licencias OEM/Retail/Linux (×6 puestos) y las 3 medidas aplicadas a tus equipos (eficiencia 80 Plus/keep_alive/suspensión, ampliabilidad y borrado seguro/RAEE).');
  if (!hasMarket) fb.push('Revisa en el informe el apartado 6 de contraste con mercado real del servidor recomendado (tabla con precios con IVA y fecha, enlaces, captura del carrito/configurador y sustitutos compatibles).');

  reports.push({
    alumno: sd.name,
    ev,
    hasOdt,
    hasPdf,
    odtWords,
    op1,
    op2,
    c1, c2, c3, c4, c5,
    partialTotal,
    alerts,
    needsReview,
    oral: suggestOralQuestions(ev),
    feedback: fb.join(' ')
  });
}

// ---------------------------------------------------------------------------
// Detección de copias entre alumnos
// ---------------------------------------------------------------------------
const pairMatches = new Map(); // "A||B" -> ['A1', 'B', ...]
for (const k of ['a1', 'a2', 'b', 'c']) {
  for (const owners of sigIndex[k].values()) {
    const uniq = [...new Set(owners)];
    if (uniq.length < 2) continue;
    for (let i = 0; i < uniq.length; i++) {
      for (let j = i + 1; j < uniq.length; j++) {
        const key = `${uniq[i]}||${uniq[j]}`;
        const list = pairMatches.get(key) || [];
        list.push(k.toUpperCase());
        pairMatches.set(key, list);
      }
    }
    if (k === 'a1' || k === 'a2') {
      for (const r of reports) {
        if (uniq.includes(r.alumno)) {
          const others = uniq.filter(o => o !== r.alumno).join(', ');
          r.alerts.push(`⚠️ Montaje idéntico en ${k.toUpperCase()} detectado con: ${others}.`);
          r.needsReview = true;
        }
      }
    }
  }
}
for (const [key, slots] of pairMatches.entries()) {
  if (slots.length >= 2) {
    const [a, b] = key.split('||');
    for (const r of reports) {
      if (r.alumno === a || r.alumno === b) {
        const other = r.alumno === a ? b : a;
        const msg = `⚠️ Coincidencia exacta en ${slots.length} equipos (${slots.join(', ')}) con: ${other}.`;
        if (!r.alerts.includes(msg)) r.alerts.push(msg);
        r.needsReview = true;
      }
    }
  }
}
for (const owners of notesIndex.values()) {
  const uniqAlumnos = [...new Set(owners.map(o => o.replace(/ \([A-Z0-9]+\)$/, '')))];
  if (uniqAlumnos.length >= 2) {
    for (const r of reports) {
      if (uniqAlumnos.includes(r.alumno)) {
        r.alerts.push(`⚠️ Texto idéntico en «Mis decisiones» detectado entre: ${owners.join(' y ')}.`);
        r.needsReview = true;
      }
    }
  }
}
for (const owners of odtIndex.values()) {
  const uniq = [...new Set(owners)];
  if (uniq.length >= 2) {
    for (const r of reports) {
      if (uniq.includes(r.alumno)) {
        r.alerts.push(`⚠️ Texto .odt idéntico detectado con: ${uniq.filter(o => o !== r.alumno).join(', ')}.`);
        r.needsReview = true;
      }
    }
  }
}

// ---------------------------------------------------------------------------
// Generar resultado_validacion.md y resultado_validacion.csv
// ---------------------------------------------------------------------------
const md = [
  '# Resultado de validación — Actividad 1 PSIRII (Simulador 3D + IA local)',
  '',
  `- **Entregas analizadas:** ${reports.length}`,
  `- **Fecha:** ${new Date().toISOString().slice(0, 10)}`,
  '',
  '> **Nota:** **C2 (Servidores A1 y A2, /3)** y **C3 (Puestos B y C, /2)** se evalúan automáticamente con el motor oficial de `pcbuildsimulator3d`. **C1* (IA/VRAM, /2)**, **C4* (Licencias/sost., /1,5)** y **C5* (Mercado real e informe, /1,5)** son pre-evaluaciones orientativas a partir del `.odt` para revisión manual. **C6 (Entrega en plazo, 0/-2)** se ajusta en el CSV si procede.',
  '',
  '| Alumno | C1* (/2) | C2 (/3) | C3 (/2) | C4* (/1,5) | C5* (/1,5) | Total (/10) | Opción 1 (A1) | Opción 2 (A2) | Estado |',
  '| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |',
  ...reports.map(r => `| ${r.alumno} | ${fmtNum(r.c1)} | ${fmtNum(r.c2)} | ${fmtNum(r.c3)} | ${fmtNum(r.c4)} | ${fmtNum(r.c5)} | **${fmtNum(r.partialTotal)}** | ${r.op1} € | ${r.op2} € | ${r.needsReview ? 'REVISIÓN MANUAL' : 'OK'} |`),
  ''
];

for (const r of reports) {
  md.push('---', '', `## ${r.alumno}${r.needsReview ? ' — `REVISIÓN MANUAL`' : ''}`, '');
  md.push(`- **Archivos:** A1=${r.ev.a1.found ? '✔' : '✖'}, A2=${r.ev.a2.found ? '✔' : '✖'}, B=${r.ev.b.found ? '✔' : '✖'}, C=${r.ev.c.found ? '✔' : '✖'}, ODT=${r.hasOdt ? `✔ (${r.odtWords} palabras)` : '✖'}, PDF=${r.hasPdf ? '✔' : '✖'}`);
  md.push(`- **Puntuación orientativa:** **${fmtNum(r.partialTotal)} / 10** (C1*=${fmtNum(r.c1)}, C2=${fmtNum(r.c2)}, C3=${fmtNum(r.c3)}, C4*=${fmtNum(r.c4)}, C5*=${fmtNum(r.c5)}, C6 plazo=0)`);
  md.push(`- **Presupuestos oficina (calculados desde JSON):** Opción 1 (A1+4B+2C) = **${r.op1} €** · Opción 2 (A2+4B+2C) = **${r.op2} €**`);
  md.push('');
  for (const k of ['a1', 'a2', 'b', 'c']) {
    const s = r.ev[k];
    if (!s.found) { md.push(`- **${s.label}:** ✖ No encontrado (${s.expectedFile})`); continue; }
    const specs = [
      `${s.price} €`,
      s.gpu ? `GPU ${s.vramGb} GB` : 'iGPU',
      `${s.ramGb} GB ${s.ramType}${s.dualChannel ? ' DC' : ''}`,
      s.nvmeMax ? `NVMe ${s.nvmeMax} GB` : 'sin NVMe',
      (k === 'a1' || k === 'a2') ? (s.raid1 ? 'RAID 1 ✔' : 'RAID 1 ✖') : null,
      s.lanGbps ? `LAN ${s.lanGbps}G` : null,
      s.os ? s.os.name : 'sin SO',
      `checks=${s.checksCount}`
    ].filter(Boolean).join(' · ');
    md.push(`- **${s.label}** (\`${s.fileName}\`): ${specs}`);
    if (s.reqFails.length) md.push(`  - ❌ Fallos: ${s.reqFails.join(' · ')}`);
    for (const note of s.infoNotes) md.push(`  - ℹ️ ${note}`);
  }
  if (r.alerts.length) {
    md.push('', '**Alertas:**');
    for (const a of r.alerts) md.push(`- ${a}`);
  }
  if (r.oral.length) {
    md.push('', '**Preguntas sugeridas de comprobación en aula:**');
    for (const q of r.oral) md.push(`- ${q}`);
  }
  md.push('', '**Retroalimentación para Aules:**', '', `> ${r.feedback}`, '');
}

const csvHeader = 'alumno;c1_ia_vram_orient_2;c2_servidores_3;c3_puestos_2;c4_licencias_sost_orient_1_5;c5_mercado_informe_orient_1_5;c6_plazo_0;nota_orientativa_10;opcion1_eur;opcion2_eur;a1_eur;a2_eur;b_eur;c_eur;revision_manual;alertas;retroalimentacion_aules';
const csvRows = reports.map(r => [
  csvEsc(r.alumno),
  fmtNum(r.c1),
  fmtNum(r.c2),
  fmtNum(r.c3),
  fmtNum(r.c4),
  fmtNum(r.c5),
  '0',
  fmtNum(r.partialTotal),
  r.op1,
  r.op2,
  r.ev.a1.price,
  r.ev.a2.price,
  r.ev.b.price,
  r.ev.c.price,
  r.needsReview ? 'SI' : 'NO',
  csvEsc(r.alerts.join(' | ')),
  csvEsc(r.feedback)
].join(';'));

const mdOut = path.join(salidaDir, 'resultado_validacion.md');
const csvOut = path.join(salidaDir, 'resultado_validacion.csv');
writeFileSync(mdOut, md.join('\n') + '\n', 'utf8');
writeFileSync(csvOut, '\uFEFF' + [csvHeader, ...csvRows].join('\n') + '\n', 'utf8');

console.log(`✔ Validación PSIRII completada: ${reports.length} entregas.`);
console.log(`  - Informe Markdown: ${mdOut}`);
console.log(`  - Hoja CSV (Calc):  ${csvOut}`);
