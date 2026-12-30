---
layout: default
title: Actividad 1. Diseña y configura tu red doméstica e IoT
description: Exploración real de red en LliureX, diseño y montaje de una red doméstica con Home Gateway y Wi-Fi IoT dedicada en Cisco Packet Tracer, y pautas de uso seguro y sostenible del móvil.
---

# Actividad 1. Diseña y configura tu red doméstica e IoT

[📊 Ver presentación de Redes domésticas](../../../../presentaciones/redes-domesticas/){: target="_blank" rel="noopener"} · [⬅️ Volver al Tema 4](../)

> **Modalidad individual.** Todo el trabajo (exploración en LliureX, simulación en Cisco Packet Tracer e informe final) se realiza de forma individual. Al terminar, pondremos en común brevemente algunos diseños en clase para contrastar decisiones y buenas prácticas.
{: .alert-info}

## 🎯 Objetivo

Vas a actuar como técnico de redes para **analizar la red real** de tu equipo de aula, **planificar y montar una red doméstica completa** en **Cisco Packet Tracer** (con cable Ethernet, una red Wi-Fi personal y una **red Wi-Fi dedicada para IoT**) y documentar unas **pautas de administración segura y sostenible** para un dispositivo móvil.

---

## 🛠️ Fase 1. Explora la red real de tu equipo en LliureX

Antes de simular una casa, observa cómo funciona la red real del aula desde la terminal de **LliureX**. Abre una terminal y ejecuta estos comandos:

```bash
ip a
ip route
ping -c 4 IP_DE_TU_PUERTA_DE_ENLACE
ping -c 4 google.es
```

Recoge tus datos en una **pequeña tabla** dentro de tu informe (y añade **una captura de pantalla** donde se vean las salidas):

| Dato observado | Tu resultado | ¿Qué significa? |
| :--- | :--- | :--- |
| Interfaz de red activa (ej. `enp3s0`) | | |
| Dirección IP privada y máscara | | |
| Dirección MAC | | |
| Puerta de enlace (Gateway) | | |
| `ping` al Gateway (¿responde? latencia media en `ms`) | | |
| `ping` a `google.es` (¿responde? latencia media en `ms`) | | |

**Cálculo rápido (conexión con el Tema 3):** si tu tarjeta Ethernet negocia un enlace a **100 Mbps** o **1 Gbps (1.000 Mbps)**, calcula cuántos **MB/s** teóricos máximos equivale dividiendo entre 8 (`1 byte = 8 bits`). Anota el resultado y explica en dos líneas por qué la velocidad real de descarga suele ser algo menor.

---

## 🗺️ Fase 2. Planificación de la vivienda

En tu informe, redacta una breve planificación de la red doméstica que vas a construir:

- **Red y direccionamiento:** `192.168.25.0/24` (máscara `255.255.255.0`), con el **`Home-Gateway-PT`** como puerta de enlace y servidor DHCP en `192.168.25.1`.
- **Qué equipos van por cable y cuáles por Wi-Fi:** justifica brevemente por qué los PC fijos y el punto de acceso adicional van por cable Ethernet y los dispositivos portátiles o domóticos por Wi-Fi.
- **Dos redes Wi-Fi separadas (ambas con WPA2-PSK):**
  - **`Casa_Principal`** (emitida por el `Home-Gateway-PT`): para el portátil y el smartphone.
  - **`Casa_IoT`** (emitida por el punto de acceso `AP-PT` dedicado): solo para los dispositivos domóticos, con una **contraseña distinta** a la de `Casa_Principal`.
- **Seguridad básica del router:** explica en 3–4 líneas qué medidas reales aplicarías en un router de casa (cambiar clave de administración, usar WPA2/WPA3, desactivar WPS y mantener el firmware actualizado).

> **Sobre la red IoT dedicada:** separar la domótica en `Casa_IoT` con su propia contraseña permite aislar mejor estos dispositivos (que suelen recibir menos actualizaciones) y cambiar su clave o desconectarlos sin afectar a tus ordenadores y móviles. **No** es necesario configurar filtrado MAC.
{: .alert-info}

---

## 💻 Fase 3. Montaje en Cisco Packet Tracer

Crea un nuevo archivo en **Cisco Packet Tracer** llamado `red_domestica_tuapellido.pkt` y monta la siguiente topología usando **`Home-Gateway-PT`** (en *Network Devices → Wireless Devices*):

### 1. Dispositivos a añadir

- **1 × `Home-Gateway-PT`** (renómbralo a `Router-Casa`).
- **2 × `PC-PT`** (renómbralos a `PC-Estudio` y `PC-Salon`).
- **1 × `AP-PT`** (renómbralo a `AP-IoT`).
- **1 × `Laptop-PT`** (renómbralo a `Portatil`).
- **1 × `Smartphone-PT`** (renómbralo a `Movil`).
- **3 dispositivos IoT inalámbricos** (en *End Devices → Home*), por ejemplo: lámpara (`Lamp`), ventilador (`Fan`) y puerta o garaje (`Door` / `Garage Door`).

### 2. Conexiones y configuración paso a paso

1. **Cableado Ethernet (Copper Straight-Through):**
   - Conecta `PC-Estudio` y `PC-Salon` a puertos **Ethernet** del `Router-Casa`.
   - Conecta `AP-IoT` a otro puerto **Ethernet** del `Router-Casa`.
   - En ambos PC, entra en *Desktop → IP Configuration* y comprueba que están en **DHCP** (deben recibir una IP `192.168.25.x`, máscara `255.255.255.0` y puerta de enlace `192.168.25.1`).
2. **Red Wi-Fi principal (`Casa_Principal`) en `Router-Casa`:**
   - Abre `Router-Casa → Config → Wireless`:
     - `SSID`: `Casa_Principal`
     - `Authentication`: **WPA2-PSK** con una contraseña segura inventada (mínimo 8–12 caracteres, **no uses tus claves reales**).
   - En *Config → LAN*, verifica que la IP es `192.168.25.1` (`255.255.255.0`).
   - En *GUI*, comprueba que **DHCP** está activado (*Enabled*).
3. **Conectar `Portatil` y `Movil` a `Casa_Principal`:**
   - En `Movil`, entra en *Config → Wireless0*: pon el SSID `Casa_Principal`, selecciona **WPA2-PSK** y escribe la contraseña.
   - En `Portatil`, si no dispone de tarjeta Wi-Fi: apágalo desde la pestaña *Physical*, extrae el módulo Ethernet, coloca el módulo inalámbrico **`WPC300N`** y **vuelve a encenderlo**. Después conéctalo a `Casa_Principal` desde *Config → Wireless0* (o *Desktop → PC Wireless*).
   - Comprueba que ambos reciben IP por **DHCP** en `192.168.25.x`.
4. **Red Wi-Fi dedicada para domótica (`Casa_IoT`) en `AP-IoT`:**
   - Abre `AP-IoT → Config → Port 1`:
     - `SSID`: `Casa_IoT`
     - `Authentication`: **WPA2-PSK** con una **contraseña distinta** a `Casa_Principal`.
5. **Conectar los 3 dispositivos IoT a `Casa_IoT` y al servidor domótico:**
   - En cada uno de los 3 dispositivos IoT:
     - En *Config → Wireless0*, conéctalo al SSID `Casa_IoT` con su clave **WPA2-PSK** y activa **DHCP**.
     - En *Config → Settings*, busca **IoT Server** y selecciona **`Home Gateway`**.
     - Renombra cada dispositivo en *Display Name* para identificarlo claramente (ej. `Lampara-Salon`, `Ventilador`, `Puerta-Entrada`).

### 3. Pruebas obligatorias de funcionamiento

- **Prueba de IP (`ipconfig`):** en `PC-Estudio`, `Portatil` y `Movil`, abre *Desktop → Command Prompt* y ejecuta `ipconfig` para confirmar IP, máscara y puerta de enlace.
- **Prueba de conectividad (`ping`):** desde `PC-Estudio`, haz `ping 192.168.25.1` y `ping` a la IP de `PC-Salon` y a la del `Movil`.
- **Prueba de control domótico (IoT):** abre `Movil → Desktop → Web Browser`, entra en `http://192.168.25.1` (usuario `admin`, contraseña `admin`), comprueba que aparecen los **3 dispositivos IoT** y **enciende/apaga o abre/cierra** cada uno.
- **Capturas para el informe:**
  1. Topología completa en Packet Tracer con los nombres claros y enlaces en verde.
  2. Resultado de `ipconfig` y `ping` en el *Command Prompt*.
  3. Navegador del `Movil` mostrando el panel de `http://192.168.25.1` con los 3 dispositivos IoT conectados y controlables.

> **Consejo:** si algún dispositivo IoT no aparece en `http://192.168.25.1`, revisa tres cosas: que esté conectado a `Casa_IoT` con la clave correcta, que tenga IP `192.168.25.x` y que en *Settings → IoT Server* esté marcada la opción **`Home Gateway`**.
{: .alert-warning}

---

## 📱 Fase 4. Dispositivos móviles: uso seguro y sostenible

Añade al final de tu informe un apartado breve respondiendo con tus propias palabras a estas **4 preguntas guiadas**:

1. **Conectividad:** cita 4 tecnologías de conexión de un teléfono móvil (ej. Wi-Fi, 4G/5G, Bluetooth, NFC, USB-C) y explica un uso concreto de cada una.
2. **Seguridad básica:** indica 3 medidas concretas para proteger un móvil frente a pérdidas, robos o aplicaciones maliciosas (bloqueo, actualizaciones, permisos, copias de seguridad…).
3. **Redes Wi-Fi e IoT:** ¿por qué conviene no hacer trámites sensibles en una Wi-Fi pública abierta y qué ventaja aporta conectar tus dispositivos domóticos en una red separada como `Casa_IoT`?
4. **Sostenibilidad y RAEE:** indica 2 hábitos para alargar la vida útil de un móvil y explica qué debes hacer antes y dónde llevarlo cuando deja de funcionar (residuos RAEE).

---

## 📤 Entrega en Aules

Sube a la tarea correspondiente en **Aules** estos **dos archivos** (reemplaza `tuapellido` por tu apellido en minúsculas y sin tildes):

1. **`red_domestica_tuapellido.pkt`** — Tu simulación completa de Cisco Packet Tracer, guardada tras comprobar que los `ping` y el control domótico desde el `Movil` funcionan.
2. **`informe_red_domestica_tuapellido.pdf`** — Tu informe exportado a PDF con:
   - Tabla, captura y cálculo `Mbps → MB/s` de la Fase 1 (LliureX).
   - Planificación y medidas de seguridad del router de la Fase 2.
   - Capturas de la topología, `ipconfig`/`ping` y panel IoT de la Fase 3.
   - Respuestas a las 4 preguntas sobre dispositivos móviles de la Fase 4.

> **Comprobación en el aula:** el profesor podrá pedirte abrir tu archivo `.pkt` para comprobar en vivo un `ping` o el control de un dispositivo IoT y preguntarte brevemente por alguna decisión de tu diseño.
{: .alert-info}

---

## 📊 Rúbrica de evaluación

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Exploración de red real en LliureX** (máx. 2 puntos) | No realiza la exploración o no aporta capturas ni datos reales del equipo. (**0**) | Recoge algunos datos sin captura o con errores importantes en IP, máscara, puerta de enlace o cálculo. (**0,5**) | Recoge correctamente los datos con `ip a`, `ip route` y `ping`, incluye captura y realiza bien el cálculo `Mbps → MB/s`. (**1**) | Todo lo anterior completo, con explicaciones claras de cada campo y una justificación acertada de por qué la descarga real es menor que la teórica. (**2**) |
| **Diseño y montaje de la red en Packet Tracer (`Casa_Principal` y `Casa_IoT`)** (máx. 4 puntos) | No entrega el `.pkt` o la topología no conecta los dispositivos básicos ni usa el `Home-Gateway-PT`. (**0**) | Monta parte de la red con fallos de cableado, DHCP o sin separar adecuadamente `Casa_Principal` y `Casa_IoT`. (**1**) | Monta la topología completa con `Home-Gateway-PT`, 2 PC cableados, `AP-IoT` dedicado, portátil, móvil y 3 IoT en sus SSID correspondientes con WPA2-PSK y DHCP. (**3**) | Todo lo anterior impecable, bien nombrado y ordenado, usando contraseñas distintas y robustas para ambas redes Wi-Fi y justificando con rigor las decisiones y medidas de seguridad del router. (**4**) |
| **Conectividad y control domótico IoT** (máx. 2 puntos) | No demuestra conectividad (`ping`) ni funcionamiento de los dispositivos IoT en el `Home-Gateway-PT`. (**0**) | Solo funciona una parte (por ejemplo, hay `ping` entre PC pero no aparecen o no se controlan los IoT desde el móvil). (**0,5**) | Funcionan `ipconfig`, los `ping` y aparecen los 3 dispositivos IoT en `http://192.168.25.1` con capturas. (**1**) | Todo comprobado y documentado con capturas claras (topología, `ipconfig`, `ping` y control real de los 3 dispositivos IoT desde el navegador del móvil). (**2**) |
| **Dispositivos móviles, seguridad, sostenibilidad y calidad del informe PDF** (máx. 2 puntos) | No entrega el PDF o omite las preguntas sobre dispositivos móviles. (**0**) | Responde de forma muy incompleta o desordenada, con capturas ilegibles o sin tratar seguridad ni sostenibilidad/RAEE. (**0,5**) | Responde correctamente las 4 preguntas guiadas (conectividad, seguridad, Wi-Fi/IoT y sostenibilidad/RAEE) en un PDF claro y ordenado. (**1**) | Informe PDF muy bien estructurado y redactado con sus propias palabras, ejemplos concretos de buen uso y seguridad móvil, borrado previo y reciclaje RAEE correctos, y capturas nítidas y comentadas. (**2**) |
| **Entrega en plazo** (máx. 0 puntos) | No entrega o retraso grave. (**-2**) | Entrega con retraso importante. (**-1,5**) | Entrega con pequeño retraso. (**-1**) | Entrega en plazo. (**0**) |
