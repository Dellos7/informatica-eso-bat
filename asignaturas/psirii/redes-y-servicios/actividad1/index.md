---
layout: default
title: Actividad 1. Auditoría y diseño hardware de la oficina en simulador 3D
description: Auditoría de un presupuesto defectuoso y diseño en simulador 3D de servidor local y puestos de trabajo, compatibilidad, conectividad, equilibrio y estimación de consumo eléctrico.
---

# Actividad 1. Auditoría y diseño hardware de la oficina en simulador 3D

> [📊 **Presentación visual de hardware**](../presentacion-hardware/) · [📖 **Apuntes 1: Arquitectura y diseño**](../apuntes-hardware) · [🖥️ **Simulador 3D de montaje**](https://dlopezcastellote.dev/pcbuildsimulator3d/) · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

La pequeña empresa/tienda del proyecto de los Temas 1 y 2 va a abrir una oficina con **6 puestos de trabajo** (4 de administración/ofimática y 2 técnicos) y **1 servidor local** encendido las 24 horas para alojar sus contenedores Docker (Nextcloud, automatizaciones y correo interno).

Tu tarea será **auditar una propuesta defectuosa de servidor** y **diseñar el equipamiento completo de la oficina** utilizando el [Simulador 3D de montaje de PC](https://dlopezcastellote.dev/pcbuildsimulator3d/), buscando el mejor equilibrio entre compatibilidad física y lógica, conectividad, prestaciones reales, presupuesto y eficiencia.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **3 sesiones**). La inteligencia artificial está **prohibida** en esta actividad salvo autorización expresa del profesor para consultas puntuales. Todas las decisiones técnicas, montajes y cálculos deben ser propios.
{: .alert-info}

---

## 🎯 Objetivos

1. Diagnosticar incompatibilidades físicas y lógicas, así como errores de dimensionado, a partir de un montaje real en el simulador 3D.
2. Diseñar tres perfiles de ordenador adaptados a usos distintos sin caer en sobredimensionados ni cuellos de botella.
3. Verificar la compatibilidad completa (socket, formato de caja/placa/fuente, DDR4/DDR5 y doble canal, ranuras M.2/SATA y bahías, refrigeración, red y salida de vídeo).
4. Estimar de forma realista el gasto eléctrico anual de la oficina y aplicar buenas prácticas básicas de eficiencia, ampliabilidad y gestión de residuos (RAEE).

---

## 📌 Paso a paso

### Paso 1: Auditoría y reparación del servidor local (Perfil A)

Un proveedor externo ha enviado a la empresa un primer presupuesto para el **servidor local 24/7**. Antes de aceptarlo, debes auditarlo:

1. Descarga el archivo del montaje propuesto: [⬇️ `propuesta-inicial-servidor.json`](./propuesta-inicial-servidor.json).
2. Abre el [Simulador 3D](https://dlopezcastellote.dev/pcbuildsimulator3d/) y cárgalo con el botón **⬆ Importar** (*Importar y sustituir*).
3. **Antes de pulsar «Comprobar compatibilidad»**, inspecciona las piezas montadas (puedes rotar el 3D, ocultar la caja con 👁 o usar la **Vista despiezada**) y anota en tu informe **qué errores de compatibilidad y de diseño crees que tiene**.
4. Pulsa **✔️ Comprobar compatibilidad**, contrasta tus predicciones con el diagnóstico del simulador y elabora una breve tabla de **hallazgos** distinguiendo:
   - Incompatibilidades físicas o lógicas (errores en rojo).
   - Avisos de montaje o configuración (avisos en amarillo).
   - Errores de criterio/equilibrio para un servidor 24/7 aunque sean técnicamente compatibles (componentes innecesarios, falta de RAM, sobrecoste, etc.).
5. **Repara y optimiza el montaje** hasta conseguir tu **Perfil A — Servidor local de oficina (1 unidad, 24/7)** con **0 errores y 0 avisos**, cumpliendo estos requisitos:
   - Alojará Linux servidor con **Docker Compose** (Nextcloud + MariaDB, correo interno y automatizaciones).
   - **CPU eficiente con gráfica integrada** (6–10 núcleos, **sin GPU dedicada**).
   - **32 GB de RAM en doble canal** (`2×16 GB`), preferiblemente en placa con ranuras libres para futura ampliación.
   - **Almacenamiento redundante:** SSD NVMe para sistema/contenedores + **2 unidades idénticas en RAID 1** para datos (comprueba bahías 3,5"/2,5", puertos SATA y conectores de la fuente).
   - **Fuente con certificación 80 Plus Bronze o Gold**, caja con **ventilación adecuada** (entrada y salida) y **red Ethernet 1 Gbps o 2,5 Gbps**.
   - **Monitor de mantenimiento reutilizado:** mantén conectado el monitor antiguo de la oficina (`Pantalla de aula 19" — sólo VGA`) a la placa base con el cable adecuado (asegúrate de que CPU y placa admitan esa conexión).
6. Completa el apartado **✍ Mis decisiones** explicando qué fallos encontraste y qué cambios aplicaste (incluyendo el **ahorro en €** respecto a la propuesta inicial), guarda el montaje y expórtalo como `perfil-a-servidor.json`.

---

### Paso 2: Diseña los dos perfiles de puestos de trabajo en el simulador 3D

Reinicia el montaje (**🗑️ Reiniciar**) y diseña en [pcbuildsimulator3d](https://dlopezcastellote.dev/pcbuildsimulator3d/) los otros dos perfiles de la oficina (ambos deben quedar con **0 errores y 0 avisos** al comprobar compatibilidad):

1. **Perfil B — Puesto de administración / ofimática (4 unidades):**
   - Uso diario de navegador, suite ofimática, facturación web, correo y Nextcloud.
   - **Requisitos:** CPU de gama entrada/media con gráfica integrada (sin GPU dedicada), **16 GB de RAM en doble canal** (`2×8 GB`), **SSD NVMe de 500 GB**, caja compacta con ventilación básica, fuente eficiente **80 Plus**, Ethernet 1 Gbps y **monitor Full HD de 24"** conectado por cable digital compatible (HDMI o DisplayPort).
   - Rellena **✍ Mis decisiones** y exporta como `perfil-b-ofimatica.json`.
2. **Perfil C — Puesto técnico (2 unidades):**
   - Uso de entornos de desarrollo, Cisco Packet Tracer, Docker en local y máquinas virtuales puntuales.
   - **Requisitos:** CPU de gama media (6–10 núcleos), **16 o 32 GB de RAM en doble canal**, **SSD NVMe de 1 TB**, buena ventilación, fuente **80 Plus**, Ethernet 1 Gbps o 2,5 Gbps y **monitor de 24" o 27"** correctamente conectado (si eliges una CPU sin gráfica integrada deberás justificar la GPU añadida; si usas iGPU, comprueba que el puerto de la placa coincide con el del monitor).
   - Rellena **✍ Mis decisiones** y exporta como `perfil-c-tecnico.json`.

Para cada uno de los tres perfiles presenta en tu informe una **tabla de componentes** con: categoría, modelo exacto del simulador, característica clave (socket, DDR4/DDR5, capacidad, 80 Plus, LAN, puertos de vídeo...) y precio, indicando el **coste total unitario** y el **presupuesto total de toda la oficina** (`1×Perfil A + 4×Perfil B + 2×Perfil C`).

---

### Paso 3: Justificación técnica de compatibilidad, conectividad y equilibrio

Responde de forma clara y precisa para tus tres diseños:

1. **Compatibilidad física y lógica:** demuestra que coinciden el **socket** (CPU, placa y disipador), el **tipo de RAM** (DDR4/DDR5 y doble canal), el **factor de forma** (placa/fuente/caja), las **ranuras M.2, puertos SATA y bahías** para tus discos, y los **conectores y margen de potencia** de la fuente.
2. **Conectividad de vídeo y red:** explica desde qué salida conectas el monitor en cada perfil, qué cable usas (HDMI, DisplayPort, VGA o DVI-D), por qué genera imagen sin tarjeta gráfica dedicada cuando corresponde, y qué velocidad **Ethernet por cable** ofrece cada placa.
3. **Equilibrio y ventaja de la contenerización:** explica por qué cada equipo evita cuellos de botella y sobredimensionados (en especial por qué no montas GPU dedicada en el servidor ni en ofimática) y calcula **cuánto ahorra la empresa** ejecutando los 3 servicios en un único servidor Docker frente a comprar 3 servidores físicos sencillos dedicados.

---

### Paso 4: Estimación de consumo eléctrico y criterios básicos de eficiencia

Estima el gasto eléctrico anual de la oficina utilizando la **potencia media realista en uso diario** (recuerda que la potencia nominal de la fuente —p. ej. 550 W— es el máximo que soporta, y el dato del simulador estima el pico en carga para dimensionar la fuente, **no** el consumo constante por hora):

- **Servidor local (Perfil A):** funcionando **24 h/día × 365 días = 8.760 h/año** (estima unos **40–65 W** de consumo medio realista sin GPU dedicada; el monitor de mantenimiento solo se enciende puntualmente, así que no suma consumo 24/7).
- **Puestos de trabajo (4×Perfil B + 2×Perfil C):** funcionando **8 h/día × 250 días laborables = 2.000 h/año** cada uno (estima una potencia media realista para cada torre en trabajo de oficina, **más el consumo externo del monitor** que indica su ficha en el simulador).

Con un precio de referencia de **0,18 €/kWh**, calcula:
1. Energía anual ($\text{kWh/año}$) y coste anual (€) del **servidor**.
2. Energía anual y coste anual de los **6 puestos de trabajo** (incluyendo sus monitores).
3. **Consumo y gasto eléctrico total anual de la oficina** (en kWh y en €).

Por último, añade un **apartado breve con 3 medidas prácticas** aplicadas a tu diseño:
1. **Eficiencia energética:** certificación 80 Plus elegida y configuración de suspensión/apagado en los puestos (y por qué no se aplica al servidor).
2. **Ampliabilidad y vida útil:** indica qué ranuras de RAM, M.2 o bahías quedan libres en tus montajes para futuras ampliaciones.
3. **Gestión responsable (reutilización y RAEE):** reutilización de periféricos/monitores funcionales y retirada de equipos obsoletos en puntos limpios **RAEE** tras el borrado seguro de los discos.

---

## 📤 Entrega y evaluación

Entrega en **Aules**:

1. Los **3 archivos JSON exportados** desde el simulador (`perfil-a-servidor.json`, `perfil-b-ofimatica.json` y `perfil-c-tecnico.json`), cada uno con el apartado **✍ Mis decisiones** debidamente cumplimentado.
2. Un **informe técnico en formato PDF** que incluya:
   - El resultado de la **auditoría del Paso 1** (predicciones iniciales, errores detectados y resumen de correcciones + ahorro conseguido).
   - Para cada perfil: **captura del montaje 3D** (se valora usar la **Vista despiezada** o mostrar el interior), **captura del modal «Resultado de la comprobación»** (0 errores y 0 avisos) y la **tabla de componentes** con precios unitarios y presupuesto total de la oficina.
   - La justificación técnica de compatibilidad, conectividad, equilibrio y ahorro con Docker (Paso 3).
   - La tabla de cálculo eléctrico anual y las 3 medidas prácticas de eficiencia, ampliabilidad y RAEE (Paso 4).

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Auditoría, reparación y diseño del servidor local (Perfil A)** (máx. 3 puntos) | **0 puntos:** No realiza la auditoría o el servidor entregado mantiene incompatibilidades graves. | **0,75 puntos:** Corrige solo parte de los errores del JSON inicial o mantiene desequilibrios importantes (GPU innecesaria, poca RAM, fuente sin certificar). | **1,5 puntos:** Audita y corrige los errores principales logrando un servidor compatible, aunque con margen de mejora en RAID 1, ventilación, ampliabilidad o coste. | **3 puntos:** Auditoría rigurosa con diagnóstico y ahorro claros; servidor 24/7 sin errores ni avisos (32 GB Dual Channel, iGPU + monitor VGA conectado, NVMe + RAID 1, fuente 80 Plus, buena ventilación y Ethernet). |
| **Diseño de los puestos de trabajo (Perfiles B y C)** (máx. 3 puntos) | **0 puntos:** No diseña ambos perfiles o presentan incompatibilidades graves / no entrega los JSON. | **0,75 puntos:** Solo diseña un perfil o no diferencia adecuadamente el puesto ofimático del técnico. | **1,5 puntos:** Ambos perfiles están completos y compatibles en los JSON, con pequeños ajustes mejorables en relación calidad-precio, ventilación o elección de monitor. | **3 puntos:** Perfiles B y C perfectamente diferenciados, sin errores ni avisos en los JSON, equilibrados, con «Mis decisiones» completo y presupuesto total exacto para la oficina. |
| **Justificación técnica de compatibilidad, conectividad y equilibrio** (máx. 2,5 puntos) | **0 puntos:** No justifica sus decisiones técnicas o contiene errores conceptuales graves. | **0,75 puntos:** Explicaciones muy breves que omiten aspectos clave (vídeo/iGPU, Dual Channel, formato, bahías o Docker). | **1,5 puntos:** Justifica correctamente la compatibilidad general y el equilibrio, aunque algún detalle de conectividad o ahorro con Docker es superficial. | **2,5 puntos:** Informe limpio con capturas 3D y de comprobación; justificación precisa de socket, RAM, formatos, bahías, refrigeración, salida de vídeo/cable, red Ethernet y ahorro frente a 3 servidores físicos. |
| **Consumo eléctrico y medidas de eficiencia/ciclo de vida** (máx. 1,5 puntos) | **0 puntos:** No realiza el cálculo eléctrico ni aporta medidas. | **0,5 puntos:** Errores matemáticos importantes (p. ej. usa los W máximos de la fuente) o medidas genéricas. | **1 punto:** Cálculos correctos en kWh y € y al menos dos medidas concretas bien planteadas. | **1,5 puntos:** Cálculos exactos (24/7 vs 2.000 h/año incluyendo monitores) y las tres medidas concretas de eficiencia, ampliabilidad real en sus placas/cajas y RAEE. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o faltan los JSON o apartados esenciales del PDF. | **-1 punto:** Entrega con un pequeño retraso o algún anexo/captura incompleto. | **0 puntos:** Entrega puntual en Aules con el PDF y los 3 JSON correctamente nombrados y completos. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **2.1:** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
