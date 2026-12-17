---
layout: default
title: Actividad 1. Diseño hardware eficiente y sostenible para la oficina
description: Selección razonada de componentes para servidor local y puestos de trabajo, compatibilidad, estimación de consumo energético anual y medidas de sostenibilidad.
---

# Actividad 1. Diseño hardware eficiente y sostenible para la oficina

> [📖 **Apuntes 1: Diseño hardware eficiente y sostenible**](../apuntes-hardware) · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

La pequeña empresa/tienda del proyecto de los Temas 1 y 2 va a abrir una oficina con **6 puestos de trabajo** (4 de administración/ofimática y 2 técnicos) y **1 servidor local** encendido las 24 horas para alojar sus contenedores Docker (Nextcloud, automatizaciones y correo interno). Tu tarea es diseñar el equipamiento completo buscando el mejor equilibrio entre prestaciones, compatibilidad, precio, consumo eléctrico y sostenibilidad.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **3 sesiones**). La inteligencia artificial está **prohibida** en esta actividad salvo autorización expresa del profesor para consultas puntuales. Todas las decisiones técnicas y cálculos deben ser propios.
{: .alert-info}

---

## 🎯 Objetivos

1. Analizar las necesidades reales de un pequeño grupo de trabajo sin caer en el sobredimensionado ni en cuellos de botella.
2. Seleccionar componentes compatibles (socket, formato de placa, tipo de RAM, almacenamiento, fuente de alimentación y red) mediante un configurador real.
3. Estimar el consumo eléctrico anual y su coste aproximado diferenciando los puestos de oficina del servidor 24/7.
4. Proponer medidas concretas de sostenibilidad, durabilidad y gestión de residuos electrónicos (RAEE).

---

## 📌 Paso a paso

### Paso 1: Define los tres perfiles de hardware

Utiliza un configurador online actual (por ejemplo [PCComponentes Configurador](https://www.pccomponentes.com/configurador) o [PCPartPicker](https://es.pcpartpicker.com/)) para elaborar tres presupuestos cerrados y compatibles:

1. **Perfil A — Servidor local de oficina (1 unidad, funcionamiento 24/7):**
   - Alojará un sistema operativo Linux servidor con **Docker Compose** (Nextcloud + MariaDB, servidor de correo y automatizaciones).
   - **Requisitos mínimos razonables:** CPU eficiente con gráfica integrada (sin GPU dedicada), **32 GB de RAM** en doble canal, almacenamiento redundante en **RAID 1** (2 SSD o 2 discos equivalentes para datos) o SSD NVMe para sistema + HDD/SSD adicional para copias, caja bien ventilada, fuente con certificación **80 Plus Bronze o Gold** y conexión **Ethernet Gigabit (1 Gbps o 2,5 Gbps)**.
2. **Perfil B — Puesto de administración / ofimática (4 unidades):**
   - Uso diario de navegador, suite ofimática, facturación web y cliente de Nextcloud/correo.
   - **Requisitos mínimos razonables:** CPU de gama entrada/media con gráfica integrada, **16 GB de RAM** (2×8 GB), **SSD NVMe de 500 GB**, caja compacta y fuente eficiente. *(Opcional: indica por separado monitor básico de 24" ergonómico, teclado y ratón).*
3. **Perfil C — Puesto técnico (2 unidades):**
   - Uso de entornos de desarrollo, simuladores (Packet Tracer), Docker local y máquinas virtuales puntuales.
   - **Requisitos mínimos razonables:** CPU de gama media (6–8 núcleos), **16 o 32 GB de RAM**, **SSD NVMe de 1 TB**, fuente 80 Plus y Ethernet Gigabit.

Para cada perfil presenta una **tabla de componentes** con: componente, modelo exacto, característica clave (socket, DDR4/DDR5, capacidad, 80 Plus, etc.) y precio aproximado, además del **coste total unitario** y el **coste total para toda la oficina** (1×Perfil A + 4×Perfil B + 2×Perfil C).

---

### Paso 2: Justifica la compatibilidad y el equilibrio

Responde de forma breve y técnica para los tres diseños:

1. **Compatibilidad:** comprueba y demuestra que coinciden el **socket** de CPU y placa base, el **tipo de RAM** (DDR4 o DDR5), el **factor de forma** (ATX/mATX/Mini-ITX) con la caja elegida y la potencia suficiente de la fuente.
2. **Ausencia de cuellos de botella:** explica por qué la combinación de CPU, RAM y almacenamiento está equilibrada para su uso real y por qué **no** incluyes tarjeta gráfica dedicada en el servidor ni en los puestos de ofimática.
3. **Ventaja de la contenerización:** calcula cuánto ahorraría la empresa al ejecutar 3 servicios en un solo servidor Docker frente a comprar 3 servidores físicos sencillos dedicados.

---

### Paso 3: Estimación de consumo eléctrico y coste anual

Estima el consumo medio realista en carga habitual (no la potencia máxima de la fuente) siguiendo la guía de los apuntes:

- **Servidor local (Perfil A):** funcionando **24 h/día × 365 días = 8.760 h/año** (estima unos 40–65 W de consumo medio realista según tu CPU sin GPU dedicada).
- **Puestos de trabajo (4×Perfil B + 2×Perfil C):** funcionando **8 h/día × 250 días laborables = 2.000 h/año** cada uno (estima una potencia media realista de trabajo de oficina para cada perfil, más ~20 W por monitor).

Calcula con un precio de referencia de **0,18 €/kWh**:
1. Energía anual ($\text{kWh/año}$) y coste anual (€) del **servidor**.
2. Energía anual y coste anual de **todos los puestos** juntos.
3. **Consumo y gasto eléctrico total anual de la oficina** (en kWh y en €).

---

### Paso 4: Medidas de sostenibilidad, ergonomía y RAEE

Redacta un apartado específico con **al menos 4 medidas concretas** aplicadas a esta oficina (evitando frases genéricas):

1. Eficiencia y configuración energética (certificación 80 Plus, perfiles de suspensión en puestos tras 15 min de inactividad, apagado nocturno de puestos y pantallas).
2. Alargamiento de la vida útil (dejar ranuras de RAM o bahías libres para futuras ampliaciones sin cambiar el equipo entero).
3. Gestión responsable de residuos cuando se renueven equipos antiguos (**RAEE** y puntos limpios autorizados, borrado seguro previo de discos).
4. Ergonomía y bienestar digital en los puestos (altura de pantalla, postura, iluminación sin reflejos y control de ruido de los equipos).

---

## 📤 Entrega y evaluación

Entrega en **Aules** un **informe técnico en formato PDF** que incluya:

1. Captura(s) o enlace exportado de las configuraciones en el configurador online utilizado.
2. Las tres tablas de componentes con precios unitarios y presupuesto total de la oficina.
3. La justificación de compatibilidad, equilibrio y ventaja de Docker frente a varios servidores físicos.
4. La tabla completa del cálculo de consumo eléctrico anual (kWh) y coste (€).
5. Las cuatro medidas concretas de sostenibilidad, bienestar y RAEE.

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Diseño del servidor local y compatibilidad** (máx. 3 puntos) | **0 puntos:** No diseña el servidor o presenta componentes incompatibles entre sí. | **0,75 puntos:** El diseño tiene errores de equilibrio (p. ej. GPU innecesaria o poca RAM) o falta algún componente esencial. | **1,5 puntos:** Servidor compatible y funcional para Docker, aunque con margen de mejora en almacenamiento o eficiencia. | **3 puntos:** Servidor perfectamente equilibrado y compatible (32 GB RAM, almacenamiento redundante/NVMe, fuente 80 Plus, Gigabit y sin GPU superflua). |
| **Diseño de los dos perfiles de puestos de trabajo** (máx. 2,5 puntos) | **0 puntos:** No incluye ambos perfiles o tienen incompatibilidades graves. | **0,75 puntos:** Solo diseña un perfil o no diferencia adecuadamente el puesto ofimático del técnico. | **1,5 puntos:** Ambos perfiles están completos y son compatibles, con pequeñas mejoras posibles en relación calidad-precio. | **2,5 puntos:** Perfiles de ofimática y técnico bien diferenciados, compatibles, equilibrados y con presupuesto total calculado para la oficina. |
| **Cálculo energético y sostenibilidad** (máx. 2,5 puntos) | **0 puntos:** No calcula el consumo ni aporta medidas de sostenibilidad. | **0,75 puntos:** El cálculo tiene errores matemáticos importantes (p. ej. usa los W máximos de la fuente) o medidas muy vagas. | **1,5 puntos:** Cálculo correcto con kWh y euros y al menos dos medidas claras de sostenibilidad o RAEE. | **2,5 puntos:** Cálculos anuales exactos (24/7 vs 2.000 h/año) con kWh y coste total, más cuatro medidas concretas de eficiencia, vida útil, RAEE y ergonomía. |
| **Documentación y justificación técnica** (máx. 2 puntos) | **0 puntos:** Entrega desordenada sin tablas ni justificación. | **0,5 puntos:** Presenta tablas incompletas y explicaciones muy breves sin justificar compatibilidades. | **1 punto:** Informe claro con tablas y capturas del configurador, aunque alguna justificación es superficial. | **2 puntos:** Informe técnico limpio en PDF, capturas del configurador, justificación precisa de compatibilidad, equilibrio y ahorro con Docker. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o faltan apartados esenciales. | **-1 punto:** Entrega con un pequeño retraso o algún anexo incompleto. | **0 puntos:** Entrega puntual en Aules con todos los apartados y evidencias requeridas. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **2.1:** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
