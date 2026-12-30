---
layout: default
title: Apuntes 2. Fundamentos de redes, binario, direccionamiento IPv4 y subnetting
description: Topología de red local, modelo TCP/IP, conversión binario-decimal, direcciones IPv4 y máscaras CIDR, subnetting básico (FLSM), seguridad Wi-Fi y método de diagnóstico por capas.
---

# 2. Fundamentos de redes, binario, direccionamiento IPv4 y subnetting

> [⬅️ **Apuntes 1: Diseño hardware eficiente**](./apuntes-hardware) · [📊 **Presentación visual de redes y subnetting**](../../../presentaciones/redes/) · [🏠 **Índice del Tema 3**](./)
{: .alert-info}

Para que los ordenadores, servidores, impresoras y dispositivos móviles de una oficina puedan compartir archivos (Nextcloud), enviar correos o navegar por Internet, necesitan una **red local (LAN)** bien diseñada y configurada.

---

## 1. Red local (LAN), topología y dispositivos

En las oficinas y aulas actuales se utiliza la **topología en estrella**: todos los equipos se conectan a un punto central de distribución (un *switch* y/o un punto de acceso Wi-Fi), lo que facilita detectar cables rotos y añadir equipos nuevos sin interrumpir a los demás.

```mermaid
flowchart TB
    INET["☁️ Internet / ISP"] <-->|"WAN"| R["🔀 Router<br/>(Enruta entre redes y sale a Internet)"]
    R <-->|"Subred 1 (Cable)"| SW1["🔌 Switch<br/>(Conecta equipos en la LAN)"]
    R <-->|"Subred 2 (Cable)"| SW2["🔌 Switch<br/>(Dirección / Impresora)"]
    R <-->|"Subred 3 (Wi-Fi)"| AP["📶 Punto de acceso Wi-Fi<br/>(WPA2/WPA3-PSK)"]
    SW1 --- PC1["💻 PC 1"]
    SW1 --- PC2["💻 PC 2"]
    SW1 --- SRV["🖥️ Servidor Local<br/>(DHCP / DNS / Nextcloud)"]
    SW2 --- PC3["💻 PC Dirección"]
    SW2 --- PRT["🖨️ Impresora de red"]
    AP -.- LAP["📱 Portátil"]
    AP -.- IOT["🌡️ Dispositivo IoT"]
```

### Función de cada dispositivo

- **Tarjeta de red (NIC):** interfaz física (Ethernet o Wi-Fi) que permite a cada dispositivo enviar y recibir datos. Posee una dirección física única llamada **MAC**.
- **Switch (conmutador):** conecta dispositivos dentro de una **misma red local** por cable y reenvía las tramas únicamente al puerto destino usando direcciones MAC.
- **Router (enrutador):** conecta **redes diferentes** entre sí (por ejemplo, distintas subredes de la oficina o la LAN interna con Internet) tomando decisiones basadas en **direcciones IP**.
- **Punto de acceso (AP):** crea una red inalámbrica (Wi-Fi) y la une a la red cableada.
- **IoT (Internet de las cosas):** sensores, cámaras, termostatos o enchufes conectados a la red. Conviene separarlos en su propia subred o red de invitados para reducir riesgos de seguridad.

---

## 2. Modelo TCP/IP y protocolos básicos

Para que equipos de distintos fabricantes puedan comunicarse, la comunicación se organiza en **capas** (modelo **TCP/IP**). Si falla una capa inferior (por ejemplo el cable o la IP), ninguna aplicación superior funcionará.

| Capa TCP/IP | Qué gestiona | Ejemplos y protocolos clave |
| :--- | :--- | :--- |
| **4. Aplicación** | Servicios que usa directamente el usuario o las aplicaciones. | **HTTP/HTTPS** (web), **DNS** (nombres a IP), **DHCP** (IP automática), **SMTP** (enviar correo), **IMAP** (leer correo). |
| **3. Transporte** | Comunicación extremo a extremo entre procesos y puertos. | **TCP** (fiable, con confirmación: web, correo, SSH) y **UDP** (rápido, sin conexión previa: DNS, vídeo, DHCP). |
| **2. Internet (Red)** | Direccionamiento lógico (**IP**) y enrutamiento entre redes. | **IPv4**, **ICMP** (usado por `ping` para probar conectividad). |
| **1. Acceso a red** | Envío físico de bits por cable o Wi-Fi y direcciones físicas (**MAC**). | **Ethernet**, **Wi-Fi (802.11)**, **ARP** (asocia una IP conocida con su dirección MAC). |

---

## 3. Direccionamiento físico (MAC) vs lógico (IPv4)

- **Dirección MAC (capa 2):** identificador físico de 48 bits escrito en hexadecimal (ejemplo: `00:1A:2B:3C:4D:5E`). Viene grabada en la tarjeta de red y solo sirve para comunicarse dentro de la red local directa.
- **Dirección IPv4 (capa 3):** identificador lógico de **32 bits** (ejemplo: `192.168.10.25`) que indica en qué red está el equipo y qué equipo concreto es dentro de ella. Permite viajar entre redes distintas a través de routers.

---

## 4. Sistema binario aplicado a redes

Los ordenadores y routers no leen números decimales (`192.168.10.1`); internamente trabajan con **bits (`0` y `1`)**. Una dirección IPv4 tiene **32 bits** divididos en **4 grupos de 8 bits llamados octetos** separados por puntos.

Cada posición de un octeto (8 bits) tiene un valor fijo que es una **potencia de 2**, de izquierda a derecha:

| Bit | $2^7$ | $2^6$ | $2^5$ | $2^4$ | $2^3$ | $2^2$ | $2^1$ | $2^0$ |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Valor decimal** | **128** | **64** | **32** | **16** | **8** | **4** | **2** | **1** |

- Valor mínimo de un octeto: `00000000` = **0**.
- Valor máximo de un octeto: `11111111` = $128+64+32+16+8+4+2+1$ = **255**.

### A) Convertir de binario a decimal

Solo hay que **sumar los valores de la tabla donde haya un `1`**.

**Ejemplo 1:** pasar `11000000` a decimal.

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | **1** | 0 | 0 | 0 | 0 | 0 | 0 |

$$\text{Resultado} = 128 + 64 = \mathbf{192}$$

**Ejemplo 2:** pasar `10101000` a decimal.

| 128 | 64 | 32 | 16 | 8 | 4 | 2 | 1 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | 0 | **1** | 0 | **1** | 0 | 0 | 0 |

$$\text{Resultado} = 128 + 32 + 8 = \mathbf{168}$$

### B) Convertir de decimal a binario (método de restas por potencias)

Recorremos los pesos de izquierda a derecha (`128, 64, 32, 16, 8, 4, 2, 1`). Si el número restante es mayor o igual que el peso, ponemos **`1`** y restamos ese peso; si es menor, ponemos **`0`**.

**Ejemplo 1:** pasar `205` a binario.
- ¿$205 \ge 128$? Sí → bit = `1`, queda $205 - 128 = 77$
- ¿$77 \ge 64$? Sí → bit = `1`, queda $77 - 64 = 13$
- ¿$13 \ge 32$? No → bit = `0`
- ¿$13 \ge 16$? No → bit = `0`
- ¿$13 \ge 8$? Sí → bit = `1`, queda $13 - 8 = 5$
- ¿$5 \ge 4$? Sí → bit = `1`, queda $5 - 4 = 1$
- ¿$1 \ge 2$? No → bit = `0`
- ¿$1 \ge 1$? Sí → bit = `1`, queda $1 - 1 = 0$

Resultado: `205` en binario = **`11001101`**.

**Ejemplo 2:** pasar `192` a binario → $128 + 64 = 192$, resto en cero → **`11000000`**.

---

## 5. Direccionamiento IPv4 y máscara de red

### Direcciones privadas vs públicas

En Internet las **IPs públicas** son únicas en todo el mundo. Dentro de una red local de empresa o casa se usan **IPs privadas** (estándar RFC 1918), que no pueden enrutarse directamente en Internet y permiten reutilizar los mismos rangos en millones de oficinas:

| Rango privado (RFC 1918) | Prefijo CIDR | Uso habitual |
| :--- | :--- | :--- |
| `10.0.0.0` – `10.255.255.255` | `/8` | Redes corporativas muy grandes. |
| `172.16.0.0` – `172.31.255.255` | `/12` | Redes medianas o contenedores internos (p. ej. redes puente de Docker). |
| `192.168.0.0` – `192.168.255.255` | `/16` (o subredes `/24`) | Oficinas pequeñas, pymes y redes domésticas. |

Además, la dirección **`127.0.0.1`** (*loopback* o `localhost`) siempre apunta al propio equipo en el que se ejecuta el programa.

### La máscara de subred y la notación CIDR

Una IP por sí sola no dice dónde termina la **parte de red** y dónde empieza la **parte de host** (equipo). Eso lo indica la **máscara de subred**:
- Los bits a **`1`** en la máscara señalan la **parte de red**.
- Los bits a **`0`** en la máscara señalan la **parte de host**.

En **notación CIDR** escribimos `/N`, donde `N` es el número de bits seguidos a `1` en la máscara:
- `/24` → `11111111.11111111.11111111.00000000` → **`255.255.255.0`** (24 bits de red, $32 - 24 = 8$ bits de host).
- `/26` → `11111111.11111111.11111111.11000000` → **`255.255.255.192`** (26 bits de red, $32 - 26 = 6$ bits de host).

### Direcciones especiales y cálculo de hosts

En cualquier red o subred hay **dos direcciones reservadas que no se pueden asignar a ningún equipo**:
1. **Dirección de red:** todos los bits de host a **`0`** (identifica a la red completa).
2. **Dirección de *broadcast*:** todos los bits de host a **`1`** (sirve para enviar un mensaje a todos los equipos de esa subred a la vez).

Por tanto, si quedan **$h$ bits para host**, el número de direcciones asignables a equipos es:

$$\text{Hosts utilizables} = 2^h - 2$$

Para una red `/24` ($h = 8$): $2^8 - 2 = 256 - 2 = \mathbf{254\text{ hosts}}$.

### Puerta de enlace (*Gateway*) y DNS

- **Puerta de enlace predeterminada (*Default Gateway*):** es la IP del interfaz del **router** dentro de esa subred. Si un PC quiere hablar con otra subred o con Internet, envía el paquete a su *gateway*.
- **Servidor DNS:** traduce nombres fáciles para las personas (como `intranet.miempresa.local`) a direcciones IP (`192.168.10.10`).

---

## 6. Subnetting básico (FLSM paso a paso)

**¿Para qué dividir una red en subredes (*subnetting*)?**
- Para **organizar y aislar departamentos** (por ejemplo: separar servidores/oficina, dirección/administración y red Wi-Fi/IoT).
- Para **reducir el tráfico de *broadcast*** y mejorar la seguridad y el rendimiento.

En este curso trabajaremos principalmente el **subnetting de tamaño fijo (FLSM)** sobre redes `/24`, donde todas las subredes tienen la misma máscara.

### Método en 4 pasos (sobre una red `/24`)

Supongamos que partimos de la red **`192.168.10.0/24`** y necesitamos **4 subredes** iguales.

1. **Calcular los bits prestados ($n$) al último octeto:**
   Necesitamos que $2^n \ge \text{número de subredes}$.
   Para 4 subredes: $2^2 = 4 \ge 4 \implies \mathbf{n = 2\text{ bits prestados}}$.
2. **Calcular la nueva máscara (CIDR y decimal):**
   - Nuevo prefijo CIDR: $24 + 2 = \mathbf{/26}$.
   - En el cuarto octeto ponemos los 2 primeros bits a `1`: `11000000` = $128 + 64 = \mathbf{192}$.
   - Máscara decimal: **`255.255.255.192`**.
3. **Calcular los hosts utilizables por subred:**
   Quedan $h = 32 - 26 = 6$ bits de host.
   $$\text{Hosts por subred} = 2^6 - 2 = 64 - 2 = \mathbf{62\text{ hosts útiles}}$$
4. **Calcular el salto entre subredes y rellenar la tabla:**
   $$\text{Salto} = 256 - \text{último octeto de la máscara} = 256 - 192 = \mathbf{64}$$
   *(También coincide con el valor del último bit prestado de la máscara, que es `64`, o con $2^h = 2^6 = 64$ direcciones totales por bloque).*

Las 4 subredes quedan exactamente así:

| Subred | Dirección de red | Primer host útil | Último host útil | Broadcast | Máscara |
| :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | `192.168.10.0/26` | `192.168.10.1` | `192.168.10.62` | `192.168.10.63` | `255.255.255.192` |
| **2** | `192.168.10.64/26` | `192.168.10.65` | `192.168.10.126` | `192.168.10.127` | `255.255.255.192` |
| **3** | `192.168.10.128/26` | `192.168.10.129` | `192.168.10.190` | `192.168.10.191` | `255.255.255.192` |
| **4** | `192.168.10.192/26` | `192.168.10.193` | `192.168.10.254` | `192.168.10.255` | `255.255.255.192` |

> **Fíjate en la regla de oro:** cada *broadcast* es siempre **1 menos** que la dirección de red de la subred siguiente (`63` antes de `64`, `127` antes de `128`, `191` antes de `192`).
{: .alert-info}

### Tabla resumen rápida para redes `/24`

| Subredes necesarias | Bits prestados ($n$) | Prefijo CIDR | Máscara decimal | Salto | Hosts útiles por subred |
| :---: | :---: | :---: | :--- | :---: | :---: |
| **2** | 1 | `/25` | `255.255.255.128` | 128 | 126 |
| **4** | 2 | `/26` | `255.255.255.192` | 64 | 62 |
| **8** | 3 | `/27` | `255.255.255.224` | 32 | 30 |
| **16** | 4 | `/28` | `255.255.255.240` | 16 | 14 |

> **Ampliación (VLSM):** cuando cada departamento necesita un tamaño distinto (por ejemplo 30 equipos en oficinas y solo 6 en dirección), en lugar de hacer todas las subredes iguales se asigna primero la subred más grande y se siguen subdividiendo los bloques sobrantes con máscaras más largas (`/27`, `/28`, `/29`...). Esto se conoce como **VLSM (*Variable Length Subnet Mask*)**.
{: .alert-info}

---

## 7. Seguridad básica en redes y diagnóstico por capas

### Buenas prácticas mínimas en una pequeña red

- **Wi-Fi cifrado:** usar siempre **WPA2-PSK (AES)** o **WPA3** con una clave larga y aleatoria; nunca dejar redes abiertas ni usar WEP (obsoleto e inseguro).
- **Cambiar credenciales por defecto:** modificar las contraseñas de fábrica de routers, puntos de acceso e impresoras de red y guardarlas en **Bitwarden**.
- **Segmentación:** mantener los dispositivos **IoT** o de invitados separados de la subred de administración/servidores.
- **Documentación actualizada:** conservar la tabla de direccionamiento y el esquema lógico facilita cualquier reparación futura.

### Método ordenado de diagnóstico por capas

Cuando un equipo «no tiene red» o un servicio falla, **no cambies cosas al azar**. Comprueba de abajo arriba (de la capa física a la aplicación):

1. **Capa física / enlace:** ¿Está conectado el cable, el puerto del router/switch encendido (`Port Status: On`) o el dispositivo conectado al SSID Wi-Fi correcto?
2. **Configuración IP local:** ¿Tiene IP dentro de su subred, máscara correcta (por ejemplo `255.255.255.192` si es `/26`) y puerta de enlace válida?
3. **Conectividad local:** hacer `ping` a la propia tarjeta (`127.0.0.1`), a otro equipo de la **misma subred** y a la **puerta de enlace**.
4. **Enrutamiento entre subredes:** hacer `ping` a un equipo o servidor en **otra subred**. Si falla, revisar el *gateway* del equipo y las interfaces del router.
5. **Resolución DNS:** hacer `ping` por **IP** al servidor y luego probar por **nombre** (o `nslookup`). Si por IP funciona y por nombre no, el fallo está en el DNS.
6. **Servicio y permisos:** si la red llega pero el servicio rechaza o no muestra datos (web, Nextcloud, correo), revisar puertos, credenciales o privilegios de usuario/grupo.

| Comando (Windows / Packet Tracer) | Comando (Linux / Lliurex) | Qué comprueba |
| :--- | :--- | :--- |
| `ipconfig` / `ipconfig /all` | `ip a` / `ip r` | Dirección IP, máscara, puerta de enlace y servidor DNS del equipo. |
| `ping <IP>` | `ping -c 4 <IP>` | Conectividad IP básica (protocolo ICMP) hasta el destino. |
| `nslookup <nombre>` | `nslookup <nombre>` / `dig <nombre>` | Si el servidor DNS traduce correctamente el nombre de dominio a IP. |
| `tracert <IP>` | `traceroute <IP>` | Por qué routers o saltos pasa un paquete hasta llegar al destino. |
