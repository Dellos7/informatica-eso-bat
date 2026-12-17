---
layout: default
title: Actividad 4. Almacenamiento compartido en red con Nextcloud y MariaDB
description: Despliegue de nube privada Nextcloud con MariaDB en Docker Compose mediante archivo .env, gestión de usuarios, grupos, cuotas y privilegios de acceso en carpetas compartidas.
---

# Actividad 4. Almacenamiento compartido en red con Nextcloud y MariaDB

> [📖 **Apuntes 2: Redes e infraestructura**](../apuntes-redes) · [⬅️ **Actividad 3: Packet Tracer**](../actividad3)
{: .alert-info}

Una vez diseñada la red de la empresa, toca desplegar los servicios internos sobre el servidor local. En esta actividad montarás el **servicio de almacenamiento compartido en red** con **Nextcloud** y **MariaDB** usando Docker Compose (aplicando las buenas prácticas de seguridad aprendidas en el Tema 2: archivo `.env` y **Bitwarden**), y configurarás **usuarios, grupos, cuotas y privilegios diferenciados**.

> **Trabajo individual y uso de la IA:** actividad individual (previsión: **4 sesiones**). La inteligencia artificial está **prohibida** salvo autorización expresa del profesor. Usa exclusivamente cuentas y datos ficticios.
{: .alert-info}

---

## 🎯 Objetivos

1. Desplegar el stack **Nextcloud + MariaDB** con Docker Compose manteniendo las contraseñas fuera de `compose.yaml` mediante `.env` y guardándolas en **Bitwarden**.
2. Configurar **grupos de trabajo**, **usuarios ficticios** y **cuotas de almacenamiento**.
3. Asignar **privilegios diferenciados** sobre carpetas compartidas (solo lectura, edición sin borrado, control completo y enlace público con contraseña y caducidad).
4. Verificar de forma real los permisos iniciando sesión con cada usuario y comprobar la **persistencia de datos** y la base de datos MariaDB.

---

## 📌 Paso a paso

### Paso 1: Preparar la carpeta, `.env` y `compose.yaml`

1. Abre una terminal (`Ctrl + Alt + T`), comprueba que Docker funciona (`docker compose version`) y crea la carpeta del proyecto:

   ```bash
   mkdir -p ~/docker-nextcloud
   cd ~/docker-nextcloud
   ```

2. Genera dos contraseñas seguras distintas (o usa el generador de Bitwarden) y **guárdalas inmediatamente en Bitwarden** antes de arrancar nada:
   - `MYSQL_ROOT_PASSWORD` (contraseña de `root` de MariaDB).
   - `MYSQL_PASSWORD` (contraseña del usuario de aplicación `nextcloud_user`).

3. Crea el archivo `.env` (no lo subas nunca a entregas públicas) con tus claves:

   ```env
   MYSQL_ROOT_PASSWORD=PON_AQUI_TU_CLAVE_ROOT
   MYSQL_DATABASE=nextcloud_db
   MYSQL_USER=nextcloud_user
   MYSQL_PASSWORD=PON_AQUI_TU_CLAVE_NEXTCLOUD
   ```

4. Crea una plantilla vacía llamada `.env.example` (sin contraseñas reales, para la entrega):

   ```env
   MYSQL_ROOT_PASSWORD=CAMBIAR_CLAVE_ROOT
   MYSQL_DATABASE=nextcloud_db
   MYSQL_USER=nextcloud_user
   MYSQL_PASSWORD=CAMBIAR_CLAVE_USUARIO
   ```

5. Crea el archivo `compose.yaml` con el siguiente contenido:

   ```yaml
   services:
     db:
       image: mariadb:10.11
       container_name: nextcloud-db
       restart: unless-stopped
       command: --transaction-isolation=READ-COMMITTED --binlog-format=ROW
       volumes:
         - db_data:/var/lib/mysql
       environment:
         MYSQL_ROOT_PASSWORD: ${MYSQL_ROOT_PASSWORD}
         MYSQL_DATABASE: ${MYSQL_DATABASE}
         MYSQL_USER: ${MYSQL_USER}
         MYSQL_PASSWORD: ${MYSQL_PASSWORD}
       networks:
         - red_nextcloud

     app:
       image: nextcloud:latest
       container_name: nextcloud-app
       restart: unless-stopped
       depends_on:
         - db
       ports:
         - "127.0.0.1:8080:80"
       volumes:
         - nextcloud_data:/var/www/html
       environment:
         MYSQL_HOST: db
         MYSQL_DATABASE: ${MYSQL_DATABASE}
         MYSQL_USER: ${MYSQL_USER}
         MYSQL_PASSWORD: ${MYSQL_PASSWORD}
       networks:
         - red_nextcloud

   volumes:
     db_data:
     nextcloud_data:

   networks:
     red_nextcloud:
   ```

> **Fíjate en la seguridad del despliegue:** la base de datos `db` **no expone ningún puerto** al exterior (`ports`), solo es accesible desde `app` a través de `red_nextcloud`. Además, `app` escucha únicamente en `127.0.0.1:8080`.
{: .alert-info}

---

### Paso 2: Despliegue y configuración inicial de Nextcloud

1. Valida la sintaxis y levanta el stack:

   ```bash
   docker compose config --quiet
   docker compose up -d
   docker compose ps
   ```

2. Abre el navegador y entra en `http://127.0.0.1:8080` (o `http://localhost:8080`).
3. En la pantalla inicial de instalación:
   - Crea tu usuario administrador (p. ej. `admin_oficina`) con una contraseña segura y **guárdala en Bitwarden**.
   - Haz clic en **Instalar** y espera a que finalice (la primera inicialización puede tardar 1–2 minutos).

---

### Paso 3: Crear grupos, usuarios ficticios y cuotas

Desde la cuenta `admin_oficina`, entra arriba a la derecha en **Cuentas / Usuarios**:

1. **Crea tres grupos de departamento:**
   - `direccion`
   - `ventas`
   - `soporte`
2. **Crea tres usuarios ficticios** (guarda sus contraseñas de prueba en Bitwarden):
   - `ana.dir` → grupo `direccion` → cuota: **`2 GB`**
   - `carlos.ventas` → grupo `ventas` → cuota: **`1 GB`**
   - `lucia.soporte` → grupo `soporte` → cuota: **`1 GB`**

---

### Paso 4: Carpetas compartidas y privilegios diferenciados

Desde `admin_oficina` (en **Archivos**), crea las tres carpetas siguientes y compártelas exactamente con estas reglas (clic en el icono de **Compartir** de cada carpeta):

1. **Carpeta `Normativa_Empresa`:**
   - Sube dentro un archivo de texto de prueba llamado `normativa_2027.txt`.
   - Compártela con los grupos **`direccion`**, **`ventas`** y **`soporte`** asignando permiso de **solo lectura** (desmarca permitir edición, creación, modificación y borrado).
2. **Carpeta `Proyectos_Ventas`:**
   - Sube dentro un archivo `presupuesto_base.txt`.
   - Compártela con el grupo **`ventas`** permitiendo **crear y editar**, pero **sin permiso de borrado** (o si tu versión muestra casillas detalladas, desmarca *Eliminar*).
   - Compártela con el grupo **`direccion`** con **todos los permisos** (incluyendo editar y eliminar).
   - El grupo `soporte` **no debe tener acceso** a esta carpeta.
3. **Carpeta `Documentacion_Clientes`:**
   - Sube un documento de prueba `catalogo_demo.txt`.
   - Crea un **enlace público para compartir** (*Compartir enlace*) activando **Solo lectura**, **Proteger con contraseña** y **Establecer fecha de caducidad** (por ejemplo, dentro de 7 días).

---

### Paso 5: Verificación real de privilegios

Abre una **ventana privada / de incógnito** en el navegador (para no cerrar tu sesión de administrador) y comprueba los permisos reales:

1. **Inicia sesión como `carlos.ventas`:**
   - Entra en `Normativa_Empresa` e intenta subir o editar un archivo: **debe impedirlo** (solo lectura).
   - Entra en `Proyectos_Ventas`, crea o edita un archivo `nota_carlos.txt` y comprueba que **sí te deja**. Intenta borrar `presupuesto_base.txt`: **debe impedirlo** (si desactivaste eliminar).
2. **Inicia sesión como `lucia.soporte`:**
   - Comprueba que ve `Normativa_Empresa` en solo lectura y que **no ve** `Proyectos_Ventas`.
3. **Prueba el enlace público:**
   - Abre el enlace público de `Documentacion_Clientes` en otra ventana privada, introduce la contraseña definida y verifica que puedes ver/descargar `catalogo_demo.txt` sin poder modificarlo.

---

### Paso 6: Prueba de persistencia y consulta guiada de MariaDB

1. **Persistencia con `docker compose down`:**
   - Detén y elimina los contenedores (**sin usar `-v`**):
     ```bash
     docker compose down
     ```
   - Vuelve a levantarlos:
     ```bash
     docker compose up -d
     ```
   - Entra de nuevo en Nextcloud y comprueba que **los usuarios, carpetas, archivos y permisos siguen intactos**.
2. **Consulta guiada de la base de datos (sin exponerla):**
   - Entra al cliente de MariaDB dentro del contenedor `db`:
     ```bash
     docker compose exec db mariadb -u nextcloud_user -p nextcloud_db
     ```
   - Introduce la contraseña `MYSQL_PASSWORD` cuando te la pida.
   - Ejecuta `SHOW TABLES;` para ver las tablas creadas por Nextcloud (por ejemplo `oc_users`, `oc_groups`, `oc_share`), **sin modificar ni borrar nada**, y sal con `exit`.

*(Cuando termines la sesión de trabajo, recuerda detener este proyecto con `docker compose down` para liberar RAM, o dejarlo listo para la comprobación en clase).*

---

## 📤 Entrega y evaluación

Entrega en **Aules**:

1. **Informe técnico en PDF** que incluya:
   - Captura de `docker compose ps` con los contenedores activos y de las entradas en **Bitwarden** (ocultando siempre las contraseñas).
   - Captura del panel de **Usuarios / Cuentas** mostrando los 3 grupos, 3 usuarios ficticios y sus cuotas.
   - Capturas de la configuración de compartir de las tres carpetas y de las **pruebas reales** como `carlos.ventas`, `lucia.soporte` y el enlace público con contraseña.
   - Captura de la prueba de persistencia (`docker compose down` → `up -d` manteniendo los archivos) y de `SHOW TABLES;` en MariaDB.
   - Respuesta breve a dos preguntas:
     1. ¿Por qué no publicamos ningún puerto (`ports`) en el servicio `db` de MariaDB y sí en `app` (`127.0.0.1:8080:80`)?
     2. ¿Qué diferencia hay entre el permiso de solo lectura y el de edición sin borrado en un grupo de trabajo?
2. **Archivos de despliegue:** `compose.yaml` y `.env.example` (¡nunca entregues tu `.env` con contraseñas reales!).

Muestra también en clase al profesor los permisos funcionando y la comprobación en terminal.

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Despliegue Docker Compose seguro con `.env` y Bitwarden** (máx. 2,5 puntos) | **0 puntos:** No levanta Nextcloud + MariaDB o deja contraseñas reales en `compose.yaml` o en la entrega. | **0,75 puntos:** El stack arranca pero expone MariaDB innecesariamente, no usa `.env` o no registra las claves en Bitwarden. | **1,5 puntos:** Stack funcionando con `.env` y Bitwarden, con algún detalle menor en la red interna o puerto local. | **2,5 puntos:** Stack limpio con `compose.yaml` + `.env`, sin exponer `db`, puerto ligado a `127.0.0.1` y todas las claves en Bitwarden. |
| **Usuarios, grupos y cuotas de almacenamiento** (máx. 2 puntos) | **0 puntos:** No crea los grupos ni los usuarios ficticios. | **0,5 puntos:** Crea usuarios sin organizarlos en los 3 grupos o sin configurar cuotas. | **1 punto:** Crea los 3 grupos y 3 usuarios ficticios, aunque falta alguna cuota. | **2 puntos:** Los 3 grupos, los 3 usuarios ficticios y sus cuotas de almacenamiento están correctamente configurados y documentados. |
| **Carpetas compartidas y verificación real de privilegios** (máx. 3,5 puntos) | **0 puntos:** No configura las carpetas compartidas ni aplica restricciones de permisos. | **1 punto:** Crea las carpetas pero deja permisos totales a todos o no configura el enlace protegido. | **2 puntos:** Configura la mayoría de permisos y el enlace público, pero faltan pruebas reales desde las cuentas de usuario. | **3,5 puntos:** Todas las reglas de privilegios (solo lectura, edición sin borrado, exclusión de `soporte` y enlace con clave/caducidad) configuradas y demostradas con sesiones reales. |
| **Persistencia de datos y consulta guiada de MariaDB** (máx. 2 puntos) | **0 puntos:** No realiza ni la prueba de persistencia ni la consulta en MariaDB. | **0,5 puntos:** Realiza solo una de las dos comprobaciones o los datos se pierden al reiniciar. | **1 punto:** Comprueba la persistencia y consulta MariaDB, aunque las respuestas de reflexión son incompletas. | **2 puntos:** Demuestra persistencia tras `docker compose down`, ejecuta `SHOW TABLES;` en MariaDB y responde con rigor a las preguntas técnicas. |
| **Entrega en plazo y documentación** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o incluye el archivo `.env` con contraseñas reales sin ocultar. | **-1,5 puntos:** Entrega con retraso importante o falta el `compose.yaml` / PDF. | **-1 punto:** Entrega con un pequeño retraso o capturas incompletas. | **0 puntos:** Entrega puntual en Aules con PDF completo, `compose.yaml`, `.env.example` y comprobación en clase. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **4.1:** Configurar el servicio de uso compartido de almacenamiento y asignar privilegios de acceso al sistema de ficheros compartido, para pequeños grupos de trabajo.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
- **2.3:** Instalar, configurar y administrar aplicaciones en pequeños grupos de trabajo.
