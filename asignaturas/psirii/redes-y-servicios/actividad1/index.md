---
layout: default
title: Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D
description: Documentación sobre IA local, selección de modelos abiertos y diseño en simulador 3D de dos alternativas de servidor (Docker + IA local) y puestos de trabajo, compatibilidad, conectividad, equilibrio y consumo eléctrico.
---

# Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D

> [📊 **Presentación visual de hardware**](../presentacion-hardware/) · [🤖 **Presentación visual de IA local**](../presentacion-ia-local/) · [📖 **Apuntes 1: Arquitectura y diseño**](../apuntes-hardware) · [🖥️ **Simulador 3D de montaje**](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

La pequeña empresa/tienda del proyecto de los Temas 1 y 2 va a abrir una oficina con **6 puestos de trabajo** (**4 de administración/ofimática** y **2 técnicos**) y **1 servidor local encendido las 24 horas** para alojar sus contenedores Docker (Nextcloud, automatizaciones y correo interno) **además de asistentes de IA local**.

La empresa desea incorporar la inteligencia artificial a su flujo de trabajo diario, pero tiene **estrictamente prohibido enviar información confidencial** (datos de clientes, presupuestos, contabilidad o código fuente) a servidores externos en la nube (como ChatGPT, Claude o Gemini). Por ello, el departamento de IT te encarga:

1. **Documentarte sobre IA local** y seleccionar **2 modelos abiertos** adaptados a dos escenarios de uso distintos.
2. **Diseñar en el [Simulador 3D de montaje de PC](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} 4 configuraciones completas** (todas con **0 errores y 0 avisos**):
   - **2 presupuestos comparativos de servidor local** (`Servidor A1` para IA de ofimática y `Servidor A2` para IA técnica avanzada, ambos alojando también Docker 24/7).
   - **1 presupuesto de puesto de administración / ofimática (`Perfil B`, 4 unidades)**.
   - **1 presupuesto de puesto técnico (`Perfil C`, 2 unidades)**.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **4 sesiones**). La inteligencia artificial externa está **prohibida** para redactar tu informe o hacer tus cálculos salvo autorización expresa del profesor para consultas puntuales. Todas las decisiones técnicas, búsquedas de modelos, montajes y estimaciones deben ser propias.
{: .alert-info}

---

## 🎯 Objetivos

1. Comprender qué es la **IA local**, sus ventajas e inconvenientes, y los conceptos clave para elegir modelos abiertos (parámetros, arquitectura densa/MoE, cuantización, ventana de contexto, KV Cache, VRAM y RAG).
2. Dimensionar y diseñar en el simulador 3D **dos presupuestos alternativos de servidor local (Docker + IA)** y **dos perfiles de puestos de trabajo** adaptados a usos distintos sin cuellos de botella ni sobredimensionados injustificados.
3. Verificar la **compatibilidad física y lógica completa** (socket, TDP y refrigeración, formato de caja/placa/fuente, longitud de GPU, DDR4/DDR5 en doble canal, ranuras M.2/SATA/bahías, conectores de energía, salida de vídeo y red Ethernet).
4. Estimar de forma realista el **gasto eléctrico anual** de la oficina en ambos escenarios de servidor y aplicar buenas prácticas de eficiencia, ampliabilidad y gestión de residuos (**RAEE**).

---

## 📌 Paso a paso

### Paso 1: Documentación sobre IA local y selección de 2 modelos abiertos

#### 1.1. ¿Qué es la IA local y en qué conceptos clave debes fijarte?

La **IA local** (*self-hosted* o *on-premise*) consiste en descargar y ejecutar modelos de lenguaje grandes (**LLM**) directamente en un ordenador o servidor propio, sin depender de APIs en la nube. Ofrece **privacidad total** (ningún dato sale de la red de la empresa), **ausencia de cuotas por token** y **funcionamiento incluso sin conexión a internet**; a cambio, exige invertir en hardware adecuado (especialmente **GPU con VRAM suficiente**) y asumir su consumo eléctrico y mantenimiento.

Para ejecutarlos en el servidor se utilizan **motores de inferencia** como **Ollama**, **LM Studio**, **llama.cpp** o **vLLM**, normalmente acompañados de una interfaz web interna desplegada en Docker (por ejemplo, **Open WebUI**) para que toda la oficina acceda desde el navegador sin instalar nada potente en cada puesto.

Antes de elegir un modelo, investiga y ten presentes estos **conceptos clave**:

| Concepto | ¿Qué significa? | ¿En qué debes fijarte? |
| :--- | :--- | :--- |
| **Número de parámetros** (`7B`, `8B`, `14B`, `27B`, `32B`, `70B`...) | Cantidad de pesos numéricos (*billions* = miles de millones) que forman el «conocimiento» del modelo. | Más parámetros suele implicar mayor capacidad de razonamiento y calidad en código, pero también **más VRAM necesaria** y menor velocidad. |
| **Arquitectura densa vs. MoE** (*Mixture of Experts*) | Un modelo **denso** activa todos sus parámetros en cada token; un **MoE** solo activa un subconjunto (p. ej. `30B` totales con `3B` activos). | En un MoE la velocidad depende de los parámetros **activos**, pero la **VRAM requerida depende de los parámetros totales** porque todo el modelo debe residir en memoria. |
| **Cuantización y formato `GGUF`** (`FP16`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`...) | Técnica que reduce la precisión numérica de cada peso (p. ej. de 16 bits a 4 bits) para ocupar menos memoria y acelerar la inferencia. | **`Q4_K_M`** ofrece el mejor equilibrio entre tamaño y calidad; **`Q5_K_M`** o **`Q8_0`** mejoran la fidelidad a costa de más VRAM. El formato **`GGUF`** es el estándar en Ollama y `llama.cpp`. |
| **Ventana de contexto y *KV Cache*** (`8K`, `32K`, `128K` tokens) | Cantidad máxima de texto (instrucciones + documentos + historial de conversación) que el modelo puede procesar de una vez. | Una ventana amplia para PDFs o código largos consume memoria extra en la llamada **KV Cache**, que también debe caber en la VRAM (crece con el contexto y el número de usuarios simultáneos). |
| **VRAM vs. RAM del sistema** | La **VRAM** es la memoria ultrarrápida de la tarjeta gráfica; la **RAM** es la memoria principal del equipo. | El modelo **debe caber íntegro en la VRAM**. Si no cabe, parte se descarga a la RAM/CPU (*offloading*) y la velocidad cae drásticamente, creando un **cuello de botella**. |
| **RAG y bases de datos vectoriales** | *Retrieval-Augmented Generation*: trocea documentos propios (PDFs, CSV, manuales), los guarda en una **BD vectorial** y pasa solo los fragmentos relevantes al modelo. | Permite consultar archivos extensos de la empresa sin saturar la ventana de contexto; requiere **RAM del sistema** y **SSD NVMe rápido** para indexar y leer los datos. |
| **Licencia abierta (*open weights*) y español** | Condiciones de uso comercial y calidad real en el idioma de la empresa. | Comprueba que la licencia permita **uso comercial interno** (Apache 2.0, MIT, Llama, Gemma, Qwen...) y que el modelo tenga buen rendimiento real en **español**. |

##### Cómo estimar la VRAM necesaria (fórmula práctica)

Para hacer una primera estimación manual del espacio que ocupará un modelo cuantizado en VRAM:

$$\text{VRAM}_{\text{pesos}} \approx \text{Parámetros (B)} \times \frac{\text{bits de cuantización}}{8}$$

$$\text{VRAM}_{\text{total}} \approx \text{VRAM}_{\text{pesos}} + \text{KV Cache (contexto)} + \text{Margen motor/CUDA (1–2 GB)}$$

**Regla orientativa para los pesos del modelo:**
- **`FP16`** (16 bits): ~2 GB por cada mil millones de parámetros (`1B`).
- **`Q8_0`** (8 bits): ~1,0–1,1 GB por cada `1B`.
- **`Q5_K_M`** (5 bits): ~0,7–0,75 GB por cada `1B`.
- **`Q4_K_M`** (4 bits): ~0,55–0,65 GB por cada `1B` (p. ej. un modelo de `8B` ocupa ~4,9–5,2 GB; uno de `32B` ocupa ~19–20 GB).

A esa cifra súmale entre **2 y 8 GB adicionales** (o más si configuras ventanas muy largas o varias peticiones concurrentes) para la **KV Cache** y el entorno del motor de inferencia. Puedes contrastar siempre tu cálculo con el tamaño real exacto que aparece en la pestaña *Tags* de Ollama.

---

#### 1.2. ¿Dónde debes buscar y comparar modelos?

Consulta estas fuentes oficiales y especializadas para investigar antes de decidir:

- **[Catálogo de Ollama](https://ollama.com/library){: target="_blank" rel="noopener"}:** ideal para explorar modelos populares (`Qwen`, `Gemma`, `Llama`, `Mistral`, `DeepSeek`, etc.). Entra en la ficha del modelo y abre la pestaña **`Tags`**: verás las distintas versiones por tamaño (`8b`, `14b`, `32b`...), el **nivel de cuantización**, el **peso exacto en GB** y la **ventana de contexto**.
- **[Hugging Face — Models](https://huggingface.co/models){: target="_blank" rel="noopener"}:** repositorio principal de modelos abiertos. Filtra por tarea **`Text Generation`** y biblioteca/formato **`GGUF`**, lee la **`Model Card`** (ficha del modelo) para comprobar su **licencia**, **soporte multilingüe (español)**, contexto máximo y qué variantes cuantizadas (`Q4_K_M`, `Q5_K_M`, `Q8_0`) existen.
- **[Artificial Analysis (Open Weights)](https://artificialanalysis.ai/models/open-weights){: target="_blank" rel="noopener"} y [Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard){: target="_blank" rel="noopener"}:** úsalos para comparar de forma objetiva la **calidad** (razonamiento, matemáticas, programación) y la **velocidad** entre modelos candidatos de tamaño parecido.
- **[Calculadora de VRAM para LLMs (Hugging Face)](https://huggingface.co/spaces/NyxKrage/LLM-Model-VRAM-Calculator){: target="_blank" rel="noopener"}:** te permite **verificar tu cálculo manual** de VRAM indicando el modelo, la cuantización y el tamaño de la ventana de contexto (*KV Cache*).

---

#### 1.3. Selección de modelos para los dos escenarios de la oficina

Selecciona **un modelo específico** para cada escenario:

1. **Escenario 1 — Asistente de ofimática y atención al cliente (Uso general):**
   - **Perfil de usuario:** personal administrativo y comercial (4 puestos).
   - **Tareas:** redacción de correos electrónicos, elaboración de informes a partir de borradores, resumen de reuniones y manejo de datos sensibles de clientes o presupuestos.
   - **Requisito clave:** **rapidez de respuesta**, **excelente dominio del español** y **bajo consumo de recursos** para dar servicio fluido a varios empleados a la vez.
   - *Rango orientativo:* modelos ligeros/medios (p. ej. **`7B–14B` en `Q4_K_M` o `Q5_K_M`**) pensados para una GPU de **12–16 GB de VRAM**.

2. **Escenario 2 — Análisis de datos y desarrollo de software (Uso técnico avanzado):**
   - **Perfil de usuario:** analistas de datos y equipo de programación (2 puestos técnicos).
   - **Tareas:** lectura, extracción y cruce de información en documentos extensos (PDFs, hojas de Excel/CSV), además de generación, depuración y documentación de código para aplicaciones internas de la empresa.
   - **Requisito clave:** **alta capacidad de razonamiento lógico**, **especialización en programación** y una **ventana de contexto amplia** (`≥ 32K–128K` tokens) capaz de procesar archivos largos sin perder precisión.
   - *Rango orientativo:* modelos avanzados (p. ej. **`24B–32B` densos o MoE equivalente en `Q4_K_M` o `Q5_K_M`**) pensados para una GPU de **24–32 GB de VRAM**.

**Qué debes incluir en tu informe (Paso 1):**
- Una **breve introducción propia sobre IA local** (qué es, arquitectura básica con motor de inferencia + Open WebUI en Docker, ventajas/límites frente a la nube y explicación de los conceptos clave).
- Una **ficha técnica de cada uno de los 2 modelos elegidos** indicando: nombre y versión exacta, creador y licencia, número de parámetros y arquitectura (densa o MoE), nivel de cuantización recomendado (`GGUF`), ventana de contexto, soporte en español, motor de inferencia propuesto (Ollama, vLLM, etc.), **cálculo desglosado de VRAM** (fórmula manual + captura o contraste con la calculadora / *Tags* de Ollama), fuente consultada y **justificación frente a al menos otra alternativa descartada**.

---

### Paso 2: Dimensionamiento y diseño de los 2 presupuestos de servidor en el Simulador 3D

Diseña en el [Simulador 3D de montaje de PC](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} **dos alternativas de servidor local 24/7** (ambas deben quedar con **0 errores y 0 avisos** al pulsar **✔️ Comprobar compatibilidad**). Además del modelo de IA correspondiente, ambos servidores alojarán **Linux servidor con Docker Compose** (Nextcloud + MariaDB, correo interno, automatizaciones y la interfaz web de IA).

1. **Presupuesto Servidor A1 — Servidor Docker + IA Ofimática (Escenario 1, 1 unidad, 24/7):**
   - **GPU y VRAM:** tarjeta gráfica capaz de alojar **íntegro** el modelo del Escenario 1 + su *KV Cache* + margen (orientativo **12–16 GB de VRAM**).
   - **RAM del sistema:** mínimo **32 GB en doble canal (`2×16 GB`)** para SO, Docker Compose, motor de inferencia y carga de documentos (deja ranuras libres para futura ampliación si es posible).
   - **CPU y refrigeración:** **6–10 núcleos** eficiente para gestionar peticiones simultáneas y preprocesamiento, con disipador adecuado al TDP.
   - **Almacenamiento:** **SSD NVMe (1–2 TB)** para SO, contenedores, motor y pesos del modelo + **2 unidades idénticas en RAID 1** para los datos críticos de la empresa (comprueba ranuras M.2, puertos SATA y bahías 3,5"/2,5").
   - **Fuente, caja, red y vídeo:** fuente **80 Plus Bronze o Gold** con margen (~35–40 %) y conectores necesarios (EPS, SATA, PCIe), caja con buen flujo de aire (entrada y salida), **Ethernet 1 Gbps o 2,5 Gbps** y monitor de mantenimiento conectado a la **GPU dedicada** con el cable digital compatible.
   - Rellena **✍ Mis decisiones** y exporta el montaje como **`servidor-a1-ia-ofimatica.json`**.

2. **Presupuesto Servidor A2 — Servidor Docker + IA Técnica Avanzada (Escenario 2, 1 unidad, 24/7):**
   - **GPU y VRAM:** tarjeta gráfica de alta capacidad (**24–32 GB de VRAM**) capaz de alojar **íntegro** el modelo técnico + una ventana de contexto amplia sin *offloading* a CPU.
   - **RAM del sistema:** **64 GB en doble canal (`2×32 GB`)** para Docker, motor de inferencia, carga simultánea de PDFs/CSV extensos y base de datos vectorial (**RAG**).
   - **CPU y refrigeración:** **8–12 núcleos** con buen rendimiento multihilo para preprocesamiento/indexación RAG y disipación robusta acorde al TDP.
   - **Almacenamiento:** **SSD NVMe rápido de 2 TB** (varios modelos descargados, índices vectoriales RAG, contenedores y registros) + **2 unidades idénticas en RAID 1** para datos de la empresa.
   - **Fuente, caja, red y vídeo:** fuente **80 Plus Gold** de alta potencia con margen y conectores adecuados (PCIe / `12VHPWR`), caja ATX amplia con excelente ventilación (verifica **longitud máxima de GPU** y altura máxima de disipador), **Ethernet 2,5 Gbps** (o 1 Gbps mínimo) y monitor de mantenimiento conectado a la **GPU dedicada**.
   - Rellena **✍ Mis decisiones** y exporta el montaje como **`servidor-a2-ia-tecnica.json`**.

> **Nota sobre arquitecturas reales de servidor para IA:** en entornos empresariales, cuando un modelo supera la VRAM de una única tarjeta doméstica/workstation, se recurre a configuraciones **multi-GPU** o a equipos con **memoria unificada** (como **Apple Silicon** con `Mac Studio` o APUs **AMD Ryzen AI Max**), donde la GPU accede directamente a gran parte de la RAM del sistema. En tu informe debes mencionar brevemente en qué caso tendría sentido optar por una de esas alternativas frente al servidor en torre del simulador.
{: .alert-info}

Incluye en tu informe una **tabla comparativa entre el Servidor A1 y el Servidor A2** (modelo de IA, VRAM, RAM, CPU, almacenamiento, consumo estimado, precio total y **recomendación razonada** para la empresa).

---

### Paso 3: Diseño de los dos perfiles de puestos de trabajo en el Simulador 3D

Reinicia el montaje (**🗑️ Reiniciar**) y diseña en el [Simulador 3D](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} los dos perfiles de puestos de trabajo de la oficina (ambos con **0 errores y 0 avisos**):

1. **Perfil B — Puesto de administración / ofimática (4 unidades):**
   - Uso diario: navegador, suite ofimática, facturación web, correo, Nextcloud y acceso vía navegador al asistente de IA local del servidor (por lo que **NO necesita GPU dedicada**).
   - **Requisitos:** CPU de gama entrada/media con **gráfica integrada (iGPU)**, **16 GB de RAM en doble canal (`2×8 GB`)**, **SSD NVMe de 500 GB**, caja compacta con ventilación básica, fuente eficiente **80 Plus**, Ethernet **1 Gbps** y **monitor Full HD de 24"** conectado por cable digital compatible (HDMI o DisplayPort).
   - Rellena **✍ Mis decisiones** y exporta como **`perfil-b-ofimatica.json`**.

2. **Perfil C — Puesto técnico (2 unidades):**
   - Uso diario: entornos de desarrollo, Cisco Packet Tracer, Docker en local, máquinas virtuales puntuales y acceso al servidor de IA técnica.
   - **Requisitos:** CPU de gama media (**6–10 núcleos**), **16 o 32 GB de RAM en doble canal**, **SSD NVMe de 1 TB**, buena ventilación, fuente **80 Plus**, Ethernet **1 Gbps o 2,5 Gbps** y **monitor de 24" o 27"** correctamente conectado (si eliges CPU sin iGPU, justifica la GPU añadida; si usas iGPU, comprueba que el puerto de la placa coincide con el del monitor).
   - Rellena **✍ Mis decisiones** y exporta como **`perfil-c-tecnico.json`**.

Para cada uno de los **4 equipos** (`Servidor A1`, `Servidor A2`, `Perfil B` y `Perfil C`), presenta en tu informe una **tabla de componentes** con: categoría, modelo exacto del simulador, característica clave (socket, DDR4/DDR5, VRAM/capacidad, 80 Plus, LAN, puertos de vídeo...) y precio. Después calcula el **presupuesto total de toda la oficina en las dos opciones**:
- **Opción 1 (con Servidor A1):** `1×Servidor A1 + 4×Perfil B + 2×Perfil C`
- **Opción 2 (con Servidor A2):** `1×Servidor A2 + 4×Perfil B + 2×Perfil C`

---

### Paso 4: Justificación técnica de compatibilidad, conectividad y equilibrio

Responde de forma clara y precisa cubriendo tus cuatro diseños:

1. **Compatibilidad física y lógica:** demuestra que coinciden el **socket** (CPU, placa y disipador) y el **margen térmico (TDP)**, el **tipo de RAM** (DDR4/DDR5 y doble canal), el **factor de forma** (placa, fuente y caja), la **longitud máxima de GPU** y **altura máxima de disipador**, las **ranuras M.2, puertos SATA y bahías** para tus discos, y los **conectores (EPS, SATA, PCIe / `12VHPWR`) y margen de potencia** de la fuente.
2. **Conectividad de vídeo y red:** explica desde qué salida conectas el monitor en cada equipo (GPU dedicada en los servidores A1/A2 frente a placa base/iGPU en los puestos ofimáticos), qué cable usas y qué velocidad **Ethernet por cable** ofrece cada placa.
3. **Equilibrio, IA centralizada y contenerización:** explica por qué centralizar la GPU en un servidor local y acceder desde navegador evita comprar 6 GPUs dedicadas, por qué Docker Compose ahorra costes frente a servidores físicos separados para cada servicio (Nextcloud, correo, automatizaciones, IA), y en qué casos reales elegirías **Servidor A1**, **Servidor A2** o una alternativa **multi-GPU / memoria unificada**.

---

### Paso 5: Estimación de consumo eléctrico y criterios de eficiencia y ciclo de vida

Estima el gasto eléctrico anual de la oficina utilizando la **potencia media realista** (recuerda que la potencia nominal de la fuente —p. ej. 850 W— es el máximo que soporta, y el dato del simulador estima el pico en carga para dimensionar la fuente, **no** el consumo constante por hora):

- **Servidores locales 24/7 (`8.760 h/año`) — Comparativa A1 vs. A2:** divide el año en dos tramos realistas para reflejar el uso de la GPU:
  - **Horario laboral con inferencia de IA activa (`2.000 h/año`):** potencia media-alta acorde a la GPU montada (orientativo **150–250 W** en A1 y **250–400 W** en A2, razonado según tus componentes).
  - **Resto del tiempo en reposo con Docker activo (`6.760 h/año`):** GPU en estado *idle* (orientativo **55–90 W**).
- **Puestos de trabajo (`4×Perfil B + 2×Perfil C`):** funcionando **8 h/día × 250 días laborables = `2.000 h/año`** cada uno (potencia media realista de la torre **más el consumo del monitor** que indica su ficha en el simulador).

Con un precio de referencia de **0,18 €/kWh**, calcula:
1. Energía anual (kWh/año) y coste anual (€) del **Servidor A1** y del **Servidor A2** (desglosando los dos tramos horarios).
2. Energía anual y coste anual de los **6 puestos de trabajo** (incluyendo sus monitores).
3. **Consumo y gasto eléctrico total anual de la oficina** en la **Opción 1 (con A1)** y en la **Opción 2 (con A2)** (en kWh y en €).

Por último, añade un **apartado breve con 3 medidas prácticas** aplicadas a tus diseños:
1. **Eficiencia energética:** certificación 80 Plus elegida, descarga automática de los modelos de la VRAM tras un tiempo de inactividad (p. ej. parámetro `keep_alive` en Ollama para reducir el consumo *idle* fuera de horario) y suspensión/apagado en los puestos (explicando por qué no se suspende el servidor 24/7).
2. **Ampliabilidad y vida útil:** indica qué ranuras de RAM, M.2, bahías y margen de fuente/caja quedan libres para futuras ampliaciones (más memoria, otro SSD o una GPU superior).
3. **Gestión responsable (reutilización y RAEE):** reutilización de periféricos/monitores funcionales y retirada de equipos obsoletos en puntos limpios **RAEE** tras el **borrado seguro de los discos** (crítico por la política de confidencialidad de la empresa).

---

## 📤 Entrega y evaluación

Entrega en **Aules**:

1. Los **4 archivos JSON exportados** desde el simulador, cada uno con el apartado **✍ Mis decisiones** debidamente cumplimentado:
   - `servidor-a1-ia-ofimatica.json`
   - `servidor-a2-ia-tecnica.json`
   - `perfil-b-ofimatica.json`
   - `perfil-c-tecnico.json`
2. Un **informe técnico en formato PDF** que incluya:
   - La documentación sobre **IA local**, las **fichas técnicas de los 2 modelos elegidos** y el **cálculo desglosado de VRAM** (Paso 1).
   - Para cada uno de los **4 equipos**: **captura del montaje 3D** (se valora usar la **Vista despiezada** o mostrar el interior), **captura del modal «Resultado de la comprobación»** (0 errores y 0 avisos) y la **tabla de componentes** con precios unitarios.
   - La **comparativa Servidor A1 vs. A2** y el **presupuesto total de la oficina** en la Opción 1 y en la Opción 2 (Pasos 2 y 3).
   - La **justificación técnica** de compatibilidad, conectividad, equilibrio, IA centralizada, Docker y alternativas multi-GPU/memoria unificada (Paso 4).
   - La tabla de **cálculo eléctrico anual** (A1 vs. A2 + 6 puestos) y las **3 medidas prácticas** de eficiencia, ampliabilidad y RAEE (Paso 5).

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Investigación de IA local, selección de modelos y cálculo de VRAM** (máx. 3 puntos) | **0 puntos:** No documenta la IA local ni selecciona modelos adecuados o falta el cálculo de VRAM. | **1 punto:** Introducción superficial y selección de modelos sin justificar parámetros, cuantización o contexto, o con errores graves en el cálculo de VRAM. | **2 puntos:** Documentación correcta y dos modelos adecuados para ambos escenarios, aunque con alguna carencia en fuentes, licencias, comparativa o detalle de KV Cache. | **3 puntos:** Explicación clara de IA local y conceptos clave, fichas completas de ambos modelos verificadas en Ollama/Hugging Face, cálculo de VRAM preciso (pesos + KV Cache + margen) y justificación frente a alternativas. |
| **Diseño de los dos servidores de IA local y Docker (A1 y A2)** (máx. 3 puntos) | **0 puntos:** No entrega ambos JSON o los servidores presentan incompatibilidades graves o VRAM insuficiente para los modelos elegidos. | **1 punto:** Solo diseña un servidor o mantiene desequilibrios importantes (sin RAID 1, poca RAM, fuente sin certificar o GPU mal dimensionada). | **2 puntos:** Ambos servidores son compatibles y alojan los modelos elegidos, aunque con margen de mejora en refrigeración, ampliabilidad, almacenamiento o tabla comparativa A1 vs A2. | **3 puntos:** Dos servidores (A1 y A2) perfectamente diferenciados, con 0 errores y 0 avisos en los JSON, VRAM y RAM bien dimensionadas, NVMe + RAID 1, fuente 80 Plus adecuada, flujo de aire, Ethernet, «Mis decisiones» completo y comparativa razonada. |
| **Diseño de los puestos de trabajo (Perfiles B y C) y presupuestos totales** (máx. 2 puntos) | **0 puntos:** No diseña ambos perfiles o presentan incompatibilidades graves / no entrega los JSON. | **0,5 puntos:** Solo diseña un perfil o no diferencia adecuadamente el puesto ofimático del técnico, o faltan los presupuestos totales. | **1 punto:** Ambos perfiles completos y compatibles con presupuestos calculados, aunque con algún ajuste mejorable en equilibrio, monitor o relación calidad-precio. | **2 puntos:** Perfiles B y C bien diferenciados, con 0 errores y 0 avisos en los JSON, sin GPU innecesaria en ofimática, «Mis decisiones» completo, tablas de los 4 equipos y presupuestos exactos para la Opción 1 (A1) y Opción 2 (A2). |
| **Justificación técnica, consumo eléctrico y eficiencia** (máx. 2 puntos) | **0 puntos:** No justifica la compatibilidad ni realiza el cálculo eléctrico o no aporta medidas de eficiencia. | **0,5 puntos:** Justificaciones muy breves o errores matemáticos importantes en el consumo (p. ej. usa los W máximos de la fuente) y medidas genéricas. | **1 punto:** Justificación y cálculos eléctricos correctos (kWh y €), aunque algún apartado de conectividad, IA centralizada, Docker o medidas prácticas es superficial. | **2 puntos:** Informe PDF impecable con capturas 3D y de comprobación, justificación precisa de compatibilidad, conectividad, Docker, IA centralizada y memoria unificada/multi-GPU, cálculos exactos (dos tramos horarios en servidores vs 2.000 h/año en puestos) y las 3 medidas concretas. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o faltan los JSON o apartados esenciales del PDF. | **-1 punto:** Entrega con un pequeño retraso o algún anexo/captura incompleto. | **0 puntos:** Entrega puntual en Aules con el PDF y los 4 JSON correctamente nombrados y completos. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **2.1:** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
