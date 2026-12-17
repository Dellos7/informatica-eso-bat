---
layout: default
title: Apuntes 1. Diseño de sistemas informáticos eficientes y sostenibles
description: Criterios de selección de componentes, equilibrio de equipos, comparativa entre puesto y servidor local, cálculo de consumo eléctrico y sostenibilidad (RAEE).
---

# 1. Diseño de sistemas informáticos eficientes y sostenibles

> [⬅️ **Volver al Tema 3**](./) · [➡️ **Apuntes 2: Redes, binario, IPv4 y subnetting**](./apuntes-redes)
{: .alert-info}

Cuando una pequeña empresa o grupo de trabajo necesita renovar o montar su equipamiento informático, no basta con elegir «el ordenador más caro» ni «el más barato». Un buen diseño equilibra **prestaciones reales**, **compatibilidad**, **coste**, **consumo energético** y **vida útil**.

---

## 1. Arquitectura y criterios de selección de componentes

Un ordenador o servidor funciona como una cadena: si un componente es demasiado lento respecto al resto, genera un **cuello de botella** que limita todo el sistema.

| Componente | Qué hace | Qué mirar al elegirlo | Error habitual |
| :--- | :--- | :--- | :--- |
| **Procesador (CPU)** | Ejecuta las instrucciones del SO y las aplicaciones. | Número de núcleos/hilos, generación reciente, **TDP** (consumo térmico en vatios) y si incluye **gráfica integrada** (evita comprar tarjeta gráfica dedicada si no hace falta). | Comprar una CPU de gama alta para tareas de oficina o elegir un socket incompatible con la placa. |
| **Placa base** | Conecta CPU, RAM, almacenamiento y periféricos. | **Socket** compatible con la CPU, factor de forma (ATX, mATX, Mini-ITX), ranuras RAM soportadas (DDR4/DDR5), conectores M.2/SATA y tarjeta de red (1 Gbps o 2,5 Gbps). | Elegir memoria DDR5 para una placa DDR4 o una caja incompatible con el formato de la placa. |
| **Memoria RAM** | Almacena temporalmente los programas y datos en ejecución. | Capacidad (16 GB para puesto actual; 32 GB+ si ejecuta máquinas virtuales o contenedores), frecuencia y **doble canal** (*Dual Channel*, por ejemplo 2×8 GB mejor que 1×16 GB). | Quedarse corto de RAM en un servidor de contenedores (provoca uso lento de disco *swap*). |
| **Almacenamiento** | Guarda de forma persistente el sistema operativo y los archivos. | **SSD NVMe** para el sistema operativo y bases de datos (máxima velocidad); **HDD** o SSD SATA adicional para copias de seguridad o archivos grandes. En servidores se valora **RAID 1** (espejo en dos discos). | Usar un único disco mecánico (HDD) para el sistema operativo o no prever redundancia ni copias de seguridad en el servidor. |
| **Fuente de alimentación (PSU)** | Convierte la corriente alterna (CA) de la red eléctrica en corriente continua (CC) para el equipo. | Potencia ajustada (ni muy corta ni absurdamente sobredimensionada), protecciones eléctricas y certificación de eficiencia **80 Plus** (Bronze, Gold, Platinum). | Comprar una fuente genérica sin certificación (desperdicia energía en forma de calor y acorta la vida del hardware). |
| **Caja y refrigeración** | Protege los componentes y evacua el calor generado. | Flujo de aire adecuado, filtros de polvo y nivel de ruido (importante en oficinas pequeñas). | En un servidor 24/7, usar cajas cerradas sin ventilación o disipadores insuficientes. |
| **Interfaz de red (NIC)** | Conecta el equipo a la red local por cable o Wi-Fi. | Cable **Ethernet Gigabit (1 Gbps)** para puestos fijos y servidor; Wi-Fi 6/6E solo donde haga falta movilidad. | Conectar un servidor local por Wi-Fi en lugar de cable Ethernet. |

---

## 2. Interacción entre componentes y equilibrio del sistema

Para evitar cuellos de botella y gastos innecesarios conviene pensar en el **flujo de trabajo completo**:

```mermaid
flowchart LR
    CPU["⚙️ CPU<br/>(Núcleos + TDP)"] <--> RAM["🧠 RAM<br/>(Capacidad + Dual Channel)"]
    RAM <--> SSD["💾 Almacenamiento<br/>(SSD NVMe / RAID)"]
    PSU["🔌 Fuente 80 Plus<br/>(Energía estable)"] --> CPU
    NIC["🌐 Red Ethernet<br/>(1 Gbps)"] <--> CPU
```

- **De nada sirve un i7/Ryzen 7 con 8 GB de RAM y disco mecánico:** el sistema irá lento cargando aplicaciones y paginando en disco.
- **Tampoco tiene sentido montar una GPU dedicada de 250 W** en un puesto de administración o en un servidor de Nextcloud y Docker: encarece el equipo, consume más electricidad todo el día y genera más calor.
- **Virtualización y contenedores como medida de ahorro:** en lugar de comprar tres ordenadores físicos distintos (uno para web, otro para Nextcloud y otro para correo), un **único servidor local con Linux y Docker Compose** ejecuta todos esos servicios aislados consumiendo mucha menos energía y espacio.

---

## 3. Comparativa de perfiles en una pequeña oficina

| Característica | Puesto de ofimática / administración | Puesto técnico (desarrollo / redes / edición ligera) | Servidor local de oficina (24/7) |
| :--- | :--- | :--- | :--- |
| **Uso principal** | Navegador, suite ofimática, correo, facturación web, Nextcloud. | Programación, Docker en local, simuladores (Packet Tracer), máquinas virtuales puntuales. | Contenedores Docker (Nextcloud + MariaDB, n8n, correo interno, copias locales). |
| **CPU recomendada** | Gama de entrada/media eficiente (4–6 núcleos, gráfica integrada). | Gama media (6–8 núcleos, gráfica integrada o básica). | Gama media eficiente o bajo consumo (6–8 núcleos, sin GPU dedicada). |
| **RAM** | 16 GB (2×8 GB). | 16–32 GB. | 32 GB (margen para múltiples servicios simultáneos). |
| **Almacenamiento** | 1× SSD NVMe de 500 GB. | 1× SSD NVMe de 1 TB. | SSD NVMe para SO/contenedores + configuración redundante (**RAID 1**) y copia externa. |
| **Conectividad** | Ethernet 1 Gbps. | Ethernet 1 Gbps (+ Wi-Fi si es portátil). | **Cable Ethernet 1 Gbps / 2,5 Gbps obligatorio**. |
| **Horario de uso** | ~8 h/día en días laborables (~250 días/año). | ~8 h/día en días laborables (~250 días/año). | **24 h/día, 365 días/año (8.760 h/año)**. |

> **¿Qué es RAID 1?** Es una configuración con **dos discos iguales** donde todo lo que se escribe en uno se copia automáticamente en el otro (*espejo*). Si un disco físico se estropea, el servidor sigue funcionando sin perder datos. **Ojo:** RAID 1 protege frente a fallos de disco, pero **no sustituye a las copias de seguridad** (si alguien borra un archivo por error, se borra en ambos discos).
{: .alert-warning}

---

## 4. Cálculo básico de consumo y coste eléctrico anual

En un pequeño grupo de trabajo, la factura eléctrica y el impacto ambiental dependen tanto de la **potencia media en carga habitual** (en vatios, W) como de las **horas de funcionamiento al año**.

Fórmulas básicas:

$$\text{Energía anual (kWh)} = \frac{\text{Potencia media (W)} \times \text{Horas al año (h)}}{1000}$$

$$\text{Coste anual (€)} = \text{Energía anual (kWh)} \times \text{Precio (€/kWh)}$$

### Ejemplo práctico resuelto

Supongamos que comparamos un servidor local eficiente frente a un equipo antiguo sobredimensionado funcionando **24 h/día durante 365 días** ($\text{Horas} = 24 \times 365 = 8.760\text{ h/año}$) con un precio de referencia de **0,18 €/kWh**:

1. **Servidor eficiente optimizado** (consumo medio real: **45 W**):
   - $\text{Energía} = \frac{45 \times 8.760}{1000} = 394{,}2\text{ kWh/año}$
   - $\text{Coste} = 394{,}2 \times 0{,}18 = 70{,}96\text{ €/año}$
2. **Equipo antiguo sobredimensionado** (consumo medio real: **180 W**):
   - $\text{Energía} = \frac{180 \times 8.760}{1000} = 1.576{,}8\text{ kWh/año}$
   - $\text{Coste} = 1.576{,}8 \times 0{,}18 = 283{,}82\text{ €/año}$

**Conclusión:** elegir hardware ajustado y eficiente ahorra más de **210 € al año** en electricidad en un solo servidor y evita emisiones innecesarias durante toda su vida útil.

> **Nota práctica:** la potencia máxima de la fuente (p. ej. 500 W) indica el **límite máximo** que puede suministrar, **no** lo que el ordenador consume cada hora. Para estimar el consumo anual se usa la **potencia media realista** según el uso (reposo / carga media).
{: .alert-info}

---

## 5. Sostenibilidad, ciclo de vida y bienestar digital

Diseñar sistemas sostenibles implica pensar en todo el ciclo de vida del hardware (*fabricación → uso → ampliación → fin de vida*):

- **Evitar el sobredimensionado:** la fabricación de un ordenador genera una gran huella ecológica y consume metales escasos; comprar justo lo que se necesita reduce costes y residuos.
- **Ampliabilidad y reparabilidad:** dejar ranuras de RAM libres o bahías de almacenamiento permite alargar la vida del equipo 3–5 años más cambiando una sola pieza en vez de tirar el ordenador entero.
- **Gestión energética:** activar suspensión automática tras inactividad en los puestos de trabajo (no en el servidor 24/7) y apagar regletas al cerrar la oficina.
- **Gestión de RAEE (Residuos de Aparatos Eléctricos y Electrónicos):** los equipos obsoletos que no puedan reutilizarse ni donarse deben entregarse en puntos limpios o gestores autorizados de **RAEE**, nunca a la basura convencional (contienen plomo, cadmio, baterías de litio y materiales recuperables como cobre u oro).
- **Bienestar digital y ergonomía:** pantallas regulables en altura y sin reflejos, iluminación adecuada, nivel de ruido controlado y pausas visuales regulares forman parte de un entorno de trabajo saludable.
