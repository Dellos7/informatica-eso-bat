---
layout: default
title: Actividad 2. Técnicos de guardia: diagnóstico de incidencias de red
description: Detección y reparación individual de 4 incidencias reales en una red doméstica simulada en Cisco Packet Tracer siguiendo un método de diagnóstico en 4 pasos.
---

# Actividad 2. Técnicos de guardia: diagnóstico de incidencias de red

[📊 Ver presentación de Redes domésticas](../../../../presentaciones/redes-domesticas/){: target="_blank" rel="noopener"} · [🛠️ Ir a la Actividad 1](../actividad1/) · [⬅️ Volver al Tema 4](../)

> **Modalidad individual.** Descargarás desde **Aules** un archivo `.pkt` con una red doméstica ya montada que contiene **4 incidencias** preparadas. Tu trabajo consiste en encontrarlas, repararlas y documentar cada una con una ficha breve de diagnóstico. Al final comentaremos en clase los fallos más habituales y cómo prevenirlos.
{: .alert-info}

## 🎯 Objetivo

Aplicar un **método ordenado de diagnóstico** para resolver **4 averías típicas** de una red doméstica con **`Home-Gateway-PT`** y red **`Casa_IoT`**, comprobando que toda la red (cable, Wi-Fi y control domótico) vuelve a funcionar correctamente.

---

## 🔍 Método de diagnóstico en 4 pasos

Antes de cambiar ajustes al azar, sigue **siempre este orden** en cada dispositivo que falle (y cambia **una sola cosa cada vez**):

1. **Enlace físico / Wi-Fi:** ¿el cable está bien conectado y con indicadores en verde? Si va por Wi-Fi, ¿está asociado al `SSID` correcto y con la clave **WPA2-PSK** exacta?
2. **IP / Máscara / DHCP:** ejecuta `ipconfig` (o mira *Config*). ¿Tiene una IP válida en `192.168.25.x` con máscara `255.255.255.0`? ¿Está duplicada o aparece una IP rara fuera de tu red?
3. **Puerta de enlace (Gateway):** ¿coincide la puerta de enlace con `192.168.25.1`? ¿Responde `ping 192.168.25.1`?
4. **Servicio / IoT:** ¿aparecen los dispositivos domóticos en `http://192.168.25.1` (`admin` / `admin`)? ¿Tienen configurado `IoT Server: Home Gateway`?

---

## 🧰 Las 4 incidencias a resolver

Abre el archivo `.pkt` descargado de Aules y revisa el funcionamiento de toda la vivienda (`PC-Estudio`, `PC-Salon`, `AP-IoT`, `Portatil`, `Movil` y los 3 dispositivos domóticos). Deberás localizar y reparar **4 fallos distintos**:

1. **Incidencia 1 — Cable o enlace físico:** un equipo cableado o el punto de acceso no tiene conexión física correcta con el `Router-Casa`.
2. **Incidencia 2 — IP, máscara o DHCP:** un dispositivo no obtiene o no tiene una dirección IP válida dentro de `192.168.25.0/24`.
3. **Incidencia 3 — Puerta de enlace (`Gateway`):** un equipo no tiene bien configurada la salida hacia `192.168.25.1` y falla la comprobación `ping`.
4. **Incidencia 4 — Wi-Fi IoT o smartphone:** un dispositivo inalámbrico (móvil o domótico) no conecta a su red (`Casa_Principal` / `Casa_IoT`) o no aparece en el panel de `http://192.168.25.1`.

### Comprobación final obligatoria

Cuando creas que has resuelto las 4 incidencias, verifica **todo** antes de guardar:

- Todos los enlaces de cable y Wi-Fi están operativos (indicadores en verde y equipos asociados a su `SSID` correcto).
- `PC-Estudio`, `PC-Salon`, `Portatil` y `Movil` tienen IP válida en `192.168.25.x`, máscara `255.255.255.0` y puerta de enlace `192.168.25.1`.
- Funcionan los `ping` hacia `192.168.25.1` y entre equipos.
- Desde `Movil → Desktop → Web Browser → http://192.168.25.1` aparecen y se pueden controlar los **3 dispositivos IoT**.

---

## 📝 Ficha de diagnóstico (una por cada incidencia)

Crea un documento (en LibreOffice Writer) y complétalo con **4 fichas**, una por incidencia, usando estos **6 campos**:

| Campo | Qué escribir |
| :--- | :--- |
| **1. Incidencia / equipo afectado** | Número (1–4) y nombre del dispositivo afectado. |
| **2. Síntoma inicial** | Qué ocurría al probarlo (sin conexión, luz roja, IP rara, no aparece en el panel IoT…). |
| **3. Paso del método y prueba realizada** | Qué comprobación del método de 4 pasos usaste (`ipconfig`, `ping`, revisión física, `Web Browser`…). |
| **4. Causa exacta encontrada** | Qué estaba mal configurado o desconectado. |
| **5. Solución aplicada + prueba final** | Qué cambiaste y captura breve demostrando que ya funciona. |
| **6. Medida preventiva** | Una recomendación sencilla para evitar que ese problema vuelva a ocurrir en casa. |

---

## 📤 Entrega en Aules

Sube a la tarea correspondiente en **Aules** estos **dos archivos** (reemplaza `tuapellido` por tu apellido en minúsculas y sin tildes):

1. **`incidencias_reparadas_tuapellido.pkt`** — El archivo de Cisco Packet Tracer con las **4 incidencias corregidas** y comprobadas.
2. **`fichas_diagnostico_tuapellido.pdf`** — Tu documento exportado a PDF con las **4 fichas de diagnóstico** completas y las capturas de comprobación final (enlaces, `ipconfig`/`ping` y panel IoT desde el móvil).

> **Comprobación en el aula:** el profesor podrá revisar tu archivo `.pkt` en vivo o preguntarte cómo detectaste una de las incidencias y por qué aplicaste esa solución.
{: .alert-info}

---

## 📊 Rúbrica de evaluación

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Resolución técnica de las 4 incidencias en Packet Tracer** (máx. 4 puntos) | No entrega el `.pkt` reparado o resuelve menos de 2 incidencias. (**0**) | Resuelve correctamente 2 incidencias, pero deja otras 2 sin corregir o rompe otros elementos de la red. (**1**) | Resuelve correctamente 3 de las 4 incidencias o deja alguna prueba menor pendiente. (**3**) | Resuelve las 4 incidencias sin introducir errores nuevos y todos los `ping` y el control de los 3 dispositivos IoT desde `http://192.168.25.1` funcionan correctamente. (**4**) |
| **Aplicación del método de diagnóstico en 4 pasos y capturas** (máx. 3 puntos) | No explica el proceso seguido ni aporta capturas de comprobación. (**0**) | Describe cambios sueltos sin seguir el orden del método o faltan capturas de las pruebas finales. (**1**) | Sigue el método de 4 pasos en la mayoría de los casos y aporta capturas de verificación claras. (**2**) | Aplica de forma sistemática y razonada el método en las 4 incidencias (`Enlace → IP/DHCP → Gateway → Servicio/IoT`), con capturas nítidas y comentadas del resultado final. (**3**) |
| **Calidad de las fichas de diagnóstico y medidas preventivas** (máx. 3 puntos) | No entrega el PDF o las fichas están vacías o incompletas. (**0**) | Faltan fichas o varios campos clave (causa, solución o medida preventiva) son demasiado vagos. (**1**) | Entrega las 4 fichas completas en PDF con causa y solución correctas y medidas preventivas razonables. (**2**) | Las 4 fichas están redactadas con claridad técnica, precisión en la causa encontrada, medidas preventivas realistas para un entorno doméstico y excelente presentación en PDF. (**3**) |
| **Entrega en plazo** (máx. 0 puntos) | No entrega o retraso grave. (**-2**) | Entrega con retraso importante. (**-1,5**) | Entrega con pequeño retraso. (**-1**) | Entrega en plazo. (**0**) |
