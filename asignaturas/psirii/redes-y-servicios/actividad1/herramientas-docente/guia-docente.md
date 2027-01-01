# Guía docente — Actividad 1 PSIRII (Simulador 3D + IA local)

> Esta carpeta (`herramientas-docente/`) está excluida de la publicación Jekyll en `_config.yml`. No subas nunca carpetas de entregas reales de alumnado al repositorio.

## 1. Motor compartido del simulador

`validar_entregas.mjs` **no duplica** el motor del simulador: importa directamente los módulos oficiales de:

```text
asignaturas/digitalizacion/equipos-informaticos/actividad1/herramientas-docente/simulador-motor/
```

Cuando se actualice `Dellos7/pcbuildsimulator3d`, basta actualizar ese motor desde la carpeta de Digitalización:

```powershell
cd ..\..\..\..\digitalizacion\equipos-informaticos\actividad1\herramientas-docente
node actualizar-motor.mjs
```

## 2. Validar y pre-evaluar entregas de Aules

1. Descarga en Aules todas las entregas de la tarea en formato ZIP y descomprímelas (una subcarpeta por alumno).
2. Desde esta carpeta ejecuta (Node 24+):

   ```powershell
   node validar_entregas.mjs C:\ruta\a\entregas
   ```

   *(Opcionalmente puedes añadir `--salida C:\ruta\salida` para guardar los informes en otra carpeta).*

3. El script soporta archivos sueltos y `.zip` entregados por el alumnado, y genera:
   - **`resultado_validacion.md`:** tabla resumen, ficha por alumno con los precios totales recalculados (`Opción 1` y `Opción 2`), alertas de fallos/copias, preguntas sugeridas para la comprobación en aula y retroalimentación en segunda persona lista para pegar en Aules.
   - **`resultado_validacion.csv`:** hoja UTF-8 con BOM separada por `;` compatible con LibreOffice Calc y Excel.

## 3. Criterios automáticos vs. revisión manual

| Criterio | Peso | Validación |
| :--- | :---: | :--- |
| **C1 · Modelos de IA local y cálculo de VRAM** | 2 pts | Pre-evaluación orientativa leyendo el `.odt` (revisión manual) |
| **C2 · Servidores A1 y A2 (Docker + IA)** | 3 pts | **Automática** en imprescindibles (0 errores/avisos, `¡Arranca!`, RAID 1, GPU ≥ 12/24 GB VRAM, vídeo por GPU, RAM doble canal, NVMe, fuente certificada, Linux, `checks`, `Mis decisiones`) + notas `ℹ️` para criterio docente (RAM < 32/64 GB, CPU < 6/8 núcleos, NVMe < 1/2 TB, fuente no Gold o LAN < 2,5 Gbps en A2) |
| **C3 · Puestos B y C y presupuestos** | 2 pts | **Automática** en imprescindibles (B sin GPU dedicada con iGPU, RAM doble canal ≥ 16 GB, SSD/NVMe, fuente certificada, SO, `checks`, `Mis decisiones`) + notas `ℹ️` (tamaño NVMe/monitor, núcleos CPU en C) y contraste de `Opción 1`/`Opción 2` |
| **C4 · Licencias de SO, eficiencia energética y sostenibilidad** | 1,5 pts | Pre-evaluación orientativa leyendo el `.odt` (revisión manual) |
| **C5 · Contraste con mercado real, informe técnico (.odt y .pdf) y visión de conjunto** | 1,5 pts | Pre-evaluación orientativa (presencia de los 6 archivos, historial, conceptos clave y Apartado 6 de contraste en tienda real con captura del carrito/configurador) |
| **C6 · Entrega en plazo** | 0 / -2 pts | Ajuste manual en el CSV si hay retraso |

## 4. Detección de copias entre alumnos

El validador marca automáticamente la entrega como **`REVISIÓN MANUAL`** cuando detecta:

- **Montaje idéntico** (mismas piezas y conexión de vídeo) en `Servidor A1`, en `Servidor A2`, o en **2 o más equipos cualesquiera** entre dos alumnos.
- **Textos idénticos** (`≥ 45` caracteres normalizados) en el campo *reasoning* de `«Mis decisiones»` de cualquiera de los 4 JSON.
- **Texto `.odt` idéntico** (`≥ 100` palabras normalizadas) entre dos alumnos.

## 5. Solución de referencia (`./solucion-referencia/`)

Incluye una entrega completa válida y contrastada con el motor oficial del simulador (excluida de la publicación Jekyll):

- **`servidor-a1-ia-ofimatica.json`** (2.457 € · `RTX 4060 Ti 16 GB`, 32 GB DDR4 DC, 1 TB NVMe + 2×2 TB RAID 1, `Debian 13`).
- **`servidor-a2-ia-tecnica.json`** (4.943 € · `RTX A5000 24 GB`, 64 GB DDR4 DC, 2 TB NVMe + 2×4 TB RAID 1, LAN 2,5 Gbps, `Debian 13`).
- **`perfil-b-ofimatica.json`** (756 € · `i3-12100` con iGPU, 16 GB DDR4 DC, 500 GB NVMe, monitor 24" HDMI, `Ubuntu 26.04 LTS`).
- **`perfil-c-tecnico.json`** (1.204 € · `i5-14400` con iGPU, 32 GB DDR4 DC, 1 TB NVMe, LAN 2,5 Gbps, monitor 27" QHD DP, `Ubuntu 26.04 LTS`).
- **`informe_hardware_ia.md`** y **`informe_hardware_ia.odt`** (listo para abrir en LibreOffice Writer, insertar capturas y exportar a PDF).

## 6. Presupuestos máximos obligatorios (`diciembre de 2026`)

| Equipo | Presupuesto máximo (con monitor y SO) |
| :--- | :--- |
| **Servidor A1** | **≤ 2.600 €** *(Linux 0 €)* |
| **Servidor A2** | **≤ 5.500 €** *(Linux 0 € · descarta GPUs de 32 GB de 10.000 € y RTX 4090 de 3.990 €)* |
| **Perfil B (×4)** | **≤ 950 €** hardware + monitor *(≤ 1.100 € con licencia Windows)* |
| **Perfil C (×2)** | **≤ 1.500 €** hardware + monitor *(≤ 1.750 € con licencia Windows)* |

El script `validar_entregas.mjs` comprueba automáticamente estos topes y los marca como fallo si se superan.
