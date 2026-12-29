// Ejecutar con Node 24+: node verificar_banco.mjs
// Comprueba todos los retos de ../retos/ junto a sus soluciones de ./soluciones/.
import { readdirSync, readFileSync } from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { parseChallengeFile, evaluate, describe } from './simulador-motor/challenge.js';
import { validateBuild } from './simulador-motor/build-file.js';
import { checkBuild, totalPrice } from './simulador-motor/compat.js';
import { powerOn } from './simulador-motor/power.js';

const here = path.dirname(fileURLToPath(import.meta.url));
const retosDir = path.join(here, '..', 'retos');
const solsDir = path.join(here, 'soluciones');

const files = readdirSync(retosDir).filter(f => f.endsWith('.json')).sort();
if (!files.length) {
  console.error('No hay archivos .json en ' + retosDir);
  process.exit(1);
}

let errors = 0;
let montajeCount = 0;
let averiaCount = 0;
const montajePairs = [];

console.log(`Verificando ${files.length} retos...\n`);

for (const file of files) {
  const code = path.basename(file, '.json');
  const retoPath = path.join(retosDir, file);
  const solPath = path.join(solsDir, `${code}.solucion.json`);

  let challenge;
  try {
    challenge = parseChallengeFile(readFileSync(retoPath, 'utf8'));
  } catch (e) {
    console.error(`✖ ${code} (reto inválido): ${e.message}`);
    errors++;
    continue;
  }

  let solData;
  try {
    solData = JSON.parse(readFileSync(solPath, 'utf8'));
  } catch (e) {
    console.error(`✖ ${code} (falta o falla solución ${solPath}): ${e.message}`);
    errors++;
    continue;
  }

  const solBuild = validateBuild(solData.build || solData);
  const compat = checkBuild(solBuild);
  const pwr = powerOn(solBuild);
  const results = evaluate(challenge, solBuild);
  const allOk = results.every(r => r.ok);
  const price = totalPrice(solBuild);

  const isAveria = !!challenge.start;
  if (isAveria) {
    averiaCount++;
    const startCompat = checkBuild(challenge.start);
    const startPwr = powerOn(challenge.start);
    const startRes = evaluate(challenge, challenge.start);
    if (startRes.every(r => r.ok)) {
      console.error(`✖ ${code}: el equipo de partida ya cumple todos los requisitos.`);
      errors++;
    }
    if (startPwr.id === 'ok' && startCompat.errors === 0 && startCompat.warnings === 0) {
      console.error(`✖ ${code}: el equipo de partida ya arranca sin errores ni avisos.`);
      errors++;
    }
  } else {
    montajeCount++;
    montajePairs.push({ code, challenge, solBuild });
  }

  const failed = results.filter(r => !r.ok);
  if (!allOk || compat.errors > 0 || pwr.id !== 'ok') {
    console.error(`✖ ${code} [${challenge.level ?? '-'}] «${challenge.title}» (${price} €) · compat err=${compat.errors} warn=${compat.warnings} · pwr=${pwr.id}`);
    for (const r of failed) {
      console.error(`    ✖ ${r.text} → ${r.now}`);
    }
    for (const iss of compat.issues.filter(i => i.level === 'error' || i.level === 'warning')) {
      console.error(`    [${iss.level}] ${iss.title}: ${iss.detail}`);
    }
    errors++;
  } else {
    const budgetReq = challenge.requirements.find(r => r.type === 'budget');
    const budgetInfo = budgetReq ? ` / máx ${budgetReq.max} € (${Math.round(((budgetReq.max - price) / budgetReq.max) * 100)}% margen)` : '';
    const tipo = isAveria ? `AVERÍA (partida: «${powerOn(challenge.start).title}»)` : `MONTAJE${budgetInfo}`;
    console.log(`✔ ${code} [N${challenge.level}] ${tipo} · ${price} € · err=${compat.errors} warn=${compat.warnings} · ${challenge.title}`);
  }
}

// Matriz de solapamiento entre retos de montaje
console.log('\n--- Comprobación de solapamiento (montaje) ---');
let maxOverlap = 0;
const overlapNotes = [];
for (const a of montajePairs) {
  let othersSolved = 0;
  const list = [];
  for (const b of montajePairs) {
    if (a.code === b.code) continue;
    if (evaluate(b.challenge, a.solBuild).every(r => r.ok)) {
      othersSolved++;
      list.push(b.code);
    }
  }
  if (othersSolved > maxOverlap) maxOverlap = othersSolved;
  if (othersSolved >= 2) overlapNotes.push(`  ⚠ La solución de ${a.code} también resuelve ${othersSolved} retos más: ${list.join(', ')}`);
}
if (overlapNotes.length) {
  console.log(overlapNotes.join('\n'));
} else {
  console.log(`✔ Solapamiento bajo: ninguna solución resuelve más de 1 reto ajeno (máximo=${maxOverlap}).`);
}

console.log(`\nResumen: ${montajeCount} montajes, ${averiaCount} averías, ${errors} errores.`);
process.exit(errors > 0 ? 1 : 0);
