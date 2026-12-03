---
layout: default
title: Guía docente — Actividad 2 (Guía y Traductor de Viaje)
description: Documento de referencia para el profesorado (PIAR I · 2.º ESO)
---

# Guía docente — Actividad 2: Guía y Traductor de Viaje

> 🔒 **Documento interno de trabajo para el profesorado.**
> Esta página **no está enlazada** desde el índice del tema ni desde la página de la actividad para que el alumnado no tenga acceso directo a las soluciones completas `.aia` ni a las capturas de bloques.
{: .alert .alert-warning}

---

## 📦 1. Proyectos `.aia` listos para importar en App Inventor

Ambos archivos están validados e importan sin errores ni avisos en `https://code.appinventor.mit.edu/`:

- **Versión básica (Partes 1 y 2, sin reto):** [`GuiaViaje_Roma_Base.aia`](./GuiaViaje_Roma_Base.aia) *(20 componentes, 45 bloques)*.
- **Versión ampliada (app completa con las 3 misiones del reto):** [`GuiaViaje_Roma_Ampliada.aia`](./GuiaViaje_Roma_Ampliada.aia) *(27 componentes, 86 bloques)*.

> 💡 **Cómo probarlos al instante:** En `code.appinventor.mit.edu`, ve a **Proyectos → Importar proyecto (`.aia`) desde mi ordenador** y selecciona cualquiera de los dos archivos.
{: .alert .alert-info}

---

## 📅 2. Secuenciación recomendada y pruebas en `Test in Web (BETA)`

### Temporalización orientativa (3–4 sesiones)
- **Sesión 1:** Carpeta `Actividad 2`, acceso sin cuenta (`codigo_appinventor.txt`), elección de destino + descarga de foto libre (anotando autor/licencia) y montaje completo del **Diseñador** (Parte 1). Exportar `.aia`.
- **Sesión 2:** Programación de **Pasos 2.1 a 2.4** (`TextoAVoz`, `Traductor` con `Notificador`, `ActivityStarter` y `SensorDeAceleracion` + lista) y prueba en `Test in Web` / móvil. Exportar `.aia`.
- **Sesión 3:** **Reto Individual** (Misión 1 multilingüe, Misión 2 frases rápidas y Misión 3 Wikipedia o mini-galería). Exportar `.aia`.
- **Sesión 4:** Prueba cruzada por parejas, capturas rotuladas, documento con créditos/licencias y entrega en Aules.

### Resultados reales comprobados en `Test in Web (BETA)`
Probado en navegador de escritorio (`code2.appinventor.mit.edu`):

| Componente | ¿Funciona en `Test in Web`? | Observación práctica en el aula |
| :--- | :---: | :--- |
| **`Traductor1`** | ✅ **Sí** | Devuelve traducción real en 1–2 s (`es-en`, `es-fr`, `es-it`). |
| **`TextoAVoz1`** | ✅ **Sí** | Dispara `BeforeSpeaking` / `AfterSpeaking` usando la síntesis de voz del navegador/SO (el alumno necesita auriculares o altavoces). |
| **`Notificador1`** | ✅ **Sí** | `MostrarAlerta` muestra el aviso flotante oscuro correctamente cuando `TxtFrase` está vacío. |
| **`Desplegable` (`SelIdioma`)** | ✅ **Sí** | Funciona como selector desplegable nativo del navegador. |
| **`SensorDeAceleracion1`** | ⚠️ **Parcial** | No se puede agitar físicamente el PC; por eso es obligatorio tener `BtnDatoCurioso` llamando al mismo procedimiento `mostrarDatoCurioso`. |
| **`ActivityStarter1`** | ❌ **No** | En `Test in Web (BETA)` muestra en consola *"The ActivityStarter component has not been implemented"*. Hay que probar `📍 Ver en Maps` y `📖 Más info en Wikipedia` con **MIT AI2 Companion** en Android (o instalando el `.apk`). |

---

## 🧩 3. Guía de la App Base (`GuiaViaje_Roma_Base.aia`)

### 3.1. Árbol de componentes y configuración exacta en el Diseñador

#### `Screen1`
- `Título`: `Guía de Roma`
- `DispHorizontal`: `Centro : 3`
- `DispVertical`: `Arriba : 1`
- `ColorDeFondo`: `#F1F5F9` *(gris azulado muy claro)*
- `Desplazable`: **`☑` Activado**
- `AjusteDeTamaño` (*Sizing*): `Responsive`
- **Medios subidos:** `roma.jpg`

#### Componentes visibles (en orden vertical)

| Jerarquía | Tipo (Paleta) | Nombre | Propiedades clave |
| :--- | :--- | :--- | :--- |
| └─ `DispCabecera` | `DisposiciónVertical` | **`DispCabecera`** | Ancho: `Ajustar al contenedor` (`-2`), `DispHorizontal: Centro : 3`, `DispVertical: Centro : 2`, ColorDeFondo: `#1E3A8A` |
| &nbsp;&nbsp;&nbsp;&nbsp;├─ `LblTitulo` | `Etiqueta` | **`LblTitulo`** | Texto: `🏛️ ROMA`, Negrita: `☑`, TamañoDeLetra: `26`, ColorDeTexto: `#FFFFFF`, Ancho: `-2`, PosiciónTexto: `Centro : 1` |
| &nbsp;&nbsp;&nbsp;&nbsp;└─ `LblSubtitulo` | `Etiqueta` | **`LblSubtitulo`** | Texto: `Italia · La Ciudad Eterna`, Cursiva: `☑`, TamañoDeLetra: `13`, ColorDeTexto: `#FDE68A`, Ancho: `-2`, PosiciónTexto: `Centro : 1` |
| └─ `ImgDestino` | `Imagen` | **`ImgDestino`** | Foto: `roma.jpg`, Ancho: `90 %`, Alto: `190` px, `EscalarImagenAlAjustar`: `☑` |
| └─ `LblDescripcion` | `Etiqueta` | **`LblDescripcion`** | Texto: descripción de 3 líneas de Roma, TamañoDeLetra: `14`, ColorDeTexto: `#334155`, Ancho: `90 %` |
| └─ `DispBotonesAccion` | `DisposiciónHorizontal` | **`DispBotonesAccion`** | Ancho: `90 %`, `DispHorizontal: Centro : 3` |
| &nbsp;&nbsp;&nbsp;&nbsp;├─ `BtnEscuchar` | `Botón` | **`BtnEscuchar`** | Texto: `🔊 Escuchar`, Negrita: `☑`, Forma: `Redondeado`, ColorDeFondo: `#1D4ED8`, ColorDeTexto: `#FFFFFF`, Ancho: `48 %` |
| &nbsp;&nbsp;&nbsp;&nbsp;└─ `BtnMapa` | `Botón` | **`BtnMapa`** | Texto: `📍 Ver en Maps`, Negrita: `☑`, Forma: `Redondeado`, ColorDeFondo: `#0F766E`, ColorDeTexto: `#FFFFFF`, Ancho: `48 %` |
| └─ `LblTituloTraductor` | `Etiqueta` | **`LblTituloTraductor`** | Texto: `🌐 Traductor rápido (ES → EN)`, Negrita: `☑`, TamañoDeLetra: `16`, ColorDeTexto: `#1E293B`, Ancho: `90 %`, PosiciónTexto: `Centro : 1` |
| └─ `TxtFrase` | `CampoDeTexto` | **`TxtFrase`** | Pista: `Escribe una frase en español...`, Ancho: `90 %` |
| └─ `BtnTraducir` | `Botón` | **`BtnTraducir`** | Texto: `🗣️ Traducir al inglés`, Negrita: `☑`, Forma: `Redondeado`, ColorDeFondo: `#4338CA`, ColorDeTexto: `#FFFFFF`, Ancho: `90 %` |
| └─ `LblTraduccion` | `Etiqueta` | **`LblTraduccion`** | Texto: `(Aquí aparecerá la traducción)`, Negrita: `☑`, TamañoDeLetra: `16`, ColorDeTexto: `#1E3A8A`, Ancho: `90 %`, PosiciónTexto: `Centro : 1` |
| └─ `BtnDatoCurioso` | `Botón` | **`BtnDatoCurioso`** | Texto: `🎲 Dato curioso (o agita)`, Negrita: `☑`, Forma: `Redondeado`, ColorDeFondo: `#D97706`, ColorDeTexto: `#FFFFFF`, Ancho: `90 %` |
| └─ `LblDatoCurioso` | `Etiqueta` | **`LblDatoCurioso`** | Texto: `Pulsa o agita el móvil para descubrir una curiosidad de Roma.`, Cursiva: `☑`, TamañoDeLetra: `14`, ColorDeTexto: `#78350F`, Ancho: `90 %`, PosiciónTexto: `Centro : 1` |

#### Componentes no visibles (debajo del Visor)

| Nombre | Tipo (Categoría) | Propiedades iniciales |
| :--- | :--- | :--- |
| **`TextoAVoz1`** | `TextoAVoz` (*Medios*) | `Idioma: es` |
| **`Traductor1`** | `Traductor` (*Medios*) | *(Por defecto)* |
| **`ActivityStarter1`** | `ActivityStarter` (*Conectividad*) | *(Se configura en bloques)* |
| **`SensorDeAceleracion1`** | `SensorDeAceleración` (*Sensores*) | *(Sin tildes en el nombre interno)* |
| **`Notificador1`** | `Notificador` (*Interfaz de usuario*) | *(Por defecto)* |

![Vista del Diseñador de la App Base en MIT App Inventor](./imagenes_docente/disenador_base.png)
{: .img}

### 3.2. Bloques completos de la App Base

![Todos los bloques de GuiaViaje_Roma_Base en MIT App Inventor](./imagenes_docente/bloques_base.png)
{: .img}

#### Resumen rápido para explicar en pizarra
1. **`listaDatos` + `mostrarDatoCurioso`**: inicializa una lista de 4 textos; el procedimiento elige uno al azar, actualiza `LblDatoCurioso.Texto`, fija `TextoAVoz1.Idioma = "es"` y lo lee. Se llama tanto desde `SensorDeAceleracion1.Agitar` como desde `BtnDatoCurioso.Clic`.
2. **`BtnEscuchar.Clic`**: fija `TextoAVoz1.Idioma = "es"` y lee `LblDescripcion.Texto`.
3. **`BtnMapa.Clic`**: asigna `Acción = "android.intent.action.VIEW"` y `UriDelDato = "https://www.google.com/maps/search/?api=1&query=Coliseo+Roma+Italia"`, y ejecuta `IniciarActividad`.
4. **`BtnTraducir.Clic` + `Traductor1.TraducciónRecibida`**: si `está vacío(TxtFrase.Texto)` → `Notificador1.MostrarAlerta`; en `else` → `Traductor1.SolicitarTraducción("es-en", TxtFrase.Texto)`. Al llegar la respuesta, escribe `tomar traducción` en `LblTraduccion.Texto`, cambia `TextoAVoz1.Idioma = "en"` y la pronuncia.

### 3.3. Errores típicos del alumnado en el aula

| Síntoma en clase | Causa habitual | Solución rápida |
| :--- | :--- | :--- |
| No puede bajar para ver los últimos botones | Olvidó activar `Screen1.Desplazable` | Activar `Desplazable` en `Screen1`. |
| La traducción sale pero la voz suena con acento español | Dejó `TextoAVoz1.Idioma` en `"es"` o puso `"es-en"` en `TextoAVoz` | Recordar: `Traductor` usa `"es-en"` y `TextoAVoz` usa `"en"`. |
| La app no traduce y da error de parámetro | Escribió solo `"en"` o puso espacios en `"es - en"` | Debe ser exactamente `"es-en"`, sin espacios. |
| Al pulsar Maps en `Test in Web` sale error `Cannot find ActivityStarter1` | `Test in Web (BETA)` no implementa `ActivityStarter` | Probar ese botón en móvil/tablet con *AI Companion*. |

---

## 🚀 4. Guía de la App Ampliada / Reto Individual (`GuiaViaje_Roma_Ampliada.aia`)

### 4.1. Qué cambia respecto a la App Base

| Misión | Cambios en el Diseñador | Cambios en Bloques |
| :--- | :--- | :--- |
| **Misión 1: Multilingüe** | Cambiar `LblTituloTraductor.Texto` a `🌐 Traductor multilingüe` y `BtnTraducir.Texto` a `🗣️ Traducir y escuchar`. Añadir **`SelIdioma`** (`Desplegable`) encima de `TxtFrase` con `ElementosDesdeCadena`: `Inglés,Francés,Italiano`, `Selección`: `Inglés`, Ancho: `90 %`. | Variable `global idiomaVoz = "en"`. Nuevo procedimiento **`traducirFrase`** con control de campo vacío + `si / si no, si / else` sobre `SelIdioma.Selección` (fija `idiomaVoz` en `"en"`/`"fr"`/`"it"` y pide `"es-en"`/`"es-fr"`/`"es-it"`). `Traductor1.TraducciónRecibida` lee `tomar global idiomaVoz`. |
| **Misión 2: Frases rápidas** | Añadir `LblFrasesRapidas` (`💬 Frases rápidas (1 toque):`) y `DispFrasesRapidas` (`DisposiciónHorizontal`, 90 %) con **`BtnFraseEstacion`**, **`BtnFrasePrecio`** y **`BtnFraseCarta`** (Ancho `32 %` cada uno, fondo `#E2E8F0`). | Cada botón pone la frase completa en `TxtFrase.Texto` y llama a **`traducirFrase`**. |
| **Misión 3 (Opción A): Wikipedia** | Añadir **`BtnWikipedia`** debajo de `LblDatoCurioso` (`📖 Más info en Wikipedia`, Ancho `90 %`, fondo `#475569`, texto blanco). | `BtnWikipedia.Clic` configura `ActivityStarter1.Acción = "android.intent.action.VIEW"`, `UriDelDato = "https://es.wikipedia.org/wiki/Roma"` y llama a `IniciarActividad`. |

![Vista del Diseñador de la App Ampliada en MIT App Inventor](./imagenes_docente/disenador_ampliada.png)
{: .img}

### 4.2. Bloques visuales del Reto Individual

#### Misión 1 — Variable `idiomaVoz`, procedimiento `traducirFrase` y voz dinámica en `Traductor1`

![Bloques de la Misión 1: traductor multilingüe y voz sincronizada](./imagenes_docente/bloques_reto_multilingue.png)
{: .img}

#### Misiones 2 y 3 — Llamada desde `BtnTraducir`, los 3 botones de frases rápidas y `BtnWikipedia`

![Bloques de las Misiones 2 y 3: frases rápidas y botón Wikipedia](./imagenes_docente/bloques_reto_frases_wiki.png)
{: .img}

#### Vista panorámica completa del proyecto ampliado

![Vista panorámica completa de todos los bloques de GuiaViaje_Roma_Ampliada](./imagenes_docente/bloques_ampliada_completa.png)
{: .img}

### 4.3. Esquema de respaldo si algún alumno elige Misión 3 Opción B (Mini-galería de 1 botón)

Si un alumno prefiere hacer la **Mini-galería de 3 fotos** en vez de `BtnWikipedia`:
1. Sube 3 imágenes en Medios (ej. `roma1.jpg`, `roma2.jpg`, `roma3.jpg`) y añade un botón **`BtnSiguienteFoto`** (`🖼️ Siguiente foto →`).
2. Crea `inicializar global listaFotos como construir una lista ("roma1.jpg", "roma2.jpg", "roma3.jpg")` e `inicializar global indiceFoto como 1`.
3. En `cuando BtnSiguienteFoto.Clic`:
   - `poner global indiceFoto a (tomar global indiceFoto + 1)`
   - `si (tomar global indiceFoto > 3) entonces poner global indiceFoto a 1`
   - `poner ImgDestino.Foto como seleccionar elemento de la lista (lista: tomar global listaFotos, índice: tomar global indiceFoto)`
