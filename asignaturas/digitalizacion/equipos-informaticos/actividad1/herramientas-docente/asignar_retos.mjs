// Ejecutar con Node 24+:
//   node asignar_retos.mjs alumnos.csv [--salt texto] [--seed texto] [--out-mapa ../mapa_retos.json] [--out-priv ./asignaciones_privadas.csv]
//   node asignar_retos.mjs alumnos_o_nuevos.csv --anadir [--seed texto] [--out-mapa ../mapa_retos.json] [--out-priv ./asignaciones_privadas.csv]
//   node asignar_retos.mjs --demo
//
// Asigna 1 reto de montaje y 1 reto de avería por alumno SIN colisiones dentro de cada grupo,
// respetando el nivel (1=refuerzo, 2=estándar, 3=ampliación). Genera:
//   - mapa_retos.json (público): únicamente hashes SHA-256 truncados → códigos de reto (sin PII).
//   - asignaciones_privadas.csv (privado): tabla completa para el profesor y el validador.
import { createHash, randomBytes } from 'node:crypto';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const here = path.dirname(fileURLToPath(import.meta.url));
const MONTAJE_N1 = ['RETO-01', 'RETO-02', 'RETO-03'];
const MONTAJE_N2 = Array.from({ length: 24 }, (_, i) => `RETO-${String(i + 4).padStart(2, '0')}`);
const MONTAJE_N3 = ['RETO-28', 'RETO-29', 'RETO-30'];

const AVERIA_N1 = ['AVERIA-01', 'AVERIA-02'];
const AVERIA_N2 = ['AVERIA-03', 'AVERIA-04', 'AVERIA-05', 'AVERIA-06', 'AVERIA-07', 'AVERIA-08'];
const AVERIA_N3 = ['AVERIA-09', 'AVERIA-10'];

function hashNia(nia, salt) {
  return createHash('sha256').update(`${String(nia).trim()}:${salt}`, 'utf8').digest('hex').slice(0, 12);
}

// PRNG determinista (Mulberry32) a partir de una cadena seed
function makeRng(seedStr) {
  const h = createHash('sha256').update(seedStr, 'utf8').digest();
  let a = h.readUInt32LE(0);
  return () => {
    a = (a + 0x6D2B79F5) >>> 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

function shuffle(list, rng) {
  const arr = [...list];
  for (let i = arr.length - 1; i > 0; i--) {
    const j = Math.floor(rng() * (i + 1));
    [arr[i], arr[j]] = [arr[j], arr[i]];
  }
  return arr;
}

function parseCsv(text) {
  const lines = text.replace(/^\uFEFF/, '').split(/\r?\n/).filter(l => l.trim().length > 0);
  if (lines.length < 2) throw new Error('El CSV debe tener cabecera y al menos un alumno.');
  const delim = lines[0].includes(';') ? ';' : ',';
  const headers = lines[0].split(delim).map(h => h.trim().toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''));
  const idxNia = headers.findIndex(h => h === 'nia' || h === 'id' || h === 'codigo');
  if (idxNia < 0) throw new Error(`Falta la columna obligatoria "nia" en el CSV (cabeceras encontradas: ${headers.join(', ')}).`);
  const idxNombre = headers.findIndex(h => h === 'nombre' || h === 'alumno' || h === 'alumne');
  const idxGrupo = headers.findIndex(h => h === 'grupo' || h === 'grup' || h === 'clase');
  const idxNivel = headers.findIndex(h => h === 'nivel' || h === 'nivell');

  const rows = [];
  const seenNia = new Set();
  for (let i = 1; i < lines.length; i++) {
    const cols = lines[i].split(delim).map(c => c.trim().replace(/^"|"$/g, ''));
    const nia = cols[idxNia] || '';
    if (!nia) continue;
    if (seenNia.has(nia)) throw new Error(`NIA duplicado en la fila ${i + 1}: ${nia}`);
    seenNia.add(nia);
    const nivelRaw = idxNivel >= 0 ? cols[idxNivel] : '';
    const nivel = ['1', '2', '3'].includes(nivelRaw) ? Number(nivelRaw) : 2;
    rows.push({
      nia,
      nombre: idxNombre >= 0 ? (cols[idxNombre] || '') : '',
      grupo: idxGrupo >= 0 ? (cols[idxGrupo] || 'UNICO') : 'UNICO',
      nivel
    });
  }
  return rows;
}

function parseExistingPrivCsv(text) {
  const lines = text.replace(/^\uFEFF/, '').split(/\r?\n/).filter(l => l.trim().length > 0);
  if (lines.length < 2) return [];
  const delim = lines[0].includes(';') ? ';' : ',';
  const headers = lines[0].split(delim).map(h => h.trim().toLowerCase());
  const get = (cols, name) => {
    const idx = headers.indexOf(name);
    return idx >= 0 ? (cols[idx] || '').trim() : '';
  };
  return lines.slice(1).map(line => {
    const cols = line.split(delim);
    const nivelRaw = get(cols, 'nivel');
    return {
      grupo: get(cols, 'grupo') || 'UNICO',
      nia: get(cols, 'nia'),
      nombre: get(cols, 'nombre'),
      nivel: ['1', '2', '3'].includes(nivelRaw) ? Number(nivelRaw) : 2,
      montaje: get(cols, 'montaje'),
      averia: get(cols, 'averia'),
      hash: get(cols, 'hash')
    };
  }).filter(r => r.nia && r.montaje && r.averia && r.hash);
}

function getArg(args, flag, fallback) {
  const i = args.indexOf(flag);
  return i >= 0 && args[i + 1] ? args[i + 1] : fallback;
}

const args = process.argv.slice(2);
const isDemo = args.includes('--demo');
const isAdd = args.includes('--anadir') || args.includes('--añadir');
const outMapa = path.resolve(here, getArg(args, '--out-mapa', '../mapa_retos.json'));
const outPriv = path.resolve(here, getArg(args, '--out-priv', './asignaciones_privadas.csv'));

if (isDemo) {
  const salt = 'demo-4eso-2026-27';
  const demoNia = '00000000';
  const h = hashNia(demoNia, salt);
  const mapa = {
    actividad: '4eso-equipos-informaticos-act1-2026-27',
    salt,
    generado: new Date().toISOString().slice(0, 10),
    modo_demo: true,
    total_retos_montaje: 30,
    total_retos_averia: 10,
    hashes: {
      [h]: { montaje: 'RETO-04', averia: 'AVERIA-03' }
    }
  };
  writeFileSync(outMapa, JSON.stringify(mapa, null, 2) + '\n', 'utf8');
  console.log(`✔ Mapa demo escrito en ${outMapa} (NIA de prueba: ${demoNia} → RETO-04 + AVERIA-03, hash=${h})`);
  process.exit(0);
}

const csvPath = args.find(a => !a.startsWith('--') && !['--salt', '--seed', '--out-mapa', '--out-priv'].includes(args[args.indexOf(a) - 1]));
if (!csvPath) {
  console.error('Uso: node asignar_retos.mjs <alumnos.csv> [--salt texto] [--seed texto] [--anadir] [--out-mapa ruta] [--out-priv ruta]');
  console.error('  o: node asignar_retos.mjs --demo');
  process.exit(2);
}

const hasSaltArg = args.includes('--salt');
const students = parseCsv(readFileSync(path.resolve(csvPath), 'utf8'));

let salt;
let seed;
const existingAssignments = [];
const existingByNia = new Map();
const hashes = {};

if (isAdd) {
  if (!existsSync(outMapa) || !existsSync(outPriv)) {
    console.error(`Error: --anadir requiere que existan ${outMapa} y ${outPriv}.`);
    process.exit(1);
  }
  const prevMapa = JSON.parse(readFileSync(outMapa, 'utf8'));
  if (!prevMapa.salt) {
    console.error(`Error: ${outMapa} no contiene un campo "salt" válido.`);
    process.exit(1);
  }
  const argSalt = hasSaltArg ? getArg(args, '--salt', null) : null;
  if (argSalt && argSalt !== prevMapa.salt) {
    console.error(`Error: --salt "${argSalt}" no coincide con el salt actual "${prevMapa.salt}". No se puede cambiar en modo --anadir.`);
    process.exit(1);
  }
  salt = prevMapa.salt;
  seed = getArg(args, '--seed', salt);

  for (const row of parseExistingPrivCsv(readFileSync(outPriv, 'utf8'))) {
    if (existingByNia.has(row.nia)) continue;
    existingByNia.set(row.nia, row);
    existingAssignments.push(row);
    hashes[row.hash] = { montaje: row.montaje, averia: row.averia };
  }
} else {
  salt = getArg(args, '--salt', `4eso-${randomBytes(4).toString('hex')}`);
  seed = getArg(args, '--seed', salt);
}

const newStudents = isAdd ? students.filter(s => !existingByNia.has(s.nia)) : students;

// Agrupar alumnado nuevo por grupo (y en --anadir conservar también los grupos ya existentes)
const groups = new Map();
for (const a of existingAssignments) {
  if (!groups.has(a.grupo)) groups.set(a.grupo, []);
}
for (const s of newStudents) {
  if (!groups.has(s.grupo)) groups.set(s.grupo, []);
  groups.get(s.grupo).push(s);
}

const assignments = [...existingAssignments];
const keptCount = existingAssignments.length;
let addedCount = 0;

for (const [grupo, list] of groups.entries()) {
  const prevInGroup = existingAssignments.filter(a => a.grupo === grupo);
  const rng = makeRng(`${seed}:${grupo}`);
  const poolM1 = shuffle(MONTAJE_N1, rng);
  const poolM2 = shuffle(MONTAJE_N2, rng);
  const poolM3 = shuffle(MONTAJE_N3, rng);
  const usedM = new Set(prevInGroup.map(a => a.montaje));

  const poolA1 = shuffle(AVERIA_N1, rng);
  const poolA2 = shuffle(AVERIA_N2, rng);
  const poolA3 = shuffle(AVERIA_N3, rng);
  const countA = new Map();
  for (const a of prevInGroup) {
    countA.set(a.averia, (countA.get(a.averia) || 0) + 1);
  }

  const pickMontaje = (nivel) => {
    const primary = nivel === 1 ? poolM1 : nivel === 3 ? poolM3 : poolM2;
    const fallback = [...poolM2, ...poolM1, ...poolM3];
    for (const c of primary) {
      if (!usedM.has(c)) { usedM.add(c); return c; }
    }
    for (const c of fallback) {
      if (!usedM.has(c)) { usedM.add(c); return c; }
    }
    // Solo ocurriría si hay >30 alumnos en un mismo grupo
    return fallback[usedM.size % fallback.length];
  };

  const pickAveria = (nivel) => {
    const pool = nivel === 1 ? poolA1 : nivel === 3 ? poolA3 : poolA2;
    let best = pool[0];
    let bestCount = countA.get(best) || 0;
    for (const c of pool) {
      const n = countA.get(c) || 0;
      if (n < bestCount) { best = c; bestCount = n; }
    }
    countA.set(best, bestCount + 1);
    return best;
  };

  // Asignar primero N1 y N3 para garantizar sus retos específicos antes de consumir N2
  const ordered = [...list].sort((a, b) => (a.nivel === 2 ? 1 : 0) - (b.nivel === 2 ? 1 : 0));
  const groupAssigned = new Map();
  for (const s of ordered) {
    const montaje = pickMontaje(s.nivel);
    const averia = pickAveria(s.nivel);
    const h = hashNia(s.nia, salt);
    if (hashes[h]) throw new Error(`Colisión inesperada de hash SHA-256 para NIA ${s.nia}. Cambia --salt.`);
    hashes[h] = { montaje, averia };
    groupAssigned.set(s.nia, { ...s, montaje, averia, hash: h });
    addedCount++;
  }

  for (const s of list) {
    assignments.push(groupAssigned.get(s.nia));
  }

  const allInGroup = [...prevInGroup, ...list.map(s => groupAssigned.get(s.nia))];
  const mSet = new Set(allInGroup.map(a => a.montaje));
  const extra = isAdd ? ` (conservados=${prevInGroup.length}, añadidos=${list.length})` : '';
  console.log(`✔ Grupo ${grupo}: ${allInGroup.length} alumnos, ${mSet.size} retos de montaje únicos (colisiones=${allInGroup.length - mSet.size})${extra}.`);
}

if (isAdd) {
  console.log(`\nResumen --anadir: conservados=${keptCount}, añadidos=${addedCount}, total=${assignments.length}.`);
}

const mapa = {
  actividad: '4eso-equipos-informaticos-act1-2026-27',
  salt,
  generado: new Date().toISOString().slice(0, 10),
  total_retos_montaje: 30,
  total_retos_averia: 10,
  hashes
};

writeFileSync(outMapa, JSON.stringify(mapa, null, 2) + '\n', 'utf8');

const csvLines = [
  'grupo;nia;nombre;nivel;montaje;averia;hash',
  ...assignments.map(a => [a.grupo, a.nia, a.nombre.replace(/;/g, ','), a.nivel, a.montaje, a.averia, a.hash].join(';'))
];
writeFileSync(outPriv, '\uFEFF' + csvLines.join('\n') + '\n', 'utf8');

console.log(`\n✔ Mapa público (sin datos personales): ${outMapa}`);
console.log(`✔ Tabla privada (para docente y validador): ${outPriv}`);
console.log('  (Recuerda: asignaciones_privadas.csv está excluido de Git y de Jekyll).');
