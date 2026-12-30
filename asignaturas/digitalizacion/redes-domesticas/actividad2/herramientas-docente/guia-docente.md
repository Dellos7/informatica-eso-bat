# Guía docente · Actividad 2 (Diagnóstico de incidencias en Packet Tracer)

> **Uso interno del profesorado.** Esta carpeta (`herramientas-docente/`) está excluida de la compilación de Jekyll (`_config.yml`), por lo que no se publica en la web del alumnado.

## 1. Preparación rápida del archivo `.pkt` (≈ 5 minutos)

Parte de una copia limpia y funcional de la topología de la **Actividad 1** (p. ej. `incidencias_base.pkt`):

- `Router-Casa` (`Home-Gateway-PT`), LAN `192.168.25.1/24`, DHCP activo, SSID `Casa_Principal` (WPA2-PSK, clave conocida que debes indicar en el enunciado de Aules o dejar anotada en una nota de texto del propio lienzo de Packet Tracer).
- `PC-Estudio` y `PC-Salon` conectados por cable Ethernet al `Router-Casa` (DHCP).
- `AP-IoT` (`AP-PT`) conectado por cable Ethernet al `Router-Casa`, SSID `Casa_IoT` (WPA2-PSK, clave distinta que también conviene indicar en una nota del lienzo).
- `Portatil` (módulo `WPC300N`) y `Movil` conectados a `Casa_Principal` (DHCP).
- 3 dispositivos IoT inalámbricos (`Lampara-Salon`, `Ventilador`, `Puerta-Entrada`) conectados a `Casa_IoT` con `IoT Server: Home Gateway`.

Antes de introducir las averías, **comprueba que todo funciona** (`ping` y panel `http://192.168.25.1` con `admin`/`admin` en el navegador del `Movil`).

## 2. Introducir las 4 incidencias principales

Guarda como `incidencias_red_domestica.pkt` (y súbelo a Aules junto con una nota de texto en el lienzo que muestre las credenciales Wi-Fi previstas para `Casa_Principal` y `Casa_IoT`, de modo que el alumnado no tenga que adivinarlas):

| # | Tipo de incidencia | Qué modificar en Packet Tracer | Cómo debe repararlo el alumnado |
| :---: | :--- | :--- | :--- |
| **1** | **Cable / enlace físico** | Borrar el cable Ethernet entre `Router-Casa` y `AP-IoT` (o dejarlo conectado a un puerto deshabilitado / puerto `Internet` erróneo del `Home-Gateway-PT`). | Volver a tender cable *Copper Straight-Through* desde un puerto **Ethernet** de `Router-Casa` al puerto Ethernet de `AP-IoT` y verificar que los LEDs pasan a verde. |
| **2** | **IP / máscara / DHCP** | En `PC-Estudio → Desktop → IP Configuration`, cambiar de `DHCP` a `Static` y poner `IP: 192.168.10.50` / `Mask: 255.255.255.0` (rango incorrecto) o `192.168.25.1` (conflicto con el router). | Detectar con `ipconfig` que la IP no pertenece al rango válido de la red y volver a activar `DHCP` (o asignar una IP estática válida libre con máscara correcta). |
| **3** | **Puerta de enlace (Gateway)** | En `PC-Salon → Desktop → IP Configuration`, dejar en `Static` una IP válida (`192.168.25.40`, `255.255.255.0`) pero poner **`Default Gateway: 192.168.25.254`** (o dejarlo en blanco / `0.0.0.0`). | Corregir la puerta de enlace a `192.168.25.1` (o pasar a `DHCP`) y confirmar con `ping 192.168.25.1`. |
| **4** | **Wi-Fi IoT o smartphone** | En `Lampara-Salon → Config → Settings`, cambiar `IoT Server` de `Home Gateway` a `None` (o en `Config → Wireless0`, escribir mal el SSID, ej. `Casa_IOT` en mayúsculas). | Corregir el SSID/clave a `Casa_IoT` y/o volver a seleccionar `IoT Server: Home Gateway`; comprobar que aparecen los 3 dispositivos en `http://192.168.25.1` desde el `Movil`. |

> **Nota práctica:** si quieres evitar que en la Incidencia 1 caigan los 3 IoT a la vez durante la revisión inicial, puedes desconectar `PC-Estudio` en lugar de `AP-IoT` y poner la Incidencia 2 en `PC-Salon` y la Incidencia 3 en `Portatil` (estática con gateway erróneo). Así cada fallo afecta a un dispositivo distinto y resulta aún más claro para el alumnado.

## 3. Variantes opcionales (para distintos grupos o recuperación)

- **Variante A (más guiada / refuerzo):** mantener las 4 incidencias en **4 equipos claramente distintos** (ej. cable en `PC-Estudio`, IP errónea en `PC-Salon`, `IoT Server: None` en `Lampara-Salon`, SSID mal escrito en `Movil`) y señalar en la nota del lienzo qué dos comandos ejecutar primero (`ipconfig` y `ping 192.168.25.1`).
- **Variante B (ampliación / recuperación):** añadir una **5.ª comprobación**: cambiar el cifrado Wi-Fi del `AP-IoT` a `Disabled` (red abierta) para que el alumnado detecte la falta de seguridad y vuelva a activar **WPA2-PSK** en el AP y en los dispositivos IoT, o provocar una **IP duplicada** entre `PC-Estudio` y `PC-Salon`.

## 4. Corrección rápida del `.pkt` entregado (≈ 1 min por alumno)

1. Comprobar visualmente que los **enlaces físicos y Wi-Fi** están activos (sin triángulos rojos).
2. Abrir `PC-Estudio` y `PC-Salon` → `ipconfig` (rango `192.168.25.x`, `/24`, GW `192.168.25.1`) y `ping 192.168.25.1`.
3. Abrir `Movil → Web Browser → http://192.168.25.1` (`admin`/`admin`), confirmar que aparecen los **3 dispositivos IoT** y accionar uno.
4. Contrastar con las **4 fichas PDF** (síntoma, paso del método, causa, solución, captura y medida preventiva).
