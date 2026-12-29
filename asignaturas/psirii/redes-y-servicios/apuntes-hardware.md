---
layout: default
title: Apuntes 1. Arquitectura y diseño de sistemas informáticos
description: Componentes de un ordenador, compatibilidad física y lógica, conectividad de vídeo y red, equilibrio de equipos, perfiles de oficina y estimación de consumo eléctrico.
---

# 1. Arquitectura y diseño de sistemas informáticos

> [⬅️ **Volver al Tema 3**](./) · [📊 **Presentación visual de hardware**](../../../presentaciones/hardware/) · [➡️ **Apuntes 2: Redes, binario, IPv4 y subnetting**](./apuntes-redes)
{: .alert-info}

Cuando una pequeña empresa o grupo de trabajo necesita montar o renovar sus ordenadores, no basta con elegir «el equipo más caro» ni «el más barato». Un buen diseño hardware combina **compatibilidad total entre componentes**, **equilibrio sin cuellos de botella**, **coste ajustado al uso real** y criterios básicos de **eficiencia, ampliabilidad y durabilidad**.

---

## 1. Componentes principales de un ordenador

Un ordenador funciona como una cadena: si un componente es incompatible el equipo no se puede montar o no arranca, y si uno es demasiado lento respecto al resto genera un **cuello de botella** que frena todo el sistema.

| Componente | Qué hace | Qué mirar al elegirlo | Error habitual |
| :--- | :--- | :--- | :--- |
| **Procesador (CPU)** | Ejecuta las instrucciones del SO y las aplicaciones. | **Socket**, número de núcleos/hilos, generación, **TDP** (calor/potencia en W), si trae **gráfica integrada (iGPU)** y si incluye disipador. | Elegir una CPU sin iGPU (p. ej. Intel «F» o Ryzen sin «G»/AM4) cuando no se monta gráfica dedicada, o un socket incompatible. |
| **Placa base** | Interconecta CPU, RAM, discos, red y periféricos. | **Socket**, **factor de forma** (ATX, MicroATX, Mini-ITX), tipo y número de ranuras RAM (DDR4/DDR5), ranuras M.2/SATA, ranuras PCIe, **salidas de vídeo** y **red Ethernet** (1 o 2,5 Gbps). | Mezclar placa DDR4 con RAM DDR5, elegir una caja que no admite el formato de la placa o quedarse sin puertos/ranuras. |
| **Memoria RAM** | Guarda temporalmente los programas y datos activos. | Generación (**DDR4/DDR5**), capacidad (16 GB para puesto general; 32 GB+ para virtualización/Docker), velocidad y **doble canal** (*Dual Channel*, p. ej. 2×8 GB mejor que 1×16 GB). | Montar un solo módulo (*single channel*) o llenar todas las ranuras sin margen de ampliación. |
| **Almacenamiento** | Guarda de forma persistente el sistema operativo, contenedores y archivos. | **SSD NVMe (M.2)** para el SO y bases de datos por su alta velocidad; **SSD SATA (2,5")** o **HDD (3,5")** para datos masivos o **RAID 1** en servidores. | Usar un disco mecánico (HDD) para el sistema operativo o no comprobar cuántas ranuras M.2 y bahías de 2,5"/3,5" tienen placa y caja. |
| **Tarjeta gráfica (GPU)** | Procesa gráficos 3D, vídeo y aceleración por GPU. | Solo necesaria para diseño 3D, edición pesada, IA local o videojuegos. Comprobar **longitud (mm)**, ranuras ocupadas, consumo y conectores PCIe de la fuente. | Incluir una GPU dedicada cara y tragona en puestos de ofimática o servidores que no la necesitan. |
| **Fuente de alimentación (PSU)** | Convierte la corriente alterna (230 V) en corriente continua estable para el PC. | Potencia con **margen (~40 %)** sobre el pico estimado, **formato** (ATX/SFX), conectores suficientes (**EPS CPU, PCIe, SATA**) y certificación **80 Plus** (Bronze/Gold). | Elegir fuentes genéricas sin certificar o sin suficientes conectores SATA/PCIe/EPS, o sobredimensionar a 1000 W sin necesidad. |
| **Caja y refrigeración** | Protege las piezas y evacua el calor generado. | Formatos de placa y fuente admitidos, altura máxima del disipador, longitud máxima de GPU, **bahías** para discos y **flujo de aire** (entrada frontal + salida trasera). | No instalar ventiladores de caja o comprar un disipador más alto que el espacio interior de la torre. |
| **Red (Ethernet / Wi-Fi)** | Conecta el equipo a la red local e internet. | **Ethernet por cable (1 Gbps o 2,5 Gbps)** integrado en la placa (o tarjeta PCIe adicional) para puestos fijos y servidores; Wi-Fi solo donde haga falta movilidad. | Conectar un servidor local por Wi-Fi o añadir una tarjeta Wi-Fi PCIe cuando la placa ya lo integra. |

---

## 2. Reglas clave de compatibilidad física y lógica

Antes de confirmar cualquier presupuesto conviene verificar seis puntos críticos (son exactamente los que pondrás a prueba en el simulador 3D):

1. **CPU ↔ Placa base ↔ Disipador:** el **socket** (AM4, AM5, LGA1700...) debe coincidir en los tres. Además, si la CPU no incluye disipador de serie (o tiene un TDP elevado), hay que añadir uno con capacidad térmica suficiente (`TDP máx. ≥ TDP CPU`) y altura inferior al límite de la caja.
2. **Memoria RAM ↔ Placa y CPU:** cada generación (DDR3, DDR4, DDR5) tiene la muesca en una posición distinta y no se pueden mezclar. El controlador de memoria está dentro de la CPU y la placa fija el tipo, número de ranuras (2 o 4) y capacidad máxima.
3. **Formato de caja ↔ Placa, fuente y discos:** una placa **ATX** no cabe en una caja **MicroATX** o **Mini-ITX**; una caja Mini-ITX suele requerir fuente **SFX** (no ATX). Comprueba también las **bahías de 3,5" y 2,5"** si montas varios discos.
4. **Ranuras PCIe y tarjetas de expansión:** una tarjeta `PCIe x1` cabe en una ranura `x1`, `x4` o `x16` libre, pero una `x4` no cabe físicamente en una `x1`. Además, una GPU gruesa (2–3 ranuras) puede tapar las ranuras contiguas.
5. **Salida de vídeo y cable del monitor:** los puertos traseros de la placa base (HDMI, DisplayPort, VGA, DVI-D) **solo generan imagen si la CPU tiene gráfica integrada (iGPU)**. Si montas una GPU dedicada, el cable del monitor debe conectarse a la GPU usando un puerto común entre salida y pantalla (VGA es analógico; HDMI, DisplayPort y DVI-D son digitales).
6. **Potencia y conectores de la fuente:** además de sumar el consumo pico estimado y añadir un margen de seguridad (~40 %), hay que verificar que la fuente tenga suficientes conectores **EPS de 8 pines** para la placa, **SATA** para discos y **PCIe / 12VHPWR** si hay GPU dedicada.

---

## 3. Equilibrio del sistema y perfiles de una pequeña oficina

```mermaid
flowchart LR
    CPU["⚙️ CPU<br/>(Socket + Núcleos + iGPU)"] <--> RAM["🧠 RAM<br/>(DDR4/DDR5 + Dual Channel)"]
    RAM <--> SSD["💾 Almacenamiento<br/>(NVMe + SATA / RAID 1)"]
    PSU["🔌 Fuente 80 Plus<br/>(Potencia + Conectores)"] --> CPU
    NIC["🌐 Red Ethernet<br/>(1 / 2,5 Gbps)"] <--> CPU
```

- **Evitar cuellos de botella:** de nada sirve un procesador de gama alta con 8 GB de RAM en un solo módulo y un disco mecánico; tampoco tiene sentido gastar 300 € en una GPU dedicada para un puesto de facturación o un servidor de contenedores.
- **Ventaja de la contenerización (Docker):** en lugar de comprar tres ordenadores físicos distintos (uno para Nextcloud, otro para correo y otro para automatizaciones), un **único servidor local con Linux y Docker Compose** ejecuta todos esos servicios aislados, reduciendo inversión inicial, espacio, ruido y mantenimiento.

| Característica | Puesto de ofimática / administración | Puesto técnico (desarrollo / redes / VMs) | Servidor local de oficina (24/7) |
| :--- | :--- | :--- | :--- |
| **Uso principal** | Navegador, ofimática, facturación web, correo y Nextcloud. | Programación, Docker local, Cisco Packet Tracer y máquinas virtuales puntuales. | Contenedores Docker (Nextcloud + MariaDB, automatizaciones, correo interno). |
| **CPU recomendada** | 4–6 núcleos con gráfica integrada (p. ej. i3/i5 o Ryzen 3/5 con iGPU). | 6–10 núcleos con gráfica integrada (o GPU básica si el perfil lo exige). | 6–10 núcleos eficiente (65 W) con gráfica integrada, sin GPU dedicada. |
| **RAM** | 16 GB (2×8 GB en Dual Channel). | 16 o 32 GB (en Dual Channel). | 32 GB (2×16 GB) con margen de ampliación. |
| **Almacenamiento** | 1× SSD NVMe de 500 GB. | 1× SSD NVMe de 1 TB. | SSD NVMe para SO/contenedores + **2 discos iguales en RAID 1** para datos. |
| **Red** | Ethernet 1 Gbps. | Ethernet 1 Gbps / 2,5 Gbps. | **Ethernet 1 Gbps / 2,5 Gbps por cable (obligatorio)**. |
| **Horario habitual** | ~8 h/día en días laborables (~2.000 h/año). | ~8 h/día en días laborables (~2.000 h/año). | **24 h/día, 365 días/año (8.760 h/año)**. |

> **¿Qué es RAID 1?** Es una configuración con **dos discos iguales** donde todo lo que se escribe en uno se duplica automáticamente en el otro (*espejo*). Si un disco físico falla, el servidor sigue funcionando sin perder los datos. **Importante:** RAID 1 protege frente a averías físicas de disco, pero **no sustituye a las copias de seguridad** (si borras un archivo por error, se borra en ambos discos).
{: .alert-warning}

---

## 4. Consumo eléctrico y criterios básicos de eficiencia y ciclo de vida

Aunque el criterio principal al diseñar un equipo es que funcione de forma **compatible, estable y equilibrada**, en una oficina conviene estimar también el gasto eléctrico anual (especialmente en un servidor 24/7) y tomar decisiones sensatas de durabilidad.

### Potencia nominal, pico estimado y consumo medio

Conviene no confundir tres cifras distintas:
- **Potencia máxima de la fuente** (p. ej. 450 W o 550 W): es el límite que puede suministrar, **no** lo que gasta el PC cada hora.
- **Consumo pico estimado** (el que calcula el simulador sumando TDP y componentes): sirve para **elegir una fuente segura** con margen.
- **Potencia media real en uso cotidiano** (mucho menor que el pico): es la que se utiliza para estimar la factura eléctrica anual.

$$\text{Energía anual (kWh)} = \frac{\text{Potencia media (W)} \times \text{Horas al año (h)}}{1000}$$

$$\text{Coste anual (€)} = \text{Energía anual (kWh)} \times \text{Precio (€/kWh)}$$

**Ejemplo rápido (0,18 €/kWh, servidor encendido 8.760 h/año):**
- Servidor eficiente sin GPU dedicada (**45 W** de media): $\frac{45 \times 8.760}{1000} = 394{,}2\text{ kWh/año} \rightarrow \mathbf{70{,}96\text{ €/año}}$.
- Equipo antiguo con GPU innecesaria (**160 W** de media): $\frac{160 \times 8.760}{1000} = 1.401{,}6\text{ kWh/año} \rightarrow \mathbf{252{,}29\text{ €/año}}$.

### Buenas prácticas de eficiencia y durabilidad

- **Eficiencia eléctrica:** elegir fuentes con certificación **80 Plus Bronze o Gold**, evitar hardware sobredimensionado y configurar suspensión automática en los puestos (nunca en el servidor 24/7).
- **Ampliabilidad y vida útil:** dejar ranuras de RAM, puertos SATA o bahías libres permite ampliar un equipo dentro de unos años sin tener que sustituirlo entero.
- **Reutilización y RAEE:** aprovechar periféricos o monitores funcionales cuando tenga sentido y entregar los equipos obsoletos en puntos limpios o gestores autorizados de **RAEE** (previo borrado seguro de los discos).
