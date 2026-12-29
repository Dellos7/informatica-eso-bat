// Ejecutar con Node 24+: node actualizar-motor.mjs
// Resincroniza los módulos ES puros de validación desde Dellos7/pcbuildsimulator3d.
import { mkdir, writeFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const BASE = 'https://raw.githubusercontent.com/Dellos7/pcbuildsimulator3d/main/js';
const FILES = [
  'data/catalog.js',
  'data/connectivity.js',
  'compat.js',
  'power.js',
  'learning.js',
  'build-file.js',
  'challenge.js'
];

const here = path.dirname(fileURLToPath(import.meta.url));
const motorDir = path.join(here, 'simulador-motor');

await mkdir(path.join(motorDir, 'data'), { recursive: true });
await writeFile(path.join(motorDir, 'package.json'), JSON.stringify({ type: 'module' }, null, 2) + '\n', 'utf8');

for (const rel of FILES) {
  const url = `${BASE}/${rel}`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Error ${res.status} al descargar ${url}`);
  const text = await res.text();
  const dest = path.join(motorDir, rel);
  await writeFile(dest, text, 'utf8');
  console.log(`✔ ${rel} (${text.length} caracteres)`);
}

console.log('\nMotor actualizado. Ejecuta ahora: node verificar_banco.mjs');
