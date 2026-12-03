---
layout: default
title: Guía rápida de MIT App Inventor
description: Acceso sin cuenta, Diseñador, Bloques y prueba en móvil
---

# Guía rápida de MIT App Inventor

En las Actividades 2 y 3 de este tema vas a dar el salto de programar videojuegos en el ordenador (**Scratch**) a crear **aplicaciones reales para teléfono móvil y tablet Android** con **MIT App Inventor** (también creada por el MIT).

---

## 🌐 1. Cómo entrar sin cuenta de Google (`code.appinventor.mit.edu`)

Para que no necesites usar ninguna cuenta personal de Google ni registrarte con tu correo, utilizaremos el servidor anónimo oficial del MIT:

1. Abre el navegador y entra en [**https://code.appinventor.mit.edu/**](https://code.appinventor.mit.edu/).
2. Pulsa en **«Continue without an account»** (*Continuar sin una cuenta*).
3. La plataforma generará automáticamente un **código secreto de 4 palabras** (por ejemplo: `apple-river-cloud-stone`).
4. **Cópialo inmediatamente** en un archivo de texto llamado **`codigo_appinventor.txt`** dentro de tu carpeta **`Documentos/PIARI/Tema 2/`** (¡y guárdate también una copia en tu correo o en Aules si quieres tenerlo doble!).
5. Si te aparece la interfaz en inglés, ve a la barra superior derecha (selector **`🌐 Español`**) y cambia el idioma a **Español** (o **Valencià**, aunque en estas guías usaremos los nombres en español).

![Ventana con el código de 4 palabras en MIT App Inventor](./imagenes/appinventor_codigo_4_palabras.png)
{: .img}

> ⚠️ **¡¡MUY IMPORTANTE!!**
> El **código de 4 palabras** es la única llave para volver a abrir tus proyectos en la siguiente sesión. **Si pierdes el código, pierdes el acceso a tus proyectos en el servidor.**
{: .alert .alert-error}

---

## 💾 2. Rutina obligatoria al terminar cada sesión: exportar el `.aia`

Además de guardar tu código de 4 palabras, al finalizar **cada sesión de clase** debes descargar una copia de seguridad real de tu proyecto en tu carpeta de trabajo:

1. En el menú superior de App Inventor, haz clic en **Proyectos → Exportar a mi ordenador el proyecto (`.aia`) seleccionado** (también puedes usar el botón **`Export`** desde la lista de proyectos, donde además tienes el botón verde **`+ Nuevo proyecto`**).
2. Guarda el archivo `.aia` dentro de la carpeta de la actividad (`Documentos/PIARI/Tema 2/Actividad 2` o `Actividad 3`).
3. Si alguna vez falla tu código de 4 palabras o cambias de equipo, podrás recuperar todo el trabajo haciendo clic en **Proyectos → Importar proyecto (`.aia`) desde mi ordenador**.

![Barra superior de proyectos en MIT App Inventor: Nuevo proyecto, Exportar, Conectar y selector de idioma](./imagenes/appinventor_barra_proyectos.png)
{: .img}

> 💡 **Truco:** El archivo **`.aia`** es el código fuente editable de tu app (como el `.sb3` en Scratch) y es el archivo que entregarás en Aules.
{: .alert .alert-info}

---

## 🎨 3. Las dos vistas de App Inventor: Diseñador y Bloques

En la esquina superior derecha tienes dos botones para cambiar entre las dos zonas de trabajo:

### A) Vista de Diseñador (*¿Cómo se ve y qué piezas tiene la app?*)

Se divide en cinco paneles de izquierda a derecha:

1. **Paleta:** Lista de componentes agrupados por categorías (*Interfaz de usuario*, *Disposición*, *Medios*, *Dibujo y animación*, *Sensores*, *Conectividad*...). Arrastras desde aquí los elementos que necesitas.
2. **Visor:** La pantalla del móvil donde ves cómo queda tu interfaz.
   - **Componentes visibles:** Botones, etiquetas, imágenes, campos de texto, lienzos... Aparecen sobre la pantalla.
   - **Componentes no visibles:** `TextoAVoz`, `Traductor`, `Reloj`, `SensorDeAceleración`, `ActivityStarter`, `Sonido`, `Notificador`... Aparecen **debajo** de la pantalla porque trabajan «por detrás».
3. **Componentes:** El árbol con todos los elementos de tu pantalla. **Renombra siempre tus componentes** con nombres claros (por ejemplo, `BtnTraducir`, `LblPuntos`, `SpriteGato`) usando el botón **Cambiar nombre**: te ahorrará muchos errores al programar.
4. **Medios:** Zona inferior derecha donde subes tus fotos (`.png`, `.jpg`) y sonidos (`.mp3`).
5. **Propiedades:** Panel derecho para ajustar colores, tamaños, textos, alineaciones, imágenes o activar opciones como `Desplazable`.

![Vista de Diseñador en MIT App Inventor](./imagenes/appinventor_disenador.png)
{: .img}

### B) Vista de Bloques (*¿Cómo funciona la app?*)

Igual que en Scratch, encajas bloques de colores por categorías:

- **Bloques integrados (izquierda arriba):**
  - 🟡 **Control:** condicionales (`si ... entonces ... else`) y bucles.
  - 🟢 **Lógica:** `cierto`, `falso`, `=`, `y`, `o`.
  - 🔵 **Matemáticas:** números, operaciones (`+`, `-`, `*`, `/`) y `entero aleatorio entre ... y ...`.
  - 🩷 **Texto:** cadenas de texto (`"hola"`), `unir` textos y comprobar `¿está vacío?`.
  - 🩵 **Listas:** `construir una lista` y `tomar un elemento al azar de la lista`.
  - 🟧 **Variables:** `inicializar global ... como`, `tomar ...`, `poner ... a`.
  - 🟣 **Procedimientos:** agrupar varios bloques repetidos bajo un nombre propio para reutilizarlos.
- **Bloques de tus componentes (izquierda abajo):** Al hacer clic en un componente (`BtnEscuchar`, `SpriteGato`, `Reloj1`...), aparecen sus bloques:
  - 🟡 **Eventos (`cuando ...`):** se disparan al tocar un botón, agitar el móvil, cumplirse un tiempo o chocar dos sprites.
  - 🟣 **Métodos (`llamar ...`):** órdenes para ejecutar una acción (`Hablar`, `SolicitarTraducción`, `MoverA`, `Rebotar`).
  - 🟩 **Propiedades (`poner ...` / `...`):** leer o cambiar el texto, el color, la velocidad o la posición de un componente mientras la app está en marcha.

![Vista de Bloques en MIT App Inventor](./imagenes/appinventor_bloques.png)
{: .img}

---

## 📱 4. Cómo probar tu aplicación en tiempo real

![Menús Conectar, Generar y cambio entre Diseñador y Bloques](./imagenes/appinventor_barra_editor.png)
{: .img}

### Opción A: Directamente en el navegador con `Test in Web (BETA)` *(la más rápida en el aula)*

MIT App Inventor incluye un emulador web integrado que permite probar tu app en una ventana del propio navegador del ordenador, **sin necesidad de móvil ni de instalar `aiStarter`**:

1. En la barra superior, haz clic en **Conectar → Test in Web** (`BETA`).
2. Se abrirá una nueva ventana con la pantalla del móvil virtual y tu app funcionando; los cambios que hagas en el Diseñador o en Bloques se irán reflejando en directo.
3. Si en algún momento deja de responder o no actualiza un cambio, pulsa **Conectar → Reiniciar conexión** y vuelve a abrir **Test in Web**.

![Menú Conectar de MIT App Inventor con AI Companion y Test in Web (BETA)](./imagenes/appinventor_menu_conectar.png)
{: .img}

> ⚠️ **¿Qué funciona en `Test in Web (BETA)` y qué limitaciones tiene?**
> Como esta opción se ejecuta dentro del navegador del ordenador (y no en un teléfono Android real) y además está en fase **BETA**:
> - ✅ **Funciona bien:** toda la interfaz (`Botón`, `Etiqueta`, `Imagen`, `CampoDeTexto`, `Notificador`, disposiciones), variables, listas, condicionales, `Lienzo`, `SpriteImagen` (moviéndolos con el ratón), `Reloj` y sonidos (`Sonido`).
> - ⚠️ **Limitaciones en ordenador / BETA:** no puede detectar movimientos físicos como agitar el móvil (`SensorDeAceleración`), ni vibrar (`Vibrar`), ni abrir apps externas de Android con `ActivityStarter` (como Google Maps). Además, `TextoAVoz` y `Traductor` dependen del audio y navegador del equipo, y algún componente como `Desplegable` puede mostrar pequeñas diferencias visuales. Si algo falla en `Test in Web`, pruébalo en un móvil Android con **AI Companion**.
{: .alert .alert-warning}

### Opción B: En móvil o tablet Android (con *MIT AI2 Companion*)

Es la opción recomendada para la **prueba final real** y la única forma de comprobar sensores físicos (agitar el móvil), vibración o `ActivityStarter`:

1. Asegúrate de que el dispositivo Android está conectado a la **misma red Wi-Fi del aula** que indicó el profesor y tiene instalada la app gratuita **MIT AI2 Companion** (Google Play).
2. En el ordenador, haz clic en el menú superior **Conectar → AI Companion**. Aparecerá un **código QR** y un código de 6 letras.
3. Abre **MIT AI2 Companion** en el móvil/tablet, pulsa **«Scan QR code»** (o escribe el código de 6 letras y pulsa *Connect with code*).
4. En pocos segundos verás tu app funcionando en directo: cualquier cambio que hagas en el ordenador se actualizará al instante en la pantalla del dispositivo.

### Opción C: Emulador `aiStarter` e instalación permanente (`.apk`)

- Si en el equipo del aula está instalado el emulador clásico (**`aiStarter`**), también puedes usar **Conectar → Emulador**.
- Si quieres llevarte tu app instalada en un móvil Android sin depender de la Wi-Fi del aula, utiliza **Generar → Android App (`.apk`)** para descargar el instalador.

---

## 🔀 5. De Scratch a App Inventor: ¿qué cambia y qué se mantiene?

| Concepto | En Scratch (Actividad 1) | En MIT App Inventor (Actividades 2 y 3) |
| :--- | :--- | :--- |
| **Espacio de trabajo** | Un único **Escenario** ($480 \times 360$) con fondos | Pantallas (`Screen1`) con **Disposiciones**, botones o un **`Lienzo`** para dibujar y mover sprites |
| **Sistema de coordenadas** | El punto $(0, 0)$ está en el **centro**; la $Y$ sube hacia arriba | El punto $(0, 0)$ está en la **esquina superior izquierda**; la $Y$ **crece hacia abajo** |
| **Personajes / Elementos** | **Objetos (*Sprites*)** con disfraces | **Componentes** de interfaz y **`SpriteImagen`** dentro de un `Lienzo` |
| **Arranque del programa** | `al presionar bandera verde ⚑` | `cuando Screen1.Inicializar` (o eventos al pulsar botones / temporizadores) |
| **Archivo del proyecto** | `.sb3` | `.aia` (editable) y `.apk` (instalable en Android) |
