// Ejecutar con Node 24+:
//   node validar_entregas.mjs <carpeta_entregas_aules> [--asignaciones asignaciones_privadas.csv] [--salida <carpeta>]
//
// Valida automáticamente las entregas de la Actividad 1 (montaje_final.json, averia_reparada.json,
// informe .odt/.pdf, también dentro de archivos .zip) usando el motor oficial de pcbuildsimulator3d.
// Genera resultado_validacion.md (con retroalimentación lista para Aules y 2 preguntas orales por alumno)
// y resultado_validacion.csv (compatible con LibreOffice Calc / Excel, separado por ';').
import { existsSync, mkdirSync, readdirSync, readFileSync, statSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { inflateRawSync } from 'node:zlib';
import { parseBuildFile } from './simulador-motor/build-file.js';
import { parseChallengeFile, evaluate, validateChallenge } from './simulador-motor/challenge.js';
import { checkBuild, totalPrice } from './simulador-motor/compat.js';
import { powerOn } from './simulador-motor/power.js';
import { BY_ID } from './simulador-motor/data/catalog.js';

const here = path.dirname(fileURLToPath(import.meta.url));
const retosDir = path.join(here, '..', 'retos');

// ---------------------------------------------------------------------------
// Lector ZIP minimalista en Node puro (soporta STORED=0 y DEFLATE=8)
// Sirve tanto para entregas comprimidas (.zip) como para leer XML dentro de .odt.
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
  return xml.replace(/<[^>]+>/g, ' ').replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&amp;/g, '&').replace(/&quot;/g, '"').replace(/&apos;/g, "'").replace(/\s+/g, ' ').trim();
}

function normalize(str) {
  return String(str || '').toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
}

function fmtNum(n) {
  return String(n).replace('.', ',');
}

function csvEsc(val) {
  return String(val ?? '').replace(/;/g, ',').replace(/\r?\n/g, ' ').trim();
}

// ---------------------------------------------------------------------------
// Cargar retos oficiales y tabla opcional de asignaciones privadas
// ---------------------------------------------------------------------------
const officialChallenges = new Map();
for (const f of readdirSync(retosDir)) {
  if (!f.endsWith('.json')) continue;
  const code = path.basename(f, '.json');
  officialChallenges.set(code, parseChallengeFile(readFileSync(path.join(retosDir, f), 'utf8')));
}

function loadAssignments(csvFile) {
  if (!csvFile || !existsSync(csvFile)) return [];
  const lines = readFileSync(csvFile, 'utf8').replace(/^\uFEFF/, '').split(/\r?\n/).filter(l => l.trim());
  if (lines.length < 2) return [];
  const delim = lines[0].includes(';') ? ';' : ',';
  const hdr = lines[0].split(delim).map(h => normalize(h));
  const get = (cols, name) => {
    const idx = hdr.indexOf(name);
    return idx >= 0 ? (cols[idx] || '').trim() : '';
  };
  return lines.slice(1).map(l => {
    const c = l.split(delim);
    return {
      grupo: get(c, 'grupo'),
      nia: get(c, 'nia'),
      nombre: get(c, 'nombre'),
      nivel: get(c, 'nivel'),
      montaje: get(c, 'montaje'),
      averia: get(c, 'averia')
    };
  });
}

function matchAssignment(folderName, assignments) {
  if (!assignments.length) return null;
  const normFolder = normalize(folderName);
  // 1) Coincidencia por NIA en el nombre de carpeta
  for (const a of assignments) {
    if (a.nia && normFolder.includes(normalize(a.nia))) return a;
  }
  // 2) Coincidencia por todas las palabras del nombre
  for (const a of assignments) {
    if (!a.nombre) continue;
    const words = normalize(a.nombre).split(' ').filter(w => w.length >= 2);
    if (words.length >= 2 && words.every(w => normFolder.includes(w))) return a;
  }
  return null;
}

// Compara el objeto challenge entregado con el oficial (ignora campo opcional student)
function canonicalChallenge(c) {
  return JSON.stringify({
    code: c.code || '',
    title: c.title,
    level: c.level ?? null,
    brief: c.brief,
    start: c.start || null,
    requirements: c.requirements
  });
}

function suggestOralQuestions(build, isAveria) {
  const comps = build.items.map(i => BY_ID[i.compId]).filter(Boolean);
  const cpu = comps.find(c => c.cat === 'cpu');
  const mb = comps.find(c => c.cat === 'motherboard');
  const gpu = comps.find(c => c.cat === 'gpu');
  const psu = comps.find(c => c.cat === 'psu');
  const box = comps.find(c => c.cat === 'case');
  const monitor = comps.find(c => c.cat === 'monitor');
  const os = comps.find(c => c.cat === 'os');
  const qs = [];

  if (isAveria) {
    qs.push('¿Qué síntoma viste al pulsar Encender antes de abrir la comprobación y qué dos hipótesis descartaste?');
    qs.push('¿Por qué cambiaste esa pieza concreta y pudiste conservar el resto del ordenador?');
    return qs;
  }

  if (cpu && !cpu.specs.igpu) {
    qs.push(`Tu CPU (${cpu.name}) no tiene gráfica integrada: ¿qué pasaría si conectaras el monitor ${monitor?.name || ''} a la placa base?`);
  } else if (gpu) {
    qs.push(`Has incluido una tarjeta gráfica dedicada (${gpu.name}): ¿dónde conectas el cable del monitor y qué ocurriría si la quitaras?`);
  } else if (mb && monitor) {
    qs.push(`¿Qué dos características comprobaste para conectar ${monitor.name} a ${mb.name} sin tarjeta gráfica ni adaptadores?`);
  }

  if (box?.specs.formFactors?.length === 1 && box.specs.formFactors[0] === 'MiniITX') {
    qs.push(`Elegiste una caja Mini-ITX (${box.name}): ¿qué pasaría si cambiaras la fuente SFX por una ATX?`);
  } else if (os) {
    qs.push(`Elegiste ${os.name}: ¿qué ventajas o inconvenientes tendría frente a cambiar entre Linux y Windows 11 OEM/Retail?`);
  } else if (psu) {
    qs.push(`Tu fuente es de ${psu.specs.watts} W (${psu.specs.efficiency}): ¿por qué no conviene elegir una de potencia justa al consumo estimado?`);
  }
  return qs.slice(0, 2);
}

function collectFiles(dir) {
  const result = { jsons: [], odts: [], pdfs: [] };
  const walk = (d) => {
    for (const entry of readdirSync(d)) {
      const full = path.join(d, entry);
      const st = statSync(full);
      if (st.isDirectory()) { walk(full); continue; }
      const lower = entry.toLowerCase();
      if (lower.endsWith('.json')) {
        result.jsons.push({ name: entry, buf: readFileSync(full) });
      } else if (lower.endsWith('.odt')) {
        result.odts.push({ name: entry, buf: readFileSync(full) });
      } else if (lower.endsWith('.pdf')) {
        result.pdfs.push({ name: entry, buf: readFileSync(full) });
      } else if (lower.endsWith('.zip')) {
        const z = readZipEntries(readFileSync(full));
        for (const [zName, zBuf] of z.entries()) {
          const base = path.basename(zName);
          const zl = base.toLowerCase();
          if (zl.endsWith('.json')) result.jsons.push({ name: `${entry}!${base}`, buf: zBuf });
          else if (zl.endsWith('.odt')) result.odts.push({ name: `${entry}!${base}`, buf: zBuf });
          else if (zl.endsWith('.pdf')) result.pdfs.push({ name: `${entry}!${base}`, buf: zBuf });
        }
      }
    }
  };
  walk(dir);
  return result;
}

function evaluateBuildSlot(label, entry, expectedCode, isAveria) {
  if (!entry) return { found: false, label, alerts: [`No se encontró archivo JSON de ${label}.`] };
  const { name, build } = entry;
  const alerts = [];
  let official = null;
  let integrityOk = true;

  const embeddedCode = build.challenge?.code || '';
  const targetCode = expectedCode || embeddedCode;
  if (targetCode && officialChallenges.has(targetCode)) {
    official = officialChallenges.get(targetCode);
  }

  if (expectedCode && embeddedCode && embeddedCode !== expectedCode) {
    integrityOk = false;
    alerts.push(`Entregó el reto ${embeddedCode}, pero tenía asignado ${expectedCode}.`);
  }

  if (official && build.challenge) {
    if (canonicalChallenge(build.challenge) !== canonicalChallenge(official)) {
      integrityOk = false;
      alerts.push(`⚠️ RETO MODIFICADO: el enunciado o requisitos incrustados no coinciden con ${official.code} oficial. Se evalúa contra el reto oficial.`);
    }
  } else if (!official) {
    alerts.push(`No se pudo contrastar con un reto oficial${embeddedCode ? ` (${embeddedCode})` : ''}.`);
  }

  const evalChallenge = official || (build.challenge ? validateChallenge(build.challenge) : null);
  const compat = checkBuild(build);
  const pwr = powerOn(build);
  const price = totalPrice(build);
  const reqResults = evalChallenge ? evaluate(evalChallenge, build) : [];
  const metCount = reqResults.filter(r => r.ok).length;
  const failedReqs = reqResults.filter(r => !r.ok);

  return {
    found: true,
    label,
    fileName: name,
    code: official?.code || embeddedCode || '(sin código)',
    title: evalChallenge?.title || '(sin reto)',
    integrityOk,
    price,
    compat,
    pwr,
    reqResults,
    metCount,
    totalReqs: reqResults.length,
    failedReqs,
    notes: build.notes,
    checksCount: build.checks.length,
    oral: suggestOralQuestions(build, isAveria),
    alerts
  };
}

// ---------------------------------------------------------------------------
// Ejecución principal
// ---------------------------------------------------------------------------
const args = process.argv.slice(2);
const getArg = (flag, fallback) => {
  const i = args.indexOf(flag);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
};

const entregasDir = args.find(a => !a.startsWith('--') && !['--asignaciones', '--salida'].includes(args[args.indexOf(a) - 1]));
if (!entregasDir) {
  console.error('Uso: node validar_entregas.mjs <carpeta_entregas_aules> [--asignaciones asignaciones_privadas.csv] [--salida <carpeta>]');
  process.exit(2);
}

const asignacionesPath = getArg('--asignaciones', path.join(here, 'asignaciones_privadas.csv'));
const salidaDir = path.resolve(getArg('--salida', entregasDir));
const assignments = loadAssignments(asignacionesPath);

if (!existsSync(entregasDir)) {
  console.error('No existe la carpeta de entregas: ' + entregasDir);
  process.exit(1);
}
mkdirSync(salidaDir, { recursive: true });

const studentDirs = readdirSync(entregasDir)
  .map(name => ({ name, full: path.join(entregasDir, name) }))
  .filter(d => statSync(d.full).isDirectory())
  .sort((a, b) => a.name.localeCompare(b.name, 'es'));

const reports = [];
const notesIndex = []; // para detectar copias literales entre alumnos

for (const sd of studentDirs) {
  const files = collectFiles(sd.full);
  const assign = matchAssignment(sd.name, assignments);
  const parsedJsons = [];
  const parseErrors = [];

  for (const jf of files.jsons) {
    try {
      const build = parseBuildFile(jf.buf.toString('utf8'));
      parsedJsons.push({ name: jf.name, build });
    } catch (e) {
      parseErrors.push(`${jf.name}: ${e.message}`);
    }
  }

  // Separar montaje (sin start) y avería (con start)
  let montajeEntry = parsedJsons.find(j => j.build.challenge && !j.build.challenge.start) || null;
  let averiaEntry = parsedJsons.find(j => j.build.challenge && j.build.challenge.start) || null;
  if (!montajeEntry) montajeEntry = parsedJsons.find(j => !j.build.challenge && /montaje|reto/i.test(j.name)) || parsedJsons.find(j => j !== averiaEntry) || null;
  if (!averiaEntry) averiaEntry = parsedJsons.find(j => j !== montajeEntry && /averia|repara/i.test(j.name)) || null;

  const evM = evaluateBuildSlot('montaje', montajeEntry, assign?.montaje || null, false);
  const evA = evaluateBuildSlot('averia', averiaEntry, assign?.averia || null, true);

  // Inspeccionar .odt (texto para comprobar justificación y menciones clave)
  let odtText = '';
  let odtMeta = '';
  for (const o of files.odts) {
    const z = readZipEntries(o.buf);
    if (z.has('content.xml')) odtText += ' ' + stripXml(z.get('content.xml').toString('utf8'));
    if (z.has('meta.xml')) odtMeta += ' ' + stripXml(z.get('meta.xml').toString('utf8'));
  }
  const odtNorm = normalize(odtText);
  const odtWords = odtText ? odtText.split(/\s+/).filter(Boolean).length : 0;

  // --- Cálculo de criterios según rúbrica oficial (máx. 10 = 4+2+2+2) ---
  // C1: Reto de montaje personalizado (0 / 1 / 3 / 4)
  let c1 = 0;
  if (evM.found && evM.integrityOk) {
    if (evM.compat.errors === 0 && evM.pwr.id === 'ok' && evM.totalReqs > 0 && evM.failedReqs.length === 0) {
      c1 = 4;
    } else if (evM.compat.errors === 0 && evM.pwr.id === 'ok' && evM.failedReqs.length <= 1) {
      c1 = 3;
    } else {
      c1 = 1;
    }
  }

  // C2: Diagnóstico y reparación de avería (0 / 0,5 / 1 / 2)
  let c2 = 0;
  if (evA.found && evA.integrityOk) {
    if (evA.compat.errors === 0 && evA.pwr.id === 'ok' && evA.totalReqs > 0 && evA.failedReqs.length === 0) {
      c2 = 2;
    } else if (evA.compat.errors === 0 && evA.pwr.id === 'ok') {
      c2 = 1;
    } else {
      c2 = 0.5;
    }
  }

  // C3: Justificación técnica, sostenibilidad y licencias (0 / 0,5 / 1 / 2 — orientativo, REVISIÓN MANUAL)
  const mNotesLen = evM.found ? (evM.notes.purpose + evM.notes.reasoning + evM.notes.correction).trim().length : 0;
  const aNotesLen = evA.found ? (evA.notes.purpose + evA.notes.reasoning + evA.notes.correction).trim().length : 0;
  const hasSost = /(sostenib|consumo|80 plus|eficienc|reutiliz|raee|residu|vida util|obsolesc|segunda vida|ecoparque|punto limpio|ampliab|ranuras libres)/.test(odtNorm) || /(sostenib|consumo|80 plus|eficienc|reutiliz|raee|ecoparque|punto limpio|ampliab|ranuras libres)/.test(normalize(evM.found ? evM.notes.reasoning : ''));
  const hasLic = /(licencia|linux|oem|retail|completa|gratuita|codigo abierto|windows)/.test(odtNorm) || /(licencia|linux|oem|retail|gratuita)/.test(normalize(evM.found ? evM.notes.reasoning : ''));
  const hasAlt = /(descart|alternativ|en lugar de|en vez de|frente a|compar)/.test(odtNorm) || /(descart|alternativ|en lugar de|en vez de)/.test(normalize(evM.found ? evM.notes.reasoning : ''));
  let c3 = 0;
  if (mNotesLen >= 80 && aNotesLen >= 40 && odtWords >= 120 && hasSost && hasLic && hasAlt) c3 = 2;
  else if ((mNotesLen >= 50 || odtWords >= 80) && (hasSost || hasLic)) c3 = 1;
  else if (mNotesLen >= 20 || aNotesLen >= 20 || odtWords >= 30) c3 = 0.5;

  // C4: Documentación, informe y proceso de trabajo (0 / 0,5 / 1 / 2)
  const hasOdt = files.odts.length > 0;
  const hasPdf = files.pdfs.length > 0;
  const hasChecks = (evM.found && evM.checksCount > 0) || (evA.found && evA.checksCount > 0);
  let c4 = 0;
  if (evM.found && evA.found && hasOdt && hasPdf && hasChecks) c4 = 2;
  else if (evM.found && evA.found && (hasOdt || hasPdf)) c4 = 1;
  else if (evM.found || evA.found || hasOdt || hasPdf) c4 = 0.5;

  // Registrar notas para detección básica de copia literal
  const mReason = evM.found ? normalize(evM.notes.reasoning) : '';
  if (mReason.length >= 45) notesIndex.push({ alumno: sd.name, text: mReason, campo: 'montaje.reasoning' });
  const aReason = evA.found ? normalize(evA.notes.correction) : '';
  if (aReason.length >= 45) notesIndex.push({ alumno: sd.name, text: aReason, campo: 'averia.correction' });

  const alerts = [...parseErrors, ...evM.alerts, ...evA.alerts];
  const needsReview = !evM.integrityOk || !evA.integrityOk || parseErrors.length > 0 || !hasOdt;

  // Retroalimentación personalizada en segunda persona para Aules
  const fb = [];
  if (evM.found) {
    if (!evM.integrityOk) fb.push(`Montaje (${evM.code}): puntuación 0 puntos porque el archivo no corresponde exactamente al reto asignado o ha sido modificado (${evM.alerts.join(' ')}).`);
    else if (c1 === 4) fb.push(`Montaje (${evM.code}): ¡perfecto! Compatible, arranca y cumple todos los requisitos (${evM.metCount}/${evM.totalReqs}, ${evM.price} €).`);
    else if (evM.failedReqs.length) fb.push(`Montaje (${evM.code}): cumples ${evM.metCount}/${evM.totalReqs} requisitos (${evM.price} €). Revisa: ${evM.failedReqs.map(r => `${r.text} (actual: ${r.now})`).join(' | ')}.`);
    else fb.push(`Montaje (${evM.code}): revisa las incompatibilidades detectadas.`);
  } else fb.push('Falta el archivo JSON del reto de montaje (montaje_final.json).');

  if (evA.found) {
    if (!evA.integrityOk) fb.push(`Avería (${evA.code}): puntuación 0 puntos porque el archivo no corresponde exactamente a la avería asignada o ha sido modificada (${evA.alerts.join(' ')}).`);
    else if (c2 === 2) fb.push(`Avería (${evA.code}): ¡reparación superada! Compatible, arranca y cumple todos los requisitos (${evA.metCount}/${evA.totalReqs}).`);
    else if (evA.failedReqs.length) fb.push(`Avería (${evA.code}): cumples ${evA.metCount}/${evA.totalReqs} requisitos. Revisa: ${evA.failedReqs.map(r => `${r.text} (actual: ${r.now})`).join(' | ')}.`);
    else fb.push(`Avería (${evA.code}): revisa el archivo entregado, sigue sin superar la reparación.`);
  } else fb.push('Falta el archivo JSON de la avería reparada (averia_reparada.json).');

  const missingDoc = [];
  if (!hasOdt) missingDoc.push('informe .odt');
  if (!hasPdf) missingDoc.push('informe .pdf');
  if (!hasChecks) missingDoc.push('historial de comprobaciones (pulsa Comprobar antes de exportar)');
  if (missingDoc.length) fb.push(`Documentación pendiente: ${missingDoc.join(', ')}.`);
  if (!hasSost || !hasLic || !hasAlt) {
    const miss = [!hasSost && 'sostenibilidad/eficiencia', !hasLic && 'licencia de SO', !hasAlt && 'alternativa descartada'].filter(Boolean);
    fb.push(`Amplía la justificación en el informe incluyendo: ${miss.join(', ')}.`);
  }

  const partialTotal = Math.round((c1 + c2 + c3 + c4) * 100) / 100;

  reports.push({
    alumno: sd.name,
    assign,
    evM,
    evA,
    hasOdt,
    hasPdf,
    odtWords,
    c1, c2, c3, c4,
    partialTotal,
    alerts,
    needsReview,
    feedback: fb.join(' ')
  });
}

// Comprobar textos idénticos entre distintos alumnos
const dupMap = new Map();
for (const item of notesIndex) {
  const prev = dupMap.get(item.text) || [];
  prev.push(`${item.alumno} (${item.campo})`);
  dupMap.set(item.text, prev);
}
for (const [text, owners] of dupMap.entries()) {
  if (owners.length >= 2) {
    for (const r of reports) {
      if (owners.some(o => o.startsWith(r.alumno + ' ('))) {
        r.alerts.push(`⚠️ Texto idéntico en «Mis decisiones» detectado entre: ${owners.join(' y ')}.`);
        r.needsReview = true;
      }
    }
  }
}

// ---------------------------------------------------------------------------
// Escribir resultado_validacion.md y resultado_validacion.csv
// ---------------------------------------------------------------------------
const md = [
  '# Resultado de validación — Actividad 1 (Simulador 3D)',
  '',
  `- **Entregas analizadas:** ${reports.length}`,
  `- **Fecha:** ${new Date().toISOString().slice(0, 10)}`,
  `- **Tabla de asignaciones:** ${assignments.length ? `${assignments.length} alumnos cargados` : 'no proporcionada (no se valida correspondencia alumno↔reto)'}`,
  '',
  '> **Nota:** C1 (Montaje, 4 pts), C2 (Avería, 2 pts) y C4 (Documentación, 2 pts) se calculan de forma automática. **C3 (Justificación, 2 pts)** es una propuesta orientativa para revisión manual. **C5 (Entrega en plazo, 0/-2)** se ajusta en el CSV si hay retraso.',
  '',
  '| Alumno | Montaje | C1 (/4) | Avería | C2 (/2) | C3* (/2) | C4 (/2) | Total (/10) | Estado |',
  '| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |',
  ...reports.map(r => `| ${r.alumno} | ${r.evM.found ? r.evM.code : '—'} | ${fmtNum(r.c1)} | ${r.evA.found ? r.evA.code : '—'} | ${fmtNum(r.c2)} | ${fmtNum(r.c3)} | ${fmtNum(r.c4)} | **${fmtNum(r.partialTotal)}** | ${r.needsReview ? 'REVISIÓN MANUAL' : 'OK'} |`),
  ''
];

for (const r of reports) {
  md.push('---', '', `## ${r.alumno}${r.needsReview ? ' — `REVISIÓN MANUAL`' : ''}`, '');
  if (r.assign) md.push(`- **Asignación esperada:** ${r.assign.montaje} + ${r.assign.averia} (Grupo ${r.assign.grupo}, Nivel ${r.assign.nivel})`);
  md.push(`- **Archivos:** JSON montaje=${r.evM.found ? '✔' : '✖'}, JSON avería=${r.evA.found ? '✔' : '✖'}, ODT=${r.hasOdt ? `✔ (${r.odtWords} palabras)` : '✖'}, PDF=${r.hasPdf ? '✔' : '✖'}`);
  md.push(`- **Puntuación orientativa:** **${fmtNum(r.partialTotal)} / 10** (C1=${fmtNum(r.c1)}, C2=${fmtNum(r.c2)}, C3*=${fmtNum(r.c3)}, C4=${fmtNum(r.c4)}, C5 plazo=0)`);
  if (r.evM.found) {
    md.push(`- **Montaje (${r.evM.code}):** ${r.evM.price} € · compat err=${r.evM.compat.errors}, warn=${r.evM.compat.warnings} · arranque=${r.evM.pwr.title} · checks=${r.evM.checksCount} · requisitos=${r.evM.metCount}/${r.evM.totalReqs}`);
    if (r.evM.failedReqs.length) md.push(`  - Fallos: ${r.evM.failedReqs.map(x => `${x.text} → ${x.now}`).join(' · ')}`);
  }
  if (r.evA.found) {
    md.push(`- **Avería (${r.evA.code}):** compat err=${r.evA.compat.errors}, warn=${r.evA.compat.warnings} · arranque=${r.evA.pwr.title} · checks=${r.evA.checksCount} · requisitos=${r.evA.metCount}/${r.evA.totalReqs}`);
    if (r.evA.failedReqs.length) md.push(`  - Fallos: ${r.evA.failedReqs.map(x => `${x.text} → ${x.now}`).join(' · ')}`);
  }
  if (r.alerts.length) {
    md.push('', '**Alertas:**');
    for (const a of r.alerts) md.push(`- ${a}`);
  }
  const qs = [...(r.evM.found ? r.evM.oral : []), ...(r.evA.found ? r.evA.oral.slice(0, 1) : [])];
  if (qs.length) {
    md.push('', '**Preguntas opcionales de contraste en aula (verificación de autoría):**');
    for (const q of qs) md.push(`- ${q}`);
  }
  md.push('', '**Retroalimentación para Aules:**', '', `> ${r.feedback}`, '');
}

const csvHeader = 'alumno;grupo;montaje_cod;c1_montaje_4;averia_cod;c2_averia_2;c3_justif_orient_2;c4_doc_2;c5_plazo_0;nota_orientativa_10;revision_manual;alertas;retroalimentacion_aules';
const csvRows = reports.map(r => [
  csvEsc(r.alumno),
  csvEsc(r.assign?.grupo || ''),
  csvEsc(r.evM.found ? r.evM.code : ''),
  fmtNum(r.c1),
  csvEsc(r.evA.found ? r.evA.code : ''),
  fmtNum(r.c2),
  fmtNum(r.c3),
  fmtNum(r.c4),
  '0',
  fmtNum(r.partialTotal),
  r.needsReview ? 'SI' : 'NO',
  csvEsc(r.alerts.join(' | ')),
  csvEsc(r.feedback)
].join(';'));

const mdOut = path.join(salidaDir, 'resultado_validacion.md');
const csvOut = path.join(salidaDir, 'resultado_validacion.csv');
writeFileSync(mdOut, md.join('\n') + '\n', 'utf8');
writeFileSync(csvOut, '\uFEFF' + [csvHeader, ...csvRows].join('\n') + '\n', 'utf8');

console.log(`✔ Validación completada: ${reports.length} entregas.`);
console.log(`  - Informe Markdown: ${mdOut}`);
console.log(`  - Hoja CSV (Calc):  ${csvOut}`);
