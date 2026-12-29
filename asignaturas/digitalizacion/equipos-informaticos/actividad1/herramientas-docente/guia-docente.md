# Guía docente — Actividad 1 (Simulador 3D, retos personalizados y validación automática)

> Esta carpeta (`herramientas-docente/`) está excluida de la publicación Jekyll en `_config.yml`. **No subas nunca `asignaciones_privadas.csv` ni listas reales de alumnos al repositorio.**

## Estructura del banco de retos

- **`../retos/` (público):**
  - `RETO-01.json` … `RETO-03.json`: **Nivel 1** (refuerzo / DUA).
  - `RETO-04.json` … `RETO-27.json`: **Nivel 2** (estándar 4.º ESO, 24 escenarios distintos calibrados a diciembre de 2026).
  - `RETO-28.json` … `RETO-30.json`: **Nivel 3** (ampliación: Mini-ITX e IA local).
  - `AVERIA-01.json` … `AVERIA-02.json`: **Nivel 1** (sin imagen por falta de GPU / puerto VGA).
  - `AVERIA-03.json` … `AVERIA-08.json`: **Nivel 2** (sin disipador, PSU insuficiente, PC 2016 incompatible con W11, RAM DDR5 en placa DDR4, falta cable PCIe, sin SO + PSU genérica).
  - `AVERIA-09.json` … `AVERIA-10.json`: **Nivel 3** (doble fallo físico/lógico y doble incompatibilidad Mini-ITX).
- **`./soluciones/` (privado):** las 40 soluciones de referencia (`RETO-XX.solucion.json` y `AVERIA-YY.solucion.json`).
- **`./simulador-motor/` (privado):** copia local de los 7 módulos ES oficiales de `Dellos7/pcbuildsimulator3d` para verificar y corregir con Node 24 sin depender del navegador.

## 1. Asignar 1 reto único por alumno (sin colisiones)

1. Prepara un CSV privado (por ejemplo `alumnos_reales_2627.csv`, ya ignorado por `.gitignore`) con estas columnas separadas por `;` (mira `alumnos_ejemplo.csv` como plantilla):
   ```csv
   nia;nombre;grupo;nivel
   12345678;Apellido Nombre;DIG1;2
   ```
   - `nivel`: `1` (refuerzo), `2` (estándar, valor por defecto) o `3` (ampliación).
   - **Desde ITACA (automático):** puedes usar el script de Tampermonkey `scripts/tampermonkey/itaca-descargar-csv-alumnos-retos.user.js`. Añade el botón **«Descargar CSV retos»** en la vista del grupo, te pide el nombre del grupo (p. ej. `DIG1`) y descarga `alumnos_reales_DIG1.csv` con `nivel=2` para todo el alumnado (editable después a `1` o `3` si hace falta). Si tienes varios grupos (`DIG1`, `DIG2`), ejecuta el primero normalmente y añade el segundo con `--anadir`.
2. Ejecuta (puedes fijar un `--salt` para que el reparto inicial sea reproducible):
   ```powershell
   node asignar_retos.mjs alumnos_reales_2627.csv --salt 4eso-2026-27
   ```
3. Se generan dos archivos:
   - **`../mapa_retos.json` (público):** solo hashes SHA-256 truncados → códigos de reto (sin nombres ni NIAs en claro). Al subir la web, el widget de `actividad1/index.md` lo lee al vuelo.
   - **`./asignaciones_privadas.csv` (privado):** relación completa para ti y para el validador automático.
4. **Si se incorpora alumnado nuevo cuando ya habéis empezado**, añade sus filas al CSV (o usa un CSV solo con los nuevos) y ejecuta con `--anadir`:
   ```powershell
   node asignar_retos.mjs alumnos_reales_2627.csv --anadir
   ```
   Conserva intacto el `salt`, los `hash` y los retos ya asignados en `asignaciones_privadas.csv`, y reparte únicamente retos libres sin colisiones a quienes no existían todavía. *(No ejecutes el script sin `--anadir` una vez empezada la actividad, porque volvería a sortear los retos).*

Actualmente `../mapa_retos.json` está en modo `--demo` (NIA `00000000` → `RETO-04` + `AVERIA-03`) para que puedas probar el widget antes de cargar tu lista real.

## 2. Validar y calificar entregas automáticamente

1. Descarga en Aules todas las entregas de la tarea en formato ZIP y descomprímelas (cada alumno en su propia subcarpeta).
2. Ejecuta:
   ```powershell
   node validar_entregas.mjs C:\ruta\a\entregas --asignaciones asignaciones_privadas.csv
   ```
3. El script:
   - Soporta archivos sueltos (`.json`, `.odt`, `.pdf`) y también `.zip` entregados por el alumnado.
   - Comprueba la **integridad anti-manipulación** comparando el `challenge` de cada entrega con el reto oficial y con `asignaciones_privadas.csv`.
   - Evalúa automáticamente con el motor oficial de `pcbuildsimulator3d` **C1 (Montaje, /4)**, **C2 (Avería, /2)** y **C4 (Documentación, /2)**.
   - Pre-evalúa **C3 (Justificación, /2)** leyendo `notes` del JSON y el texto del `.odt` (marcado para revisión manual rápida). Total orientativo: **/10** (+ penalización por retraso `0 / -2`).
   - Sugiere **2–3 preguntas opcionales de contraste en aula** según las piezas concretas entregadas (para verificar autoría cuando proceda, sin criterio propio en la rúbrica).
   - Detecta textos literales duplicados en `«Mis decisiones»` entre alumnos.
   - Genera **`resultado_validacion.md`** (con bloque de retroalimentación en segunda persona listo para pegar en Aules) y **`resultado_validacion.csv`** (para LibreOffice Calc / Excel).

## 3. Distribución orientativa de las 7 sesiones

- **Sesión 1:** Presentación visual de hardware (25 min) + inicio de Fase 1 (*Modo Aprendizaje*, pasos 1–6).
- **Sesión 2:** Finalizar *Modo Aprendizaje* + captura + descarga de retos personalizados (`RETO-XX.json` y `AVERIA-YY.json`) + planificación Fase 2.
- **Sesión 3–4:** Montaje, comprobación, encendido, *Mis decisiones*, exportación de `montaje_final.json` y descarga del `.odt` base.
- **Sesión 5:** Fase 3 (*Avería asignada*): encendido, síntoma, 2 hipótesis, reparación mínima y exportación de `averia_reparada.json`.
- **Sesión 6:** Completar `informe_hardware.odt` en LibreOffice Writer, exportar PDF y entregar en Aules.
- **Sesión 7:** Cierre y puesta en común de averías frecuentes (y comprobaciones puntuales en aula si proceden).

## 4. Mantenimiento cuando se actualice el simulador

Si cambian precios, piezas o reglas en `Dellos7/pcbuildsimulator3d`:

```powershell
node actualizar-motor.mjs
node verificar_banco.mjs
```

Si algún presupuesto queda corto por subidas de precio, ajusta `max` en el reto correspondiente (y vuelve a ejecutar `verificar_banco.mjs`).
