---
layout: default
title: Actividad 3. Videojuego móvil en App Inventor.¡Persígueme!
description: Actividad 3 del Tema 2
---

# Actividad 3. Videojuego móvil en App Inventor: ¡Persígueme!

En la Actividad 1 creaste tu primer videojuego en el ordenador con **Scratch** (*El Laberinto de Mario*), y en la Actividad 2 aprendiste a moverte por **MIT App Inventor** diseñando tu *Guía y Traductor de Viaje*. Ahora vas a unir ambos mundos para programar un **videojuego arcade táctil para móvil**: **¡Persígueme!**

En este juego controlarás con el dedo a un **ratón** dentro de un tablero (`Lienzo`) para recoger todos los **quesos** que puedas mientras un **gato** te persigue sin descanso y cada vez más rápido.

```mermaid
flowchart LR
    T["Dedo sobre el Lienzo"] --> M["Mueve el Ratón"]
    R["Reloj cada 200 ms"] --> G["Gato apunta al Ratón"]
    M --> Q{"¿Toca el Queso?"}
    Q -- "Sí" --> P["+1 punto · Queso al azar · +Velocidad Gato"]
    M --> C{"¿Toca al Gato?"}
    G --> C
    C -- "Sí" --> F["Sonido final + Notificador Game Over"]
    F --> J["Botón Jugar de nuevo → Reiniciar"]
```

> ⏱️ **Duración orientativa:** 4–5 sesiones. Trabajo individual con pruebas cruzadas por parejas.
{: .alert .alert-info}

---

## 🌐 Paso previo: Carpeta, recursos base y acceso a MIT App Inventor

Antes de empezar a montar el juego, prepara tu espacio de trabajo siguiendo la [Guía rápida de MIT App Inventor](../introduccion-app-inventor):

1. Dentro de tu carpeta **`Documentos/PIARI/Tema 2`**, crea una carpeta nueva llamada **`Actividad 3`**.
2. Descarga desde **Aules** el paquete de recursos base facilitado por el profesor y descomprímelo dentro de tu carpeta `Actividad 3`. Comprueba que tienes estos **5 archivos**:
   - 🖼️ Imágenes: **`gato.png`**, **`rata.png`**, **`queso.png`**
   - 🔊 Sonidos: **`gato.mp3`**, **`final.mp3`**
3. Entra en [**https://code.appinventor.mit.edu/**](https://code.appinventor.mit.edu/) con tu **código de 4 palabras** (recuerda tenerlo anotado en `codigo_appinventor.txt`).
4. Crea un nuevo proyecto pulsando **`+ Nuevo proyecto`** (o **Proyectos → Comenzar un proyecto nuevo**) llamado **`Persigueme_Apellido`** (sin espacios ni tildes).

> ⚠️ **¡¡MUY IMPORTANTE: EXPORTA EL `.aia` EN CADA SESIÓN!!**
> Al finalizar cada clase, haz clic en **Proyectos → Exportar a mi ordenador el proyecto (`.aia`) seleccionado** y guárdalo en `Documentos/PIARI/Tema 2/Actividad 3`.
{: .alert .alert-error}

---

## 🧭 Recuerda antes de empezar: Coordenadas del `Lienzo` vs. Scratch

Aunque los bloques se parecen mucho a los de Scratch, el sistema de coordenadas de una pantalla móvil funciona de otra manera:

> 🧠 **¿Dónde está el punto $(0, 0)$ en App Inventor?**
> - En **Scratch** (Actividad 1), el $(0, 0)$ estaba en el **centro** de la pantalla y la $Y$ crecía hacia arriba.
> - En **App Inventor**, el $(0, 0)$ está en la **esquina superior izquierda** del `Lienzo`:
>   - La coordenada **$X$** crece hacia la **derecha** (de `0` hasta `Lienzo1.Ancho`).
>   - La coordenada **$Y$** crece **hacia abajo** (de `0` hasta `Lienzo1.Alto`).
> - Además, la posición $(X, Y)$ de un `SpriteImagen` marca su **esquina superior izquierda**, no su centro.
{: .alert .alert-info}

---

## 🎨 Parte 1: Montaje del escenario, sprites y sonidos (Diseñador)

### Paso 1.1: Sube los medios y configura `Screen1`

1. En el panel **Medios** (abajo a la derecha), pulsa **Subir archivo** y sube los 5 archivos descargados: `gato.png`, `rata.png`, `queso.png`, `gato.mp3` y `final.mp3`.
2. Selecciona **`Screen1`** en el panel *Componentes* y ajusta sus **Propiedades**:
   - **Título (*Title*):** `¡Persígueme!`
   - **OrientaciónDeLaPantalla (*ScreenOrientation*):** `Vertical` (*Portrait*)
   - **`Desplazable` (*Scrollable*):** **DESACTIVADO (`☐`)**

![Paneles de Componentes, Cambiar nombre, Medios y Propiedades en el Diseñador](../imagenes/appinventor_componentes_propiedades.png)
{: .img}

> ⚠️ **¿Por qué debe estar `Desplazable` desactivado?**
> Si dejas `Desplazable` activado, cuando arrastres el dedo por la pantalla para mover el ratón, el móvil intentará hacer *scroll* en toda la página en lugar de mover el personaje suavemente dentro del `Lienzo`.
{: .alert .alert-warning}

### Paso 1.2: Añade la barra superior, el `Lienzo`, los sprites y los componentes invisibles

Arrastra desde la **Paleta** al **Visor** y **renombra** cada componente exactamente así:

#### Componentes visibles (en la pantalla)

| Orden | Componente (Paleta → Categoría) | Nombre nuevo | Propiedades clave |
| :---: | :--- | :--- | :--- |
| 1 | `DisposiciónHorizontal` (**Disposición**) | **`DispMarcador`** | Ancho: `Ajustar al contenedor`, `DispVertical: Centro : 2` |
| 1a | `Etiqueta` *(dentro de `DispMarcador`)* | **`LblTextoPuntos`** | Texto: `Puntos: `, **Negrita**, TamañoDeLetra: `18` |
| 1b | `Etiqueta` *(dentro de `DispMarcador`)* | **`LblPuntos`** | Texto: `0`, **Negrita**, TamañoDeLetra: `20`, Ancho: `Ajustar al contenedor` |
| 1c | `Botón` *(dentro de `DispMarcador`)* | **`BtnReiniciar`** | Texto: `🔄 Reiniciar` |
| 2 | `Lienzo` (*Canvas* → **Dibujo y animación**) | **`Lienzo1`** | Ancho: `Ajustar al contenedor`, Alto: `Ajustar al contenedor`, ColorDeFondo suave (ej. crema o gris muy claro) |
| 2a | `SpriteImagen` *(arrastrar dentro de `Lienzo1`)* | **`SpriteGato`** | Foto: `gato.png`, Ancho: `60`, Alto: `60`, Velocidad: `4`, Intervalo: `40`, **`Rota` desactivado (`☐`)**, `X: 10`, `Y: 10` |
| 2b | `SpriteImagen` *(arrastrar dentro de `Lienzo1`)* | **`SpriteRaton`** | Foto: `rata.png`, Ancho: `50`, Alto: `50`, Velocidad: `0`, **`Rota` desactivado (`☐`)**, `X: 200`, `Y: 320` |
| 2c | `SpriteImagen` *(arrastrar dentro de `Lienzo1`)* | **`SpriteQueso`** | Foto: `queso.png`, Ancho: `45`, Alto: `45`, Velocidad: `0`, `X: 130`, `Y: 180` |

> 💡 **¿Para qué sirve desactivar `Rota` en `SpriteGato`?** Así el dibujo del gato se mueve en cualquier ángulo persiguiendo al ratón sin ponerse boca abajo cuando corre hacia la izquierda. Y al colocar al gato arriba a la izquierda `(10, 10)` y al ratón abajo `(200, 320)`, evitas morir en el primer segundo al abrir la app.
{: .alert .alert-tip}

#### Componentes no visibles (aparecen debajo del Visor)

| Componente (Paleta → Categoría) | Nombre nuevo | Propiedades clave |
| :--- | :--- | :--- |
| `Reloj` (*Clock* → **Sensores**) | **`RelojPersecucion`** | `IntervaloDelTemporizador: 200`, `TemporizadorHabilitado` activado (`☑`) |
| `Sonido` (*Sound* → **Medios**) | **`SonidoGato`** | `Origen: gato.mp3` |
| `Sonido` (*Sound* → **Medios**) | **`SonidoFinal`** | `Origen: final.mp3` |
| `Notificador` (*Notifier* → **Interfaz de usuario**) | **`NotificadorFin`** | *(Sin cambios necesarios)* |

---

## 🛠️ Parte 2: Programación guiada del juego base (Bloques)

Pasa a la vista **Bloques** y construye la lógica del videojuego en 4 pasos claros.

### Paso 2.1: Puntuación, colocación aleatoria del queso y reinicio (`Variables` y `Procedimientos`)

1. **Crea la variable de puntuación:**
   - En **Variables**, saca 🟧 `inicializar global puntos como` y conéctale el número 🔵 `0`.
2. **Crea el procedimiento `moverQuesoAlAzar`:**
   - En **Procedimientos**, crea 🟣 `como moverQuesoAlAzar ejecutar`.
   - Dentro, llama a 🟣 `llamar SpriteQueso.MoverA`:
     - En **`x`**: 🔵 `entero aleatorio entre (0) y (Lienzo1.Ancho - SpriteQueso.Ancho)`
     - En **`y`**: 🔵 `entero aleatorio entre (0) y (Lienzo1.Alto - SpriteQueso.Alto)`
   - *¿Por qué restamos el ancho y el alto del queso?* Porque la posición de un sprite se mide desde su esquina superior izquierda; si saliera justo en `Lienzo1.Ancho`, quedaría fuera de la pantalla.
3. **Crea el procedimiento `reiniciarPartida`:**
   - En **Procedimientos**, crea 🟣 `como reiniciarPartida ejecutar`.
   - Dentro, coloca en este orden:
     1. 🟧 `poner global puntos a` 🔵 `0`
     2. 🟩 `poner LblPuntos.Texto como` `"0"`
     3. 🟣 `llamar SpriteGato.MoverA` (`x: 10`, `y: 10`)
     4. 🟣 `llamar SpriteRaton.MoverA` (`x: Lienzo1.Ancho - SpriteRaton.Ancho - 10`, `y: Lienzo1.Alto - SpriteRaton.Alto - 10`)
     5. 🟣 `llamar moverQuesoAlAzar`
     6. 🟩 `poner SpriteGato.Velocidad como` 🔵 `4`
     7. 🟩 `poner RelojPersecucion.TemporizadorHabilitado como` 🟢 `cierto`

> ⚠️ **¡Aviso técnico importante!** No llames a `moverQuesoAlAzar` ni a `reiniciarPartida` dentro de `Screen1.Inicializar`. En el milisegundo en que se abre la pantalla, el `Lienzo1` todavía no se ha dibujado del todo y `Lienzo1.Ancho` puede devolver `0`. Por eso dejamos las posiciones de arranque ya colocadas en el Diseñador y usamos `reiniciarPartida` cuando el jugador pulsa **Reiniciar** o **Jugar de nuevo**.
{: .alert .alert-warning}

---

### Paso 2.2: Mover al ratón con el dedo (`Lienzo1.Arrastrado` y `Lienzo1.Tocado`)

Queremos que el ratón siga tu dedo por todo el tablero **solo mientras la partida esté activa**:

1. En **`Lienzo1`**, saca el evento 🟡 `cuando Lienzo1.Arrastrado (xInicial, yInicial, xPrevio, yPrevio, xActual, yActual, arrastradoSprite) ejecutar`.
2. Añade un condicional 🟠 `si <RelojPersecucion.TemporizadorHabilitado = cierto> entonces`.
3. Dentro del `entonces`, llama a 🟣 `llamar SpriteRaton.MoverA`:
   - **`x`**: 🔵 `tomar xActual - (SpriteRaton.Ancho / 2)`
   - **`y`**: 🔵 `tomar yActual - (SpriteRaton.Alto / 2)`
   *(Restamos la mitad del ancho y del alto para que el ratón quede centrado justo bajo la punta de tu dedo).*
4. **Extra muy útil:** Repite exactamente lo mismo con el evento 🟡 `cuando Lienzo1.Tocado (x, y, tocadoAlgúnSprite) ejecutar` usando `tomar x` y `tomar y`. Así también podrás mover al ratón dando toques rápidos en el móvil o **arrastrando y haciendo clic con el ratón del ordenador** al probar en **`Test in Web (BETA)`**.

---

### Paso 2.3: Persecución autónoma del gato (`Reloj`) y rebote en los bordes

El gato debe recalcular continuamente hacia dónde está el ratón y no quedarse atascado en las esquinas:

1. **Persecución con el reloj (cada 200 ms):**
   - Saca 🟡 `cuando RelojPersecucion.Temporizador ejecutar`.
   - Dentro, llama a 🟣 `llamar SpriteGato.ApuntarEnDirección`:
     - **`x`**: 🟩 `SpriteRaton.X`
     - **`y`**: 🟩 `SpriteRaton.Y`
2. **Rebote en los bordes del tablero:**
   - Saca 🟡 `cuando SpriteGato.TocarBorde (borde) ejecutar`.
   - Dentro, llama a 🟣 `llamar SpriteGato.Rebotar` con `borde`: `tomar borde`.

---

### Paso 2.4: Colisiones: comer queso, dificultad progresiva y fin de juego (`Notificador`)

Ahora programaremos qué pasa cuando **`SpriteRaton`** choca con otro objeto del tablero:

1. En **`SpriteRaton`**, saca el evento 🟡 `cuando SpriteRaton.EnColisiónCon (otro) ejecutar`.
2. **Si choca con el queso (`SpriteQueso`):**
   - Añade 🟠 `si <tomar otro = SpriteQueso> entonces`:
     1. 🟧 `poner global puntos a` → 🔵 `tomar global puntos + 1`
     2. 🟩 `poner LblPuntos.Texto como` → 🟧 `tomar global puntos`
     3. 🟣 `llamar moverQuesoAlAzar`
     4. **Dificultad progresiva:** 🟩 `poner SpriteGato.Velocidad como` → 🔵 `SpriteGato.Velocidad + 0.5` *(cada queso que comes vuelve al gato un poco más rápido)*.
     5. 🟣 `llamar SonidoGato.Reproducir` *(para avisarte con un maullido de que el gato se acelera)*.
3. **Si choca con el gato (`SpriteGato`):**
   - Añade otro condicional 🟠 `si <tomar otro = SpriteGato> entonces`:
     1. **Detener el juego:** 🟩 `poner RelojPersecucion.TemporizadorHabilitado como` 🟢 `falso` y 🟩 `poner SpriteGato.Velocidad como` 🔵 `0`.
     2. **Efecto final:** 🟣 `llamar SonidoFinal.Reproducir` *(y opcionalmente 🟣 `llamar SonidoFinal.Vibrar` con `300` milisegundos; recuerda que la vibración solo se nota en un móvil real, no en `Test in Web`)*.
     3. **Mostrar diálogo de fin de juego:** 🟣 `llamar NotificadorFin.MostrarDiálogoDeElección`:
        - `mensaje`: 🟣 `unir` `"¡El gato te ha atrapado! Puntuación final: "` y 🟧 `tomar global puntos`
        - `título`: `"GAME OVER"`
        - `textoBotón1`: `"Jugar de nuevo"`
        - `textoBotón2`: `"Cerrar"`
        - `cancelable`: 🟢 `falso`
4. **Botones de reinicio:**
   - En **`NotificadorFin`**, saca 🟡 `cuando NotificadorFin.DespuésDeElegir (elección) ejecutar`:
     - Si `tomar elección = "Jugar de nuevo"` → 🟣 `llamar reiniciarPartida`.
   - En **`BtnReiniciar`**, saca 🟡 `cuando BtnReiniciar.Clic ejecutar`:
     - 🟣 `llamar reiniciarPartida`.

---

### Paso 2.5: Prueba completa y copia `.aia`

Prueba tu juego directamente en el navegador con **`Conectar → Test in Web (BETA)`** (arrastrando o haciendo clic con el ratón sobre el `Lienzo`, y usando **`Conectar → Reiniciar conexión`** si algún cambio no se refresca) o en un dispositivo Android con *MIT AI2 Companion*. Comprueba que el ratón sigue tu control sin mover toda la pantalla, que el gato te persigue y acelera al comer quesos, y que al atraparte suena `final.mp3`, aparece el `Notificador` y el botón **Jugar de nuevo** reinicia limpiamente la partida.

Exporta tu copia `.aia` antes de empezar el reto individual.

---

## 🚀 Parte 3: Reto Individual (Amplía tu videojuego)

Cuando el juego base funcione perfectamente, completa **obligatoriamente las 3 misiones siguientes** para convertir el juego en una creación tuya:

### 🎨 Misión 1: Personalización visual y creativa (enlace con GIMP)
Elige **una** de estas dos formas de personalizar el aspecto del juego:

- **Opción A (Tus propios 3 personajes con GIMP):** Igual que hiciste en la Actividad 1, utiliza **GIMP** para recortar o diseñar **3 nuevos sprites con fondo transparente** (guardando sus archivos **`.xcf`** y **`.png`** en tu carpeta `Actividad 3`) y cambia la temática del juego: por ejemplo, *Policía – Ladrón – Diamante*, *Pac-Man – Fantasma – Fruta* o *Tiburón – Buzo – Tesoro*.
- **Opción B (Escenario propio y pausa):** Diseña en **GIMP** un **fondo de escenario personalizado** para `Lienzo1` (`.xcf` y `.png`, por ejemplo un suelo de cocina, una pista espacial o un prado), súbelo a `Lienzo1.ImagenDeFondo` y añade además un botón **`⏸️ Pausa / Reanudar`** en la barra superior que detenga temporalmente al gato y al reloj sin perder los puntos.

---

### ❤️ Misión 2: Sistema de 3 vidas o Récord de puntuación
Elige e implementa **una** de estas dos mecánicas clásicas de arcade:

- **Opción A (Sistema de 3 vidas):**
  1. Crea una variable global `vidas` (inicializada a `3`) y una etiqueta `LblVidas` visible en la barra superior (`❤️ Vidas: 3`).
  2. Cuando el gato atrape al ratón, resta `1` vida.
  3. **Muy importante:** Si todavía quedan vidas (`vidas > 0`), reproduce `SonidoGato` y **separa al gato y al ratón a esquinas opuestas** con `MoverA` para evitar perder las 3 vidas de golpe en el mismo choque.
  4. Solo cuando `vidas = 0`, detén el juego, reproduce `SonidoFinal` y muestra el `Notificador` de *GAME OVER*.
- **Opción B (Récord de puntuación):**
  1. Crea una variable global `record` (inicializada a `0`) y una etiqueta `LblRecord` en la barra superior (`🏆 Récord: 0`).
  2. Cada vez que `puntos > record`, actualiza `record` y su etiqueta.
  3. En el diálogo de *GAME OVER*, felicita al jugador si ha igualado o superado su mejor marca *(reto extra opcional: usa el componente **`TinyDB`** en Almacenamiento para que el récord se guarde incluso al cerrar la app)*.

---

### ⚡ Misión 3: Mecánica extra de jugabilidad (elige al menos una)

1. 🎚️ **Selector de dificultad (`Fácil`, `Normal`, `Difícil`)**: Añade 3 botones o un `Desplegable` que cambien la velocidad inicial del gato (`3`, `4.5` o `6`) y cuánto acelera cada vez que comes un queso.
2. 🌟 **Objeto bonus temporal**: Añade un cuarto `SpriteImagen` (por ejemplo, un queso dorado o una estrella) que empiece invisible (`Visible: falso`), aparezca en una posición aleatoria cada `5` puntos y al cogerlo sume **`+3` puntos** o **frene temporalmente al gato** reduciendo su velocidad.
3. 👾 **Segundo enemigo / obstáculo**: Añade otro sprite enemigo que comience oculto o quieto y empiece a moverse por el tablero cuando alcances `10` puntos.

---

## 🤝 Prueba por parejas, autoría y comparativa de entornos

### 1. Prueba cruzada por parejas
Trabajad por parejas intercambiando vuestros proyectos (sin modificar el código del compañero): asume alternativamente el papel de **autor/a** y **revisor/a**. Comprobad:
- ¿Se controla bien el ratón sin que se desplace la pantalla?
- ¿El gato rebota bien y aumenta la dificultad?
- ¿Funciona el reinicio tras el *Game Over* sin chocar instantáneamente?
- ¿Funcionan todas las ampliaciones del Reto Individual?

Anota en tu documento **una observación recibida** durante la prueba y **qué ajuste aplicaste** para mejorar tu juego.

### 2. Créditos, licencias y puente con Scratch (CE4.3)
En tu documento de entrega incluye:
- **Créditos y reutilización:** identifica qué recursos son tuyos (bloques, reto individual, gráficos o fondo editados en GIMP) y qué recursos son reutilizados (imágenes y sonidos base de clase o de bancos libres), indicando su origen/licencia.
- **Comparativa Scratch vs. App Inventor (4–6 líneas):** responde con tus palabras: *¿En qué se parece y en qué se diferencia programar un videojuego en Scratch (Actividad 1) frente a MIT App Inventor (Actividad 3)?* Piensa en las coordenadas, los controles (teclado frente a pantalla táctil), los eventos y el dispositivo donde se ejecuta.

> 🔮 **Puente hacia el Tema 3 (Inteligencia Artificial):** Fíjate en que tanto en *El Laberinto de Mario* como en *¡Persígueme!* **tú has escrito todas las reglas exactas** («si toca el color negro...», «apunta hacia X e Y cada 200 ms...»). En el próximo tema descubrirás qué ocurre cuando un problema no se puede resolver escribiendo reglas fijas y hace falta que la máquina aprenda a partir de ejemplos.
{: .alert .alert-info}

---

## 📤 Entrega en Aules

Debes enviar a través de la tarea correspondiente en Aules:

1. **El archivo de tu proyecto de App Inventor (`.aia`)**: En App Inventor haz clic en **Proyectos → Exportar a mi ordenador el proyecto (`.aia`) seleccionado** y nómbralo **`apellido_nombre_persigueme.aia`**.
2. **Solo si has creado sprites o fondo en GIMP (Misión 1):** un archivo **`.zip`** llamado **`graficos_apellido_nombre.zip`** con tus archivos editables **`.xcf`** y exportados **`.png`**.
3. **Dos capturas de pantalla** de tu proyecto en App Inventor con tu **nombre y apellidos rotulados**:
   - **`captura_disenador.png`**: vista del Diseñador mostrando el `Lienzo`, el marcador y los sprites.
   - **`captura_bloques.png`**: vista de Bloques donde se vean tus programas principales.
4. **Un breve documento de texto** (`explicacion.odt` o `.pdf`) explicando:
   - Tu **código de 4 palabras** de `code.appinventor.mit.edu`.
   - Cómo funciona el **algoritmo de persecución del gato** (`Reloj` + `ApuntarEnDirección`) y cómo has resuelto cada una de las **3 misiones del Reto Individual**.
   - El registro de la **prueba por parejas** (observación y mejora), los **créditos/licencias** y tu **comparativa entre Scratch y App Inventor**.

---

## 📊 Rúbrica – Actividad 3: ¡Persígueme! en App Inventor (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
|---|---|---|---|---|
| **Diseño del escenario (`Lienzo`), sprites y recursos multimedia** (máx. 2 puntos) | **0 puntos:** No monta el escenario ni los sprites básicos, o el tablero no es jugable. | **0,5 puntos:** Falta algún sprite, sonido o el marcador, `Desplazable` sigue activado impidiendo arrastrar bien, o los tamaños/posiciones provocan choque inmediato al empezar. | **1 punto:** Escenario funcional con `Lienzo`, los 3 sprites, marcador y sonidos cargados, aunque con algún fallo menor en propiedades (`Rota`, tamaños o nombres sin personalizar). | **2 puntos:** Escenario limpio y bien proporcionado con `Desplazable` desactivado, `Lienzo` ajustado, marcador ordenado, sprites con `Rota` desactivado y posiciones iniciales seguras, sonidos vinculados y componentes renombrados. |
| **Programación del juego base en App Inventor** (máx. 3 puntos) | **0 puntos:** El proyecto `.aia` no funciona, el ratón no responde o el gato no persigue. | **1 punto:** El ratón se mueve pero fallan la persecución periódica con `Reloj`, el rebote en bordes, el marcador de puntos o el diálogo de fin de partida. | **2 puntos:** El juego base es jugable (movimiento táctil, persecución, puntos y fin de juego), pero presenta algún fallo puntual en el queso aleatorio, el aumento de velocidad o el reinicio. | **3 puntos:** El juego base funciona de forma fluida y completa: movimiento táctil centrado, persecución con `Reloj`, rebote en bordes, queso aleatorio dentro de límites, velocidad progresiva, sonidos y reinicio limpio desde `Notificador` y botón. |
| **Reto Individual: personalización y ampliaciones** (máx. 3 puntos) | **0 puntos:** No implementa ninguna de las misiones del Reto Individual. | **1 punto:** Implementa parcialmente solo 1 misión, o las ampliaciones provocan errores graves en la partida. | **2 puntos:** Completa correctamente 2 de las 3 misiones obligatorias, o incluye las 3 con algún fallo menor en gráficos GIMP, sistema de vidas/récord o mecánica extra. | **3 puntos:** Supera las 3 misiones obligatorias con éxito: personalización gráfica cuidada (con `.xcf`/`.png` si usa GIMP), sistema de 3 vidas sin muerte instantánea o récord funcional, y al menos una mecánica extra de jugabilidad bien integrada. |
| **Entregables, pruebas por parejas y comparativa Scratch vs. App Inventor** (máx. 2 puntos) | **0 puntos:** Faltan entregables esenciales (`.aia`, capturas o explicación) o la entrega está vacía o ilegible. | **0,5 puntos:** Entrega incompleta, capturas sin rotular, sin `.zip` de gráficos si usó GIMP, o explicación muy pobre sin prueba por parejas ni comparativa con Scratch. | **1 punto:** Aporta los entregables solicitados, pero falta rotular alguna captura, algún archivo no sigue la nomenclatura o la comparativa Scratch vs. App Inventor, pruebas por parejas o créditos son superficiales. | **2 puntos:** Entrega completa y bien nombrada (`.aia`, `.zip` de GIMP si procede, `captura_disenador.png` y `captura_bloques.png` rotuladas, y `explicacion.odt` o `.pdf`) con código de 4 palabras, explicación técnica clara, prueba por parejas, créditos/licencias y comparativa razonada Scratch vs. App Inventor. |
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
