---
layout: default
title: Actividad 3. Simulación y administración de la red en Cisco Packet Tracer
description: Montaje y configuración de la red con tres subredes /26 en Cisco Packet Tracer: router 2911, DHCP, DNS, HTTP, red Wi-Fi segura WPA2-PSK e IoT, y verificación en modo simulación.
---

# Actividad 3. Simulación y administración de la red en Cisco Packet Tracer

> [📊 **Presentación visual de redes**](../../../../presentaciones/redes/) · [📖 **Apuntes 2: Redes, binario, IPv4 y subnetting**](../apuntes-redes) · [⬅️ **Actividad 2: Binario, IPv4 y subnetting**](../actividad2)
{: .alert-info}

En esta actividad trasladarás el diseño de red de tu **Actividad 2** (`192.168.X.0/24` dividida en subredes `/26`) a un simulador real de redes: **Cisco Packet Tracer**. Configuraremos el enrutamiento entre las tres subredes de la oficina, los servicios internos (**DHCP**, **DNS** y **Web HTTP**) y una red inalámbrica segura con **WPA2-PSK** para equipos portátiles e **IoT**.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **5 sesiones**). La inteligencia artificial está **prohibida** en esta actividad salvo autorización expresa del profesor. Ten a mano la **tabla de direccionamiento** de tu Actividad 2.
{: .alert-info}

---

## 🎯 Objetivos

1. Montar la topología física completa de las tres subredes activas de la oficina usando un **Router 2911** (con 3 puertos GigabitEthernet integrados), **Switches 2960**, un **Servidor**, un **Punto de Acceso Wi-Fi** y equipos finales.
2. Configurar las puertas de enlace en el router desde su interfaz gráfica (**Config**) para habilitar el enrutamiento entre subredes.
3. Configurar los servicios **DHCP**, **DNS** y **HTTP** en el servidor de la oficina.
4. Asegurar la red inalámbrica mediante SSID propio y cifrado **WPA2-PSK**, conectando un portátil y un dispositivo inalámbrico/IoT.
5. Verificar la conectividad extremo a extremo (`ipconfig`, `ping`, navegador web por dominio DNS) e inspeccionar paquetes en el **modo Simulación**.

---

## 📌 Paso a paso

### Paso 1: Montar la topología física en Packet Tracer

Crea un proyecto nuevo en **Cisco Packet Tracer** (guárdalo como `oficina_tuNombre.pkt`) y coloca los dispositivos organizados por zonas (puedes usar rectángulos de colores para marcar las 3 subredes):

- **Centro de distribución:**
  - 1 Router **`2911`** *(incluye de serie los tres puertos `GigabitEthernet0/0`, `GigabitEthernet0/1` y `GigabitEthernet0/2`)*.
- **Subred 1 (Oficina y Servicios):**
  - 1 Switch **`2960-24TT`**
  - 2 PCs (`PC-PT`: `PC1-Oficina`, `PC2-Oficina`)
  - 1 Servidor (`Server-PT`: `Servidor-Local`)
- **Subred 2 (Dirección / Administración):**
  - 1 Switch **`2960-24TT`**
  - 1 PC (`PC-PT`: `PC-Direccion`)
  - 1 Impresora de red (`Printer-PT`: `Impresora`)
- **Subred 3 (Wi-Fi e IoT):**
  - 1 Punto de acceso (`AP-PT`: `AP-Oficina`)
  - 1 Portátil (`Laptop-PT`: `Portatil-WiFi`)
  - 1 Smartphone o dispositivo IoT inalámbrico (`Smartphone-PT` o un dispositivo IoT con interfaz inalámbrica, p. ej. `IoT-Sensor`)

**Cableado correcto** *(usa cable **Copper Straight-Through** —directo— para conectar dispositivos distintos, o el rayo automático si tienes dudas, comprobando los puertos del router)*:
- `Router Gig0/0` ↔ `Switch Subred 1` (y a este switch conecta `PC1`, `PC2` y `Servidor-Local`).
- `Router Gig0/1` ↔ `Switch Subred 2` (y a este switch conecta `PC-Direccion` e `Impresora`).
- `Router Gig0/2` ↔ `AP-Oficina (Port 0)`.

---

### Paso 2: Configurar las interfaces del Router 2911 (sin CLI compleja)

Haz clic en el **Router 2911** → pestaña **Config** → sección **INTERFACE** y configura cada puerto con los datos de tu tabla de la Actividad 2 *(recuerda marcar **`Port Status: On`** en los tres)*:

1. **`GigabitEthernet0/0` (Subred 1):**
   - `IPv4 Address`: primer host útil de tu **Subred 1** (p. ej. `192.168.X.1`)
   - `Subnet Mask`: `255.255.255.192`
   - `Port Status`: **On** (activado)
2. **`GigabitEthernet0/1` (Subred 2):**
   - `IPv4 Address`: primer host útil de tu **Subred 2** (p. ej. `192.168.X.65`)
   - `Subnet Mask`: `255.255.255.192`
   - `Port Status`: **On** (activado)
3. **`GigabitEthernet0/2` (Subred 3):**
   - `IPv4 Address`: primer host útil de tu **Subred 3** (p. ej. `192.168.X.129`)
   - `Subnet Mask`: `255.255.255.192`
   - `Port Status`: **On** (activado)

Espera unos segundos (o pulsa el botón **Fast Forward Time** `⏭️`) hasta que todos los triángulos de enlace estén en **verde**.

---

### Paso 3: Configurar el Servidor Local (IP estática + DHCP + DNS + HTTP)

Haz clic en `Servidor-Local`:

1. **IP estática (pestaña Desktop → IP Configuration):**
   - `IPv4 Address`: segundo host útil de tu **Subred 1** (p. ej. `192.168.X.2`).
   - `Subnet Mask`: `255.255.255.192`.
   - `Default Gateway`: IP de `Router Gig0/0` (`192.168.X.1`).
   - `DNS Server`: su **propia IP** (`192.168.X.2`).

2. **Servicio DHCP (pestaña Services → DHCP):**
   - Pon **Service: `On`**.
   - Edita el pool `serverPool`:
     - `Default Gateway`: IP de `Router Gig0/0` (`192.168.X.1`).
     - `DNS Server`: IP de `Servidor-Local` (`192.168.X.2`).
     - `Start IP Address`: por ejemplo el host `.10` de tu **Subred 1** (`192.168.X.10`, dejando libres `.1` y `.2` para router y servidor).
     - `Subnet Mask`: `255.255.255.192`.
     - `Maximum Number of Users`: `20` (dentro del rango de Subred 1).
   - Pulsa **Save** *(importante: Save, no Add si modificas el pool por defecto)*.

3. **Servicio DNS (pestaña Services → DNS):**
   - Pon **Service: `On`**.
   - Añade dos registros tipo **`A Record`**:
     - `Name`: `intranet.miempresa.local` → `Address`: IP de `Servidor-Local` (`192.168.X.2`) → **Add**.
     - `Name`: `nube.miempresa.local` → `Address`: IP de `Servidor-Local` (`192.168.X.2`) → **Add**.

4. **Servicio HTTP (pestaña Services → HTTP):**
   - Comprueba que **HTTP** está en **`On`**.
   - Edita `index.html` y personalízalo con el nombre de tu empresa y tu nombre como administrador/a de red → **Save**.

---

### Paso 4: Configurar los equipos cableados (Subredes 1 y 2)

1. **En `PC1-Oficina` y `PC2-Oficina` (Subred 1):**
   - Ve a **Desktop → IP Configuration** y selecciona **`DHCP`**.
   - Comprueba que reciben automáticamente una IP a partir de `.10`, máscara `255.255.255.192`, puerta de enlace `192.168.X.1` y DNS `192.168.X.2`.
2. **En `PC-Direccion` (Subred 2):**
   - En **Desktop → IP Configuration** selecciona **`Static`** e introduce la IP de **Subred 2** de tu tabla (p. ej. `192.168.X.66`), máscara `255.255.255.192`, gateway `192.168.X.65` y **DNS `192.168.X.2`** (la IP del servidor en Subred 1).
3. **En `Impresora` (Subred 2):**
   - Ve a **Config → Settings** y configura `Gateway/DNS Server` (`192.168.X.65` y `192.168.X.2`).
   - Ve a **Config → Interface → FastEthernet0**, pon **Static** y asigna la IP de la impresora en **Subred 2** (p. ej. `192.168.X.67`) y máscara `255.255.255.192`.

---

### Paso 5: Configurar la red inalámbrica segura (Subred 3: Wi-Fi + IoT)

1. **Configurar el Punto de Acceso (`AP-Oficina`):**
   - Ve a **Config → Interface → Port 1**:
     - `SSID`: `Oficina_WiFi_X` (sustituyendo `X` por tu número).
     - `Authentication`: **`WPA2-PSK`**.
     - `PSK Pass Phrase`: una clave robusta (al menos 10 caracteres combinando letras y números; anótala en Bitwarden o en tu ficha).
     - `Encryption Type`: `AES`.
2. **Cambiar la tarjeta del portátil a Wi-Fi (`Portatil-WiFi`):**
   - En la pestaña **Physical**: apaga el portátil pulsando el botón de encendido, **arrastra el módulo Ethernet actual fuera** hacia la lista izquierda para retirarlo y coloca el módulo inalámbrico **`WPC300N`** en la ranura vacía. Vuelve a **encender** el portátil.
   - Ve a **Desktop → PC Wireless → Connect** (o **Config → Wireless0**), introduce el SSID `Oficina_WiFi_X`, elige **WPA2-PSK** y escribe la clave. Verás la línea discontinua de conexión con el AP.
   - En **Desktop → IP Configuration** pon **`Static`** con su IP de **Subred 3** (p. ej. `192.168.X.130`), máscara `255.255.255.192`, gateway `192.168.X.129` y DNS `192.168.X.2`.
3. **Conectar el segundo equipo inalámbrico / IoT (`Smartphone-PT` o `IoT-Sensor`):**
   - Ve a **Config → Wireless0**, escribe el SSID `Oficina_WiFi_X`, selecciona **WPA2-PSK** e introduce la clave.
   - Configura su IP estática de **Subred 3** (p. ej. `192.168.X.131`), máscara `255.255.255.192`, gateway `192.168.X.129` y DNS `192.168.X.2`.

---

### Paso 6: Pruebas de verificación y modo Simulación

Ejecuta y captura evidencias de estas **cinco comprobaciones**:

1. **Comprobación DHCP (`PC1-Oficina` → Desktop → Command Prompt):** ejecuta `ipconfig /all` y verifica IP, máscara `/26`, gateway y DNS.
2. **Conectividad en la misma subred:** desde `PC1-Oficina` ejecuta `ping` al `Servidor-Local`.
3. **Conectividad entre subredes diferentes:**
   - Desde `PC-Direccion` (Subred 2) ejecuta `ping` a `PC1-Oficina` (Subred 1) y a `Portatil-WiFi` (Subred 3). *(Nota: el primer paquete tras arrancar puede dar `Request timed out` por ARP; repite el `ping` y deben llegar 4/4).*
4. **Prueba real de DNS + Enrutamiento + Web:** desde el navegador (**Desktop → Web Browser**) de `PC-Direccion` (Subred 2) y de `Portatil-WiFi` (Subred 3), entra en `http://intranet.miempresa.local` y comprueba que carga tu página personalizada.
5. **Inspección en modo Simulación:** cambia abajo a la derecha de **Realtime** a **Simulation**, filtra por **ICMP** y **DNS**, lanza un `ping` o una consulta web desde `PC-Direccion` hacia `Servidor-Local` y avanza paso a paso (*Capture / Forward*) observando qué ocurre en el Switch y en el Router. Explica en 4–5 líneas el recorrido del paquete.

---

## 🛠️ Diagnóstico rápido de problemas frecuentes

| Síntoma | Qué revisar en Packet Tracer |
| :--- | :--- |
| Los triángulos del router siguen en **rojo** | Entra en `Router → Config` y marca **`Port Status: On`** en `Gig0/0`, `Gig0/1` y `Gig0/2`. |
| Un PC de Subred 1 recibe IP `169.254.x.x` (APIPA) | El servidor DHCP está en `Off`, no se guardó el pool (`Save`) o el enlace con el switch sigue en naranja/rojo. |
| Funciona el `ping` dentro de la subred pero falla hacia otra subred | Revisa que la **máscara** sea `255.255.255.192` (y no `255.255.255.0`) y que la **Default Gateway** coincida con la IP del puerto del router de esa subred. |
| El portátil no se conecta al AP | Verifica que apagaste el portátil antes de poner el módulo `WPC300N`, que lo volviste a encender y que SSID + contraseña WPA2-PSK coinciden exactamente. |
| `ping` por IP al servidor funciona, pero `http://intranet.miempresa.local` falla | Comprueba el servicio **DNS** (`On` y registro `A` creado) y que el campo **DNS Server** del equipo cliente apunta a la IP del servidor. |

---

## 📤 Entrega y evaluación

Entrega en **Aules**:

1. **Archivo de Packet Tracer (`.pkt`)** guardado con el nombre `oficina_tuNombre.pkt`.
2. **Informe técnico en PDF** con:
   - Captura general de tu topología con todas las conexiones en verde/activas.
   - Capturas de la configuración del router, servicios del servidor (DHCP, DNS, HTTP) y seguridad WPA2-PSK del AP.
   - Capturas de las 5 pruebas del Paso 6 (`ipconfig /all`, `ping` intra e inter-subred, navegador abriendo `http://intranet.miempresa.local` desde otra subred y captura en modo Simulación con su breve explicación).

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Topología física y configuración del router** (máx. 2,5 puntos) | **0 puntos:** La topología está incompleta o las interfaces del router no enrutan. | **0,75 puntos:** Topología montada pero alguna interfaz está apagada o usa máscara `/24` en vez de `/26`. | **1,5 puntos:** Las 3 subredes están conectadas y enrutadas correctamente, con algún detalle de etiquetado mejorable. | **2,5 puntos:** Topología limpia y bien etiquetada, 3 interfaces del router operativas con sus puertas de enlace y máscara `255.255.255.192`. |
| **Servicios de red: DHCP, DNS y HTTP** (máx. 2,5 puntos) | **0 puntos:** Los servicios del servidor no están configurados o no funcionan. | **0,75 puntos:** Funciona solo uno de los servicios (p. ej. HTTP) pero falla DHCP o DNS. | **1,5 puntos:** Funcionan DHCP, DNS y HTTP, aunque el rango DHCP o la página personalizada tienen algún fallo menor. | **2,5 puntos:** Servidor con IP estática, DHCP entregando rango correcto de Subred 1, DNS resolviendo dominios locales y HTTP personalizado accesible desde otras subredes. |
| **Red inalámbrica segura WPA2-PSK e IoT** (máx. 2,5 puntos) | **0 puntos:** No configura el punto de acceso o deja la red abierta sin contraseña. | **0,75 puntos:** Conecta solo un dispositivo inalámbrico o no aplica WPA2-PSK correctamente. | **1,5 puntos:** AP con WPA2-PSK y ambos dispositivos conectados, con algún fallo menor en puerta de enlace o DNS. | **2,5 puntos:** AP configurado con SSID propio y WPA2-PSK robusto, portátil (con módulo WPC300N) y dispositivo IoT/móvil conectados y enrutando correctamente. |
| **Pruebas de conectividad, simulación y memoria técnica** (máx. 2,5 puntos) | **0 puntos:** No aporta pruebas de conectividad ni informe. | **0,75 puntos:** Aporta capturas aisladas sin demostrar comunicación entre subredes ni simulación. | **1,5 puntos:** Demuestra `ping` y web entre subredes, pero la explicación del modo simulación es incompleta. | **2,5 puntos:** Todas las pruebas documentadas (`ipconfig`, `ping` intra/inter-subred, web por dominio DNS) más análisis claro del paquete en modo Simulación. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o falta el archivo `.pkt` o el PDF. | **-1 punto:** Entrega con un pequeño retraso o capturas incompletas. | **0 puntos:** Entrega puntual en Aules con archivo `.pkt` operativo e informe PDF completo. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **3.1:** Diseñar redes informáticas para pequeños grupos de trabajo evaluando las diferentes alternativas y seleccionando la más adecuada según su propósito.
- **3.2:** Administrar redes informáticas para pequeños grupos de trabajo.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
