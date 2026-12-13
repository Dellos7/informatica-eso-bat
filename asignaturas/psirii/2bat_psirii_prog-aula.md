# Programación de aula · Programación, Redes y Sistemas Informáticos II (PSIR II) · 2.º Bachillerato · 2026-2027

> Documento sincronizado con [2bat_psirii_propuesta-pedagogica-y-programacion-aula.docx](2bat_psirii_propuesta-pedagogica-y-programacion-aula.docx). Situación del curso a fecha **13/12/2026**: SA 1 impartida; SA 2 en curso (finalizando la Actividad 2 de Docker; queda la Actividad 3); SA 3 a 5 previstas.
{: .alert-info}

**Materia:** Programación, Redes y Sistemas Informáticos II · **Nivel:** 2.º Bachillerato · **Grupo:** Grupo de 2.º Bachillerato con la optativa · **Propuesta pedagógica:** [2bat_psirii_propuesta-pedagogica-departamento.md](2bat_psirii_propuesta-pedagogica-departamento.md)

## Distribución temporal

| SA | Título | Sesiones | Periodo | Estado |
| :---: | :--- | :---: | :--- | :--- |
| 1 | Servicios web: de la máquina virtual a la nube | 28 | Septiembre - octubre 2026 | Impartida (1.er trimestre) |
| 2 | Contenerización con Docker: automatización e IA en servicios en red | 34 | Noviembre 2026 - enero 2027 | En curso: finalizando la Actividad 2; falta la Actividad 3 |
| 3 | Redes y servicios para un pequeño grupo de trabajo | 22 | Enero - marzo 2027 | Prevista |
| 4 | Programación de aplicaciones con Python y bases de datos | 26 | Marzo - mayo 2027 | Prevista |
| 5 | Ciberseguridad y ética en la sociedad digital | 10 | Mayo 2027 | Prevista |
| | **Total** | **120** | | |

Optativa de 4 h semanales (≈ 120 sesiones de 55 min entre el 9/9/2026 y el final de las clases de 2.º de Bachillerato en mayo de 2027). Fechas de final de 2.º, evaluación ordinaria y extraordinaria según el calendario del centro y la PAU.

## Situación de aprendizaje 1: Servicios web: de la máquina virtual a la nube

**Estado:** Impartida (1.er trimestre) · **Periodo:** Septiembre - octubre 2026 · **Sesiones:** 28

**Contexto:**

| Personal | Educativo | Social | Profesional |
| :--- | :--- | :--- | :--- |
| Crea y administra su propia web y comprende qué hay detrás de los servicios que usa. | Integra virtualización, servidores, bases de datos y gestores de contenidos en un proyecto real. | Publica contenidos respetuosos, accesibles y respetando la autoría. | Trabaja como un administrador web: entornos de desarrollo, staging y producción, copias de seguridad. |

**Descripción / Justificación:**

Tras la actividad inicial, el alumnado instala Linux Mint en VirtualBox, despliega XAMPP (Apache, MariaDB, PHP), crea la base de datos y el usuario específico de WordPress, lo personaliza con temas y complementos y genera copias de seguridad. Después pasa a la nube (WordPress.com), trabaja con entornos de staging y desarrollo apoyado en IA de forma documentada; como alternativa local, despliega un segundo servicio en XAMPP (Moodle, PrestaShop o MediaWiki).

Producto: servidor web local funcional con WordPress, sitio en la nube con entorno de staging y memoria técnica.

**Relación con los retos del s. XXI y los ODS:**

ODS 4 y ODS 9: infraestructuras digitales y conocimiento abierto.

ODS 12: virtualización como uso eficiente del hardware.

Reto del s. XXI: publicación responsable y uso transparente de la IA en el desarrollo.

**Competencias específicas y criterios de evaluación vinculados:**

- **CE2.** Diseñar, instalar, configurar y administrar sistemas informáticos en el entorno personal y de pequeños grupos de trabajo utilizándolos de manera segura y sostenible.
- **CE4.** Aprovechar y utilizar de manera eficiente sistemas de información conectados en red para pequeños grupos de trabajo.
- **CE5.** Ejercer una ciudadanía digital crítica, responsable y solidaria frente a los principales retos de una sociedad digitalizada.
  - **2.2** Instalar, configurar y administrar sistemas operativos en pequeños grupos de trabajo. (of. 5.2.2)
  - **2.3** Instalar, configurar y administrar aplicaciones en pequeños grupos de trabajo. (of. 5.2.3)
  - **4.2** Instalar y configurar un servidor web local de manera segura.
  - **4.3** Instalar, configurar y añadir complementos a un gestor de contenidos.
  - **5.1** Integrar recursos digitales de manera autónoma y gestionar el entorno personal de aprendizaje para favorecer el aprendizaje permanente.
  - **5.2** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.

**Saberes básicos:**

- **Bloque 2. Sistemas informáticos:** Instalación, configuración y administración de sistemas operativos; Sistemas operativos sobre máquinas virtuales; Instalación, configuración y administración de aplicaciones.
- **Bloque 4. Servicios en red:** Instalación y configuración básica de un servidor web; Personalización del servidor web; Configuración e instalación de complementos de un gestor de contenidos; Servidores web y sistemas gestores de contenidos como herramientas de publicación y colaboración en línea respetuosas; Uso y mantenimiento de bases de datos.
- **Bloque 1. Programación:** Implicaciones éticas del Big Data y la inteligencia artificial.

**Organización:**

| Secuenciación de actividades | Organización de los espacios | Distribución del tiempo | Recursos y materiales | Medidas de respuesta educativa para la inclusión |
| :--- | :--- | :--- | :--- | :--- |
| **Actividad inicial y Actividad 1. Instalación de Linux Mint, XAMPP y WordPress.** Máquina virtual y servicios (Apache, MariaDB, PHP), base de datos y usuario específico, instalación y personalización de WordPress con complementos y copia de seguridad. | Aula de informática (puesto individual) | 1 + 14 sesiones | VirtualBox, Linux Mint, XAMPP, WordPress, apuntes de virtualización y conceptos web. | **Nivel II · TDAH:** hitos: VM, servicios, CMS, personalización, copia.<br>**Nivel III · Refuerzo:** Imprescindible: XAMPP funcionando, base de datos y usuario creados y WordPress instalado; guía con comprobaciones por paso.<br>**Nivel III · Ampliación:** Copia de seguridad y restauración del sitio y HTTPS local. |
| **Actividad 2. Despliegue cloud en WordPress.com, staging y desarrollo con IA (alternativa: segundo servicio en XAMPP).** Sitio en la nube, entorno de staging y sincronización; mejoras desarrolladas con apoyo de IA declarado; o despliegue local de Moodle, PrestaShop o MediaWiki con escenario funcional. | Aula de informática (puesto individual) | 13 sesiones | WordPress.com, herramientas de IA autorizadas, XAMPP. | **Nivel II · Brecha digital:** itinerario alternativo 100 % local.<br>**Nivel III · Refuerzo:** Imprescindible: sitio en la nube con staging, o segundo servicio local; plantilla de memoria técnica.<br>**Nivel III · Ampliación:** Mejoras desarrolladas con IA declarada y documentación de la sincronización. |

**Instrumentos de recogida de información para la valoración del progreso del alumnado:**

- Rúbrica de cada actividad (vinculada a los criterios de la SA) aplicada a los productos entregados en Aules.
- Registro de observación del desempeño durante las prácticas y comprobación individual (explicar o modificar el propio trabajo).
- Comprobación de los servicios en funcionamiento y de la copia de seguridad.
- Memoria técnica de despliegue.
- Modelo de registro: cuaderno digital del profesor (hoja de cálculo por criterio de evaluación y actividad) y calificaciones en Aules.

## Situación de aprendizaje 2: Contenerización con Docker: automatización e IA en servicios en red

**Estado:** En curso: finalizando la Actividad 2; falta la Actividad 3 · **Periodo:** Noviembre 2026 - enero 2027 · **Sesiones:** 34

**Contexto:**

| Personal | Educativo | Social | Profesional |
| :--- | :--- | :--- | :--- |
| Despliega sus propios servicios (automatización, bases de datos, chat con IA) de forma segura. | Comprende contenedores, volúmenes, redes y variables de entorno con Docker Compose. | Reflexiona sobre la privacidad de los datos y el uso responsable de la IA generativa. | Usa herramientas reales de DevOps, automatización (n8n) y RAG del sector profesional. |

**Descripción / Justificación:**

El alumnado despliega con Docker Compose servicios multicontenedor: n8n con túnel público (Pinggy); un chat de IA con RAG para WordPress (n8n, base vectorial Qdrant y base de datos Baserow) que responde con los contenidos de su web; y, finalmente, endurece la seguridad del despliegue (variables de entorno y secretos, credenciales, exposición de puertos, autenticación) y evoluciona el chat a un agente con herramientas.

Producto: archivos docker-compose.yml y .env documentados, flujos de n8n exportados, chat RAG integrado en WordPress y agente endurecido con memoria técnica.

**Relación con los retos del s. XXI y los ODS:**

ODS 9 (innovación) e ODS 16 (protección de datos y uso responsable de la IA).

ODS 12: eficiencia de los contenedores frente a máquinas completas.

Reto del s. XXI: IA generativa fiable, transparente y segura.

**Competencias específicas y criterios de evaluación vinculados:**

- **CE1.** Analizar problemas de diferentes contextos y tipos y afrontar su resolución mediante el desarrollo de software, aplicando el pensamiento computacional.
- **CE2.** Diseñar, instalar, configurar y administrar sistemas informáticos en el entorno personal y de pequeños grupos de trabajo utilizándolos de manera segura y sostenible.
- **CE4.** Aprovechar y utilizar de manera eficiente sistemas de información conectados en red para pequeños grupos de trabajo.
- **CE5.** Ejercer una ciudadanía digital crítica, responsable y solidaria frente a los principales retos de una sociedad digitalizada.
  - **1.2** Programar de manera autónoma aplicaciones de creciente nivel de dificultad. (of. 5.1.2)
  - **2.3** Instalar, configurar y administrar aplicaciones en pequeños grupos de trabajo. (of. 5.2.3)
  - **2.4** Identificar incidencias en sistemas informáticos en el entorno personal y de pequeños grupos de trabajo y proponer soluciones razonadas de manera crítica. (of. 5.2.4)
  - **4.4** Instalar, configurar y utilizar un servidor de bases de datos en red y herramientas de gestión en red.
  - **5.3** Gestionar situaciones de incertidumbre en el diseño y explotación de sistemas, redes y servicios y en el desarrollo del software, creando estructuras de trabajo colaborativo y asumiendo proactivamente responsabilidades.
  - **5.4** Diseñar, utilizar y mantener estrategias de seguridad en dispositivos digitales, redes informáticas y servicios en red, salvaguardando los equipos y la información que contienen, valorando el bienestar personal y colectivo.

**Saberes básicos:**

- **Bloque 1. Programación:** Operaciones básicas con bases de datos: consultas, inserciones y modificación; Implicaciones éticas del Big Data y la inteligencia artificial.
- **Bloque 2. Sistemas informáticos:** Sistemas operativos para servidores; Instalación, configuración y administración de aplicaciones; Herramientas de monitorización; Estrategias para la prevención, detección y solución de problemas en equipos informáticos.
- **Bloque 4. Servicios en red:** Instalación y configuración de un gestor de bases de datos en red; Uso y mantenimiento de bases de datos; La privacidad en la red. La protección de los datos de carácter personal. Información y consentimiento.

**Organización:**

| Secuenciación de actividades | Organización de los espacios | Distribución del tiempo | Recursos y materiales | Medidas de respuesta educativa para la inclusión |
| :--- | :--- | :--- | :--- | :--- |
| **Actividad 1. Despliegue de n8n y túnel público con Pinggy en Docker Compose (impartida).** Conceptos de imagen, contenedor, volumen y red; despliegue de n8n con persistencia, túnel público y primer flujo de automatización. | Aula de informática (puesto individual) | 10 sesiones | Docker, Docker Compose, n8n, Pinggy, apuntes de Docker. | **Nivel II · Representación:** diagramas de contenedores, puertos y volúmenes.<br>**Nivel III · Refuerzo:** Imprescindible: n8n con volumen persistente y un flujo simple; docker-compose de partida comentado.<br>**Nivel III · Ampliación:** Variables de entorno y red personalizada. |
| **Actividad 2. Chat de IA con RAG para WordPress: n8n, Qdrant y Baserow (finalizando).** Embeddings y base vectorial, ingesta de contenidos de WordPress, flujo de chat con recuperación aumentada, registro de conversaciones en Baserow e integración en la web. | Aula de informática (puesto individual) | 16 sesiones | n8n, Qdrant, Baserow, WordPress, guías y workflows de la web. | **Nivel III · Refuerzo:** Imprescindible: ingesta y respuesta del chat con fuentes del propio WordPress; flujo base importable.<br>**Nivel III · Ampliación:** Evaluar la calidad de las respuestas y ajustar la fragmentación. |
| **Actividad 3. Endurecimiento de seguridad y evolución del chat a Agente 2.0.** Gestión de secretos y variables de entorno, reducción de la superficie expuesta, autenticación, copias de seguridad de volúmenes y agente con herramientas; documentación y demostración individual. | Aula de informática (puesto individual) | 8 sesiones | Docker Compose, n8n, lista de verificación de seguridad. | **Nivel II · TDAH:** lista de verificación de seguridad por hitos.<br>**Nivel III · Refuerzo:** Imprescindible: secretos fuera del código, puertos mínimos y copia de seguridad; lista de comprobación de endurecimiento.<br>**Nivel III · Ampliación:** Agente con herramientas y registro de auditoría. |

**Instrumentos de recogida de información para la valoración del progreso del alumnado:**

- Rúbrica de cada actividad (vinculada a los criterios de la SA) aplicada a los productos entregados en Aules.
- Registro de observación del desempeño durante las prácticas y comprobación individual (explicar o modificar el propio trabajo).
- Demostración individual del despliegue y explicación de los archivos de configuración.
- Memoria técnica y flujos exportados.
- Modelo de registro: cuaderno digital del profesor (hoja de cálculo por criterio de evaluación y actividad) y calificaciones en Aules.

## Situación de aprendizaje 3: Redes y servicios para un pequeño grupo de trabajo

**Estado:** Prevista · **Periodo:** Enero - marzo 2027 · **Sesiones:** 22

**Contexto:**

| Personal | Educativo | Social | Profesional |
| :--- | :--- | :--- | :--- |
| Entiende y diagnostica la red que usa a diario (direcciones, DNS, Wi-Fi). | Diseña, simula y administra la red de una pequeña oficina con sus servicios. | Valora la conectividad, el IoT y la seguridad de las redes compartidas. | Desempeña tareas de técnico de redes: direccionamiento, enrutadores, almacenamiento compartido y correo. |

**Descripción / Justificación:**

Encargo de una pequeña empresa ficticia: el alumnado razona el diseño del servidor y de los equipos (componentes, eficiencia y sostenibilidad), diseña y simula la red (direccionamiento, subredes, enrutadores, DHCP, DNS, Wi-Fi seguro e IoT), configura almacenamiento compartido con permisos y despliega un servidor de correo de laboratorio en Docker, documentando y resolviendo incidencias preparadas.

Producto: diseño y simulación de la red, servicios compartidos y de correo funcionando y documentación técnica de explotación.

**Relación con los retos del s. XXI y los ODS:**

ODS 9 (infraestructuras resilientes) y ODS 12 (eficiencia energética de equipos).

Reto del s. XXI: seguridad de las redes y de las comunicaciones.

**Competencias específicas y criterios de evaluación vinculados:**

- **CE2.** Diseñar, instalar, configurar y administrar sistemas informáticos en el entorno personal y de pequeños grupos de trabajo utilizándolos de manera segura y sostenible.
- **CE3.** Diseñar, configurar y administrar redes informáticas seguras para pequeños grupos de trabajo.
- **CE4.** Aprovechar y utilizar de manera eficiente sistemas de información conectados en red para pequeños grupos de trabajo.
- **CE5.** Ejercer una ciudadanía digital crítica, responsable y solidaria frente a los principales retos de una sociedad digitalizada.
  - **2.1** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad. (of. 5.2.1)
  - **3.1** Diseñar redes informáticas para pequeños grupos de trabajo evaluando las diferentes alternativas y seleccionando la más adecuada según su propósito.
  - **3.2** Administrar redes informáticas para pequeños grupos de trabajo.
  - **3.3** Identificar incidencias en redes informáticas para pequeños grupos de trabajo y proponer soluciones razonadas de manera crítica.
  - **4.1** Configurar el servicio de uso compartido de almacenamiento y asignar privilegios de acceso al sistema de ficheros compartido, para pequeños grupos de trabajo.
  - **4.5** Desplegar un servidor de correo electrónico para pequeños grupos de trabajo.
  - **5.2** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.

**Saberes básicos:**

- **Bloque 2. Sistemas informáticos:** Arquitectura y diseño de un ordenador. Elementos, componentes físicos y sus características; Criterios de selección de los componentes de un ordenador. Montaje. Simuladores de hardware. Configuración de componentes; Interacción de los componentes del equipo en su funcionamiento. Prestaciones y rendimiento; Implicaciones del uso de los dispositivos digitales sobre el bienestar digital, la salud, la sostenibilidad y el medio ambiente.
- **Bloque 3. Redes:** Modelos y protocolos de comunicación; Direccionamiento físico y lógico; Diseño, instalación y configuración de redes. Simuladores; Seguridad en redes cableadas e inalámbricas. Cifrado y encriptación; Configuración y administración de enrutadores; Interconexión de sistemas e Internet de las cosas; Herramientas de monitorización y gestión de redes; Detección y solución de problemas en redes; Estrategias para la prevención de problemas técnicos; Documentación técnica del diseño y explotación de una red.
- **Bloque 4. Servicios en red:** Espacio compartido de disco en una red; Servidor de correo electrónico. Protocolos de intercambio de mensajes.

**Organización:**

| Secuenciación de actividades | Organización de los espacios | Distribución del tiempo | Recursos y materiales | Medidas de respuesta educativa para la inclusión |
| :--- | :--- | :--- | :--- | :--- |
| **Actividad 1. Diseño del sistema y de la red de la oficina.** Selección razonada del servidor y equipos (prestaciones, consumo, coste); diseño de la red, tabla de direccionamiento y subredes. | Aula de informática (puesto individual) | 5 sesiones | Configuradores de hardware, Packet Tracer, plantilla de documentación. | **Nivel II · Representación:** diagramas etiquetados de dispositivos e IP.<br>**Nivel III · Refuerzo:** Imprescindible: esquema y tabla de direccionamiento coherentes; plantilla de subredes.<br>**Nivel III · Ampliación:** Subredes de tamaño variable (VLSM) y presupuesto con consumo energético. |
| **Actividad 2. Configuración y administración de la red simulada.** Enrutadores, DHCP, DNS, Wi-Fi seguro, IoT y monitorización; pruebas de conectividad. | Aula de informática (puesto individual) | 6 sesiones | Packet Tracer. | **Nivel II · TDAH:** configurar y comprobar dispositivo a dispositivo.<br>**Nivel III · Refuerzo:** Imprescindible: DHCP, DNS y conectividad comprobados; guía por fases.<br>**Nivel III · Ampliación:** Monitorización y redundancia. |
| **Actividad 3. Almacenamiento compartido y servidor de correo de laboratorio.** Recurso compartido con usuarios, grupos y permisos (Samba o Nextcloud) y servidor de correo en Docker con dos cuentas: envío y recepción en ambos sentidos con cliente configurado. | Aula de informática (puesto individual) | 7 sesiones | Docker, Samba/Nextcloud, servidor de correo de laboratorio, cliente de correo. | **Nivel III · Refuerzo:** Imprescindible: recurso compartido con permisos por grupo y correo entre dos cuentas; docker-compose de partida.<br>**Nivel III · Ampliación:** SPF y DKIM explicados y cuotas de usuario. |
| **Actividad 4. Diagnóstico de incidencias de red y servicios.** Resolución de fallos preparados (cable, IP, puerta de enlace, DNS, permisos, correo) con informe razonado; contraste por parejas. | Aula de informática (parejas) | 4 sesiones | Packet Tracer, ficha de diagnóstico. | **Nivel II · Representación:** mapa de posibles causas.<br>**Nivel II · Convivencia:** roles de diagnosticador y verificador.<br>**Nivel III · Refuerzo:** Imprescindible: dos incidencias resueltas con el método por capas y la hoja de diagnóstico.<br>**Nivel III · Ampliación:** Crear incidencias para otro grupo. |

**Instrumentos de recogida de información para la valoración del progreso del alumnado:**

- Rúbrica de cada actividad (vinculada a los criterios de la SA) aplicada a los productos entregados en Aules.
- Registro de observación del desempeño durante las prácticas y comprobación individual (explicar o modificar el propio trabajo).
- Archivos de simulación y comprobación de servicios en funcionamiento.
- Informe de diagnóstico de incidencias.
- Modelo de registro: cuaderno digital del profesor (hoja de cálculo por criterio de evaluación y actividad) y calificaciones en Aules.

## Situación de aprendizaje 4: Programación de aplicaciones con Python y bases de datos

**Estado:** Prevista · **Periodo:** Marzo - mayo 2027 · **Sesiones:** 26

**Contexto:**

| Personal | Educativo | Social | Profesional |
| :--- | :--- | :--- | :--- |
| Desarrolla una aplicación útil para sí mismo o su entorno. | Consolida algoritmos, estructuras de datos, funciones y acceso a bases de datos. | Diseña software inclusivo y accesible y valora las implicaciones éticas de los datos. | Sigue un ciclo de desarrollo profesional: control de versiones, pruebas, documentación y mantenimiento. |

**Descripción / Justificación:**

Repaso y ampliación de Python (estructuras de datos, funciones, módulos, ficheros y objetos), acceso a bases de datos en red con SQL y desarrollo de una aplicación web sencilla con Flask y MariaDB: consulta y modificación de datos, pruebas, depuración, optimización y documentación. Se usa control de versiones y se permite apoyo de IA solo en las fases autorizadas, documentando las ayudas.

Producto: aplicación web funcional en un repositorio con documentación técnica y pruebas, y defensa individual.

**Relación con los retos del s. XXI y los ODS:**

ODS 4 y ODS 10: software accesible e inclusivo.

Reto del s. XXI: ética del dato, sesgos algorítmicos y uso responsable de la IA en programación.

**Competencias específicas y criterios de evaluación vinculados:**

- **CE1.** Analizar problemas de diferentes contextos y tipos y afrontar su resolución mediante el desarrollo de software, aplicando el pensamiento computacional.
- **CE4.** Aprovechar y utilizar de manera eficiente sistemas de información conectados en red para pequeños grupos de trabajo.
- **CE5.** Ejercer una ciudadanía digital crítica, responsable y solidaria frente a los principales retos de una sociedad digitalizada.
  - **1.1** Resolver problemas de creciente nivel de dificultad mediante los algoritmos y las estructuras de datos y paradigmas más adecuados, de manera autónoma. (of. 5.1.1)
  - **1.2** Programar de manera autónoma aplicaciones de creciente nivel de dificultad. (of. 5.1.2)
  - **1.3** Evaluar, optimizar y mantener las aplicaciones informáticas desarrolladas. (of. 5.1.3)
  - **4.4** Instalar, configurar y utilizar un servidor de bases de datos en red y herramientas de gestión en red.
  - **5.1** Integrar recursos digitales de manera autónoma y gestionar el entorno personal de aprendizaje para favorecer el aprendizaje permanente.
  - **5.2** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
  - **5.3** Gestionar situaciones de incertidumbre en el diseño y explotación de sistemas, redes y servicios y en el desarrollo del software, creando estructuras de trabajo colaborativo y asumiendo proactivamente responsabilidades.

**Saberes básicos:**

- **Bloque 1. Programación:** Representación de problemas mediante el modelado de la realidad; Abstracción, secuenciación, algorítmica. Detección y generalización de patrones; Sostenibilidad e inclusión como requisitos del diseño del software; Lenguajes de programación. Paradigmas de programación. Objetos y eventos; Lenguajes compilados e interpretados; Elementos de un programa: constantes y variables, tipos y estructuras de datos, operaciones, operadores y conversiones, expresiones, estructuras de control, funciones y procedimientos; Operaciones básicas con bases de datos: consultas, inserciones y modificación; Instalación y uso de entornos de desarrollo. Funcionalidades; Herramientas de depuración y validación de software; Optimización y mantenimiento de software; Documentación técnica asociada al desarrollo del software; Propiedad intelectual: tipos de derechos, duración, límites a los derechos de autoría y licencias de distribución y explotación; Comunidades de desarrollo de software libre.
- **Bloque 4. Servicios en red:** Instalación y configuración de un gestor de bases de datos en red; Uso y mantenimiento de bases de datos.

**Organización:**

| Secuenciación de actividades | Organización de los espacios | Distribución del tiempo | Recursos y materiales | Medidas de respuesta educativa para la inclusión |
| :--- | :--- | :--- | :--- | :--- |
| **Actividad 1. Python: estructuras de datos, funciones y ficheros.** Retos de dificultad creciente con listas, diccionarios, matrices, funciones y ficheros; pruebas y depuración. | Aula de informática (puesto individual) | 9 sesiones | VS Code, Python, repositorio Git. | **Nivel II · Representación:** trazas de estructuras de datos en tablas.<br>**Nivel III · Refuerzo:** Imprescindible: retos básicos con listas, funciones y ficheros; ejemplos resueltos análogos.<br>**Nivel III · Ampliación:** Retos avanzados con matrices y pruebas automatizadas. |
| **Actividad 2. Datos en red: SQL desde Python.** Base de datos en MariaDB en red, consultas, inserciones y modificaciones desde Python con consultas parametrizadas. | Aula de informática (puesto individual) | 5 sesiones | MariaDB (Docker), conector de Python, herramienta de gestión. | **Nivel III · Refuerzo:** Imprescindible: SELECT e INSERT con consultas parametrizadas; script base de conexión.<br>**Nivel III · Ampliación:** Transacciones y gestión de errores. |
| **Actividad 3. Aplicación web con Flask.** Rutas, plantillas, formularios y acceso a datos; pruebas de funcionamiento, optimización y documentación técnica; defensa individual (explicar, modificar un requisito y corregir un error). | Aula de informática (puesto individual) | 12 sesiones | Flask, HTML/CSS, MariaDB, Git, IA solo en fases autorizadas. | **Nivel II · TDAH:** hitos por funcionalidad.<br>**Nivel III · Refuerzo:** Imprescindible: dos rutas con plantilla y lectura de la base de datos; esqueleto del proyecto.<br>**Nivel III · Ampliación:** Autenticación, validación y despliegue en Docker. |

**Instrumentos de recogida de información para la valoración del progreso del alumnado:**

- Rúbrica de cada actividad (vinculada a los criterios de la SA) aplicada a los productos entregados en Aules.
- Registro de observación del desempeño durante las prácticas y comprobación individual (explicar o modificar el propio trabajo).
- Repositorio con historial de commits y pruebas.
- Defensa individual del código.
- Modelo de registro: cuaderno digital del profesor (hoja de cálculo por criterio de evaluación y actividad) y calificaciones en Aules.

## Situación de aprendizaje 5: Ciberseguridad y ética en la sociedad digital

**Estado:** Prevista · **Periodo:** Mayo 2027 · **Sesiones:** 10

**Contexto:**

| Personal | Educativo | Social | Profesional |
| :--- | :--- | :--- | :--- |
| Protege su identidad digital y sus datos con criptografía y buenas prácticas. | Integra la seguridad en todos los sistemas, redes y servicios trabajados. | Debate sobre la ética de la IA, el Big Data y la brecha digital. | Conoce certificados, firma digital y auditorías básicas de seguridad. |

**Descripción / Justificación:**

Cierre del curso: criptografía simétrica y asimétrica, certificados y firma digital, HTTPS y auditoría básica de los servicios desplegados durante el curso; privacidad, identidad y huella digital; debate argumentado sobre las implicaciones éticas del Big Data y la IA, los sesgos algorítmicos y el software libre; guía de seguridad para la ciudadanía.

Producto: informe de auditoría con medidas aplicadas, participación en el debate y guía de difusión.

**Relación con los retos del s. XXI y los ODS:**

ODS 16 (instituciones sólidas y protección de derechos) y ODS 10 (brecha digital).

Reto del s. XXI: ciberseguridad, privacidad y gobernanza ética de la IA.

**Competencias específicas y criterios de evaluación vinculados:**

- **CE5.** Ejercer una ciudadanía digital crítica, responsable y solidaria frente a los principales retos de una sociedad digitalizada.
  - **5.2** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
  - **5.4** Diseñar, utilizar y mantener estrategias de seguridad en dispositivos digitales, redes informáticas y servicios en red, salvaguardando los equipos y la información que contienen, valorando el bienestar personal y colectivo.

**Saberes básicos:**

- **Bloque 1. Programación:** Importancia de la computación en el desarrollo igualitario de la sociedad. Sesgos en los algoritmos; Implicaciones éticas del Big Data y la inteligencia artificial.
- **Bloque 3. Redes:** Seguridad en redes cableadas e inalámbricas. Cifrado y encriptación.
- **Bloque 4. Servicios en red:** Certificado y firma digital; Gestión de la identidad digital. La huella digital; Estrategias para una ciberconvivencia igualitaria, segura y saludable. Etiqueta digital; La privacidad en la red. La protección de los datos de carácter personal. Información y consentimiento.

**Organización:**

| Secuenciación de actividades | Organización de los espacios | Distribución del tiempo | Recursos y materiales | Medidas de respuesta educativa para la inclusión |
| :--- | :--- | :--- | :--- | :--- |
| **Actividad 1. Auditoría de seguridad: criptografía y protección de servicios.** Cifrado, claves, certificados (OpenSSL), HTTPS y revisión de seguridad de los despliegues propios. | Aula de informática (puesto individual) | 4 sesiones | OpenSSL, servicios del curso, lista de verificación. | **Nivel II · Representación:** infografías de cifrado simétrico/asimétrico.<br>**Nivel III · Refuerzo:** Imprescindible: generar un certificado y verificar HTTPS con la guía de comandos.<br>**Nivel III · Ampliación:** Análisis con herramientas de escaneo en el laboratorio y plan de mejora. |
| **Actividad 2. Debate: ética de la IA, Big Data y brecha digital.** Preparación con fuentes fiables (RGPD, Reglamento europeo de IA) y debate con roles. | Aula con disposición para debate | 3 sesiones | Artículos y textos legales. | **Nivel II · Dislexia/DEA:** textos breves con lectura apoyada.<br>**Nivel II · Convivencia:** turnos anticipados.<br>**Nivel III · Refuerzo:** Ficha de argumentos con fuentes y rol asignado con antelación.<br>**Nivel III · Ampliación:** Moderar el debate y redactar la síntesis final. |
| **Actividad 3. Guía de seguridad para la ciudadanía.** Documento o vídeo divulgativo sobre buenas prácticas de seguridad dirigido a otro público (alumnado de ESO, familias). | Aula de informática (puesto individual) | 3 sesiones | Herramientas de edición multimedia. | **Nivel II · Implicación:** elección del público y formato.<br>**Nivel III · Refuerzo:** Imprescindible: cinco buenas prácticas explicadas para un público concreto, con plantilla.<br>**Nivel III · Ampliación:** Versión en vídeo subtitulado. |

**Instrumentos de recogida de información para la valoración del progreso del alumnado:**

- Rúbrica de cada actividad (vinculada a los criterios de la SA) aplicada a los productos entregados en Aules.
- Registro de observación del desempeño durante las prácticas y comprobación individual (explicar o modificar el propio trabajo).
- Rúbrica de debate (argumentos, fuentes, respeto).
- Modelo de registro: cuaderno digital del profesor (hoja de cálculo por criterio de evaluación y actividad) y calificaciones en Aules.

## Matriz de criterios de evaluación y situaciones de aprendizaje

| Criterio | SA 1 | SA 2 | SA 3 | SA 4 | SA 5 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| 1.1 |  |  |  | ✓ |  |
| 1.2 |  | ✓ |  | ✓ |  |
| 1.3 |  |  |  | ✓ |  |
| 2.1 |  |  | ✓ |  |  |
| 2.2 | ✓ |  |  |  |  |
| 2.3 | ✓ | ✓ |  |  |  |
| 2.4 |  | ✓ |  |  |  |
| 3.1 |  |  | ✓ |  |  |
| 3.2 |  |  | ✓ |  |  |
| 3.3 |  |  | ✓ |  |  |
| 4.1 |  |  | ✓ |  |  |
| 4.2 | ✓ |  |  |  |  |
| 4.3 | ✓ |  |  |  |  |
| 4.4 |  | ✓ |  | ✓ |  |
| 4.5 |  |  | ✓ |  |  |
| 5.1 | ✓ |  |  | ✓ |  |
| 5.2 | ✓ |  | ✓ | ✓ | ✓ |
| 5.3 |  | ✓ |  | ✓ |  |
| 5.4 |  | ✓ |  |  | ✓ |
