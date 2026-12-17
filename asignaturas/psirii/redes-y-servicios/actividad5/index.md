---
layout: default
title: Actividad 5. Servidor de correo de laboratorio
description: Despliegue de un servidor SMTP e IMAP con Docker (GreenMail), configuración en Thunderbird, pruebas en ambos sentidos y diagnóstico básico.
---

# Actividad 5. Servidor de correo de laboratorio

> [📖 **Apuntes 2: Redes y servicios**](../apuntes-redes) · [⬅️ **Actividad 4: Nextcloud y MariaDB**](../actividad4)
{: .alert-info}

Vas a desplegar un servidor de correo interno para un pequeño grupo de usuarios de prueba y comprobar el envío y la recepción desde un cliente. Utilizaremos **GreenMail**, un servidor de laboratorio que implementa **SMTP** e **IMAP** y no reenvía mensajes a Internet.

> **Trabajo y apoyos:** actividad individual con contraste de resultados por parejas (previsión: **3–4 sesiones**). El profesor podrá facilitar apoyos visuales, modelado, acompañamiento y ajustes de tiempo. La IA está prohibida salvo autorización expresa del profesor o del enunciado, y solo para las partes indicadas.
{: .alert-info}

---

## 1. Preparar y desplegar el servidor

1. Comprueba que Docker y Compose funcionan, como en la actividad anterior.
2. Crea una carpeta nueva para esta práctica (`mkdir -p ~/docker-correo && cd ~/docker-correo`) y descarga dentro el archivo [compose.yaml](./compose.yaml).
3. Ábrelo y localiza la imagen, las dos cuentas, los servicios y los puertos. El archivo utiliza cuentas ficticias: `ana@aula.test` y `luis@aula.test`, con las contraseñas de laboratorio que aparecen en la configuración. No reutilices contraseñas personales.
4. Desde una terminal situada en esa carpeta ejecuta:

   ```bash
   docker compose config --quiet
   docker compose up -d
   docker compose ps
   docker compose logs correo
   ```

5. Comprueba que el servidor arranca. Explica para qué se utilizarán **SMTP (3025)** e **IMAP (3143)** y qué significa publicar los puertos en `127.0.0.1`.

> Este montaje solo es accesible desde el propio ordenador. Usaremos conexiones sin cifrado exclusivamente en este laboratorio local, con cuentas ficticias. No cambies la publicación a todas las interfaces ni lo utilices como correo real. Los buzones son temporales: conserva las evidencias antes de detener o reiniciar el servidor.
{: .alert-warning}

## 2. Configurar las cuentas en Thunderbird

Utiliza Thunderbird en el mismo ordenador que ejecuta Docker. Añade las dos cuentas mediante **configuración manual**, sin aceptar una configuración automática de un proveedor externo.

| Ajuste | Cuenta Ana | Cuenta Luis |
| :--- | :--- | :--- |
| Dirección de correo | `ana@aula.test` | `luis@aula.test` |
| Servidor entrante | `127.0.0.1` | `127.0.0.1` |
| Protocolo / puerto | IMAP / `3143` | IMAP / `3143` |
| Servidor saliente / puerto | `127.0.0.1` / `3025` | `127.0.0.1` / `3025` |
| Seguridad de conexión | Ninguna, solo en este laboratorio | Ninguna, solo en este laboratorio |
| Autenticación | Contraseña normal | Contraseña normal |
| Nombre de usuario | `ana` | `luis` |
| Contraseña de prueba | `ClaveAna2026` | `ClaveLuis2026` |

Asocia a cada cuenta su configuración SMTP con el usuario correspondiente. Si el asistente pide confirmar el uso local sin cifrado, revisa con el profesor que la dirección sea `127.0.0.1`.

## 3. Probar envío y recepción

1. Envía de Ana a Luis un mensaje con el asunto `Prueba 1` y una explicación breve de la diferencia entre SMTP e IMAP.
2. Comprueba su llegada en el buzón de Luis y responde desde Luis a Ana con `Prueba 2`.
3. Envía un segundo mensaje con un pequeño archivo de texto adjunto y comprueba que se recibe y se abre.
4. Captura ambos buzones y la configuración, manteniendo ocultas las contraseñas. No envíes mensajes a direcciones externas.

## 4. Diagnosticar una incidencia

1. Cambia temporalmente el puerto IMAP de una cuenta a `3144` e intenta consultar su correo.
2. Registra el síntoma observado. Comprueba el estado del contenedor y compara la configuración del cliente con los puertos publicados.
3. Restablece `3143`, vuelve a consultar el buzón y documenta el resultado.
4. Explica por qué un problema al leer el buzón no demuestra que SMTP también haya dejado de funcionar.
5. Tras guardar las evidencias, detén únicamente este proyecto desde su carpeta:

   ```bash
   docker compose down
   ```

## 📤 Entrega en Aules

Entrega un **informe PDF** con el despliegue, la configuración de las dos cuentas, los mensajes en ambos sentidos, el adjunto y el registro de diagnóstico. Incluye el archivo de configuración utilizado; contiene exclusivamente las credenciales ficticias de esta práctica.

Durante la comprobación en clase, explica el recorrido del mensaje y demuestra que sabes localizar y corregir un ajuste incorrecto.

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Despliegue del servidor** (máx. 2 puntos) | **0 puntos:** El contenedor no arranca o modifica el montaje exponiéndolo al exterior. | **0,5 puntos:** Arranca con ayuda pero no explica los puertos ni el alcance local. | **1 punto:** Despliega correctamente el contenedor aunque la explicación de SMTP/IMAP es parcial. | **2 puntos:** Despliega el servidor en `127.0.0.1` y explica con claridad la función de SMTP, IMAP y los puertos locales. |
| **Configuración del cliente Thunderbird** (máx. 2 puntos) | **0 puntos:** No consigue configurar las cuentas en Thunderbird. | **0,5 puntos:** Configura solo una cuenta o mezcla el servidor saliente entre usuarios. | **1 punto:** Ambas cuentas configuradas, con algún ajuste menor pendiente al enviar o recibir. | **2 puntos:** Ambas cuentas configuradas manualmente en Thunderbird con su propio servidor saliente SMTP y sin errores. |
| **Pruebas de envío, recepción y adjunto** (máx. 2 puntos) | **0 puntos:** No aporta pruebas de envío ni recepción. | **0,5 puntos:** Prueba un solo sentido o no comprueba el archivo adjunto. | **1 punto:** Comprueba ambos sentidos y el adjunto, con capturas poco claras. | **2 puntos:** Evidencias claras de envío y recepción en ambos sentidos (`Prueba 1` y `Prueba 2`) y apertura correcta del adjunto. |
| **Diagnóstico de incidencia IMAP** (máx. 2 puntos) | **0 puntos:** No realiza la prueba de fallo del puerto `3144` ni identifica el problema. | **0,5 puntos:** Corrige el puerto con ayuda pero no compara con los puertos del contenedor. | **1 punto:** Identifica y corrige el puerto `3144`, aunque explica de forma incompleta por qué SMTP sigue operativo. | **2 puntos:** Relaciona síntoma, verificación del contenedor, causa, corrección (`3143`) y diferencia entre fallo IMAP y SMTP. |
| **Documentación y explicación individual** (máx. 2 puntos) | **0 puntos:** No documenta ni sabe explicar el funcionamiento en clase. | **0,5 puntos:** Informe o explicación oral muy incompletos. | **1 punto:** Informe ordenado con capturas, pero explicación oral superficial sobre el recorrido del mensaje. | **2 puntos:** Informe PDF claro con `compose.yaml` y explicación individual precisa del recorrido del correo y los límites del laboratorio. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso injustificado. | **-1,5 puntos:** Entrega con retraso importante o faltan evidencias clave. | **-1 punto:** Entrega con un pequeño retraso o documentación incompleta. | **0 puntos:** Entrega puntual en Aules con informe completo, `compose.yaml` y comprobación en clase. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **4.5:** Desplegar un servidor de correo electrónico para pequeños grupos de trabajo.
- **2.3:** Instalar, configurar y administrar aplicaciones en pequeños grupos de trabajo.
- **2.4:** Identificar incidencias en sistemas informáticos en el entorno personal y de pequeños grupos de trabajo y proponer soluciones razonadas de manera crítica.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.

## 📚 Referencia técnica

[Documentación oficial de GreenMail: servidor independiente y despliegue Docker](https://greenmail-mail-test.github.io/greenmail/#deploy_docker_standalone).
