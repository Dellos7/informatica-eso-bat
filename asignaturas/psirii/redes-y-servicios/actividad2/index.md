---
layout: default
title: Actividad 2. Binario, direccionamiento IPv4 y subnetting
description: Ejercicios paso a paso de conversión binario-decimal, análisis de máscaras y rangos IPv4, y diseño completo de subredes /26 y tabla de direccionamiento para la oficina.
---

# Actividad 2. Binario, direccionamiento IPv4 y subnetting

> [📊 **Presentación visual de redes**](../../../../presentaciones/redes/) · [📖 **Apuntes 2: Redes, binario, IPv4 y subnetting**](../apuntes-redes) · [⬅️ **Actividad 1: Diseño hardware**](../actividad1)
{: .alert-info}

Antes de montar y configurar la red de nuestra oficina en **Cisco Packet Tracer**, necesitas dominar cómo «piensan» los routers: convertir direcciones IP a binario, interpretar máscaras de subred y dividir una red en subredes para organizar cada zona de la oficina sin conflictos.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **4 sesiones**). La inteligencia artificial y las calculadoras automáticas de subredes están **prohibidas** como sustituto del procedimiento: debes mostrar los cálculos paso a paso en tus ejercicios.
{: .alert-info}

---

## 🎯 Objetivos

1. Convertir con soltura octetos entre **decimal y binario** usando la tabla de potencias de 2.
2. Identificar la parte de red, la parte de host, las direcciones privadas/públicas y los límites útiles de una dirección IPv4 con prefijo CIDR.
3. Dividir una red `/24` en **4 subredes iguales (`/26`)** aplicando el método de *subnetting* paso a paso.
4. Elaborar el **plano lógico** y la **tabla de direccionamiento completa** de la oficina que implementarás en la **Actividad 3**.

---

## 📌 Parte 1: Sistema binario y estructura de una IPv4

Muestra las operaciones (tabla de potencias `128 64 32 16 8 4 2 1` o restas sucesivas) en todos los apartados:

1. **Pasa de decimal a binario (8 bits por número):**
   - `192`
   - `168`
   - `75`
   - `224`
2. **Pasa de binario a decimal:**
   - `11000000`
   - `10101100`
   - `00111101`
   - `11111000`
3. **Analiza una IP en binario:** pasa a binario completo (32 bits) la dirección **`192.168.10.35`** y su máscara **`255.255.255.0`** (`/24`). Señala visualmente (por ejemplo en negrita o con una línea separadora) qué bits corresponden a la **red** y cuáles al **host**.

---

## 📌 Parte 2: Análisis de direcciones IPv4 y máscaras

Completa una tabla como la siguiente analizando estas cinco direcciones IPv4:

| IP / CIDR | ¿Pública o privada? | Máscara decimal | Dirección de red | Primer host útil | Último host útil | Broadcast | Nº de hosts útiles ($2^h - 2$) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `192.168.15.40/24` | | | | | | | |
| `10.20.30.15/8` | | | | | | | |
| `172.16.5.200/16` | | | | | | | |
| `192.168.50.70/26` | | | | | | | |
| `8.8.8.8/24` | | | | | | | |

---

## 📌 Parte 3: Subnetting completo de la oficina (tu red personal)

Para que el diseño sea propio y diferente en cada puesto, sustituye **`X`** por el **número asignado a tu puesto o el número que te indique el profesor** (un valor entre `10` y `40`).

Partimos de la red base privada: **`192.168.X.0/24`**.

Necesitamos dividirla en **4 subredes de igual tamaño (FLSM)** para la oficina de nuestra empresa:
- **Subred 1 — Oficina y Servicios locales:** PC 1, PC 2 y Servidor local (DHCP, DNS e Intranet Web).
- **Subred 2 — Dirección / Administración:** PC Dirección e Impresora de red.
- **Subred 3 — Wi-Fi e IoT:** Punto de acceso Wi-Fi, Portátil inalámbrico y Dispositivo IoT.
- **Subred 4 — Reserva:** reservada para ampliación futura de la empresa.

### 1. Cálculos del subnetting (paso a paso)

Responde justificando cada cálculo:
1. ¿Cuántos bits $n$ necesitas pedir prestados al cuarto octeto para obtener al menos 4 subredes?
2. ¿Cuál es el **nuevo prefijo CIDR** y la **nueva máscara en decimal** (y en binario el último octeto)?
3. ¿Cuántos bits $h$ quedan para host y cuántos **hosts utilizables** caben en cada subred?
4. ¿Cuál es el **salto** entre subredes?

### 2. Tabla de subredes

Rellena la tabla con tus datos usando tu valor de `X`:

| Subred | Zona asignada | Dirección de red / CIDR | Máscara decimal | Primer host útil | Último host útil | Broadcast |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | Oficina y Servicios | | | | | |
| **2** | Dirección / Administración | | | | | |
| **3** | Wi-Fi e IoT | | | | | |
| **4** | Reserva (ampliación) | | | | | |

### 3. Tabla de direccionamiento dispositivo a dispositivo

Esta tabla será tu **plano de trabajo para montar la red en Packet Tracer en la Actividad 3**. Usa como **puerta de enlace (*Gateway*)** de cada subred su **primer host útil**, y asigna IPs coherentes dentro del rango de cada subred:

| Dispositivo | Subred | Modo de IP (Estática / DHCP) | Dirección IP | Máscara | Puerta de enlace (Gateway) | Servidor DNS |
| :--- | :---: | :--- | :--- | :--- | :--- | :--- |
| **Router (`Gig0/0`)** | 1 | Estática | *(1.er host Subred 1)* | | — | — |
| **Router (`Gig0/1`)** | 2 | Estática | *(1.er host Subred 2)* | | — | — |
| **Router (`Gig0/2`)** | 3 | Estática | *(1.er host Subred 3)* | | — | — |
| **Servidor Local** | 1 | Estática | *(p. ej. 2.º host Subred 1)* | | *(Gateway Subred 1)* | *(su propia IP)* |
| **PC 1 (Oficina)** | 1 | DHCP | *(Rango DHCP Subred 1)* | | *(Gateway Subred 1)* | *(IP del Servidor)* |
| **PC 2 (Oficina)** | 1 | DHCP | *(Rango DHCP Subred 1)* | | *(Gateway Subred 1)* | *(IP del Servidor)* |
| **PC Dirección** | 2 | Estática | *(dentro de Subred 2)* | | *(Gateway Subred 2)* | *(IP del Servidor)* |
| **Impresora de red** | 2 | Estática | *(dentro de Subred 2)* | | *(Gateway Subred 2)* | *(IP del Servidor)* |
| **Portátil (Wi-Fi)** | 3 | Estática | *(dentro de Subred 3)* | | *(Gateway Subred 3)* | *(IP del Servidor)* |
| **Dispositivo IoT / Smartphone** | 3 | Estática | *(dentro de Subred 3)* | | *(Gateway Subred 3)* | *(IP del Servidor)* |

### 4. Esquema lógico de la red

Dibuja un esquema claro (a mano limpia escaneada o con herramienta de diagramas como draw.io / Excalidraw) donde aparezcan:
- El **Router** con sus tres interfaces (`Gig0/0`, `Gig0/1`, `Gig0/2`) y su IP/máscara.
- Los dos **Switches**, el **Punto de Acceso Wi-Fi** y los equipos finales etiquetados con su IP.
- El nombre y rango CIDR de cada una de las subredes.

> **Reto de ampliación opcional (VLSM):** si terminas antes, calcula en un anexo cómo repartirías la misma red `192.168.X.0/24` si la empresa pidiera tamaños distintos: Subred 1 (30 hosts), Subred 2 (14 hosts), Subred 3 (14 hosts) y Subred 4 (6 hosts), aplicando máscaras variables (`/27`, `/28`, `/29`).
{: .alert-info}

---

## 📤 Entrega y evaluación

Entrega en **Aules** un **documento PDF único** con:

1. **Parte 1:** conversiones binario ↔ decimal con desarrollo y análisis en binario de `192.168.10.35/24`.
2. **Parte 2:** tabla completa con las cinco direcciones IPv4 analizadas.
3. **Parte 3:** indicando claramente tu número **`X`** elegido/asignado, los cálculos paso a paso del subnetting `/26`, la tabla de las 4 subredes, la tabla de direccionamiento dispositivo a dispositivo y el esquema lógico de la red.

Conserva esta tabla de direccionamiento: la utilizarás directamente en la **Actividad 3**.

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Conversiones binario-decimal y estructura IPv4** (máx. 2,5 puntos) | **0 puntos:** No realiza las conversiones o la mayoría son incorrectas. | **0,75 puntos:** Resuelve algunas conversiones sin mostrar procedimiento o falla al separar red y host. | **1,5 puntos:** Realiza correctamente casi todas las conversiones mostrando el método, con algún error menor en los 32 bits. | **2,5 puntos:** Todas las conversiones binario ↔ decimal y el análisis completo de los 32 bits red/host son exactos y están bien explicados. |
| **Análisis de redes, máscaras y rangos** (máx. 2,5 puntos) | **0 puntos:** No completa la tabla o confunde red, broadcast y máscara. | **0,75 puntos:** Completa menos de la mitad de la tabla correctamente o falla en la subred `/26`. | **1,5 puntos:** Analiza correctamente la mayoría de las 5 IPs (incluidos rangos privados/públicos) con algún fallo menor en un rango. | **2,5 puntos:** Analiza de forma impecable las 5 direcciones IPv4 (tipo, máscara, red, rango útil, broadcast y número de hosts). |
| **Subnetting de la oficina y tabla de direccionamiento** (máx. 3,5 puntos) | **0 puntos:** No realiza el subnetting o las subredes se solapan / están fuera de rango. | **1 punto:** Calcula los bits o la máscara de forma parcial, pero la tabla de subredes o dispositivos tiene errores de rango o gateway. | **2 puntos:** Las 4 subredes `/26` están bien calculadas y casi todas las IPs de la tabla de dispositivos son coherentes. | **3,5 puntos:** Cálculos paso a paso exactos para su red `192.168.X.0/24`, tabla de 4 subredes `/26` impecable y tabla dispositivo a dispositivo 100 % coherente. |
| **Esquema lógico y claridad de cálculos** (máx. 1,5 puntos) | **0 puntos:** No entrega esquema lógico ni orden en los cálculos. | **0,5 puntos:** Esquema incompleto o sin etiquetas de IP/interfaces. | **1 punto:** Esquema claro con dispositivos y subredes, aunque falta alguna etiqueta de interfaz o gateway. | **1,5 puntos:** Esquema lógico limpio, completo y perfectamente etiquetado (interfaces del router, subredes, switches, AP y equipos). |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o faltan bloques completos. | **-1 punto:** Entrega con un pequeño retraso o algún ejercicio sin procedimiento. | **0 puntos:** Entrega puntual en Aules del PDF completo, ordenado y legible. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **3.1:** Diseñar redes informáticas para pequeños grupos de trabajo evaluando las diferentes alternativas y seleccionando la más adecuada según su propósito.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
