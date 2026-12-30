---
layout: default
title: Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D
description: Selección de modelos abiertos de IA local, diseño en simulador 3D de dos alternativas de servidor (Docker + IA) y puestos de trabajo con sistema operativo y prueba de encendido, licencias, presupuestos, consumo eléctrico anual e informe técnico (.odt y .pdf) en LibreOffice Writer.
---

# Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D

> [📊 **Presentación visual de hardware**](../../../../presentaciones/hardware/) · [🤖 **Presentación visual de IA local**](../../../../presentaciones/ia-local/) · [🛠️ **Guía práctica: IA local en Docker**](../guia-ia-local-docker) · [🖥️ **Simulador 3D de montaje**](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

La pequeña empresa/tienda del proyecto de los Temas 1 y 2 va a abrir una oficina con **6 puestos de trabajo** (**4 de administración/ofimática** y **2 técnicos**) y **1 servidor local encendido las 24 horas** para alojar sus contenedores Docker (Nextcloud, automatizaciones y correo interno) **además de asistentes de IA local**.

La empresa tiene **estrictamente prohibido enviar información confidencial** (datos de clientes, presupuestos, contabilidad o código fuente) a servidores externos en la nube (como ChatGPT, Claude o Gemini). Por ello, trabajarás como responsable de IT en **cuatro fases**:

1. **Fase 1 · Selección de 2 modelos abiertos de IA local y cálculo de VRAM** para dos escenarios reales de la oficina.
2. **Fase 2 · Diseño de los 2 servidores locales (`Servidor A1` y `Servidor A2`)** en el simulador 3D (Docker + IA 24/7).
3. **Fase 3 · Diseño de los 2 perfiles de puestos de trabajo (`Perfil B` y `Perfil C`)** en el simulador 3D.
4. **Fase 4 · Informe técnico en LibreOffice Writer (`.odt` y `.pdf`)** con comparativas, presupuestos totales, análisis de licencias, consumo eléctrico anual y medidas de sostenibilidad.

![Resumen visual de los 6 puestos de trabajo y el servidor local de la oficina](./resumen-oficina.png)

> **Trabajo individual y uso de la IA:** actividad individual. La inteligencia artificial externa está **prohibida** para redactar tu informe o hacer tus cálculos salvo autorización expresa del profesor para consultas puntuales. Todas las decisiones técnicas, búsquedas de modelos, montajes y estimaciones deben ser propias.
{: .alert-info}

---

## 🎯 Objetivos

1. Seleccionar y justificar modelos abiertos de **IA local** adaptados a distintos escenarios de empresa, calculando con precisión la **VRAM necesaria** (pesos, *KV Cache* y margen).
2. Diseñar, verificar y arrancar en el simulador 3D **dos alternativas de servidor local (Docker + IA)** y **dos perfiles de puestos de trabajo** con su sistema operativo, sin incompatibilidades ni cuellos de botella.
3. Contrastar la **compatibilidad física y lógica completa**, la conectividad de vídeo y red, la eficiencia económica y el impacto de las **licencias de sistema operativo** (Linux vs. Windows *Retail*/*OEM*).
4. Estimar de forma realista el **gasto eléctrico anual** de la oficina en ambos escenarios, proponer medidas concretas de eficiencia, ampliabilidad y **RAEE**, y documentarlo en un informe técnico **`.odt` y `.pdf`**.

---

## 🛠️ Cómo trabajar con el Simulador 3D

Antes de montar los 4 equipos en el [Simulador 3D de montaje de PC](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"}, repasa la [**Presentación visual de hardware**](../../../../presentaciones/hardware/) y ten en cuenta estas claves:

- **🎓 Modo Aprendizaje vs. 🔧 Modo Libre:** si es la primera vez que lo usas, puedes empezar montando el **`Perfil B`** con la guía de 13 pasos del **🎓 Modo Aprendizaje** y cambiar después a **🔧 Modo Libre** para el resto de equipos.
- **Catálogo y precios (`diciembre de 2026`):** usa el buscador (`AM5`, `DDR4`, `2,5 Gbps`, `NAS`, `DisplayPort`…), el **filtro «VRAM mínima»** en *Tarjeta gráfica* y los **Kits de RAM** (colocan dos módulos iguales en doble canal de un clic). El símbolo **`≈`** indica precio estimado.
- **Inspección 3D, predicción y ayudas:** el simulador **no avisa mientras montas** (una pieza levantada, sobre la mesa o un cable suelto indican error). Usa la **Vista despiezada**, el botón **👁** y varias fichas abiertas a la vez (**▾ Ver características** / **⤢ Ampliar**). Al pulsar **✔️ Comprobar compatibilidad** tendrás que **predecir** el resultado; fallar o pedir ayuda (*zona → pista → explicación*) **NO resta nota**: el historial viaja en el JSON para reflejar tu proceso de diagnóstico.
- **Sistema operativo y prueba de encendido (`⏻ Encender`):** instala un **Sistema operativo** en los 4 equipos y pulsa **⏻ Encender** para comprobar que llegan a **`¡Arranca!`** mostrando el logotipo del SO en pantalla.
- **Reutiliza `📄 Informe y presupuesto` (`.odt`):** al acabar cada equipo, descarga su `.odt` del simulador para aprovechar sus tablas de componentes, precios y consumos en LibreOffice Writer sin copiarlas a mano.

> ⚠️ **Exporta cada montaje antes de reiniciar o cerrar:** **💾 Guardar** solo persiste en el navegador de este ordenador y **🗑️ Reiniciar** borra las piezas, **✍ Mis decisiones** y las comprobaciones (no los montajes guardados con nombre). Al terminar cada uno de los **4 equipos**, rellena **✍ Mis decisiones**, pulsa **⬇ Exportar** (renombrando el JSON al nombre exacto pedido), descarga **📄 Informe y presupuesto** (`.odt`) y haz las capturas **antes** de reiniciar.
{: .alert-warning}

---

## Paso a paso de la actividad

### Fase 1. Selección de 2 modelos abiertos de IA local y cálculo de VRAM

Antes de empezar, repasa la [**Presentación visual de IA local**](../../../../presentaciones/ia-local/) (estimador de VRAM, RAG y lectura de fichas) y la [**Guía práctica: IA local en Docker**](../guia-ia-local-docker) (despliegue real con `Ollama` y `Open WebUI`).

#### Fuentes de consulta

- **[Ollama Library](https://ollama.com/library){: target="_blank" rel="noopener"}:** abre la pestaña **`Tags`** de cada modelo para ver versiones (`8b`, `14b`, `32b`…), cuantización, peso exacto en GB y ventana de contexto.
- **[Hugging Face — Models](https://huggingface.co/models){: target="_blank" rel="noopener"}:** filtra por `Text Generation` + `GGUF` y lee la **`Model Card`** (licencia comercial, español, contexto y variantes).
- **[Artificial Analysis (Open Weights)](https://artificialanalysis.ai/models/open-source){: target="_blank" rel="noopener"}** y **[Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard){: target="_blank" rel="noopener"}:** compara calidad (razonamiento, código) y velocidad entre modelos candidatos.
- **[Calculadora de VRAM para LLMs](https://huggingface.co/spaces/NyxKrage/LLM-Model-VRAM-Calculator){: target="_blank" rel="noopener"}:** contrasta tu estimación manual indicando modelo, cuantización y contexto (*KV Cache*).

#### Escenarios de selección

1. **Escenario 1 — Asistente de ofimática y atención al cliente (Uso general):**
   - **Perfil:** personal administrativo y comercial (4 puestos).
   - **Tareas:** redacción de correos, elaboración de informes a partir de borradores, resumen de reuniones y tratamiento de datos sensibles de clientes o presupuestos.
   - **Requisitos clave:** **rapidez de respuesta**, **excelente dominio del español** y **bajo consumo de recursos** para atender a varios empleados a la vez.
   - *Rango orientativo:* modelos ligeros/medios (p. ej. **`7B–14B` en `Q4_K_M` o `Q5_K_M`**) para GPU de **12–16 GB de VRAM**.

2. **Escenario 2 — Análisis de datos y desarrollo de software (Uso técnico avanzado):**
   - **Perfil:** analistas de datos y equipo de programación (2 puestos técnicos).
   - **Tareas:** lectura, extracción y cruce de información en documentos extensos (PDFs, Excel/CSV), además de generación, depuración y documentación de código interno.
   - **Requisitos clave:** **alta capacidad de razonamiento lógico**, **especialización en programación** y **ventana de contexto amplia** (`≥ 32K–128K` tokens).
   - *Rango orientativo:* modelos avanzados (p. ej. **`24B–32B` densos o MoE equivalente en `Q4_K_M` o `Q5_K_M`**) para GPU de **24–32 GB de VRAM**.

#### Qué debes hacer en esta fase

1. Busca al menos **dos modelos candidatos por escenario** en Ollama Library, Hugging Face y los *leaderboards* anteriores.
2. Elige **un modelo específico para cada escenario** comprobando su **licencia comercial**, soporte en español y disponibilidad en `GGUF`.
3. Calcula la **VRAM total desglosada** de cada modelo: **pesos + *KV Cache* + margen del motor** (para la ventana de contexto objetivo).
4. **Haz una captura de verificación** en la pestaña **`Tags`** de Ollama o en la **Calculadora de VRAM** y guarda los datos en una ficha técnica siguiendo esta plantilla *(la incluirás en el informe de la Fase 4)*:

| Campo | Escenario 1 (Ofimática) | Escenario 2 (Técnico) |
| :--- | :--- | :--- |
| **Nombre y `tag` exacto** | | |
| **Creador y licencia comercial** | | |
| **Parámetros y arquitectura** (densa o MoE: activos/totales) | | |
| **Cuantización `GGUF`** (`Q4_K_M`, `Q5_K_M`…) | | |
| **Ventana de contexto objetivo** (tokens) | | |
| **Soporte en español** | | |
| **Motor de inferencia propuesto** (Ollama, vLLM, llama.cpp…) | | |
| **Cálculo de VRAM** (pesos + *KV Cache* + margen = total GB) | | |
| **Alternativa descartada y motivo** | | |

---

## 📋 Requisitos funcionales de los 4 equipos

Antes de abrir el simulador, revisa la carga de trabajo, los requisitos funcionales y los rangos de precio orientativos de cada equipo:

| Requisito | Servidor A1 (×1, 24/7) | Servidor A2 (×1, 24/7) | Perfil B (×4) | Perfil C (×2) |
| :--- | :--- | :--- | :--- | :--- |
| **Carga de trabajo** | Docker 24/7 (Nextcloud + MariaDB, correo, automatizaciones) + **modelo IA del Escenario 1** íntegro en VRAM | Docker 24/7 + **modelo IA del Escenario 2** (razonamiento, código, contexto largo y **RAG**) íntegro en VRAM | Administración y ofimática (navegador, suite ofimática, facturación web, correo, Nextcloud y acceso web a la IA) | Entornos de desarrollo, Cisco Packet Tracer, Docker local, máquinas virtuales puntuales y acceso a la IA técnica |
| **Requisitos clave de diseño** | Servicio continuo 24/7 eficiente, **tolerancia al fallo de un disco** (RAID 1) en datos de empresa, almacenamiento rápido para SO/contenedores/modelos, buena ventilación, red cableada y monitor de mantenimiento | Servicio 24/7 de alta eficiencia, **tolerancia al fallo de un disco** (RAID 1), mayor capacidad rápida para varios modelos e índices RAG, refrigeración robusta, **red local de alta velocidad** y monitor de mantenimiento | Equipo equilibrado, eficiente y **sin hardware innecesario** (la IA corre en el servidor), pantalla de oficina con conexión digital y red cableada | Buen rendimiento multitarea y memoria holgada para desarrollo/virtualización, almacenamiento rápido y amplio, pantalla cómoda para programar con conexión digital y red cableada |
| **Sistema operativo** | Linux de servidor (0 €) | Linux de servidor (0 €) | A elegir y justificar (Linux o Windows) | A elegir y justificar (Linux o Windows) |
| **Rango orientativo** *(con monitor y SO)* | **≈ 1.800 – 2.900 €** | **≈ 3.200 – 6.500 €** *(superior si eliges GPU de 32 GB)* | **≈ 650 – 950 €** *(+ licencia si eliges Windows)* | **≈ 900 – 1.600 €** *(según plataforma, pantalla y licencia)* |
| **Archivo JSON** | `servidor-a1-ia-ofimatica.json` | `servidor-a2-ia-tecnica.json` | `perfil-b-ofimatica.json` | `perfil-c-tecnico.json` |

> **Tú decides los componentes:** el dimensionamiento concreto de cada pieza (CPU, placa base, RAM, GPU, almacenamiento, refrigeración, fuente, caja, monitor y cableado) es **decisión técnica tuya** a partir de las fichas del simulador y de tu cálculo de VRAM de la Fase 1. Los rangos orientativos (`diciembre de 2026`) no son un tope rígido, pero se valorará la eficiencia económica y evitar sobredimensionamientos injustificados.
{: .alert-info}

---

### Fase 2. Diseño de los 2 servidores locales (`Servidor A1` y `Servidor A2`)

Ambos servidores alojarán **Linux + Docker Compose** (Nextcloud + MariaDB, correo interno, automatizaciones e interfaz web de IA) y deben quedar con **0 errores, 0 avisos**, la nota informativa **`ℹ️ Unidades iguales aptas para RAID 1`** y **`¡Arranca!`** con Linux en **`⏻ Encender`**.

#### 1. Servidor A1 — Docker + IA Ofimática (Escenario 1)

1. Dimensiona la **GPU** a partir de tu cálculo de VRAM de la Fase 1 (Escenario 1) para alojar el modelo íntegro sin *offloading*.
2. Elige **CPU, placa base, memoria RAM, refrigeración, caja y almacenamiento rápido** dimensionados para alojar Docker 24/7 junto con el asistente de ofimática, dejando margen razonable para futuras ampliaciones.
3. Añade **redundancia frente al fallo de un disco** para los datos críticos de la empresa y comprueba que el simulador muestre la nota **`ℹ️ Unidades iguales aptas para RAID 1`**.
4. Completa el diseño con **alimentación eficiente y dimensionada para operación 24/7**, **red Ethernet por cable**, **monitor de mantenimiento** con conexión digital compatible y un **sistema operativo Linux de servidor**.
5. Pulsa **✔️ Comprobar compatibilidad** (`0 errores`, `0 avisos` y aviso de RAID 1) y **⏻ Encender** (`¡Arranca!`). Haz las **capturas** del interior 3D (o vista despiezada), del resultado de la comprobación y del arranque con Linux.
6. Completa **✍ Mis decisiones** con:
   - **Uso y presupuesto** del equipo.
   - **Justificación del dimensionamiento y compatibilidad física/lógica verificada** en este montaje (socket, RAM, TDP/refrigeración, espacio en caja, bahías y discos, conectores y margen de la fuente, salida de vídeo y red).
   - **Correcciones** aplicadas si hubo fallos al comprobar.
7. Pulsa **⬇ Exportar** renombrando el archivo a **`servidor-a1-ia-ofimatica.json`** y descarga **📄 Informe y presupuesto** (`.odt`).

#### 2. Servidor A2 — Docker + IA Técnica Avanzada (Escenario 2)

1. Pulsa **🗑️ Reiniciar** y escala el diseño para cubrir el **Escenario 2** (modelo técnico con ventana amplia sin *offloading* y base de datos vectorial **RAG**).
2. Dimensiona la **GPU** según tu cálculo de VRAM de la Fase 1 y escala **memoria RAM, CPU, refrigeración y almacenamiento rápido** para soportar varios modelos descargados, índices RAG y carga concurrente, manteniendo la redundancia **RAID 1**.
3. Prioriza **alta eficiencia energética**, un buen **flujo de aire** y **red Ethernet de alta velocidad**. Revisa cuidadosamente en las fichas la compatibilidad física (longitud/grosor de GPU, disipador y bahías) y de vídeo (salidas disponibles y monitor de mantenimiento) e instala un **SO Linux de servidor**.
4. Comprueba (`0 errores`, `0 avisos` y aviso de RAID 1), enciende (**`¡Arranca!`** con Linux) y toma las **capturas**.
5. Rellena **✍ Mis decisiones** con la justificación del escalado, la compatibilidad física/lógica concreta de este servidor y los errores corregidos.
6. Exporta **`servidor-a2-ia-tecnica.json`** y descarga su **`.odt`** base.

---

### Fase 3. Diseño de los 2 perfiles de puestos de trabajo (`Perfil B` y `Perfil C`)

Los puestos de trabajo acceden a Nextcloud y a la IA local del servidor **a través del navegador**. Ambos deben quedar con **0 errores, 0 avisos** y llegar a **`¡Arranca!`** con el logotipo de su sistema operativo.

#### 1. Perfil B — Puesto de administración / ofimática (4 unidades)

1. Pulsa **🗑️ Reiniciar** *(si es tu primera vez en el simulador, puedes empezar este equipo en **🎓 Modo Aprendizaje**)*.
2. Ten presente que se adquirirán **4 unidades** (cualquier sobrecoste innecesario se multiplica por 4) y que las tareas pesadas de IA se ejecutan en el servidor. Dimensiona **CPU, memoria RAM, almacenamiento, caja, refrigeración, alimentación eficiente, red cableada, pantalla de oficina con conexión digital compatible** y el **sistema operativo elegido y justificado**, evitando hardware innecesario para ofimática.
3. Comprueba (`0 errores`, `0 avisos`), enciende (**`¡Arranca!`**) y haz las **capturas**.
4. Completa **✍ Mis decisiones** (uso, justificación del dimensionamiento, compatibilidad y SO de este puesto, y errores corregidos), exporta **`perfil-b-ofimatica.json`** y descarga su **`.odt`** base.

#### 2. Perfil C — Puesto técnico (2 unidades)

1. Pulsa **🗑️ Reiniciar** y diseña un equipo pensado para **entornos de desarrollo, Cisco Packet Tracer, Docker local y máquinas virtuales puntuales**, además de acceder al servidor de IA técnica.
2. Dimensiona **CPU, memoria RAM, almacenamiento rápido, ventilación, alimentación eficiente, red cableada, pantalla adecuada para programar y analizar datos** (verificando puertos y cable digital en las fichas) y el **sistema operativo elegido y justificado**.
3. Comprueba (`0 errores`, `0 avisos`), enciende (**`¡Arranca!`**) y haz las **capturas**.
4. Completa **✍ Mis decisiones** (justificación técnica, compatibilidad específica y SO de este puesto, y errores corregidos), exporta **`perfil-c-tecnico.json`** y descarga su **`.odt`** base.

---

### Fase 4. Elaboración del informe técnico en LibreOffice Writer (`.odt` y `.pdf`)

1. Abre en **LibreOffice Writer** el `.odt` descargado del simulador para el **`Servidor A1`** y guárdalo como **`informe_hardware_ia.odt`**.
2. Integra dentro de este documento las tablas de componentes, precios y consumos de los otros tres `.odt` (`A2`, `B` y `C`) para **evitar copiar tablas a mano**, y aplica estilos limpios (títulos, índice o secciones claras, encabezados y pies de página).

> **Reparto de roles (sin repetir trabajo):** la justificación pieza a pieza, la compatibilidad física/lógica detallada y los fallos corregidos al montar **cada equipo** ya van en **`✍ Mis decisiones`** de su respectivo JSON. En este informe céntrate en la **IA local, las evidencias visuales, las comparativas, los presupuestos y el análisis global de ingeniería**.
{: .alert-info}

Incluye estos **6 apartados** en **`informe_hardware_ia.odt`**:

1. **Portada / cabecera y justificación aplicada de IA local:**
   - Tu nombre, grupo y título de la actividad.
   - Breve justificación **aplicada a la empresa** explicando por qué conviene desplegar IA local centralizada (motor de inferencia como `Ollama` o `vLLM` + interfaz web `Open WebUI` en Docker; consulta la [Guía práctica de IA local en Docker](../guia-ia-local-docker)) frente a servicios en la nube para cumplir la política de confidencialidad *(no copies definiciones genéricas de la presentación)*.

2. **Modelos abiertos seleccionados y cálculo de VRAM (Fase 1):**
   - La tabla de **fichas técnicas** de tus 2 modelos (plantilla de la Fase 1) con su cálculo desglosado de VRAM y la alternativa descartada.
   - Las **capturas de verificación** en la pestaña *Tags* de Ollama o en la Calculadora de VRAM.

3. **Documentación de los 4 equipos (Fases 2 y 3):**
   - Para cada equipo (`Servidor A1`, `Servidor A2`, `Perfil B` y `Perfil C`):
     - **Tabla de componentes y precios unitarios** importada del `.odt` del simulador (incluyendo monitor y sistema operativo; marca con `≈` los estimados).
     - **Captura del montaje 3D** (se valora usar **Vista despiezada** o **👁**) y de **`⏻ Encender`** confirmando **`¡Arranca!`** con el logotipo del sistema operativo.
     - **Captura del modal «Resultado de la comprobación»** con **0 errores y 0 avisos** (`✅ ¡Montaje compatible!`), mostrando el aviso de **RAID 1** en los servidores y la tabla de consumo estimado.

4. **Comparativa `Servidor A1` vs. `Servidor A2` y presupuestos totales de la oficina:**
   - Completa esta **tabla comparativa** y añade una **recomendación razonada** (técnica y económica) para la empresa:

| Característica | Servidor A1 (Ofimática) | Servidor A2 (Técnico) |
| :--- | :--- | :--- |
| **Modelo de IA local** | | |
| **GPU y VRAM** | | |
| **CPU y refrigeración** | | |
| **RAM** | | |
| **Almacenamiento (SO + RAID 1)** | | |
| **Red Ethernet** | | |
| **Consumo pico / medio anual** | | |
| **Precio total (con mant. y SO)** | | |

   - Calcula el **presupuesto total de toda la oficina** en las dos opciones:
     - **Opción 1 (con Servidor A1):** `1×Servidor A1 + 4×Perfil B + 2×Perfil C`
     - **Opción 2 (con Servidor A2):** `1×Servidor A2 + 4×Perfil B + 2×Perfil C`

5. **Análisis global de ingeniería (conectividad, licencias, Docker y escalado):**
   - **Conectividad de vídeo y red:** resume desde qué salida conectas el monitor en cada equipo, qué cable digital sin adaptadores utilizas en ambos extremos y qué velocidad Ethernet por cable ofrece cada configuración.
   - **Sistema operativo y licencias (×6 puestos):** justifica el SO elegido en servidores y puestos, y compara coste y condiciones entre **Linux (0 €)**, **Windows 11 *OEM*** (ligado a placa base) y **Windows 11 *Retail*/completa** (transferible) multiplicadas por los **6 puestos** (consulta la [Presentación visual de hardware](../../../../presentaciones/hardware/)).
   - **IA centralizada, Docker y escalado:** explica por qué centralizar la GPU en un servidor con `Ollama`/`Open WebUI` en Docker evita comprar 6 GPUs dedicadas, por qué Docker Compose ahorra costes frente a servidores físicos separados (Nextcloud, correo, automatizaciones, IA) y en qué caso real tendría sentido elegir **Servidor A1**, **Servidor A2** o una alternativa **multi-GPU / memoria unificada**.

6. **Estimación de consumo eléctrico anual y medidas de sostenibilidad:**
   - Repasa las fórmulas y la diferencia entre potencia nominal, pico estimado y potencia media real en la [Presentación visual de hardware](../../../../presentaciones/hardware/).
   - Con un precio de referencia de **`0,18 €/kWh`**, utiliza **potencia media realista**:
     - **Servidores 24/7 (`8.760 h/año`)** *(monitor de mantenimiento apagado habitualmente)*:
       - **Inferencia activa (`2.000 h/año`):** orientativo **150–250 W** en A1 y **250–400 W** en A2 *(ajusta al alza de forma razonada si la GPU supera los 400 W de TDP)*.
       - **Reposo con Docker activo (`6.760 h/año`):** GPU en *idle* (orientativo **55–90 W**).
     - **Puestos de trabajo (`4×Perfil B + 2×Perfil C`):** **8 h/día × 250 días laborables = `2.000 h/año`** cada uno (**torre + consumo del monitor** que indica su ficha en el simulador).
   - Completa esta **tabla de consumo eléctrico anual**:

| Equipo / Tramo | Potencia media (W) | Horas/año | Energía (kWh/año) | Coste anual (€) |
| :--- | :---: | :---: | :---: | :---: |
| Servidor A1 — Inferencia activa | | 2.000 | | |
| Servidor A1 — Reposo (Docker) | | 6.760 | | |
| **Subtotal Servidor A1** | — | **8.760** | | |
| Servidor A2 — Inferencia activa | | 2.000 | | |
| Servidor A2 — Reposo (Docker) | | 6.760 | | |
| **Subtotal Servidor A2** | — | **8.760** | | |
| 4 × Perfil B (torre + monitor) | | 2.000 × 4 | | |
| 2 × Perfil C (torre + monitor) | | 2.000 × 2 | | |
| **TOTAL Oficina — Opción 1 (con A1)** | — | — | | |
| **TOTAL Oficina — Opción 2 (con A2)** | — | — | | |

   - Añade **3 medidas prácticas** aplicadas concretamente a tus diseños:
     1. **Eficiencia energética:** certificación 80 Plus elegida, descarga automática de modelos de la VRAM tras un tiempo sin uso (p. ej. parámetro `keep_alive` en Ollama para reducir el consumo *idle* fuera de horario) y suspensión/apagado en los puestos (explicando por qué no se suspende el servidor 24/7).
     2. **Ampliabilidad y vida útil:** qué ranuras de RAM, M.2, PCIe, bahías y margen de fuente/caja quedan libres en tus montajes para futuras ampliaciones.
     3. **Gestión responsable (reutilización y RAEE):** reutilización de periféricos/monitores funcionales y retirada de equipos obsoletos en puntos limpios **RAEE** tras el **borrado seguro de los discos** (crítico por la confidencialidad de la empresa).

3. Cuando esté terminado, exporta el documento desde LibreOffice Writer a **`informe_hardware_ia.pdf`**.

---

## 📤 Entrega en Aules

Sube a la tarea de **Aules** estos **6 archivos obligatorios** (sueltos o comprimidos en `hardware_ia_tuapellido_tunombre.zip`):

1. **`servidor-a1-ia-ofimatica.json`** — montaje del Servidor A1 (0 errores, 0 avisos, RAID 1, `¡Arranca!` con Linux, `✍ Mis decisiones` completo e historial).
2. **`servidor-a2-ia-tecnica.json`** — montaje del Servidor A2 (0 errores, 0 avisos, RAID 1, `¡Arranca!` con Linux, `✍ Mis decisiones` completo e historial).
3. **`perfil-b-ofimatica.json`** — montaje del Perfil B (0 errores, 0 avisos, equilibrado para ofimática, `¡Arranca!` con su SO, `✍ Mis decisiones` completo e historial).
4. **`perfil-c-tecnico.json`** — montaje del Perfil C (0 errores, 0 avisos, `¡Arranca!` con su SO, `✍ Mis decisiones` completo e historial).
5. **`informe_hardware_ia.odt`** — informe editable en LibreOffice Writer elaborado a partir de los `.odt` del simulador.
6. **`informe_hardware_ia.pdf`** — exportación en PDF del mismo informe.

> ⚠️ **Revisa antes de entregar:** asegúrate de que los nombres de archivo coinciden exactamente, de que los 4 `.json` se pueden volver a importar en el simulador y de que pulsaste **✔️ Comprobar compatibilidad** antes de exportar cada uno.
{: .alert-warning}

> **Comprobación en aula:** los archivos JSON y el informe pueden ser contrastados por el profesor mediante una breve explicación o modificación en directo sobre cualquiera de los 4 montajes.
{: .alert-info}

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Selección de modelos de IA local y cálculo de VRAM** (máx. 2 puntos) | **0 puntos:** No justifica la IA local aplicada ni selecciona modelos adecuados o falta el cálculo de VRAM. | **0,5 puntos:** Justificación superficial o selección sin detallar parámetros, cuantización o contexto, o con errores graves de VRAM. | **1 punto:** Justificación correcta y dos modelos adecuados, aunque con carencias en fuentes, licencias, descarte o *KV Cache*. | **2 puntos:** Justificación aplicada clara de la IA local, fichas completas verificadas en Ollama/Hugging Face con captura, cálculo de VRAM preciso (pesos + *KV Cache* + margen) y alternativa descartada razonada. |
| **Diseño de los dos servidores de IA local y Docker (A1 y A2)** (máx. 3 puntos) | **0 puntos:** No entrega ambos JSON o presentan incompatibilidades graves, no arrancan o tienen VRAM insuficiente. | **1 punto:** Solo diseña un servidor o mantiene desequilibrios importantes (sin RAID 1, poca RAM, fuente sin certificar, sin Linux o GPU mal dimensionada). | **2 puntos:** Ambos servidores son compatibles, arrancan y alojan los modelos elegidos, aunque con avisos o margen de mejora en refrigeración, ampliabilidad, eficiencia económica o comparativa A1 vs. A2. | **3 puntos:** Servidores A1 y A2 bien diferenciados, 0 errores y 0 avisos en los JSON, aviso de RAID 1, Linux arrancando en `Encender`, VRAM/RAM/red/80 Plus adecuados, «Mis decisiones» completo y comparativa A1 vs. A2 razonada. |
| **Diseño de los puestos de trabajo (Perfiles B y C) y presupuestos totales** (máx. 2 puntos) | **0 puntos:** No diseña ambos perfiles, no entrega los JSON o presentan incompatibilidades graves. | **0,5 puntos:** Solo diseña un perfil o no diferencia ofimática de técnico, omite el SO o faltan los presupuestos totales. | **1 punto:** Ambos perfiles compatibles, con SO y presupuestos calculados, aunque con algún ajuste mejorable en equilibrio, monitor, eficiencia económica o tablas de piezas. | **2 puntos:** Perfiles B y C bien diferenciados, 0 errores y 0 avisos en los JSON, arrancando con su SO, ofimática bien dimensionada sin sobrecostes innecesarios, «Mis decisiones» completo, tablas de los 4 equipos y presupuestos exactos de Opción 1 y Opción 2. |
| **Consumo eléctrico anual, licencias de SO y sostenibilidad** (máx. 2 puntos) | **0 puntos:** No realiza el cálculo eléctrico ni analiza licencias ni propone medidas de eficiencia y sostenibilidad. | **0,5 puntos:** Omite el análisis de licencias, comete errores matemáticos graves en el consumo (p. ej. usa W máximos de la fuente) o propone medidas genéricas. | **1 punto:** Cálculos eléctricos correctos (kWh y €), aunque algún apartado de licencias ×6 puestos o de las 3 medidas prácticas (eficiencia, ampliabilidad, RAEE) es superficial. | **2 puntos:** Cálculos exactos en dos tramos horarios en servidores y 2.000 h/año en puestos con monitor, análisis preciso de licencias (Linux vs. Windows OEM/Retail ×6) y 3 medidas concretas aplicadas a sus diseños (`keep_alive`, ampliabilidad y borrado seguro/RAEE). |
| **Informe técnico (.odt y .pdf), evidencias y visión de conjunto** (máx. 1 punto) | **0 puntos:** Faltan el `.odt` y el `.pdf` o la mayoría de capturas y apartados esenciales. | **0,25 puntos:** Entrega incompleta (falta `.odt` o `.pdf`, faltan capturas de varios equipos o no incluye historial de comprobaciones). | **0,5 puntos:** Entrega `.odt` y `.pdf` con capturas, aunque falta detalle en conectividad, IA centralizada, Docker o alternativas multi-GPU/memoria unificada. | **1 punto:** Entrega completa y bien maquetada (`informe_hardware_ia.odt` y `.pdf` desde el simulador + 4 JSON con historial), capturas claras de los 4 equipos y análisis sólido de conectividad, IA centralizada, Docker y escalado multi-GPU/memoria unificada. |
| **Entrega en plazo** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso grave injustificado. | **-1,5 puntos:** Entrega con retraso importante. | **-1 punto:** Entrega con un pequeño retraso. | **0 puntos:** Entrega dentro del plazo establecido. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **2.1:** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
