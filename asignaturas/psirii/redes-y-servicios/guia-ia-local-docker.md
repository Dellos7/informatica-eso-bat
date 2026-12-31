---
layout: default
title: Guía práctica. Instalar y probar IA local con Ollama y Open WebUI en Docker
description: Guía paso a paso para desplegar Ollama y Open WebUI con Docker Compose en ordenadores de 16 GB de RAM sin GPU, comprobar la privacidad en local y entender cómo trabajar con archivos (RAG, terminal y agentes/MCP).
---

# Guía práctica. Instalar y probar IA local con Ollama y Open WebUI en Docker

> [🤖 **Presentación visual de IA local**](../../../presentaciones/ia-local/) · [📝 **Actividad 1: Diseño hardware e IA local**](./actividad1) · [🏠 **Volver al Tema 3**](./)
{: .alert-info}

Esta guía muestra cómo levantar en pocos minutos un asistente de **IA local completo** usando **Docker Compose** en un ordenador de aula con **16 GB de RAM y sin tarjeta gráfica dedicada (solo CPU)**.

El despliegue reproduce exactamente la arquitectura en **dos contenedores** explicada en la presentación:
- **`Ollama` (motor de inferencia):** carga el modelo `.GGUF` y genera las respuestas. Escucha en el puerto interno `11434`, **sin exponerlo** al exterior.
- **`Open WebUI` (interfaz web de chat):** ofrece una web similar a ChatGPT accesible en `http://127.0.0.1:3000`, que consulta a `Ollama` por la red interna de Docker.

| Entorno | Modelos viables | Velocidad típica | Uso recomendado |
| :--- | :--- | :--- | :--- |
| **PC de aula (16 GB RAM, solo CPU)** | Compactos (`1B–4B`) | ~8–35 tok/s | Pruebas, aprendizaje y prácticas en clase |
| **Servidor local con GPU (12–32 GB VRAM)** | Medios y grandes (`8B–32B`) | ~30–100+ tok/s | Producción para una oficina o equipo |

---

## Paso 1: Preparar la carpeta y `compose.yaml` (solo CPU)

1. Abre una terminal (`Ctrl + Alt + T`), comprueba que Docker está operativo (`docker compose version`) y crea la carpeta del proyecto:

   ```bash
   mkdir -p ~/docker-ia-local
   cd ~/docker-ia-local
   ```

2. Crea el archivo `compose.yaml` con este contenido:

   ```yaml
   services:
     ollama:
       image: ollama/ollama:latest
       container_name: ollama
       restart: unless-stopped
       environment:
         - OLLAMA_CONTEXT_LENGTH=8192
       volumes:
         - ollama:/root/.ollama
       networks:
         - red_ia

     open-webui:
       image: ghcr.io/open-webui/open-webui:main
       container_name: open-webui
       restart: unless-stopped
       depends_on:
         - ollama
       ports:
         - "127.0.0.1:3000:8080"
       environment:
         - OLLAMA_BASE_URL=http://ollama:11434
         - ENABLE_PERSISTENT_CONFIG=false
         - 'DEFAULT_MODEL_PARAMS={"function_calling":"legacy"}'
         - RAG_FULL_CONTEXT=true
         - ENABLE_RETRIEVAL_QUERY_GENERATION=false
       volumes:
         - open-webui:/app/backend/data
       networks:
         - red_ia

   volumes:
     ollama:
     open-webui:

   networks:
     red_ia:
   ```

> **Seguridad del despliegue y ajustes clave:** el motor **`ollama` no publica ningún puerto (`ports`)**: solo es accesible para `open-webui` mediante `http://ollama:11434` dentro de `red_ia`, y `open-webui` escucha únicamente en `127.0.0.1:3000`. Además, las variables de entorno incluidas evitan el truncado y la lentitud al adjuntar archivos en CPU:
> - `OLLAMA_CONTEXT_LENGTH=8192`: evita que Ollama recorte prompts largos en modo solo CPU (por defecto usa `4096`).
> - `DEFAULT_MODEL_PARAMS={"function_calling":"legacy"}`, `RAG_FULL_CONTEXT=true` y `ENABLE_RETRIEVAL_QUERY_GENERATION=false`: inyectan el contenido completo de archivos cortos adjuntos (CSV, TXT, PDF) sin enviar ~10.000 tokens de herramientas integradas en cada mensaje ni hacer llamadas extra al modelo en CPU.
> - `ENABLE_PERSISTENT_CONFIG=false`: asegura que cualquier ajuste en `compose.yaml` se aplique al reiniciar los contenedores sin tener que borrar el volumen de datos.
{: .alert-info}

<details>
<summary><strong>Opcional: ¿qué cambia si el equipo sí tiene GPU NVIDIA?</strong></summary>

<p>En Linux con <em>NVIDIA Container Toolkit</em> instalado (o en Windows con Docker Desktop + WSL2), basta añadir este bloque dentro del servicio <code>ollama</code> en <code>compose.yaml</code>:</p>

```yaml
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: all
              capabilities: [gpu]
```

</details>

---

## Paso 2: Arrancar los contenedores y descargar un modelo compacto

1. Valida la sintaxis y levanta los dos contenedores:

   ```bash
   docker compose config --quiet
   docker compose up -d
   docker compose ps
   ```

2. Descarga el modelo **`qwen3:4b`** (equilibrado en español, usable en 16 GB de RAM solo con CPU y con soporte nativo de `tools`):

   ```bash
   docker compose exec ollama ollama pull qwen3:4b
   ```

#### Modelos recomendados para 16 GB de RAM (solo CPU)

| Modelo (`tag` en Ollama) | Peso aprox. | RAM necesaria | Experiencia en CPU moderna |
| :--- | :---: | :---: | :--- |
| **`qwen3:4b`** *(recomendado)* | ~2,5 GB | ~5–6 GB | Muy buen equilibrio en español y soporte nativo de `tools` (~6–12 tok/s) |
| **`qwen3:1.7b`** | ~1,4 GB | ~3 GB | Alternativa más ligera y rápida si tu CPU va justa (~15–25 tok/s) |
| **`llama3.2:3b`** | ~2,0 GB | ~4 GB | Alternativa equilibrada con soporte de `tools` (~8–15 tok/s) |

*(Puedes descargar cualquiera de ellos sustituyendo el tag en el comando `ollama pull`, por ejemplo `docker compose exec ollama ollama pull qwen3:1.7b`.)*

> **Soporte de `tools` y velocidad en CPU:** gracias a `function_calling: "legacy"` y `RAG_FULL_CONTEXT=true` en `compose.yaml`, al adjuntar archivos cortos (CSV, PDF, TXT) Open WebUI inyecta su contenido directamente en el contexto sin volcar sus herramientas integradas nativas. Así se evita tanto el truncado en CPU como el error `does not support tools` (por ejemplo, en `gemma3`). Aun así, los modelos recomendados (`qwen3:4b`, `qwen3:1.7b`, `llama3.2:3b`) incluyen soporte nativo de `tools` por si más adelante quieres probar agentes/MCP (Nivel 3). Además, `qwen3:4b` trae activado el modo razonamiento (*thinking*): si quieres respuestas más rápidas en tareas sencillas, añade `/no_think` al final del prompt o desactívalo en los ajustes de Open WebUI.
{: .alert-info}

---

## Paso 3: Configurar Open WebUI, comprobar la privacidad y probar prompts

1. Abre el navegador y entra en **`http://127.0.0.1:3000`** (la primera vez puede tardar ~20–30 segundos en inicializar su base de datos interna).
2. Crea la **cuenta administradora local** (nombre, correo ficticio y contraseña). Todo se guarda únicamente dentro del volumen Docker `open-webui`.
3. Arriba a la izquierda, selecciona el modelo **`qwen3:4b`** y envía una pregunta de prueba en español.
4. **Prueba de privacidad real:** desconecta el cable de red o desactiva el Wi-Fi del ordenador y envía otra pregunta. El asistente **seguirá respondiendo con normalidad**, demostrando que ningún dato sale a internet.

#### Prompts de ejemplo para probar

Los modelos compactos (`1,7B–4B`) no destacan en memoria enciclopédica ni razonamiento largo, pero **rinden muy bien** cuando les das los datos en el prompt o en un archivo y les pides **redactar, transformar, clasificar o resumir**. Prueba estos ejemplos copiándolos tal cual:

1. **Redactar un correo profesional a partir de notas sueltas:**
   > Redacta un correo formal en español dirigido a un cliente llamado Carlos Ruiz. Usa únicamente estos datos:
   > - Su pedido #4821 llegará con 2 días de retraso por falta de stock en proveedor.
   > - Nueva fecha estimada de entrega: jueves 15 de mayo.
   > - Ofrecemos envío urgente gratuito en su próxima compra como disculpa.
   > - Firma: Departamento de Atención al Cliente.
   > Hazlo breve (máximo 120 palabras) y sin inventar información.

2. **Extraer datos de texto libre a tabla Markdown o JSON:**
   > Convierte el siguiente texto en una tabla Markdown con las columnas: Cliente, Producto, Cantidad y Prioridad. No inventes nada que no aparezca:
   > «Hola, soy Laura de TecniSur y necesitamos 4 monitores de 24 pulgadas con prioridad alta para el lunes. También llamó Marcos de Panadería Sol pidiendo 2 impresoras térmicas, sin prisa (prioridad baja), y Elena de Clínica Norte encargó 1 servidor local con prioridad media.»

3. **Clasificar incidencias técnicas por categoría y prioridad:**
   > Clasifica cada incidencia en una categoría (`Red`, `Hardware`, `Correo` o `Software`) y una prioridad (`Alta`, `Media`, `Baja`). Responde solo con una lista numerada breve:
   > 1. El servidor no arranca y huele a quemado.
   > 2. No puedo adjuntar un PDF de 30 MB en el correo.
   > 3. El ordenador de recepción no tiene acceso a internet pero sí ve el router.
   > 4. LibreOffice se cierra al abrir una hoja de cálculo concreta.

4. **Resumir un acta de reunión:**
   > Resume esta reunión en 3 bloques cortos: **Decisiones tomadas**, **Tareas pendientes (con responsable y fecha)** y **Dudas abiertas**:
   > «En la reunión del martes decidimos cambiar el proveedor de fibra antes de junio porque hay cortes diarios. Marta pedirá 3 presupuestos antes del viernes. Sergio revisará si el switch actual soporta 2,5 Gbps esta semana. Quedó pendiente decidir si renovamos los dos monitores antiguos de administración.»

5. **Explicar tu propio `compose.yaml`:**
   > Explica paso a paso, en español claro y en menos de 8 viñetas, qué hace este archivo `compose.yaml` y por qué el servicio `ollama` no tiene sección `ports`:
   > *(pega aquí el contenido de tu `compose.yaml`)*

6. **Consultar un archivo adjunto en Open WebUI (RAG anti-alucinaciones):**
   *(Adjunta primero un `.txt`, `.md`, `.csv` o `.pdf` corto con **`+`** en el chat)*
   > Responde en español usando **únicamente** la información del documento adjunto. Si un dato no aparece en el documento, responde exactamente «No consta en el documento».
   > 1. ¿Cuál es el horario de atención?
   > 2. ¿Qué requisitos pide para [dato concreto del archivo]?
   > 3. Resume los 3 puntos más importantes en viñetas.

---

## Paso 4: Comprobar el cuello de botella de la CPU y gestionar los modelos

Para comprobar en primera persona **por qué en un servidor de empresa hace falta una GPU con VRAM dedicada**, prueba un modelo **`8B`** de la misma familia en tu CPU:

```bash
docker compose exec ollama ollama pull qwen3:8b
```

El archivo (~5,2 GB) **cabe sobradamente** en los 16 GB de RAM del sistema, pero al seleccionar `qwen3:8b` en Open WebUI la velocidad caerá a unos pocos tokens por segundo (**~2–5 tok/s**). Así verás en la práctica la gran diferencia de ancho de banda entre la **RAM del sistema** y la **VRAM de una GPU**.

#### Comandos útiles de gestión y limpieza

| Acción | Comando |
| :--- | :--- |
| Ver modelos descargados | `docker compose exec ollama ollama list` |
| Ver qué modelo está cargado en memoria | `docker compose exec ollama ollama ps` |
| Borrar un modelo concreto para liberar disco | `docker compose exec ollama ollama rm qwen3:8b` |
| Detener contenedores (conservando modelos y chats) | `docker compose down` |
| Detener y **borrar todo** (modelos, cuentas y chats) | `docker compose down -v` |

---

## Paso 5: ¿Pueden los modelos locales acceder a archivos del ordenador para hacer algo?

**Por sí solo, no.** Un modelo de lenguaje (`.GGUF`) únicamente recibe texto y devuelve texto: no tiene acceso al disco duro, ni al explorador de archivos, ni a la terminal (y menos aún ejecutándose aislado dentro de Docker).

Para que una IA local trabaje con archivos existen **tres niveles** muy distintos según lo que necesites hacer:

### Nivel 1 — Subir archivos o crear una base RAG en Open WebUI (de serie y seguro)

Es la opción más sencilla y **funciona bien incluso con modelos pequeños (`1B–3B`)**:

- **Adjuntar en un chat:** pulsa el botón **`+`** o arrastra archivos (`.pdf`, `.txt`, `.md`, `.csv`, `.docx` o código fuente) directamente al chat para pedir resúmenes, extraer tablas, traducir o detectar errores.
- **Base de conocimiento (RAG persistente):**
  1. Ve a **Workspace → Knowledge** (*Espacio de trabajo → Conocimiento*).
  2. Crea una colección (por ejemplo, `Manuales_Empresa`) y sube varios documentos.
  3. En cualquier chat, escribe **`#Manuales_Empresa`** para que Open WebUI recupere solo los fragmentos relevantes y los pase al modelo.

> **Alcance del Nivel 1:** Open WebUI solo trabaja sobre **copias subidas**. El modelo **no puede modificar, renombrar ni borrar** archivos reales de tu ordenador.
{: .alert-info}

---

### Nivel 2 — Procesar archivos locales desde la terminal o con automatizaciones (Docker / n8n)

Si quieres automatizar tareas sobre archivos de texto, CSV o registros sin abrir el chat, puedes enviar el contenido del archivo a Ollama usando la terminal o un flujo automatizado:

```bash
cat datos.csv | docker compose exec -T ollama ollama run qwen3:4b "Resume los puntos clave de este CSV en español"
```

También puedes conectar un flujo de **n8n** (en la misma red Docker que `ollama`) para que lea un archivo de una carpeta controlada, lo envíe a la API `http://ollama:11434` y guarde el resumen generado en otro archivo o envíe un aviso.

---

### Nivel 3 — Acceso real al sistema de archivos (leer, crear o editar) mediante *Tools* / MCP / Agentes

Para que el modelo **decida por sí mismo** explorar carpetas, leer ficheros, crear documentos o editar código, necesita un **agente (*harness*)** conectado a herramientas (*Tool Calling*):

- **En Open WebUI:** conectando **Tools / servidores MCP** (por ejemplo, un *Filesystem MCP* configurado sobre una carpeta concreta).
- **En editores de código:** usando un entorno con agente local (como VS Code con una extensión compatible con Ollama) que permite al modelo proponer y aplicar cambios en un proyecto.

**Limitación práctica en 16 GB sin GPU:** el uso fiable de herramientas (*Tool Calling* y MCP) suele requerir modelos más grandes (**`7B–14B+`** pensados para agentes). Los modelos `1B–3B` van bien para el **Nivel 1 (consulta y RAG)**, pero suelen equivocarse al encadenar acciones o formatear llamadas a herramientas.

> **Regla de seguridad al dar acceso a archivos:** si montas carpetas del equipo en Docker o conectas un servidor MCP de sistema de archivos, limita siempre el acceso a una **carpeta de pruebas concreta** (nunca tu carpeta personal completa ni el sistema) y móntala en **solo lectura (`:ro`)** cuando solo necesites consultar información.
{: .alert-warning}
