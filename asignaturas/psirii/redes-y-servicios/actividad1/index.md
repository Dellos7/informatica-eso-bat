---
layout: default
title: Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D
description: Selección de modelos abiertos de IA local, diseño en simulador 3D de dos alternativas de servidor (Docker + IA) y puestos de trabajo con sistema operativo y prueba de encendido, licencias, presupuestos y consumo eléctrico anual.
---

# Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D

> [📊 **Presentación visual de hardware**](../../../../presentaciones/hardware/) · [🤖 **Presentación visual de IA local**](../presentacion-ia-local/) · [🖥️ **Simulador 3D de montaje**](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

La pequeña empresa/tienda del proyecto de los Temas 1 y 2 va a abrir una oficina con **6 puestos de trabajo** (**4 de administración/ofimática** y **2 técnicos**) y **1 servidor local encendido las 24 horas** para alojar sus contenedores Docker (Nextcloud, automatizaciones y correo interno) **además de asistentes de IA local**.

La empresa desea incorporar la inteligencia artificial a su flujo de trabajo diario, pero tiene **estrictamente prohibido enviar información confidencial** (datos de clientes, presupuestos, contabilidad o código fuente) a servidores externos en la nube (como ChatGPT, Claude o Gemini). Por ello, el departamento de IT te encarga:

1. **Seleccionar 2 modelos abiertos de IA local** adaptados a dos escenarios de uso distintos y calcular su VRAM real.
2. **Diseñar, comprobar y arrancar en el [Simulador 3D de montaje de PC](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} 4 configuraciones completas** (todas con **0 errores, 0 avisos** y llegando a **`¡Arranca!`** en **⏻ Encender**):
   - **2 presupuestos comparativos de servidor local** (`Servidor A1` para IA de ofimática y `Servidor A2` para IA técnica avanzada, ambos alojando también Docker 24/7).
   - **1 presupuesto de puesto de administración / ofimática (`Perfil B`, 4 unidades)**.
   - **1 presupuesto de puesto técnico (`Perfil C`, 2 unidades)**.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **4 sesiones**). La inteligencia artificial externa está **prohibida** para redactar tu informe o hacer tus cálculos salvo autorización expresa del profesor para consultas puntuales. Todas las decisiones técnicas, búsquedas de modelos, montajes y estimaciones deben ser propias.
{: .alert-info}

---

## 🎯 Objetivos

1. Seleccionar y justificar modelos abiertos de **IA local** adaptados a distintos escenarios de empresa, calculando con precisión la **VRAM necesaria** (pesos, *KV Cache* y margen).
2. Diseñar, verificar y arrancar en el simulador 3D **dos alternativas de servidor local (Docker + IA)** y **dos perfiles de puestos de trabajo** con su sistema operativo, sin incompatibilidades ni cuellos de botella.
3. Contrastar la **compatibilidad física y lógica completa**, la conectividad de vídeo y red, el equilibrio hardware y el impacto económico de las **licencias de sistema operativo** (Linux vs. Windows *Retail*/*OEM*).
4. Estimar de forma realista el **gasto eléctrico anual** de la oficina en ambos escenarios y proponer medidas concretas de eficiencia, ampliabilidad y gestión responsable (**RAEE**).

---

## 📌 Paso a paso

### Paso 1: Selección de 2 modelos abiertos de IA local y cálculo de VRAM

Antes de empezar, repasa la [**Presentación visual de IA local**](../presentacion-ia-local/) (conceptos clave, estimador interactivo de VRAM, RAG y lectura de fichas en Ollama y Hugging Face).

#### Fuentes de consulta

- **[Ollama Library](https://ollama.com/library){: target="_blank" rel="noopener"}:** abre la pestaña **`Tags`** de cada modelo para comprobar versiones (`8b`, `14b`, `32b`...), cuantización, peso exacto en GB y ventana de contexto.
- **[Hugging Face — Models](https://huggingface.co/models){: target="_blank" rel="noopener"}:** filtra por `Text Generation` + `GGUF` y lee la **`Model Card`** (licencia comercial, español, contexto y variantes).
- **[Artificial Analysis (Open Weights)](https://artificialanalysis.ai/models/open-weights){: target="_blank" rel="noopener"}** y **[Open LLM Leaderboard](https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard){: target="_blank" rel="noopener"}:** compara calidad (razonamiento, código) y velocidad entre modelos candidatos.
- **[Calculadora de VRAM para LLMs](https://huggingface.co/spaces/NyxKrage/LLM-Model-VRAM-Calculator){: target="_blank" rel="noopener"}:** contrasta tu estimación manual indicando modelo, cuantización y contexto (*KV Cache*).

#### Escenarios de selección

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
- Una **breve justificación aplicada a la empresa** explicando por qué conviene desplegar IA local centralizada (motor de inferencia + Open WebUI en Docker) frente a servicios en la nube para cumplir la política de confidencialidad *(no copies definiciones teóricas generales de la presentación)*.
- Una **ficha técnica de cada uno de los 2 modelos elegidos** indicando: nombre y etiqueta exacta (`tag`), creador y licencia comercial, parámetros y arquitectura (densa o MoE con activos/totales), cuantización `GGUF`, ventana de contexto objetivo, soporte en español, motor de inferencia propuesto, **cálculo desglosado de VRAM** (pesos + *KV Cache* + margen del motor, verificado con captura de la pestaña *Tags* de Ollama o de la calculadora de VRAM) y **justificación frente a al menos una alternativa descartada**.

---

### Cómo trabajar con el Simulador 3D

Antes de montar los 4 equipos en el [Simulador 3D de montaje de PC](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"}, repasa la [**Presentación visual de hardware**](../../../../presentaciones/hardware/) (componentes, conexiones de vídeo, licencias de sistema operativo y fuentes de alimentación) y ten en cuenta cómo funciona el simulador para aprovecharlo al máximo:

- **🎓 Modo Aprendizaje vs. 🔧 Modo Libre:** si es la primera vez que lo usas, puedes empezar montando el **`Perfil B`** con la guía de 13 pasos del **🎓 Modo Aprendizaje** y cambiar después a **🔧 Modo Libre** para el resto de equipos.
- **Catálogo optimizado para IA:** utiliza el buscador (`AM5`, `DDR4`, `2,5 Gbps`, `NAS`, `DisplayPort`…), el **filtro «VRAM mínima»** en *Tarjeta gráfica* (mira los chips de VRAM, longitud, ranuras, TDP y conector) y los **Kits de RAM** (añaden dos módulos iguales en doble canal de un clic). Los precios corresponden a **diciembre de 2026** (`≈` indica precio estimado).
- **Inspección 3D sin avisos en tiempo real:** el simulador **no avisa mientras montas**; revisa la escena 3D (una pieza levantada, sobre la mesa o un cable suelto indican error), activa la **Vista despiezada**, oculta la caja con **👁** y abre varias fichas a la vez con **▾ Ver características** o **⤢ Ampliar**.
- **Predicción, ayudas e historial:** al pulsar **✔️ Comprobar compatibilidad** tendrás que **predecir** el resultado antes de verlo; si hay fallos, pide ayuda progresiva (*zona → pista → explicación*). **Fallar una predicción o usar ayudas durante el proceso NO resta nota**: el historial viaja en el JSON para reflejar tu proceso de diagnóstico.
- **Sistema operativo y prueba de encendido (`⏻ Encender`):** instala un **Sistema operativo** en los 4 equipos y pulsa **⏻ Encender** para comprobar que no aparecen síntomas de fallo y el equipo llega a **`¡Arranca!`** mostrando el logotipo del SO en pantalla.
- **Guardar, reiniciar y exportar:** **💾 Guardar** solo persiste en ese navegador; **🗑️ Reiniciar** borra las piezas, **✍ Mis decisiones** y las comprobaciones (no los montajes guardados con nombre). Rellena **✍ Mis decisiones** y pulsa **⬇ Exportar** **antes de reiniciar**, renombrando el JSON descargado al nombre exacto pedido.

> ⚠️ **Exporta cada montaje y presupuesto al terminarlo:** **💾 Guardar** solo persiste en el navegador de este ordenador y **🗑️ Reiniciar** borra las piezas, **✍ Mis decisiones** y las comprobaciones (no los montajes guardados con nombre). Al acabar cada uno de los **4 equipos**, completa **✍ Mis decisiones**, pulsa **⬇ Exportar** (renombrando el JSON al nombre exacto exigido), haz las capturas y anota su lista de componentes y precio **antes de reiniciar o cerrar la sesión**.
{: .alert-warning}

---

### Paso 2: Diseño de los 2 presupuestos de servidor en el Simulador 3D

Diseña en el [Simulador 3D](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} **dos alternativas de servidor local 24/7**. Ambas deben quedar con **0 errores y 0 avisos** en **✔️ Comprobar compatibilidad**, mostrar la nota informativa **`ℹ️ Unidades iguales aptas para RAID 1`** y llegar a **`¡Arranca!`** con Linux en **`⏻ Encender`**.

Además del modelo de IA correspondiente, ambos servidores alojarán **Linux servidor con Docker Compose** (Nextcloud + MariaDB, correo interno, automatizaciones y la interfaz web de IA).

1. **Presupuesto Servidor A1 — Servidor Docker + IA Ofimática (Escenario 1, 1 unidad, 24/7):**
   - **GPU y VRAM:** usa el filtro de VRAM mínima para elegir una tarjeta (**12–16 GB de VRAM**) capaz de alojar **íntegro** el modelo del Escenario 1 + su *KV Cache* + margen.
   - **RAM del sistema:** mínimo **32 GB en doble canal (`2×16 GB`)** (deja ranuras libres para futura ampliación si es posible).
   - **CPU y refrigeración:** **6–10 núcleos** eficiente con disipador adecuado al TDP (comprueba si la CPU incluye disipador de serie o requiere uno dedicado y revisa altura máxima / espacio sobre la RAM).
   - **Almacenamiento:** **SSD NVMe (1–2 TB)** para SO, contenedores, motor y pesos del modelo + **2 unidades idénticas en RAID 1** para datos críticos (verifica ranuras M.2, puertos SATA y **bahías 3,5"/2,5"** — varias cajas solo admiten 1 disco de 3,5").
   - **Fuente, caja, red, vídeo y SO:** fuente **80 Plus Bronze o Gold** con margen (~40 %) y conectores necesarios (`EPS`, `SATA`, `PCIe` / `12VHPWR`), caja con buen flujo de aire (revisa si incluye ventiladores o añade entrada + salida), **Ethernet 1 Gbps o 2,5 Gbps**, monitor de mantenimiento conectado a la **GPU dedicada** con cable digital compatible y **SO Linux (`Debian 13` o `Ubuntu 26.04 LTS`, 0 €)**.
   - Rellena **✍ Mis decisiones** (uso y presupuesto, justificación de piezas y errores corregidos si los hubo) y exporta el montaje como **`servidor-a1-ia-ofimatica.json`**.

2. **Presupuesto Servidor A2 — Servidor Docker + IA Técnica Avanzada (Escenario 2, 1 unidad, 24/7):**
   - **GPU y VRAM:** tarjeta gráfica de alta capacidad (**24–32 GB de VRAM**) capaz de alojar **íntegro** el modelo técnico + una ventana amplia sin *offloading* a CPU. Valora precio, consumo y conectividad *(atención: las GPUs de estación de trabajo del catálogo solo ofrecen salida **`DisplayPort`**)*.
   - **RAM del sistema:** **64 GB en doble canal (`2×32 GB`)** para Docker, motor de inferencia, carga simultánea de PDFs/CSV extensos y base de datos vectorial (**RAG**).
   - **CPU y refrigeración:** **8–14 núcleos** (o superior) con buen rendimiento multihilo y disipación robusta acorde al TDP (verifica altura o soporte de radiador y posibles choques con GPU o RAM).
   - **Almacenamiento:** **SSD NVMe rápido de 2 TB** (varios modelos descargados, índices vectoriales RAG, contenedores y registros) + **2 unidades idénticas en RAID 1** para datos de la empresa.
   - **Fuente, caja, red, vídeo y SO:** fuente **80 Plus Gold** de alta potencia con margen (~40 %) y conectores adecuados (`PCIe` / `12VHPWR`), caja ATX amplia con excelente ventilación (verifica **longitud y grosor en ranuras** de la GPU, altura de disipador y bahías), **Ethernet 2,5 Gbps** (integrado en placa o con tarjeta PCIe), monitor de mantenimiento conectado a la **GPU dedicada** con cable compatible y **SO Linux (`Debian 13` o `Ubuntu 26.04 LTS`, 0 €)**.
   - Rellena **✍ Mis decisiones** y exporta el montaje como **`servidor-a2-ia-tecnica.json`**.

> ⚠️ **¡No olvides exportar antes de continuar!** Cuando termines el **Servidor A1**, rellena **✍ Mis decisiones**, exporta **`servidor-a1-ia-ofimatica.json`** y guarda sus capturas y presupuesto **antes de pulsar `🗑️ Reiniciar`**. Haz lo mismo al acabar el **Servidor A2** exportando **`servidor-a2-ia-tecnica.json`** antes de pasar al Paso 3.
{: .alert-warning}

Incluye en tu informe una **tabla comparativa entre el Servidor A1 y el Servidor A2** (modelo de IA, VRAM, RAM, CPU, almacenamiento, SO, consumo estimado, precio total y **recomendación razonada** para la empresa).

---

### Paso 3: Diseño de los dos perfiles de puestos de trabajo y presupuestos totales

Pulsa **🗑️ Reiniciar** (después de exportar) y diseña en el [Simulador 3D](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} los dos perfiles de puestos de trabajo de la oficina. Ambos deben quedar con **0 errores y 0 avisos** y llegar a **`¡Arranca!`** con el logotipo de su sistema operativo en **`⏻ Encender`**.

1. **Perfil B — Puesto de administración / ofimática (4 unidades):**
   - Uso diario: navegador, suite ofimática, facturación web, correo, Nextcloud y acceso vía navegador al asistente de IA local del servidor (**NO necesita GPU dedicada**).
   - **Requisitos:** CPU de gama entrada/media con **gráfica integrada (iGPU)**, **16 GB de RAM en doble canal (`2×8 GB` montando dos módulos iguales)**, **SSD NVMe de 500 GB**, caja compacta con ventilación básica (incluida o añadida), fuente eficiente **80 Plus**, Ethernet **1 Gbps**, **monitor Full HD de 24"** conectado por cable digital compatible (`HDMI` o `DisplayPort`) y **sistema operativo elegido** (Linux gratuito o Windows 11 Home/Pro *Retail* u *OEM*, razonando tu elección).
   - Rellena **✍ Mis decisiones** y exporta como **`perfil-b-ofimatica.json`**.

2. **Perfil C — Puesto técnico (2 unidades):**
   - Uso diario: entornos de desarrollo, Cisco Packet Tracer, Docker en local, máquinas virtuales puntuales y acceso al servidor de IA técnica.
   - **Requisitos:** CPU de gama media (**6–14 núcleos**), **16 o 32 GB de RAM en doble canal**, **SSD NVMe de 1 TB**, buena ventilación, fuente **80 Plus**, Ethernet **1 Gbps o 2,5 Gbps**, **monitor de 24" o 27"** correctamente conectado *(fíjate en las entradas: el monitor de 27" del catálogo solo admite **`DisplayPort`**; si eliges CPU sin iGPU, justifica la GPU añadida)* y **sistema operativo elegido** (Linux gratuito o Windows 11 Pro *Retail* u *OEM*).
   - Rellena **✍ Mis decisiones** y exporta como **`perfil-c-tecnico.json`**.

> ⚠️ **¡Exporta cada perfil al acabarlo!** Al finalizar el **Perfil B**, rellena **✍ Mis decisiones**, exporta **`perfil-b-ofimatica.json`** y anota su presupuesto y capturas **antes de pulsar `🗑️ Reiniciar`** para montar el **Perfil C**. Al terminar este último, exporta también **`perfil-c-tecnico.json`** y guarda sus datos para no perder el trabajo al cambiar de equipo o cerrar el navegador.
{: .alert-warning}

Para cada uno de los **4 equipos** (`Servidor A1`, `Servidor A2`, `Perfil B` y `Perfil C`), presenta en tu informe una **tabla de componentes** con: categoría, modelo exacto del simulador, característica clave (socket, DDR4/DDR5, VRAM/capacidad, 80 Plus, LAN, puertos de vídeo, licencia de SO…) y precio unitario (marca con `≈` los estimados, incluyendo monitor y sistema operativo). Después calcula el **presupuesto total de toda la oficina en las dos opciones**:
- **Opción 1 (con Servidor A1):** `1×Servidor A1 + 4×Perfil B + 2×Perfil C`
- **Opción 2 (con Servidor A2):** `1×Servidor A2 + 4×Perfil B + 2×Perfil C`

---

### Paso 4: Justificación técnica de compatibilidad, conectividad, licencias y equilibrio

Responde de forma clara y precisa cubriendo tus cuatro diseños:

1. **Compatibilidad física y lógica:** demuestra que coinciden el **socket** (CPU, placa y disipador), el **margen térmico (TDP)** y la altura libre sobre la RAM si procede, el **tipo de RAM** (DDR4/DDR5 y doble canal), el **factor de forma** (placa, fuente y caja), la **longitud y grosor en ranuras de GPU**, la **altura máxima de disipador / compatibilidad de radiador**, las **ranuras M.2, puertos SATA y bahías** para tus discos, y los **conectores (`EPS`, `SATA`, `PCIe` / `12VHPWR`) y margen de potencia (~40 %)** de la fuente.
2. **Conectividad de vídeo y red:** explica desde qué salida conectas el monitor en cada equipo (GPU dedicada en los servidores A1/A2 frente a placa base/iGPU en ofimática), qué cable digital sin adaptadores usas en ambos extremos y qué velocidad **Ethernet por cable** ofrece cada placa (o tarjeta de expansión).
3. **Sistema operativo y licencias:** justifica el SO elegido para servidores y puestos, y analiza brevemente la diferencia de coste y condiciones entre **Linux (0 €)**, **Windows 11 *OEM*** (ligado a la placa base) y **Windows 11 completo/*Retail*** (transferible) multiplicada por los 6 puestos (consulta la [**Presentación visual de hardware**](../../../../presentaciones/hardware/)).
4. **Equilibrio, IA centralizada, Docker y escalado:** explica por qué centralizar la GPU en un servidor + Open WebUI evita comprar 6 GPUs dedicadas, por qué Docker Compose ahorra costes frente a servidores físicos separados (Nextcloud, correo, automatizaciones, IA), y en qué caso real tendría sentido elegir **Servidor A1**, **Servidor A2** o una alternativa **multi-GPU / memoria unificada** (consulta la [**Presentación visual de IA local**](../presentacion-ia-local/)).

---

### Paso 5: Estimación de consumo eléctrico anual y medidas de eficiencia y ciclo de vida

Repasa las fórmulas y la diferencia entre potencia nominal, pico estimado y potencia media real en la [**Presentación visual de hardware**](../../../../presentaciones/hardware/) antes de calcular.

Con un precio de referencia de **`0,18 €/kWh`**, utiliza la **potencia media realista** en cada caso:

- **Servidores locales 24/7 (`8.760 h/año`) — Comparativa A1 vs. A2** *(monitor de mantenimiento apagado habitualmente)*:
  - **Horario laboral con inferencia de IA activa (`2.000 h/año`):** potencia media realista acorde a la GPU y CPU montadas (orientativo **150–250 W** en A1 y **250–400 W** en A2; si la GPU elegida supera los 400 W de TDP, ajusta el rango al alza de forma razonada).
  - **Resto del tiempo en reposo con Docker activo (`6.760 h/año`):** GPU en estado *idle* (orientativo **55–90 W**).
- **Puestos de trabajo (`4×Perfil B + 2×Perfil C`):** **8 h/día × 250 días laborables = `2.000 h/año`** cada uno (potencia media realista de la torre **más el consumo del monitor** que indica su ficha en el simulador).

Calcula y presenta en tabla:
1. Energía anual (`kWh/año`) y coste anual (`€`) del **Servidor A1** y del **Servidor A2** (desglosando los dos tramos horarios).
2. Energía anual y coste anual de los **6 puestos de trabajo** (incluyendo sus monitores).
3. **Consumo y gasto eléctrico total anual de la oficina** en la **Opción 1 (con A1)** y en la **Opción 2 (con A2)** (en `kWh` y en `€`).

Añade un apartado breve con **3 medidas prácticas** aplicadas concretamente a tus diseños:
1. **Eficiencia energética:** certificación 80 Plus elegida, descarga automática de los modelos de la VRAM tras un tiempo sin uso (p. ej. parámetro `keep_alive` en Ollama para reducir el consumo *idle* fuera de horario) y suspensión/apagado en los puestos (explicando por qué no se suspende el servidor 24/7).
2. **Ampliabilidad y vida útil:** qué ranuras de RAM, M.2, PCIe, bahías y margen de fuente/caja quedan libres en tus montajes para futuras ampliaciones.
3. **Gestión responsable (reutilización y RAEE):** reutilización de periféricos/monitores funcionales y retirada de equipos obsoletos en puntos limpios **RAEE** tras el **borrado seguro de los discos** (crítico por la política de confidencialidad de la empresa).

---

## 📤 Entrega y evaluación

Entrega en **Aules**:

1. Los **4 archivos JSON exportados y renombrados** desde el simulador, cada uno con **✍ Mis decisiones** completo y su historial de comprobaciones:
   - `servidor-a1-ia-ofimatica.json`
   - `servidor-a2-ia-tecnica.json`
   - `perfil-b-ofimatica.json`
   - `perfil-c-tecnico.json`
2. Un **informe técnico en formato PDF** que incluya:
   - La **justificación aplicada de IA local**, las **fichas técnicas de los 2 modelos elegidos**, el **cálculo desglosado de VRAM** y captura de verificación en Ollama (*Tags*) o calculadora de VRAM (Paso 1).
   - Para cada uno de los **4 equipos**:
     - **Captura del montaje 3D y encendido (`⏻ Encender`):** vista del interior (se valora usar **Vista despiezada** o `👁`) y confirmación de **`¡Arranca!`** mostrando el logotipo del sistema operativo en pantalla.
     - **Captura del modal «Resultado de la comprobación»:** con **0 errores y 0 avisos** (`✅ ¡Montaje compatible!`), mostrando el aviso informativo de RAID 1 en los servidores y la tabla de consumo estimado.
     - **Tabla de componentes** con precios unitarios (incluyendo monitor y sistema operativo).
   - La **comparativa Servidor A1 vs. A2** y el **presupuesto total de la oficina** en la Opción 1 y en la Opción 2 (Pasos 2 y 3).
   - La **justificación técnica** de compatibilidad, conectividad, SO y licencias, equilibrio, IA centralizada, Docker y alternativas multi-GPU/memoria unificada (Paso 4).
   - La tabla de **cálculo eléctrico anual** (A1 vs. A2 + 6 puestos con monitor) y las **3 medidas prácticas** de eficiencia, ampliabilidad y RAEE (Paso 5).

> **Comprobación en aula:** los archivos JSON y el informe pueden ser contrastados por el profesor mediante una breve explicación o modificación en directo sobre cualquiera de los 4 montajes.
{: .alert-info}

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Selección de modelos de IA local y cálculo de VRAM** (máx. 3 puntos) | **0 puntos:** No justifica la IA local aplicada ni selecciona modelos adecuados o falta el cálculo de VRAM. | **1 punto:** Justificación superficial y selección de modelos sin detallar parámetros, cuantización o contexto, o con errores graves en el cálculo de VRAM. | **2 puntos:** Justificación correcta y dos modelos adecuados para ambos escenarios, aunque con alguna carencia en fuentes, licencias, comparativa o detalle de *KV Cache*. | **3 puntos:** Justificación aplicada clara de la IA local en la empresa, fichas completas de ambos modelos verificadas en Ollama/Hugging Face con captura, cálculo de VRAM preciso (pesos + *KV Cache* + margen) y comparativa frente a alternativas descartadas. |
| **Diseño de los dos servidores de IA local y Docker (A1 y A2)** (máx. 3 puntos) | **0 puntos:** No entrega ambos JSON o los servidores presentan incompatibilidades graves, no arrancan o tienen VRAM insuficiente. | **1 punto:** Solo diseña un servidor o mantiene desequilibrios importantes (sin RAID 1, poca RAM, fuente sin certificar, sin SO o GPU mal dimensionada). | **2 puntos:** Ambos servidores son compatibles, arrancan y alojan los modelos elegidos, aunque con margen de mejora en refrigeración, ampliabilidad, almacenamiento o comparativa A1 vs A2. | **3 puntos:** Dos servidores (A1 y A2) bien diferenciados, con 0 errores y 0 avisos en los JSON, aviso de RAID 1, Linux arrancando en `Encender`, VRAM y RAM adecuadas, fuente 80 Plus, flujo de aire, Ethernet, «Mis decisiones» completo y comparativa razonada. |
| **Diseño de los puestos de trabajo (Perfiles B y C), SO y presupuestos totales** (máx. 2 puntos) | **0 puntos:** No diseña ambos perfiles o presentan incompatibilidades graves / no entrega los JSON. | **0,5 puntos:** Solo diseña un perfil o no diferencia el puesto ofimático del técnico, omite el SO o faltan los presupuestos totales. | **1 punto:** Ambos perfiles completos, compatibles y con SO, con presupuestos calculados, aunque con algún ajuste mejorable en equilibrio, monitor, licencias o precios estimados. | **2 puntos:** Perfiles B y C bien diferenciados, con 0 errores y 0 avisos en los JSON, arrancando con su SO, sin GPU innecesaria en ofimática, «Mis decisiones» completo, tablas de los 4 equipos con monitor/SO y presupuestos exactos para la Opción 1 (A1) y Opción 2 (A2). |
| **Justificación técnica, licencias, consumo eléctrico y eficiencia** (máx. 2 puntos) | **0 puntos:** No justifica la compatibilidad ni realiza el cálculo eléctrico o no aporta medidas de eficiencia. | **0,5 puntos:** Justificaciones muy breves, omite el análisis de licencias o comete errores matemáticos graves en el consumo (p. ej. usa los W máximos de la fuente). | **1 punto:** Justificación y cálculos eléctricos correctos (kWh y €), aunque algún apartado de conectividad, licencias, IA centralizada, Docker o medidas prácticas es superficial. | **2 puntos:** Informe PDF completo con capturas 3D, de comprobación y de arranque, justificación precisa de compatibilidad, conectividad, licencias de SO, Docker, IA centralizada y memoria unificada/multi-GPU, cálculos exactos (dos tramos horarios en servidores vs 2.000 h/año en puestos con monitor) y las 3 medidas concretas. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o faltan los JSON o apartados esenciales del PDF. | **-1 punto:** Entrega con un pequeño retraso o algún anexo/captura incompleto. | **0 puntos:** Entrega puntual en Aules con el PDF y los 4 JSON correctamente nombrados y completos. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **2.1:** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
