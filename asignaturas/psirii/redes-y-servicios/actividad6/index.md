---
layout: default
title: Actividad 6. Diagnóstico y resolución de incidencias de red y servicios
description: Taller práctico por parejas para diagnosticar y resolver fallos preparados en Cisco Packet Tracer y en almacenamiento compartido Nextcloud aplicando el método por capas.
---

# Actividad 6. Diagnóstico y resolución de incidencias de red y servicios

> [📖 **Apuntes 2: Diagnóstico por capas**](../apuntes-redes#7-seguridad-básica-en-redes-y-diagnóstico-por-capas) · [⬅️ **Actividad 5: Servidor de correo**](../actividad5)
{: .alert-info}

En un entorno real, configurar una red o un servicio desde cero es solo la mitad del trabajo; la otra mitad consiste en **diagnosticar por qué algo ha dejado de funcionar** sin ir tocando parámetros al azar. En esta actividad de cierre del Tema 3 resolveréis en pareja cuatro incidencias reales preparadas (tres en red en **Packet Tracer** y una en **Nextcloud**).

> **Trabajo por parejas y uso de la IA:** actividad en **parejas** con roles rotativos (previsión: **3 sesiones**). La inteligencia artificial está **prohibida** en esta actividad salvo autorización expresa del profesor.
{: .alert-info}

---

## 🎯 Objetivos

1. Aplicar un **método ordenado por capas** (física/Wi-Fi → IP/máscara → gateway → DNS → servicio/permisos) para aislar la causa raíz de un fallo.
2. Utilizar comandos básicos de red (`ipconfig /all`, `ping`, `nslookup`) e inspección de configuración en Packet Tracer y Docker/Nextcloud.
3. Redactar **fichas de diagnóstico técnico** claras proponiendo medidas preventivas para evitar que el fallo se repita.

---

## 👥 Organización por parejas

En cada una de las 4 incidencias alternaréis los papeles:
- **Rol A — Diagnosticador/a:** dirige las pruebas, interpreta los resultados y aplica la corrección.
- **Rol B — Verificador/a:** anota en la ficha el síntoma, las pruebas ejecutadas, comprueba que la solución funciona y verifica que no se haya roto nada más.

*(Rotad los roles en cada incidencia para que ambos miembros realicen al menos 2 diagnósticos y 2 verificaciones).*

---

## 📋 Plantilla de ficha de diagnóstico (obligatoria para cada incidencia)

Para **cada una de las 4 incidencias** deberéis completar una ficha con estos 7 campos:

| Campo | Qué incluir |
| :--- | :--- |
| **1. Incidencia y responsable** | Número de incidencia, quién hizo de Diagnosticador/a y quién de Verificador/a. |
| **2. Síntoma inicial** | Qué falla exactamente para el usuario (con captura o salida del error). |
| **3. Capa sospechosa e hipótesis** | En qué capa del método crees que está el problema y por qué. |
| **4. Comprobaciones realizadas** | Comandos ejecutados (`ipconfig /all`, `ping`, `nslookup`) o ajustes inspeccionados y qué devolvieron. |
| **5. Causa raíz exacta** | Qué estaba mal configurado exactamente. |
| **6. Solución y verificación** | Qué cambio aplicaste y captura demostrando que ya funciona todo. |
| **7. Medida preventiva** | Qué buena práctica evita este fallo en el futuro (p. ej. revisar máscara `/26` en plantilla, documentar cambios, etc.). |

---

## 📌 Parte 1: Tres incidencias de red en Packet Tracer

Descarga de **Aules** el archivo `.pkt` con incidencias facilitado por el profesor *(o, si el profesor os indica intercambio entre parejas, utilizad una copia de vuestra Actividad 3 en la que otra pareja haya introducido **3 fallos** de la lista aprobada y anotado las soluciones aparte)*.

En el escenario habrá **3 incidencias distintas** repartidas por las subredes que deberéis localizar y reparar aplicando el método por capas:

1. **Incidencia 1 (Nivel físico / enlace o direccionamiento local):** un equipo no logra comunicarse ni siquiera dentro de su propia subred (revisa cable/puerto, conexión Wi-Fi WPA2-PSK, IP fuera de rango o máscara incorrecta).
2. **Incidencia 2 (Nivel de enrutamiento entre subredes):** los equipos se comunican dentro de su subred, pero no llegan a otras subredes ni al servidor (revisa puerta de enlace *Gateway* o estado `Port Status` de las interfaces del router).
3. **Incidencia 3 (Nivel de servicio DNS / aplicación):** el `ping` por dirección IP hasta el servidor responde correctamente, pero falla el acceso al abrir `http://intranet.miempresa.local` en el navegador (revisa la configuración DNS en el cliente y en el servidor).

**Comprobación final de la Parte 1:** desde todos los equipos de las tres subredes vuelve a funcionar `ping` entre subredes y carga `http://intranet.miempresa.local`.

---

## 📌 Parte 2: Una incidencia de servicio y permisos en Nextcloud

Uno de vosotros abre su despliegue de **Nextcloud + MariaDB** de la Actividad 4 (o el entorno indicado por el profesor) y realiza/simula el siguiente fallo de administración de servicio compartido:

- **Escenario (Incidencia 4):** la usuaria `lucia.soporte` afirma que *«no encuentra o no puede editar un archivo compartido de un proyecto urgente de su departamento»*, o bien `carlos.ventas` pierde acceso a `Proyectos_Ventas`.
- **Qué debéis hacer:**
  1. Reproducir primero el síntoma entrando con la cuenta afectada.
  2. Revisar como `admin_oficina` la pertenencia a **grupos**, las **cuotas** y la pestaña **Compartir** de la carpeta implicada para detectar el fallo (permiso mal asignado, grupo incorrecto o enlace caducado).
  3. Corregir la configuración respetando el principio de **mínimo privilegio** (sin dar permisos de administrador ni abrir la carpeta a todo el mundo).
  4. Verificar de nuevo desde la cuenta afectada y documentar la **ficha de diagnóstico 4**.

*(Si al terminar la práctica vais a cerrar el equipo, detened el stack con `docker compose down` sin `-v`).*

---

## 📤 Entrega y evaluación

Entrega en **Aules** (un miembro de la pareja o ambos según indique el profesor, haciendo constar los dos nombres):

1. **Archivo `.pkt` reparado** con todas las incidencias de red resueltas.
2. **Informe técnico en PDF** con:
   - El cuadro de reparto y rotación de roles (quién diagnosticó y quién verificó cada incidencia).
   - Las **4 fichas de diagnóstico completas** (3 de Packet Tracer + 1 de Nextcloud) con sus capturas de síntoma, comprobaciones y verificación final.

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Método de diagnóstico por capas y uso de comandos** (máx. 2,5 puntos) | **0 puntos:** Cambia parámetros al azar sin usar comandos ni seguir un orden lógico. | **0,75 puntos:** Usa algún comando básico (`ping`) pero sin explicar hipótesis ni seguir el orden por capas. | **1,5 puntos:** Aplica el método por capas en la mayoría de incidencias con uso correcto de `ipconfig`, `ping` y `nslookup`. | **2,5 puntos:** Aplica rigurosamente el método por capas en las 4 incidencias justificando cada prueba con comandos y capturas. |
| **Resolución de las 3 incidencias de red (Packet Tracer)** (máx. 3,5 puntos) | **0 puntos:** No resuelve ninguna incidencia de red o el archivo `.pkt` sigue incomunicado. | **1 punto:** Resuelve 1 incidencia o deja fallos secundarios al intentar arreglar otras. | **2 puntos:** Resuelve 2 incidencias completas o las 3 pero dejando algún fallo menor entre subredes o en DNS. | **3,5 puntos:** Resuelve las 3 incidencias de red dejando el `.pkt` 100 % operativo entre todas las subredes y con DNS funcionando. |
| **Resolución de la incidencia de permisos en Nextcloud** (máx. 2 puntos) | **0 puntos:** No resuelve la incidencia en Nextcloud o rompe el principio de mínimo privilegio dando acceso total a todos. | **0,5 puntos:** Identifica el problema pero lo soluciona dando permisos excesivos (p. ej. borrado o admin). | **1 punto:** Corrige la incidencia en Nextcloud aunque falta evidencia previa o posterior con el usuario afectado. | **2 puntos:** Reproduce el síntoma, corrige el permiso/grupo respetando el mínimo privilegio y verifica con la cuenta afectada. |
| **Calidad de fichas, medidas preventivas y trabajo en pareja** (máx. 2 puntos) | **0 puntos:** No entrega fichas o no hay constancia de rotación de roles. | **0,5 puntos:** Fichas incompletas sin causa raíz clara ni medidas preventivas. | **1 punto:** Fichas claras con rotación de roles, aunque alguna medida preventiva es genérica. | **2 puntos:** Cuatro fichas completas con los 7 campos, rotación equilibrada de roles y medidas preventivas realistas y útiles. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o falta el archivo `.pkt` o el PDF. | **-1 punto:** Entrega con un pequeño retraso o documentación incompleta. | **0 puntos:** Entrega puntual en Aules con archivo `.pkt` reparado e informe PDF completo. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **3.3:** Identificar incidencias en redes informáticas para pequeños grupos de trabajo y proponer soluciones razonadas de manera crítica.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
