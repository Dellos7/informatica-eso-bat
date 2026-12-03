---
layout: default
title: Actividad 2. Guía y Traductor de Viaje en App Inventor
description: Actividad 2 del Tema 2
---

# Actividad 2. Tu primera app móvil en App Inventor: Guía y Traductor de Viaje

En la Actividad 1 programaste un videojuego por bloques en el ordenador. Ahora vas a dar el salto a **MIT App Inventor** para diseñar y programar tu **primera aplicación móvil Android real**: una **Guía y Traductor de Viaje** sobre una ciudad o lugar que tú elijas (por ejemplo, Roma, Tokio, París, Londres o tu propia localidad).

Tu aplicación permitirá ver una ficha visual con cabecera elegante y foto del destino, escuchar su descripción en voz alta, **traducir frases en tiempo real** y escuchar su pronunciación, abrir la ubicación en **Google Maps** y descubrir un **dato curioso aleatorio al agitar el teléfono**.

```mermaid
flowchart LR
    U["Usuario en el móvil"] --> B1["Botón Escuchar"] --> T1["TextoAVoz lee la ficha"]
    U --> B2["Botón Traducir"] --> C1{"¿Texto vacío?"}
    C1 -- "Sí" --> N1["Notificador avisa"]
    C1 -- "No" --> TR["Traductor traduce y TextoAVoz pronuncia"]
    U --> B3["Botón Maps"] --> AS["ActivityStarter abre Google Maps"]
    U --> AG["Agitar móvil o Botón Dato"] --> LS["Lista de datos + TextoAVoz"]
```

> ⏱️ **Duración orientativa:** 3–4 sesiones. Trabajo individual con pruebas cruzadas por parejas.
{: .alert .alert-info}

---

## 🌐 Paso previo: Carpeta de trabajo y acceso a MIT App Inventor

Antes de diseñar la pantalla, prepara tu carpeta y abre el entorno siguiendo la [Guía rápida de MIT App Inventor](../introduccion-app-inventor):

1. Dentro de tu carpeta **`Documentos/PIARI/Tema 2`**, crea una carpeta nueva llamada **`Actividad 2`**.
2. Entra en [**https://code.appinventor.mit.edu/**](https://code.appinventor.mit.edu/) y pulsa **«Continue without an account»**.
3. **Anota tu código secreto de 4 palabras** dentro de un archivo de texto llamado **`codigo_appinventor.txt`** en tu carpeta `Actividad 2`.
4. Si la plataforma aparece en inglés, cámbiala a **Español** desde el selector superior derecho.
5. Pulsa el botón verde **`+ Nuevo proyecto`** (o **Proyectos → Comenzar un proyecto nuevo**) y llámalo **`GuiaViaje_Apellido`** (sin espacios ni tildes, por ejemplo `GuiaViaje_Garcia`).

![Ventana con el código de 4 palabras al entrar sin cuenta](../imagenes/appinventor_codigo_4_palabras.png)
{: .img}

> ⚠️ **¡¡MUY IMPORTANTE: CÓDIGO DE 4 PALABRAS Y COPIA `.aia`!!**
> Al acabar **cada sesión**, exporta una copia de seguridad en tu carpeta `Actividad 2` mediante **Proyectos → Exportar a mi ordenador el proyecto (`.aia`) seleccionado**. Sin el código de 4 palabras o el archivo `.aia`, perderás tu aplicación.
{: .alert .alert-error}

---

## 🎨 Parte 1: Elección del destino, imagen libre y diseño de pantalla (Diseñador)

### Paso 1.1: Prepara el contenido y una imagen libre de derechos

1. **Elige tu destino de viaje:** puede ser una ciudad famosa (Roma, Tokio, París, Londres...) o tu propia localidad.
2. **Busca 1 fotografía libre de derechos** en bancos gratuitos como [Wikimedia Commons](https://commons.wikimedia.org/), [Pixabay](https://pixabay.com/) o [Unsplash](https://unsplash.com/) (evita fotografías donde aparezcan personas reconocibles o datos privados).
3. Guarda la imagen en tu carpeta `Actividad 2` (por ejemplo `roma.jpg`) y **anota quién es su autor/a y qué licencia tiene** (la necesitarás al final para los créditos).
4. Redacta un borrador breve con:
   - Una **descripción turística** de 3 líneas sobre ese lugar.
   - **4 datos curiosos reales** y cortos sobre el destino.

### Paso 1.2: Configura `Screen1` y sube la foto

1. En la vista de **Diseñador**, selecciona **`Screen1`** en el panel *Componentes* y ajusta sus **Propiedades**:
   - **Título (*Title*):** `Guía de [Nombre de tu destino]`
   - **`DispHorizontal` (*AlignHorizontal*):** `Centro : 3`
   - **`Desplazable` (*Scrollable*):** **activado (`☑`)** *(imprescindible para que el usuario pueda deslizar la pantalla hacia abajo si no caben todos los elementos en móviles pequeños)*.
   - **ColorDeFondo (*BackgroundColor*):** un tono suave (por ejemplo `#F1F5F9` o gris muy claro).
2. En el panel **Medios** (abajo a la derecha), pulsa **Subir archivo** y sube tu imagen (por ejemplo `roma.jpg`).

![Paneles de Componentes, Cambiar nombre, Medios y Propiedades en el Diseñador](../imagenes/appinventor_componentes_propiedades.png)
{: .img}

### Paso 1.3: Añade y renombra los componentes de la app

Arrastra desde la **Paleta** al **Visor** los siguientes componentes en orden, **renombrándolos** en el panel *Componentes* con el botón **Cambiar nombre** *(sin usar tildes en los nombres internos para evitar problemas al compilar)*:

#### Componentes visibles (en la pantalla)

| Orden | Componente (Paleta → Categoría) | Nombre nuevo | Propiedades recomendadas |
| :---: | :--- | :--- | :--- |
| 1 | `DisposiciónVertical` (**Disposición**) | **`DispCabecera`** | Ancho: `Ajustar al contenedor`, `DispHorizontal: Centro : 3`, ColorDeFondo oscuro elegante (ej. azul `#1E3A8A`) |
| 1a | `Etiqueta` *(dentro de `DispCabecera`)* | **`LblTitulo`** | Texto: `🏛️ ROMA` (tu ciudad), **Negrita**, TamañoDeLetra: `26`, ColorDeTexto: Blanco, Ancho: `Ajustar al contenedor`, PosiciónTexto: `Centro : 1` |
| 1b | `Etiqueta` *(dentro de `DispCabecera`)* | **`LblSubtitulo`** | Texto: `Italia · La Ciudad Eterna`, *Cursiva*, TamañoDeLetra: `13`, ColorDeTexto: Amarillo claro (`#FDE68A`), Ancho: `Ajustar al contenedor`, PosiciónTexto: `Centro : 1` |
| 2 | `Imagen` (**Interfaz de usuario**) | **`ImgDestino`** | Foto: tu imagen (`roma.jpg`), Ancho: `90 %`, Alto: `190` px, `EscalarImagenAlAjustar` activado (`☑`) |
| 3 | `Etiqueta` (**Interfaz de usuario**) | **`LblDescripcion`** | Texto: tu descripción de 3 líneas, Ancho: `90 %`, TamañoDeLetra: `14` |
| 4 | `DisposiciónHorizontal` (**Disposición**) | **`DispBotonesAccion`** | Ancho: `Ajustar al contenedor`, `DispHorizontal: Centro : 3` |
| 4a | `Botón` *(dentro de `DispBotonesAccion`)* | **`BtnEscuchar`** | Texto: `🔊 Escuchar`, Ancho: `48 %`, Forma: `Redondeado`, ColorDeFondo azul (`#1D4ED8`), ColorDeTexto: Blanco |
| 4b | `Botón` *(dentro de `DispBotonesAccion`)* | **`BtnMapa`** | Texto: `📍 Ver en Maps`, Ancho: `48 %`, Forma: `Redondeado`, ColorDeFondo verde (`#0F766E`), ColorDeTexto: Blanco |
| 5 | `Etiqueta` (**Interfaz de usuario**) | **`LblTituloTraductor`** | Texto: `🌐 Traductor rápido (ES → EN)`, **Negrita**, TamañoDeLetra: `16`, PosiciónTexto: `Centro : 1` |
| 6 | `CampoDeTexto` (**Interfaz de usuario**) | **`TxtFrase`** | Pista (*Hint*): `Escribe una frase en español...`, Ancho: `90 %` |
| 7 | `Botón` (**Interfaz de usuario**) | **`BtnTraducir`** | Texto: `🗣️ Traducir al inglés`, Ancho: `90 %`, Forma: `Redondeado`, ColorDeFondo morado/índigo (`#4338CA`), ColorDeTexto: Blanco |
| 8 | `Etiqueta` (**Interfaz de usuario**) | **`LblTraduccion`** | Texto: `(Aquí aparecerá la traducción)`, Ancho: `90 %`, **Negrita**, TamañoDeLetra: `16`, ColorDeTexto azul oscuro (`#1E3A8A`), PosiciónTexto: `Centro : 1` |
| 9 | `Botón` (**Interfaz de usuario**) | **`BtnDatoCurioso`** | Texto: `🎲 Dato curioso (o agita)`, Ancho: `90 %`, Forma: `Redondeado`, ColorDeFondo ámbar (`#D97706`), ColorDeTexto: Blanco |
| 10 | `Etiqueta` (**Interfaz de usuario**) | **`LblDatoCurioso`** | Texto: `Pulsa o agita el móvil para descubrir una curiosidad de Roma.`, *Cursiva*, Ancho: `90 %`, PosiciónTexto: `Centro : 1` |

#### Componentes no visibles (aparecen debajo del Visor)

| Componente (Paleta → Categoría) | Nombre nuevo | Para qué sirve |
| :--- | :--- | :--- |
| `TextoAVoz` (*TextToSpeech* → **Medios**) | **`TextoAVoz1`** | Lee en voz alta textos en el idioma que le indiques |
| `Traductor` (*Translator* → **Medios**) | **`Traductor1`** | Traduce texto entre dos idiomas a través de internet |
| `ActivityStarter` (**Conectividad**) | **`ActivityStarter1`** | Abre otra aplicación externa del móvil (Google Maps o navegador) |
| `SensorDeAceleración` (*AccelerometerSensor* → **Sensores**) | **`SensorDeAceleracion1`** | Detecta cuándo el usuario agita el teléfono |
| `Notificador` (*Notifier* → **Interfaz de usuario**) | **`Notificador1`** | Muestra avisos emergentes cuando el usuario olvida escribir texto |

#### 👀 Así debe quedar tu diseño base al terminar la Parte 1

![Vista de cómo debe quedar el diseño base de tu app](./imagenes/paso1_diseno_base.png)
{: .img .img-450}

---

## 🛠️ Parte 2: Programación guiada de la app (Bloques)

Cambia a la vista **Bloques** (arriba a la derecha) y programa cada función paso a paso, comprobando el resultado según avanzas con **`Conectar → Test in Web (BETA)`** (o con *MIT AI2 Companion*).

### Paso 2.1: Escuchar la descripción del destino (`TextoAVoz`)

Queremos que, al pulsar **`BtnEscuchar`**, la app lea en español el texto de **`LblDescripcion`**:

1. En **`BtnEscuchar`**, saca el evento 🟡 `cuando BtnEscuchar.Clic ejecutar`.
2. Pon el idioma de voz con 🟩 `poner TextoAVoz1.Idioma como` `"es"`.
3. Debajo, llama a 🟣 `llamar TextoAVoz1.Hablar` con `mensaje`: 🟩 `LblDescripcion.Texto`.

---

### Paso 2.2: Traducir frases y controlar errores (`Traductor` + condicional + `Notificador`)

Queremos traducir la frase escrita en **`TxtFrase`** del español al inglés (`"es-en"`) y hacer que el móvil la pronuncie en inglés al recibir la respuesta. Si el usuario pulsa el botón sin haber escrito nada, avisaremos con el **`Notificador`**:

> 🧠 **¡Ojo al formato de idioma de cada componente!**
> - **`Traductor.SolicitarTraducción`** utiliza el formato **`origen-destino`** en el hueco **`lenguajeAlQueTraducir`**: por ejemplo **`"es-en"`** (español a inglés), **`"es-fr"`** (español a francés) o **`"es-it"`** (español a italiano).
> - **`TextoAVoz.Idioma`** utiliza un único código de dos letras: **`"es"`**, **`"en"`**, **`"fr"`**, **`"it"`**.
{: .alert .alert-info}

1. **Al pulsar `BtnTraducir`:**
   - Saca 🟡 `cuando BtnTraducir.Clic ejecutar`.
   - En la categoría **Control**, encaja el bloque condicional 🟡 `si ... entonces ... else ...` *(fíjate en la captura: en la interfaz en español la rama «si no» aparece escrita como `else`)*.
   - En la condición `si`, coloca el bloque 🩷 `¿está vacío?` (categoría *Texto*) conectado a 🟩 `TxtFrase.Texto`.
   - En la rama **`entonces`** (el cuadro estaba vacío): llama a 🟣 `Notificador1.MostrarAlerta` con `aviso`: `"Escribe primero una frase para traducir"`.
   - En la rama **`else`** (sí hay texto): llama a 🟣 `Traductor1.SolicitarTraducción`:
     - `lenguajeAlQueTraducir`: `"es-en"`
     - `TextoATraducir`: 🟩 `TxtFrase.Texto`

![Bloques condicionales en la categoría Control](../imagenes/appinventor_condicionales.png)
{: .img}

2. **Cuando llega la traducción desde internet:**
   - Saca el evento 🟡 `cuando Traductor1.TraducciónRecibida (códigoDeRespuesta, traducción) ejecutar`.
   - Muestra el texto traducido en la etiqueta con 🟩 `poner LblTraduccion.Texto como` `tomar traducción`.
   - Cambia la voz a inglés con 🟩 `poner TextoAVoz1.Idioma como` `"en"`.
   - Haz que la pronuncie con 🟣 `llamar TextoAVoz1.Hablar` (`mensaje`: `tomar traducción`).

#### 👀 Prueba este paso en `Test in Web`: aviso con caja vacía y traducción al inglés

![Aviso del Notificador al pulsar traducir con la caja vacía](./imagenes/paso2_aviso_vacio.png)
{: .img .img-450}

![Traducción al inglés funcionando en Test in Web](./imagenes/paso2_traductor_ingles.png)
{: .img .img-450}

---

### Paso 2.3: Abrir la ubicación del destino en Google Maps (`ActivityStarter`)

Para abrir una app externa desde App Inventor usamos **`ActivityStarter`**, indicándole **qué acción** queremos hacer y **qué dirección (`UriDelDato`)** debe abrir:

1. Saca el evento 🟡 `cuando BtnMapa.Clic ejecutar`.
2. Pon la propiedad 🟩 `poner ActivityStarter1.Acción como` `"android.intent.action.VIEW"`.
3. Pon la propiedad 🟩 `poner ActivityStarter1.UriDelDato como` `"https://www.google.com/maps/search/?api=1&query=Coliseo+Roma+Italia"` *(cambia el final por tu destino sustituyendo cada espacio por un símbolo `+`, por ejemplo `Valencia+España` o `Torre+Eiffel+Paris`)*.
4. Llama a 🟣 `llamar ActivityStarter1.IniciarActividad`.

> 💡 **¿Cómo probar `ActivityStarter` si estás usando `Test in Web (BETA)`?**
> La función **`ActivityStarter` aún no está implementada en `Test in Web (BETA)`**, por lo que en el navegador del ordenador este botón mostrará un error o no abrirá Maps. **Es completamente normal**: guarda tus bloques igual y pruébalo en un móvil o tablet Android con **`Conectar → AI Companion`**.
{: .alert .alert-warning}

---

### Paso 2.4: Dato curioso aleatorio al agitar el móvil (`SensorDeAceleracion1` + Lista + Procedimiento)

Los teléfonos móviles llevan dentro un **acelerómetro**: un sensor físico capaz de medir movimientos bruscos (es el mismo principio de sensores que veremos más adelante en Robótica). Vamos a usarlo para mostrar y leer un **dato curioso aleatorio**:

1. **Crea la lista con tus datos curiosos:**
   - En **Variables**, saca 🟧 `inicializar global listaDatos como` y conéctale el bloque 🩵 `construir una lista` (pulsa en la rueda dentada azul ⚙️ para añadir **4 elementos** y pega tus 4 curiosidades reales del destino).
2. **Crea un procedimiento reutilizable** *(así no repites código entre el botón y el sensor)*:
   - En **Procedimientos**, saca 🟣 `como mostrarDatoCurioso ejecutar`.
   - Dentro del procedimiento:
     1. 🟩 `poner LblDatoCurioso.Texto como` → 🩵 `toma un elemento al azar lista` → 🟧 `tomar global listaDatos`.
     2. 🟩 `poner TextoAVoz1.Idioma como` `"es"`.
     3. 🟣 `llamar TextoAVoz1.Hablar` con `mensaje`: 🟩 `LblDatoCurioso.Texto`.
3. **Conecta los dos activadores al procedimiento:**
   - En **`SensorDeAceleracion1`**, saca 🟡 `cuando SensorDeAceleracion1.Agitar ejecutar` y dentro llama a 🟣 `llamar mostrarDatoCurioso`.
   - En **`BtnDatoCurioso`**, saca 🟡 `cuando BtnDatoCurioso.Clic ejecutar` y dentro llama también a 🟣 `llamar mostrarDatoCurioso` *(imprescindible para probarlo con **`Test in Web (BETA)`**, donde no puedes agitar el ordenador)*.

#### 👀 Así se ve la app tras completar el Paso 2.4

![Dato curioso aleatorio mostrado en pantalla](./imagenes/paso3_dato_curioso.png)
{: .img .img-450}

---

### Paso 2.5: Prueba completa y copia de seguridad `.aia`

Comprueba tu app base en **`Conectar → Test in Web (BETA)`** (con auriculares/altavoces para escuchar `TextoAVoz`, usando `BtnDatoCurioso`) y, si dispones de dispositivo Android, verifica también en **`Conectar → AI Companion`** el agitado físico y `📍 Ver en Maps`.

Exporta una copia de seguridad mediante **Proyectos → Exportar a mi ordenador el proyecto (`.aia`) seleccionado** antes de pasar al Reto Individual.

---

## 🚀 Parte 3: Reto Individual (Amplía tu aplicación)

Una vez que la app base funcione perfectamente, completa **obligatoriamente las 3 misiones siguientes** para personalizarla y demostrar lo que sabes programar:

### 🌍 Misión 1: Traductor multilingüe con pronunciación inteligente
Añade **al menos dos idiomas más** a tu traductor (por ejemplo **Francés** e **Italiano**, para elegir entre **Inglés, Francés e Italiano**):

1. En el **Diseñador**, añade un componente **`Desplegable`** (*Spinner*) llamado **`SelIdioma`** justo encima de `TxtFrase`, con `Ancho: 90 %` y `ElementosDesdeCadena`: `Inglés,Francés,Italiano` (y `Selección`: `Inglés`). Cambia el título a `🌐 Traductor multilingüe`.
2. En **Bloques**:
   - Crea una variable global **`idiomaVoz`** inicializada a `"en"`.
   - Crea un procedimiento llamado **`traducirFrase`** que primero compruebe si `TxtFrase.Texto` está vacío (`Notificador1.MostrarAlerta`) y, en la rama `else`, use un condicional **`si ... entonces ... si no, si ... entonces ... else`** comprobando `SelIdioma.Selección`:
     - Si es `"Inglés"` → `global idiomaVoz = "en"` y `Traductor1.SolicitarTraducción` con `"es-en"`.
     - Si es `"Francés"` → `global idiomaVoz = "fr"` y `Traductor1.SolicitarTraducción` con `"es-fr"`.
     - En caso contrario (`else`, Italiano) → `global idiomaVoz = "it"` y `Traductor1.SolicitarTraducción` con `"es-it"`.
   - En `BtnTraducir.Clic`, simplemente llama a `traducirFrase`.
   - En `Traductor1.TraducciónRecibida`, usa 🟧 `tomar global idiomaVoz` dentro de `TextoAVoz1.Idioma` para que pronuncie siempre en el idioma correcto.

---

### 💬 Misión 2: Frases rápidas de supervivencia turística
Añade debajo de `LblTraduccion` una etiqueta **`LblFrasesRapidas`** (`💬 Frases rápidas (1 toque):`) y una **`DisposiciónHorizontal`** (**`DispFrasesRapidas`**) con **3 botones** (`Ancho: 32 %` cada uno):
- Por ejemplo: **`🚉 Estación`** (`BtnFraseEstacion`), **`💶 Precio`** (`BtnFrasePrecio`) y **`🍽️ Carta`** (`BtnFraseCarta`).
- Al pulsar cada botón:
  1. Coloca la frase completa en **`TxtFrase.Texto`** (por ejemplo `"¿Dónde está la estación de tren?"`).
  2. Llama directamente a **`traducirFrase`** para traducirla y pronunciarla en el idioma elegido con un solo toque.

---

### ✨ Misión 3: Una mejora propia (elige una opción)

1. 📖 **Botón «Más info en Wikipedia» (`ActivityStarter`)**: Añade un botón llamado **`BtnWikipedia`** debajo de `LblDatoCurioso` que utilice `ActivityStarter1` (`Acción`: `"android.intent.action.VIEW"`, `UriDelDato`: `"https://es.wikipedia.org/wiki/Roma"` — o la página de tu destino) para abrir más información turística.
2. 🖼️ **Mini-galería de 3 fotos (1 solo botón `Siguiente foto →`)**: Sube **3 fotografías libres** de tu destino (anotando también sus licencias), guárdalas en una lista global `listaFotos`, crea una variable `indiceFoto` inicializada a `1` y añade un botón **`BtnSiguienteFoto`** que sume `1` a `indiceFoto` (y si supera `3`, vuelva a `1` con un condicional) cambiando `ImgDestino.Foto` mediante `seleccionar elemento de la lista`.

#### 👀 Así queda tu aplicación terminada tras completar el Reto Individual

![Vista final de la app ampliada con selector de idiomas, frases rápidas y botón Wikipedia](./imagenes/paso4_reto_ampliado.png)
{: .img .img-450}

---

## 🤝 Prueba por parejas, autoría y reutilización

Trabajad por parejas para probar vuestras aplicaciones: cada persona conserva su proyecto individual y asume alternativamente los papeles de **autor/a** y **revisor/a**. Comprobad al menos estos 4 puntos en la app de tu compañero/a:
1. ¿Avisa el `Notificador` si intentas traducir con el campo vacío?
2. ¿Traduce y pronuncia correctamente en **todos** los idiomas del desplegable?
3. ¿Funcionan los 3 botones de frases rápidas con un solo toque y la mejora de la Misión 3?
4. ¿Cambia y lee el dato curioso al pulsar el botón (y al agitar si probáis con móvil Android)?

Anota en tu documento **una observación recibida** durante la prueba y **qué ajuste hiciste** para mejorarla.

En tu documento incluye también el apartado **«Créditos y reutilización»**: indica de dónde proceden las fotografías utilizadas, quién es su autor/a y qué licencia tienen (por ejemplo, *Pixabay Content License* o *CC BY-SA 4.0*), explicando brevemente qué te permite hacer esa licencia.

---

## 📤 Entrega en Aules

Debes enviar a través de la tarea correspondiente en Aules:

1. **El archivo de tu proyecto de App Inventor (`.aia`)**: En App Inventor ve a **Proyectos → Exportar a mi ordenador el proyecto (`.aia`) seleccionado** y nómbralo **`apellido_nombre_guia_viaje.aia`**.
2. **Dos capturas de pantalla** de tu proyecto en App Inventor con tu **nombre y apellidos rotulados** en una esquina (por ejemplo con GIMP o KolourPaint):
   - **`captura_disenador.png`**: vista del Diseñador mostrando la pantalla de tu app y los componentes renombrados.
   - **`captura_bloques.png`**: vista de Bloques donde se vean tus programas ordenados.
   - *(Opcional)*: una captura o vídeo corto de tu app funcionando en `Test in Web` o en el móvil.
3. **Un breve documento de texto** (`explicacion.odt` o `.pdf`) que incluya:
   - Tu **código de 4 palabras** de `code.appinventor.mit.edu`.
   - Una explicación breve de qué hace cada componente utilizado en la app (**`TextoAVoz`**, **`Traductor`**, **`ActivityStarter`**, **`Notificador`** y **`SensorDeAceleración`**).
   - Qué has programado en cada una de las **3 misiones del Reto Individual**.
   - El registro de la **prueba por parejas** (observación recibida y mejora aplicada) y el apartado de **Créditos y licencias**.

---

## 📊 Rúbrica – Actividad 2: Guía y Traductor de Viaje en App Inventor (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
|---|---|---|---|---|
| **Diseño de interfaz y organización de componentes** (máx. 2 puntos) | **0 puntos:** No presenta diseño funcional, faltan componentes esenciales o no se visualiza correctamente. | **0,5 puntos:** Pantalla desordenada o incompleta, sin `Desplazable` activado, sin renombrar componentes o con imagen de baja calidad/sin licencia libre. | **1 punto:** Interfaz clara con cabecera, foto y componentes necesarios, aunque con algún fallo menor de alineación, tamaños o nombres sin personalizar. | **2 puntos:** Interfaz limpia, equilibrada y legible con cabecera cuidada, disposiciones bien ajustadas, pantalla `Desplazable`, componentes correctamente renombrados e imagen libre de derechos bien integrada. |
| **Programación de funciones base (voz, traducción, mapas y sensor)** (máx. 3 puntos) | **0 puntos:** El proyecto `.aia` no funciona o no implementa la lógica básica de los botones. | **1 punto:** Solo funcionan 1 o 2 funciones base, falta el control de campo vacío con `Notificador` o el sensor de aceleración no responde. | **2 puntos:** Funcionan voz, traducción, mapas y dato curioso al agitar/pulsar, pero presenta algún fallo menor en idiomas de voz, URL de mapas o control de texto vacío. | **3 puntos:** Todas las funciones base operan sin errores: lectura en español, traducción con control de campo vacío mediante `Notificador`, pronunciación en idioma destino, apertura de Maps con `ActivityStarter` y dato curioso aleatorio con lista y `SensorDeAceleracion` mediante procedimiento. |
| **Reto Individual: ampliaciones y lógica propia** (máx. 3 puntos) | **0 puntos:** No implementa ninguna de las misiones del Reto Individual. | **1 punto:** Implementa parcialmente solo 1 misión, o el código añadido provoca errores en la traducción o en la interfaz. | **2 puntos:** Completa correctamente 2 de las 3 misiones obligatorias, o incluye las 3 con algún fallo menor en la sincronización de idioma/voz, frases rápidas o mejora elegida. | **3 puntos:** Supera las 3 misiones obligatorias con éxito: traductor multilingüe con pronunciación sincronizada mediante variable y condicionales, 3 frases rápidas de viaje funcionales con un toque y la mejora elegida (Wikipedia o mini-galería) completa y bien integrada. |
| **Entregables, pruebas por parejas, autoría y reflexión** (máx. 2 puntos) | **0 puntos:** Faltan entregables esenciales (`.aia`, capturas o explicación) o la entrega está vacía o ilegible. | **0,5 puntos:** Entrega incompleta, capturas sin rotular, sin código de 4 palabras o explicación muy pobre que omite las pruebas por parejas o los créditos de las imágenes. | **1 punto:** Aporta los entregables solicitados, pero falta rotular alguna captura, algún archivo no sigue la nomenclatura o la explicación de componentes, pruebas por parejas o licencias es superficial. | **2 puntos:** Entrega completa y bien nombrada (`.aia`, `captura_disenador.png` y `captura_bloques.png` rotuladas, y `explicacion.odt` o `.pdf`) con código de 4 palabras, explicación clara de componentes y misiones, registro de prueba por parejas y créditos con autoría y licencias. |
| **Entrega en plazo** (máx. 0 puntos) | **-2 puntos:** No entrega o realiza una entrega vacía o fuera de plazo sin justificación. | **-1,5 puntos:** Entrega con retraso importante de más de dos días. | **-1 punto:** Entrega con pequeño retraso (hasta 2 días). | **0 puntos:** Entrega puntual dentro del plazo establecido. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert .alert-error}

---

## 📌 Criterios de evaluación asociados

- **CE2.1**: Analizar problemas elementales significativos para el alumnado, mediante la abstracción y modelización de la realidad.
- **CE2.3**: Resolver de forma guiada problemas elementales utilizando los algoritmos y las estructuras de datos necesarias.
- **CE2.4**: Programar aplicaciones sencillas de forma guiada para resolver problemas elementales.
- **CE2.5**: Describir y valorar los derechos de autoría y las licencias de uso y explotación de obras y aplicaciones digitales.
- **CE4.1**: Participar activamente en el diseño y desarrollo de soluciones digitales colaborativas y creativas.
- **CE4.3**: Describir y valorar la adecuación de las tecnologías, entornos de desarrollo, dispositivos y componentes para resolver los retos planteados.
- **CE4.4**: Resolver problemas técnicos sencillos surgidos en el análisis, desarrollo y uso de software, reformulando el procedimiento utilizado en caso necesario.
