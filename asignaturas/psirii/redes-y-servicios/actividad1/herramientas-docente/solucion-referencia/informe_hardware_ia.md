# Informe técnico — Actividad 1: Diseño hardware de la oficina y servidores de IA local

> **Solución de referencia docente (PSIRII · 2.º Bachillerato)**
> Precios calibrados al catálogo del simulador 3D (`diciembre de 2026`). El símbolo `≈` indica precio estimado.

- **Autor/a:** *(Solución de referencia)*
- **Grupo:** 2.º Bachillerato — PSIRII
- **Actividad:** Tema 3 · Actividad 1 (Diseño hardware, IA local en Docker y eficiencia energética)
- **Archivos adjuntos:** `servidor-a1-ia-ofimatica.json`, `servidor-a2-ia-tecnica.json`, `perfil-b-ofimatica.json`, `perfil-c-tecnico.json`, `informe_hardware_ia.odt`, `informe_hardware_ia.pdf`

---

## 1. Justificación aplicada de IA local centralizada

La oficina gestiona **datos confidenciales** (clientes, presupuestos, contabilidad y código fuente interno) que **no pueden enviarse a nubes externas** como ChatGPT, Claude o Gemini. Para cumplir esta política manteniendo un coste asumible para una pyme de 6 puestos:

- **Centralización en un único servidor local 24/7:** en lugar de instalar 6 tarjetas gráficas dedicadas en los puestos de trabajo, la GPU y los modelos abiertos residen en el servidor central junto con **Docker Compose** (Nextcloud + MariaDB, correo interno y automatizaciones).
- **Arquitectura en dos contenedores aislados:** `Ollama` actúa como motor de inferencia en la red interna de Docker (puerto `11434` **no expuesto** al exterior) y `Open WebUI` ofrece a los 6 empleados una interfaz web tipo chat desde el navegador, protegiendo las peticiones y manteniendo todos los documentos dentro de la LAN.
- **Ventaja operativa:** un solo equipo con respaldo **RAID 1**, monitorizado y encendido 24/7, simplifica actualizaciones, copias de seguridad y control de acceso, mientras los puestos administrativos y técnicos siguen siendo ligeros, silenciosos y de bajo consumo.

---

## 2. Modelos abiertos seleccionados y cálculo de VRAM (Fase 1)

Se compararon modelos candidatos en **Ollama Library (pestaña *Tags*)**, **Hugging Face (*Models / Model Card*)**, **Artificial Analysis (`open-source`)** y la **Calculadora de VRAM para LLMs**.

| Campo | Escenario 1 (Ofimática) | Escenario 2 (Técnico) |
| :--- | :--- | :--- |
| **Nombre y `tag` exacto** | `qwen3:14b-q4_K_M` | `qwen3-coder:30b` *(MoE 30B-A3B, Q4_K_M)* |
| **Creador y licencia comercial** | Alibaba / Qwen · **Apache 2.0** (uso comercial libre) | Alibaba / Qwen · **Apache 2.0** (uso comercial libre) |
| **Parámetros y arquitectura** | Denso · **14,8 B** parámetros | **MoE** · **30,5 B** totales / **3,3 B** activos por token |
| **Cuantización `GGUF`** | `Q4_K_M` (equilibrio calidad/VRAM) | `Q4_K_M` |
| **Ventana de contexto objetivo** | **32K tokens** (máx. nativo 40K en Ollama) | **32K tokens** con RAG (máx. nativo 256K) |
| **Soporte en español** | Excelente (redacción, resumen, correo formal) | Excelente (documentación, análisis y código) |
| **Motor de inferencia propuesto** | `Ollama` + `Open WebUI` en Docker | `Ollama` + `Open WebUI` en Docker |
| **Cálculo de VRAM** | **9,3 GB** pesos + **2,5 GB** *KV Cache* (32K) + **1,5 GB** margen = **13,3 GB** → **GPU 16 GB** | **19,0 GB** pesos + **2,8 GB** *KV Cache* GQA (32K) + **1,5 GB** margen = **23,3 GB** → **GPU 24 GB** |
| **Alternativa descartada y motivo** | `gemma3:12b-it-q4_K_M` (8,2 GB): licencia *Gemma Terms* con más condiciones que Apache 2.0; también `qwen3:8b-q4_K_M` por menor precisión en informes complejos | `qwen2.5-coder:32b-instruct-q4_K_M` (20 GB denso): más lento en concurrencia (32B activos frente a 3,3B del MoE) y menos margen de *KV Cache* en 24 GB |

> *[Espacio para captura del alumno: pestaña Tags de Ollama (`qwen3:14b-q4_K_M` y `qwen3-coder:30b`) y resultado de la Calculadora de VRAM confirmando que ambos caben sin offloading.]*

---

## 3. Documentación de los 4 equipos (Fases 2 y 3)

### 3.1. Servidor A1 — Docker + IA Ofimática (×1, 24/7)

| Categoría | Modelo exacto | Característica clave | Precio |
| :--- | :--- | :--- | :---: |
| Caja / Torre | Lian Li Lancool 216 (frontal de rejilla) | ATX/MicroATX/MiniITX/E-ATX · GPU ≤ 392 mm · 2×3,5" | 83 € |
| Placa base | ASUS TUF GAMING B760-PLUS WIFI D4 (DDR4) | LGA1700 · DDR4 (4 DIMM) · 3 M.2 · LAN 2,5 Gbps | ≈ 190 € |
| Procesador (CPU) | Intel Core i5-14400 | LGA1700 · 10c/16h · TDP 148 W · iGPU: Intel UHD 730 | 173 € |
| Refrigeración | Arctic Freezer 36 | Aire · 159 mm · hasta 220 W | 26 € |
| Memoria RAM | Corsair Vengeance LPX 16 GB DDR4-3200 | DDR4-3200 · 16 GB · h=34 mm | 138 € |
| Memoria RAM | Corsair Vengeance LPX 16 GB DDR4-3200 | DDR4-3200 · 16 GB · h=34 mm | 138 € |
| Tarjeta gráfica | NVIDIA RTX 4060 Ti 16 GB (MSI Ventus 2X) | 16 GB VRAM · 199 mm · TDP 165 W · HDMI/DisplayPort | ≈ 1000 € |
| Almacenamiento | WD Blue SN580 1 TB | NVME · 1 TB · M.2 2280 | ≈ 170 € |
| Almacenamiento | WD Red Plus 2 TB (NAS 24/7) | HDD · 2 TB · 3,5" | 167 € |
| Almacenamiento | WD Red Plus 2 TB (NAS 24/7) | HDD · 2 TB · 3,5" | 167 € |
| Fuente de alimentación | Seasonic Focus GX-650 | 650 W · 80 PLUS Gold · Modular: Sí (total) | ≈ 95 € |
| Monitor / Pantalla | Pantalla Full HD 24" — HDMI | 24" · 1920 × 1080 · HDMI · 25 W | ≈ 110 € |
| Sistema operativo | Debian 13 | Linux · Gratuita y de código abierto | 0 € |
| **TOTAL** | **Servidor A1 — Docker + IA Ofimática** | Pico torre: **402 W** (PSU rec. 600 W) · Monitor: **25 W** | **2457 €** |

- **Archivo JSON:** `servidor-a1-ia-ofimatica.json` · **Comprobación:** 0 errores, 0 avisos, `ℹ️ Unidades iguales aptas para RAID 1` · **Encendido:** `¡Arranca!` (Debian 13).
- **Vídeo y red:** Monitor Full HD 24" conectado por **HDMI** a la **RTX 4060 Ti 16 GB** · Ethernet **2,5 Gbps** integrado.

> *[Espacio para capturas de Servidor A1: interior 3D / Vista despiezada, modal de comprobación (0 errores, 0 avisos, RAID 1) y pantalla de encendido con Debian 13.]*

### 3.2. Servidor A2 — Docker + IA Técnica Avanzada (×1, 24/7)

| Categoría | Modelo exacto | Característica clave | Precio |
| :--- | :--- | :--- | :---: |
| Caja / Torre | Lian Li Lancool 216 (frontal de rejilla) | ATX/MicroATX/MiniITX/E-ATX · GPU ≤ 392 mm · 2×3,5" | 83 € |
| Placa base | ASUS TUF GAMING B760-PLUS WIFI D4 (DDR4) | LGA1700 · DDR4 (4 DIMM) · 3 M.2 · LAN 2,5 Gbps | ≈ 190 € |
| Procesador (CPU) | Intel Core i5-14500 | LGA1700 · 14c/20h · TDP 154 W · iGPU: Intel UHD 770 | 273 € |
| Refrigeración | Thermalright Peerless Assassin 120 SE (doble torre) | Aire · 155 mm · hasta 265 W | 45 € |
| Memoria RAM | Corsair Vengeance LPX 32 GB DDR4-3200 | DDR4-3200 · 32 GB · h=34 mm | ≈ 320 € |
| Memoria RAM | Corsair Vengeance LPX 32 GB DDR4-3200 | DDR4-3200 · 32 GB · h=34 mm | ≈ 320 € |
| Tarjeta gráfica | NVIDIA RTX A5000 24 GB (estación de trabajo) | 24 GB VRAM · 267 mm · TDP 230 W · DisplayPort | ≈ 2600 € |
| Almacenamiento | Kingston KC3000 2 TB | NVME · 2 TB · M.2 2280 | 428 € |
| Almacenamiento | Seagate IronWolf 4 TB (NAS 24/7) | HDD · 4 TB · 3,5" | 215 € |
| Almacenamiento | Seagate IronWolf 4 TB (NAS 24/7) | HDD · 4 TB · 3,5" | 215 € |
| Fuente de alimentación | Corsair RM750e | 750 W · 80 PLUS Gold · Modular: Sí (total) | 104 € |
| Monitor / Pantalla | Pantalla Full HD 24" — HDMI / DP / VGA | 24" · 1920 × 1080 · HDMI/DisplayPort/VGA · 25 W | ≈ 150 € |
| Sistema operativo | Debian 13 | Linux · Gratuita y de código abierto | 0 € |
| **TOTAL** | **Servidor A2 — Docker + IA Técnica Avanzada** | Pico torre: **473 W** (PSU rec. 700 W) · Monitor: **25 W** | **4943 €** |

- **Archivo JSON:** `servidor-a2-ia-tecnica.json` · **Comprobación:** 0 errores, 0 avisos, `ℹ️ Unidades iguales aptas para RAID 1` · **Encendido:** `¡Arranca!` (Debian 13).
- **Vídeo y red:** Monitor 24" multi-entrada conectado por **DisplayPort** a la **RTX A5000 24 GB** (única salida de vídeo de la tarjeta) · Ethernet **2,5 Gbps** integrado.

> *[Espacio para capturas de Servidor A2: interior 3D / Vista despiezada, modal de comprobación (0 errores, 0 avisos, RAID 1) y pantalla de encendido con Debian 13.]*

### 3.3. Perfil B — Puesto de administración / ofimática (×4 unidades)

| Categoría | Modelo exacto | Característica clave | Precio |
| :--- | :--- | :--- | :---: |
| Caja / Torre | Cooler Master MasterBox Q300L | MicroATX/MiniITX · GPU ≤ 360 mm · 1×3,5" | 77 € |
| Placa base | MSI PRO B760M-P DDR4 | LGA1700 · DDR4 (4 DIMM) · 2 M.2 · LAN 1 Gbps | 91 € |
| Procesador (CPU) | Intel Core i3-12100 | LGA1700 · 4c/8h · TDP 89 W · iGPU: Intel UHD 730 | 146 € |
| Refrigeración | Intel Laminar RM1 (el que viene con la CPU) | Aire · 47 mm · hasta 65 W | 0 € |
| Memoria RAM | Corsair Vengeance LPX 8 GB DDR4-3200 | DDR4-3200 · 8 GB · h=34 mm | 78 € |
| Memoria RAM | Corsair Vengeance LPX 8 GB DDR4-3200 | DDR4-3200 · 8 GB · h=34 mm | 78 € |
| Almacenamiento | WD Blue SN580 500 GB | NVME · 500 GB · M.2 2280 | ≈ 110 € |
| Fuente de alimentación | be quiet! System Power 10 450 W | 450 W · 80 PLUS Bronze · Modular: No | ≈ 50 € |
| Ventiladores de caja | Arctic P12 PWM 120 mm | 120 mm · 4 pines PWM | ≈ 8 € |
| Ventiladores de caja | Arctic P12 PWM 120 mm | 120 mm · 4 pines PWM | ≈ 8 € |
| Monitor / Pantalla | Pantalla Full HD 24" — HDMI | 24" · 1920 × 1080 · HDMI · 25 W | ≈ 110 € |
| Sistema operativo | Ubuntu 26.04 LTS | Linux · Gratuita y de código abierto | 0 € |
| **TOTAL** | **Perfil B — Puesto de administración / ofimática (×4)** | Pico torre: **155 W** (PSU rec. 300 W) · Monitor: **25 W** | **756 €** |

- **Archivo JSON:** `perfil-b-ofimatica.json` · **Comprobación:** 0 errores, 0 avisos · **Encendido:** `¡Arranca!` (Ubuntu 26.04 LTS).
- **Vídeo y red:** Monitor Full HD 24" conectado por **HDMI** a la **placa base** (iGPU Intel UHD 730) · Ethernet **1 Gbps** integrado.

> *[Espacio para capturas de Perfil B: interior 3D, modal de comprobación (0 errores, 0 avisos) y pantalla de encendido con Ubuntu 26.04 LTS.]*

### 3.4. Perfil C — Puesto técnico (×2 unidades)

| Categoría | Modelo exacto | Característica clave | Precio |
| :--- | :--- | :--- | :---: |
| Caja / Torre | Corsair 4000D Airflow | ATX/MicroATX/MiniITX · GPU ≤ 360 mm · 2×3,5" | 109 € |
| Placa base | ASUS TUF GAMING B760-PLUS WIFI D4 (DDR4) | LGA1700 · DDR4 (4 DIMM) · 3 M.2 · LAN 2,5 Gbps | ≈ 190 € |
| Procesador (CPU) | Intel Core i5-14400 | LGA1700 · 10c/16h · TDP 148 W · iGPU: Intel UHD 730 | 173 € |
| Refrigeración | Arctic Freezer 36 | Aire · 159 mm · hasta 220 W | 26 € |
| Memoria RAM | Corsair Vengeance LPX 16 GB DDR4-3200 | DDR4-3200 · 16 GB · h=34 mm | 138 € |
| Memoria RAM | Corsair Vengeance LPX 16 GB DDR4-3200 | DDR4-3200 · 16 GB · h=34 mm | 138 € |
| Almacenamiento | WD Blue SN580 1 TB | NVME · 1 TB · M.2 2280 | ≈ 170 € |
| Fuente de alimentación | Corsair CX550 | 550 W · 80 PLUS Bronze · Modular: No | 60 € |
| Monitor / Pantalla | Pantalla QHD 27" — DisplayPort | 27" · 2560 × 1440 · DisplayPort · 40 W | ≈ 200 € |
| Sistema operativo | Ubuntu 26.04 LTS | Linux · Gratuita y de código abierto | 0 € |
| **TOTAL** | **Perfil C — Puesto técnico (×2)** | Pico torre: **216 W** (PSU rec. 350 W) · Monitor: **40 W** | **1204 €** |

- **Archivo JSON:** `perfil-c-tecnico.json` · **Comprobación:** 0 errores, 0 avisos · **Encendido:** `¡Arranca!` (Ubuntu 26.04 LTS).
- **Vídeo y red:** Monitor QHD 27" conectado por **DisplayPort** a la **placa base** (iGPU Intel UHD 730; única entrada del monitor) · Ethernet **2,5 Gbps** integrado.

> *[Espacio para capturas de Perfil C: interior 3D, modal de comprobación (0 errores, 0 avisos) y pantalla de encendido con Ubuntu 26.04 LTS.]*

---

## 4. Comparativa Servidor A1 vs. Servidor A2 y presupuestos totales

| Característica | Servidor A1 (Ofimática) | Servidor A2 (Técnico) |
| :--- | :--- | :--- |
| **Modelo de IA local** | `qwen3:14b-q4_K_M` (14,8B denso) | `qwen3-coder:30b` (MoE 30,5B / 3,3B activos) |
| **GPU y VRAM** | RTX 4060 Ti **16 GB** (TDP 165 W) | RTX A5000 **24 GB** (TDP 230 W) |
| **CPU y refrigeración** | i5-14400 (10c/16h) + Arctic Freezer 36 | i5-14500 (14c/20h) + Peerless Assassin 120 SE |
| **RAM** | **32 GB** DDR4-3200 (2×16 GB, 2 libres) | **64 GB** DDR4-3200 (2×32 GB, 2 libres) |
| **Almacenamiento (SO + RAID 1)** | NVMe 1 TB + **2×2 TB WD Red Plus** | NVMe 2 TB + **2×4 TB IronWolf NAS** |
| **Red Ethernet** | 2,5 Gbps (integrado) | 2,5 Gbps (integrado) |
| **Consumo pico / energía anual** | 402 W pico · **819,4 kWh/año (147,49 €)** | 473 W pico · **1.087,0 kWh/año (195,66 €)** |
| **Precio total (con mant. y SO)** | **2457 €** | **4943 €** |

### Presupuesto total de la oficina

- **Opción 1 (con Servidor A1):** 1 × 2457 € + 4 × 756 € + 2 × 1204 € = **7889 €**
- **Opción 2 (con Servidor A2):** 1 × 4943 € + 4 × 756 € + 2 × 1204 € = **10.375 €**

### Recomendación razonada

- La **Opción 2 (Servidor A2)** supone **+2486 €** de inversión inicial y únicamente **+48,17 €/año** en factura eléctrica. Si los **2 puestos técnicos** van a usar la IA a diario para depuración de código y consultas **RAG** sobre PDFs/CSV extensos, la arquitectura MoE de `qwen3-coder:30b` con 64 GB de RAM y 2 TB NVMe se amortiza en pocos meses gracias al ahorro de tiempo y a la eficiencia de la RTX A5000 (230 W).
- La **Opción 1 (Servidor A1)** resulta preferible únicamente si el presupuesto inicial es muy ajustado y las tareas de la empresa se centran en ofimática y atención al cliente. Como la caja Lancool 216 admite GPUs de hasta 392 mm y la placa deja 2 ranuras DIMM y 2 M.2 libres, se podría escalar más adelante.

---

## 5. Análisis global de ingeniería

### 5.1. Conectividad de vídeo y red

| Equipo | Origen de señal de vídeo | Cable digital (sin adaptadores) | Ethernet por cable |
| :--- | :--- | :--- | :--- |
| **Servidor A1** | GPU dedicada (RTX 4060 Ti 16 GB) | **HDMI** → Monitor 24" Full HD | **2,5 Gbps** (integrado) |
| **Servidor A2** | GPU dedicada (RTX A5000 24 GB) | **DisplayPort** → Monitor 24" multi | **2,5 Gbps** (integrado) |
| **Perfil B (×4)** | Placa base (iGPU Intel UHD 730) | **HDMI** → Monitor 24" Full HD | **1 Gbps** (integrado) |
| **Perfil C (×2)** | Placa base (iGPU Intel UHD 730) | **DisplayPort** → Monitor 27" QHD | **2,5 Gbps** (integrado) |

### 5.2. Sistema operativo y licencias (impacto en 6 puestos)

| Opción de licenciamiento (6 puestos) | Coste total licencias | Condición principal |
| :--- | :---: | :--- |
| **Linux (Ubuntu 26.04 LTS en puestos + Debian 13 en servidor)** | **0 €** | Software libre, sin límite de equipos, Docker nativo y máxima estabilidad |
| **Windows 11 *OEM*** (4×Home 96 € + 2×Pro 113 €) | **610 €** *(6×Pro OEM: 678 €)* | **Ligada a la placa base**: no transferible si se sustituye la placa o el PC |
| **Windows 11 *Retail* / completa** (4×Home 145 € + 2×Pro 235 €) | **1.050 €** *(6×Pro Retail: 1.410 €)* | **Transferible** a otro equipo si se desinstala del anterior |

Se elige **Debian 13** en los servidores por estabilidad y mínimo consumo de recursos en segundo plano, y **Ubuntu 26.04 LTS** en los 6 puestos porque cubre ofimática (LibreOffice), navegador y herramientas de desarrollo/Docker nativo con **0 € en licencias**. Si algún programa de contabilidad exigiera Windows en administración, añadir licencias *OEM* en esos 4 puestos supondría +384 € (Home) o +452 € (Pro).

### 5.3. IA centralizada, Docker Compose y escalado

- **Centralizar la GPU frente a 6 GPUs dedicadas:** dotar a los 6 puestos de GPUs de 16 GB multiplicaría el gasto por más de 6.000 € solo en gráficas y dispararía el consumo y el ruido en la oficina. Un servidor central sirve a todos por red local con cola de peticiones.
- **Docker Compose frente a servidores físicos separados:** agrupar Nextcloud + MariaDB, correo interno, automatizaciones y el stack de IA (`Ollama` + `Open WebUI`) en contenedores dentro del mismo servidor elimina 3–4 máquinas adicionales, reduciendo hardware, espacio, mantenimiento y consumo eléctrico 24/7.
- **Criterio de escalado (A1 vs. A2 vs. multi-GPU / memoria unificada):** **A1** cubre asistentes 7B–14B con baja concurrencia; **A2** resuelve modelos 24B–32B densos o MoE (hasta 24 GB VRAM) con RAG; si la empresa necesitara modelos **70B+** o decenas de usuarios simultáneos, habría que dar el salto a una estación **multi-GPU** (p. ej. 2×24 GB) o a un sistema de **memoria unificada** de gran capacidad (64–128 GB con alto ancho de banda).

---

## 6. Estimación de consumo eléctrico anual y medidas de sostenibilidad

Cálculos realizados con una tarifa de referencia de **0,18 €/kWh** y **potencia media realista** (nunca la potencia máxima de la fuente):

- **Servidores 24/7 (8.760 h/año, monitor apagado habitualmente):** 2.000 h/año de inferencia activa + 6.760 h/año en reposo con Docker activo.
- **Puestos de trabajo (2.000 h/año = 8 h/día × 250 días laborables):** potencia media realista de la torre + consumo del monitor indicado en el simulador.

| Equipo / Tramo | Potencia media (W) | Horas/año | Energía (kWh/año) | Coste anual (€) |
| :--- | :---: | :---: | :---: | :---: |
| Servidor A1 — Inferencia activa | 190 | 2.000 | 380,0 | 68,40 |
| Servidor A1 — Reposo (Docker) | 65 | 6.760 | 439,4 | 79,09 |
| **Subtotal Servidor A1** | — | **8.760** | **819,4** | **147,49** |
| Servidor A2 — Inferencia activa | 290 | 2.000 | 580,0 | 104,40 |
| Servidor A2 — Reposo (Docker) | 75 | 6.760 | 507,0 | 91,26 |
| **Subtotal Servidor A2** | — | **8.760** | **1.087,0** | **195,66** |
| 4 × Perfil B (45 W torre + 25 W monitor = 70 W c/u) | 70 × 4 | 2.000 × 4 | 560,0 | 100,80 |
| 2 × Perfil C (75 W torre + 40 W monitor = 115 W c/u) | 115 × 2 | 2.000 × 2 | 460,0 | 82,80 |
| **TOTAL Oficina — Opción 1 (con A1)** | — | — | **1.839,4** | **331,09** |
| **TOTAL Oficina — Opción 2 (con A2)** | — | — | **2.107,0** | **379,26** |

### Medidas prácticas aplicadas a estos diseños

1. **Eficiencia energética:** ambos servidores montan fuentes **80 PLUS Gold** (menor pérdida térmica trabajando 24/7) y los puestos **80 PLUS Bronze**. En `compose.yaml` de Ollama se configura `OLLAMA_KEEP_ALIVE=5m` para descargar automáticamente el modelo de la VRAM tras 5 minutos sin consultas, devolviendo la GPU a estado *idle* fuera del horario laboral. Los 6 puestos aplican suspensión/apagado automático al finalizar la jornada; el servidor no se suspende porque mantiene Nextcloud, correo interno y tareas/copias nocturnas.
2. **Ampliabilidad y vida útil:** los 4 diseños dejan **2 ranuras DIMM libres** (A1 ampliable a 64 GB, A2 a 128 GB, B a 32 GB, C a 64 GB), ranuras **M.2 libres** (2 en A1/A2/C y 1 en B) y **puertos SATA disponibles** (2 libres en A1/A2 y 4 en B/C). La caja **Lancool 216** admite GPUs de hasta 392 mm y las fuentes Gold de 650/750 W dejan margen para actualizar la gráfica o añadir discos sin sustituir el servidor entero.
3. **Gestión responsable (reutilización y RAEE):** siempre que la oficina ya disponga de monitores digitales funcionales, teclados o ratones, se reutilizan para evitar residuos electrónicos y abaratar la compra (especialmente en los 4 puestos B). Al retirar equipos antiguos o discos sustituidos del RAID 1, se realiza previamente un **borrado seguro** (`nvme format` / ATA Secure Erase o destrucción de clave en discos cifrados) para cumplir la confidencialidad, y el hardware se entrega en un **punto limpio / ecoparque RAEE** autorizado.
