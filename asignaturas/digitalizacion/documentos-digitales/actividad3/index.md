---
layout: default
title: Actividad 3. Automatización de documentos con Combinación de Correspondencia
description: Tema 2 - Documentos digitales
---

> 🛑 **PENDIENTE DE REVISAR**: Continuar revisando desde paso 5
{: .alert-error}

# 🎪 Actividad 3 – Automatización de documentos: Pases Oficiales de Festival con Combinación de Correspondencia (Writer + Calc)

## Objetivo
Aprender a automatizar la creación masiva de documentos personalizados combinando la potencia de estructuración y gestión de datos de **LibreOffice Calc** con el diseño y maquetación avanzada de **LibreOffice Writer**. A través de esta actividad, actuarás como el equipo técnico de acreditaciones del festival de música **«Mediterrani Sound Fest 2027»**, crearás la base de datos de asistentes con diferentes perfiles de compra, registrarás la fuente de datos, diseñarás una **plantilla de entrada/pase digital nominativo**, insertarás **campos de combinación dinámicos**, aplicarás **lógica condicional (control legal de menores de edad y ventajas exclusivas VIP)** y generarás el lote final de entradas personalizadas en formato PDF listas para su emisión.

---

## Pasos de la actividad

> ⚠️ **¡Atención!** Trabaja de forma organizada. Guarda todos los archivos generados dentro de tu carpeta personal del curso: `Digitalizacion_4ESO/Tema_2/Actividad_3/`.
{: .alert-warning}

> ℹ️ **Idioma de los menús:** En los ordenadores del aula LibreOffice Calc y LibreOffice Writer suelen aparecer en catalán. A lo largo de esta actividad verás cada opción en **castellano** seguida de su nombre en **catalán** entre paréntesis, por ejemplo: *Ver -> Orígenes de datos* (*Visualitza -> Fonts de dades*).
{: .alert-info}

### 1. Preparación del Origen de Datos en LibreOffice Calc
Para que una combinación de correspondencia funcione a la perfección, la hoja de cálculo debe estar rigurosamente organizada: cada columna representa un **campo** (con su nombre en la fila 1) y cada fila posterior representa un **registro único de asistente** (sin celdas combinadas ni filas intermedias en blanco).

1. Abre **LibreOffice Calc** y guarda (*Archivo -> Guardar* / *Fitxer -> Desa*) el archivo con el nombre `asistentes_festival.ods` en tu carpeta de la actividad.
2. Renombra la primera pestaña como **`Asistentes`** (doble clic sobre la pestaña inferior «Hoja1» / *«Full1»*).

![Renombrar la pestaña Full1 a Asistentes en LibreOffice Calc](./guia_pestanas_hoja.png)
{: .img}

3. **Cabecera de campos (`A1:J1`):**
   * Escribe en la primera fila los siguientes nombres de columna:
     `ID_Entrada`, `Tratamiento`, `Nombre`, `Apellidos`, `DNI`, `Ciudad_Origen`, `Tipo_Entrada`, `Precio_Pagado`, `Zona_Acceso`, `Menor_Edad`.
   * *Formato de la cabecera:* Aplica color de fondo azul oscuro (*Color de fons*), texto blanco (*Color de la lletra*) en negrita (*Negreta*), alineación centrada horizontal (*Centra horitzontalment*) y vertical (*Centra verticalment*) y añade bordes (*Vores*) ![Icono Bordes](./icono_bordes.png){: .no-border style="height: 1.25em; vertical-align: middle;"} a la cabecera.
{:start="3"}

4. **Serie de identificadores (`A2:A11`):**
   * Escribe en `A2`: `MSF-2027-P001` y arrastra el tirador de autorrelleno hacia abajo hasta `A11` para generar los códigos (`MSF-2027-P001` a `MSF-2027-P010`).
{:start="4"}
5. **Introducción de los 10 registros de asistentes (`Filas 2 a 11`):**
   * Rellena las filas con **10 asistentes distintos** (hombres y mujeres, combinando varias ciudades de origen). Puedes utilizar ChatGPT u otra IA para generar estos datos:
     - `Tratamiento`: Asigna `D.` o `Dña.` según corresponda.
     - `Nombre` y `Apellidos`: Nombres realistas.
     - `DNI`: Formato de 8 dígitos y letra (ej. `48712345X`).
     - `Ciudad_Origen`: Combina ciudades como *Valencia, Alicante, Castellón, Madrid, Barcelona, etc.*
     - `Tipo_Entrada`: Debe haber variedad: asigna al menos 4 asistentes con `General`, 3 con `Front Stage` y 3 con `VIP Backstage`.
     - `Precio_Pagado`: Asigna `60,00 €` para General, `95,00 €` para Front Stage y `145,00 €` para VIP Backstage. Aplica formato **Moneda (€)** (*Formata com a moneda*) ![Icono Moneda](./icono_moneda.png){: .no-border style="height: 1.25em; vertical-align: middle;"} a toda la columna `H2:H11`.
     - `Zona_Acceso`: Asigna `Pista B` (para General), `Pista A - Zona Delantera` (para Front Stage) o `Terraza VIP y Escenario` (para VIP Backstage).
     - `Menor_Edad`: Asigna el valor `Sí` a 4 de los asistentes y `No` a los otros 6 (para que podamos comprobar más adelante la lógica condicional de menores).
{:start="5"}
6. **Ajuste y guardado:**
   * Aplica bordes completos (*Vores*) ![Icono Bordes](./icono_bordes.png){: .no-border style="height: 1.25em; vertical-align: middle;"} a toda la tabla (`A1:J11`) y ajusta el ancho de las columnas (*Formato -> Columnas -> Anchura óptima...* / *Format -> Columnes -> Amplada òptima...*).
   * Guarda (*Archivo -> Guardar* / *Fitxer -> Desa*) el archivo `asistentes_festival.ods` y **ciérralo en Calc** (es fundamental cerrar Calc para que Writer pueda conectarse al archivo sin bloqueos de lectura).
{:start="6"}

![Botones de formato, alineación, moneda y bordes en LibreOffice Calc](./guia_formato_celdas.png)
{: .img}

**Ejemplo de resultado esperado (Origen de datos en Calc):**
{: .centrado}

![Ejemplo Ejercicio 1](./captura_ejercicio1_calc_real.png)
{: .img}

> **Importante**: Sube a Aules el archivo con el **ejercicio 1 finalizado**: `actividad3_calc_tuapellido_tunombre.ods`
{: .alert-success}

---

### 2. Conexión y Registro de la Fuente de Datos en LibreOffice
Para que LibreOffice Writer pueda leer las columnas de nuestra hoja de Calc como campos dinámicos, debemos registrar el archivo como fuente de datos en el sistema.

1. Abre **LibreOffice Writer** con un documento nuevo en blanco.
2. Pulsa `Ctrl + Mayús + F4` (o ve al menú superior: *Ver -> Orígenes de datos* / *Visualitza -> Fonts de dades*) ![Icono Orígenes de datos](./icono_fuentes_datos.png){: .no-border style="height: 1.25em; vertical-align: middle;"}. Aparecerá un panel en la parte superior con las bases de datos registradas.
3. Para registrar tu hoja de cálculo como base de datos:
   * Ve al menú superior: *Editar -> Cambiar base de datos...* (*Edita -> Canvia la base de dades...*).
   * Haz clic en el botón **Examinar...** (*Navega...*) y selecciona tu archivo `asistentes_festival.ods`. LibreOffice la registrará automáticamente en *Bases de datos disponibles* con el mismo nombre que tenga el archivo (`asistentes_festival`).
   * Despliega **`asistentes_festival`** en la lista de la derecha, selecciona la tabla **`Asistentes`** y pulsa **Definir** (*Defineix*) (y después **Cerrar** / *Tanca*).

![Ventana Cambiar bases de datos en LibreOffice Writer](./guia_cambiar_bd.png)
{: .img .img-450}

**Ventana «Cambiar bases de datos» con `asistentes_festival -> Asistentes` seleccionada antes de pulsar Definir**
{: .centrado}

4. Vuelve al panel superior de orígenes de datos (`Ctrl + Mayús + F4` / *Visualitza -> Fonts de dades*), despliega el árbol de la izquierda: **`asistentes_festival -> Tablas -> Asistentes`** (*`asistentes_festival -> Taules -> Asistentes`*).
{:start="4"}
5. Comprueba que en la cuadrícula superior aparecen perfectamente tus 10 asistentes con todas sus columnas.
{:start="5"}

**Ejemplo de resultado esperado (Panel de Orígenes de Datos en Writer):**
{: .centrado}

![Ejemplo Ejercicio 2](./captura_ejercicio2_writer_real.png)
{: .img}

> **Importante**: Sube a Aules el documento con la conexión preparada: `actividad3_writer_tuapellido_tunombre_ej2.odt`
{: .alert-success}

---

### 3. Diseño y Maquetación de la Plantilla de Entrada en Writer
Diseñaremos una entrada / pase oficial con estilo moderno, limpio y profesional aplicando los conocimientos de formato y maquetación de la Actividad 1.

1. **Configuración de página:**
   * Márgenes: Superior e inferior `1,5 cm`, izquierdo y derecho `2,0 cm` (*Formato -> Estilo de página... -> pestaña Página* / *Format -> Estil de pàgina... -> pestaña Pàgina*).
2. **Cabecera gráfica y Banner del Festival:**
   * Inserta un encabezado corporativo:
     - Título principal: **«🎉 MEDITERRANI SOUND FEST 2027 🎉»** (fuente *Liberation Sans*, 22 pt, negrita / *Negreta*, color Azul oscuro / Morado festival).
     - Subtítulo: *«Pase Digital Nominativo Oficial – 10 al 12 de Julio de 2027 – Recinto de Conciertos de la Comunitat Valenciana»* (fuente *Liberation Sans*, 11 pt, negrita y cursiva / *Negreta i cursiva*, color Gris oscuro y alineación centrada / *Centra*).
     - **Línea divisoria inferior (borde de párrafo):** antes de poner el borde, pulsa `Intro` un par de veces al final del subtítulo (para dejar líneas vacías sin borde donde seguir escribiendo debajo). Después, vuelve a colocar el cursor sobre el párrafo del subtítulo y ve a *Formato -> Párrafo... -> pestaña Bordes* (*Format -> Paràgraf... -> pestaña Vores*). En **Disposición de líneas** (*Disposició de les línies*) haz clic en la línea **inferior** del recuadro *Definido por el usuario* (*Definit per l'usuari*), configura **Anchura** (*Amplada*) en `1,50 pt`, **Color** en azul oscuro, añade una separación inferior (*Espaiat -> A baix*) de `0,20 cm` para que no quede pegada al texto y pulsa **Aceptar** (*D'acord*). *(Así la línea divisoria quedará fija debajo del subtítulo y no se arrastrará hacia abajo al seguir escribiendo).*
3. **Bloque de Localizador y Código de Barras Dinámico de Control de Accesos:**
   * **Instala la fuente tipográfica del código de barras** (sin permisos de administrador): descarga **[`LibreBarcode39Text-Regular.ttf`](./LibreBarcode39Text-Regular.ttf)**, haz doble clic sobre el archivo descargado en tu explorador y pulsa **Instalar -> Personal** (*Instal·la -> Personal*) en LliureX (o **Instalar** / *Instal·la* en Windows). Después, guarda tu documento, cierra LibreOffice Writer y vuelve a abrirlo para que aparezca la fuente **`Libre Barcode 39 Text`**.
   * Escribe el texto identificativo del pase (fuente *Liberation Sans*, `11 pt`, alineación izquierda / *Alinea a l'esquerra*, con las etiquetas en **negrita** / *Negreta*, y el campo posterior en texto normal negro):
     - **`Identificador de Pase:`** *(aquí irá el campo del ID en el Paso 4)*
     - **`Fecha de Emisión:`** *(inserta un campo dinámico: Insertar -> Campo -> Fecha / Insereix -> Camp -> Data)* ![Icono Insertar campo](./icono_insertar_campo.png){: .no-border style="height: 1.25em; vertical-align: middle;"}
   * Reserva debajo una línea vacía centrada (o alineada a la derecha) donde colocaremos el **código de barras dinámico único** de cada asistente en el siguiente paso.
4. **Caja / Tabla de Información de Acceso:**
   * Inserta una tabla de **2 columnas y 4 filas** (*Tabla -> Insertar tabla...* / *Taula -> Insereix una taula...*) ![Icono Tabla](./icono_tabla.png){: .no-border style="height: 1.25em; vertical-align: middle;"} con fondo suave y bordes corporativos:
     - Fila 1: `Titular de la entrada:` | *(espacio para tratamiento, nombre, apellidos y DNI)*
     - Fila 2: `Modalidad de pase:` | *(espacio para tipo de entrada)*
     - Fila 3: `Zona y Puerta de acceso:` | *(espacio para zona y puerta)*
     - Fila 4: `Importe total abonado:` | *(espacio para precio)*
   * **Alineación, bordes ligeros, relleno y fondo de la tabla:** selecciona toda la tabla y haz clic derecho -> *Propiedades de la tabla...* (*Propietats de la taula...*):
     - En **Flujo del texto** (*Flux del text*): aplica **Alineación vertical: Centrado** (*Alineació vertical: Centrat*) en todas las celdas.
     - En **Bordes** (*Vores*): aplica todos los bordes con una línea ligera de **Anchura** (*Amplada*) `0,50 pt` y **Color** gris claro o azul grisáceo suave; en **Relleno** (*Espaiat* / *Separació del contingut*), marca **Sincronizar** (*Sincronitza*) y escribe `0,25 cm` para dejar espacio alrededor del texto dentro de cada celda.
     - En **Fondo** (*Fons*): selecciona **únicamente la primera columna**, aplícale un **color de fondo gris claro** (dejando la **segunda columna en blanco / sin color**) y pon en **negrita** (*Negreta*) los textos de esa primera columna.

5. **Pie con Cláusulas de Seguridad y Aforo:**
   * Activa el **Pie de página** (*Insertar -> Cabecera y pie -> Pie de página -> Estilo de página predeterminado* / *Insereix -> Capçalera i peu -> Peu de pàgina -> Estil de pàgina predeterminat*) para que quede siempre anclado al final de cada entrada.
   * Copia el siguiente texto y pégalo sin formato (`Ctrl + Mayús + V` -> *Texto sin formato* / *Text sense format*) dentro del pie de página:

     ```text
     CONDICIONES GENERALES DE ACCESO Y SEGURIDAD — MEDITERRANI SOUND FEST 2027: Por normativa de seguridad, queda terminantemente prohibida la introducción de envases de vidrio, latas, objetos contundentes o peligrosos al recinto. El acceso está sujeto a control de aforo regulado y la organización se reserva el derecho de admisión conforme a la legislación vigente. Este pase es personal e intransferible y deberá canjearse obligatoriamente en taquilla por la pulsera oficial identificativa, siendo imprescindible llevarla colocada e intacta para acceder y permanecer en el recinto.
     ```

   * **Formato del pie:** selecciona el texto pegado y aplícale fuente *Liberation Sans*, tamaño **`8 pt`**, color **Gris oscuro** y alineación **Justificada** (*Justifica*). *(Opcionalmente, añade un borde superior de párrafo fino de `0,50 pt` en color gris claro para separarlo visualmente).*

**Ejemplo de resultado esperado (Maquetación base de la entrada):**
{: .centrado}

![Ejemplo Ejercicio 3](./captura_ejercicio3_writer_real.png)
{: .no-border .img .img-450}

> **Importante**: Sube a Aules la plantilla maquetada: `actividad3_plantilla_base_tuapellido_tunombre_ej3.odt`
{: .alert-success}

---

### 4. Inserción de Campos de Combinación de Correspondencia
Sustituiremos los textos genéricos de la plantilla por **campos de combinación** (*Camps de combinació de correu*) vinculados a la base de datos registrada.

1. Abre el panel de orígenes de datos (`Ctrl + Mayús + F4` / *Visualitza -> Fonts de dades*) ![Icono Orígenes de datos](./icono_fuentes_datos.png){: .no-border style="height: 1.25em; vertical-align: middle;"} o ve al menú: *Insertar -> Campo -> Más campos... -> pestaña Base de datos -> tipo Campos de combinación de correspondencia* (*Insereix -> Camp -> Més camps... -> pestaña Bases de dades -> tipus Camps de combinació de correu*) ![Icono Insertar campo](./icono_insertar_campo.png){: .no-border style="height: 1.25em; vertical-align: middle;"}.
2. Asegúrate de tener seleccionada la base de datos `asistentes_festival` y la tabla `Asistentes`.
3. **Inserción del identificador y del código de barras dinámico:**
   * Junto a `Identificador de Pase:`, selecciona el campo **`ID_Entrada`** e insértalo (*Insertar* / *Insereix*). Verás que aparece `<ID_Entrada>`.
   * En la línea reservada para el **código de barras**, escribe un asterisco `*`, vuelve a insertar el campo **`ID_Entrada`** y escribe otro asterisco `*` al final para que quede exactamente así: **`*<ID_Entrada>*`** *(los dos asteriscos son obligatorios en el estándar Code 39 para que cualquier lector reconozca el inicio y el fin del código)*.
   * Selecciona **`*<ID_Entrada>*`** completo (incluidos ambos asteriscos), cámbiale la tipografía a **`Libre Barcode 39 Text`** con tamaño **`36 pt`** y comprueba que la **Cursiva (`K`)** esté **desactivada** (si está inclinada hacia la derecha `///`, el lector no podrá escanear las barras rectas `|||`). Verás que al instante se transforma en un código de barras real con el texto debajo.
4. **Inserción de los datos del Titular (en la tabla):**
   * En la celda del Titular, inserta en orden: `<Tratamiento> <Nombre> <Apellidos> — DNI: <DNI> (de <Ciudad_Origen>)`.
5. **Inserción de los datos del Pase:**
   * En la celda de Modalidad: inserta el campo `<Tipo_Entrada>`.
   * En la celda de Zona y Puerta: inserta `<Zona_Acceso>`.
   * En la celda de Importe: inserta `<Precio_Pagado>` (IVA incluido).
6. **Comprobación interactiva:**
   * **Desde el panel superior de *Orígenes de datos*:** haz clic en el **cuadradito gris del extremo izquierdo** de cualquier asistente (donde aparece el triángulo verde `▶`) para seleccionar la fila completa. Al hacerlo se activará el icono **Datos en campos** (*Dades a camps*) ![Icono Datos en campos](./icono_datos_a_campos.png){: .no-border style="height: 1.25em; vertical-align: middle;"} en la barra del panel; púlsalo para rellenar la plantilla con los datos de ese asistente.
   * **Con la barra *Combinar correspondencia*:** si quieres pasar cómodamente del registro `1` al `10` con las flechas `◀ ▶`, activa la barra desde *Ver -> Barras de herramientas -> Combinar correspondencia* (*Visualitza -> Barres d'eines -> Combinació de correu*).

**Ejemplo de resultado esperado (Campos de combinación vinculados):**
{: .centrado}

![Ejemplo Ejercicio 4](./captura_ejercicio4_writer_real.png)
{: .img .img-550}

> **Importante**: Sube a Aules la plantilla con los campos insertados: `actividad3_plantilla_campos_tuapellido_tunombre_ej4.odt`
{: .alert-success}

---

### 5. Lógica Condicional Avanzada (Control de Menores y Ventajas VIP)
Para que las entradas muestren instrucciones personalizadas según el perfil de cada asistente, utilizaremos **campos de Texto Condicional** (*Text condicional*).

#### 🔹 Regla Condicional 1: Control de Menores de 18 Años (Normativa Legal)
1. Coloca el cursor debajo de la tabla de accesos.
2. Ve a *Insertar -> Campo -> Más campos...* (*Insereix -> Camp -> Més camps...*) ![Icono Insertar campo](./icono_insertar_campo.png){: .no-border style="height: 1.25em; vertical-align: middle;"} y entra en la pestaña **Funciones** (*Funcions*).
3. En la lista de tipos de campo, selecciona **Texto condicional** (*Text condicional*).
4. En el panel derecho, configura:
   * **Condición** (*Condició*): `asistentes_festival.Asistentes.Menor_Edad == "Sí"`
   * **Entonces** (*Aleshores*): `⚠️ AVISO OBLIGATORIO PARA MENORES DE 18 AÑOS: Para acceder al recinto debes presentar en el control de accesos tu DNI original junto con la Autorización Oficial de Menores firmada por tu tutor/a legal y fotocopia de su DNI. Queda terminantemente prohibida la compra y consumo de bebidas alcohólicas.`
   * **De lo contrario / Si no** (*Sinó*): `✅ ACCESO ADULTOS: Acceso directo habilitado presentando tu DNI o pasaporte original en vigor junto a este pase.`
5. Haz clic en **Insertar** (*Insereix*).
6. Aplica a este párrafo un estilo destacado (*Formato -> Párrafo...* / *Format -> Paràgraf...*):
   * En la pestaña **Bordes** (*Vores*): activa el borde **izquierdo** de `3,00 pt` en color naranja y configura el **Relleno** (*Espaiat* / *Separació del contingut*) con **Sincronizar** (*Sincronitza*) a **`0,25 cm`** en los cuatro lados *(para que el texto tenga espacio interior respecto al borde y al fondo)*.
   * En la pestaña **Área** (*Àrea*): aplica un color de fondo gris muy claro.
   * En la pestaña **Sangrías y espaciado** (*Sagnats i espaiat*): añade sangría lateral (`0,30 cm` antes y después del texto) y un espaciado debajo del párrafo de `0,30 cm`.

#### 🔹 Regla Condicional 2: Beneficios Exclusivos para Pases VIP
1. Introduce una línea en blanco debajo del aviso de menores.
2. Vuelve a *Insertar -> Campo -> Más campos... -> pestaña Funciones -> Texto condicional* (*Insereix -> Camp -> Més camps... -> pestaña Funcions -> Text condicional*).
3. Configura:
   * **Condición** (*Condició*): `asistentes_festival.Asistentes.Tipo_Entrada == "VIP Backstage"`
   * **Entonces** (*Aleshores*): `🌟 SERVICIOS VIP INCLUIDOS: Tu pulsera incluye acceso al carril prioritario Fast-Track sin colas, 2 consumiciones de cortesía, catering en zona lounge y pase exclusivo a la terraza VIP.`
   * **De lo contrario / Si no** (*Sinó*): `ℹ️ RECOMENDACIÓN DE ACCESO: Te aconsejamos llegar con al menos 45 minutos de antelación para validar tu pulsera en las taquillas generales y evitar aglomeraciones.`
4. Haz clic en **Insertar** (*Insereix*).
5. Navega entre los 10 registros y comprueba cómo cambian ambos avisos en tiempo real dependiendo de si el asistente es menor de edad y del tipo de entrada que tiene.

> 💡 **Recordatorio importante:** En la condición de LibreOffice Writer, la ruta completa (`asistentes_festival.Asistentes.Columna`) debe coincidir exactamente con el nombre con el que guardaste el archivo `.ods` (`asistentes_festival`), el de la pestaña (`Asistentes`) y el de la columna, y el texto a comparar debe ir siempre entre comillas dobles (por ejemplo: `== "Sí"` o `== "VIP Backstage"`).
{: .alert-info}

**Ejemplo de resultado esperado (Texto condicional dinámico):**
{: .centrado}

![Ejemplo Ejercicio 5](./captura_ejercicio5_writer_real.png)
{: .no-border .img .img-450}

> **Importante**: Sube a Aules la plantilla con la lógica condicional: `actividad3_plantilla_condicional_tuapellido_tunombre_ej5.odt`
{: .alert-success}

---

### 6. Fusión Masiva (*Mail Merge*), Generación del Lote y Exportación a PDF
En este paso final realizaremos la combinación (*Combinació de correu*) para generar el lote definitivo de entradas.

1. Con la plantilla abierta, ve al menú superior: *Archivo -> Imprimir...* (*Fitxer -> Imprimeix...*) o haz clic en el icono **Combinar correspondencia** (*Combinació de correu*) ![Icono Combinar correspondencia](./icono_combinar_correspondencia.png){: .no-border style="height: 1.25em; vertical-align: middle;"} de la barra de herramientas.
2. LibreOffice detectará los campos dinámicos y mostrará el mensaje: *«El documento contiene campos de bases de datos con direcciones. ¿Quiere imprimir una carta modelo?»* (*«El document conté camps d'adreces de bases de dades. Voleu imprimir una carta model?»*) -> Haz clic en **Sí** (*Sí*).
3. En el cuadro de diálogo de **Combinación de correspondencia** (*Combinació de correu*):
   * En la sección **Registros** (*Registres*), selecciona **Todo / Todos** (*Tot*) para incluir los 10 asistentes.
   * En la sección **Salida** (*Sortida*), marca **Archivo** (*Fitxer*).
   * En **Guardar documento combinado** (*Desa el document combinat*), selecciona la opción **Guardar como documento único** (*Desa com a un sol document*): esto creará un solo archivo `.odt` que contendrá las 10 entradas, una por página.
   * Haz clic en **Aceptar** (*D'acord*) y guarda (*Desa*) el archivo con el nombre: `actividad3_entradas_combinadas_final.odt`.
4. Abre el archivo `actividad3_entradas_combinadas_final.odt`:
   * Comprueba que contiene exactamente **10 páginas**.
   * Revisa que cada página corresponde a un asistente distinto con sus datos, importes y textos condicionales correctamente actualizados.
5. Exporta todo el documento a PDF (*Archivo -> Exportar a -> Exportar a PDF...* / *Fitxer -> Exporta com a -> Exporta com a PDF...*, o con el botón directo **Exportar directamente a PDF** / *Exporta directament a PDF* ![Icono Exportar a PDF](./icono_exportar_pdf.png){: .no-border style="height: 1.25em; vertical-align: middle;"}) y guárdalo como `actividad3_entradas_combinadas_tuapellido_tunombre.pdf`.

**Ejemplo de resultado esperado (Documento combinado multipágina):**
{: .centrado}

![Ejemplo Ejercicio 6](./captura_ejercicio6_writer_real.png)
{: .no-border .img .img-450}

> **Importante**: Sube a Aules los entregables finales indicados a continuación.
{: .alert-success}

---

## Entregables en Aules

Sube a la tarea de Aules los siguientes **tres archivos**:
1. **`actividad3_calc_tuapellido_tunombre.ods`**: Hoja de cálculo de Calc con los 10 asistentes y sus datos estructurados.
2. **`actividad3_plantilla_maestra_tuapellido_tunombre.odt`**: Plantilla de Writer con el diseño gráfico, los campos de combinación y las dos reglas de texto condicional.
3. **`actividad3_entradas_combinadas_tuapellido_tunombre.pdf`**: Documento final combinado en PDF con las 10 entradas personalizadas listas para su emisión.

> 💡 **¿Cómo exportar a PDF en LibreOffice Writer?**
> 1. Ve al menú superior: *Archivo -> Exportar a -> Exportar a PDF...* (*Fitxer -> Exporta com a -> Exporta com a PDF...*), o haz clic en el botón directo **Exportar directamente a PDF** (*Exporta directament a PDF*) ![Icono Exportar a PDF](./icono_exportar_pdf.png){: .no-border style="height: 1.25em; vertical-align: middle;"} de la barra de herramientas superior.
> 2. En la ventana emergente de opciones de PDF, haz clic en **Exportar** (*Exporta*).
> 3. Selecciona la carpeta de la actividad, asegúrate de nombrarlo como `actividad3_entradas_combinadas_tuapellido_tunombre.pdf` y haz clic en **Guardar** (*Desa*).
>
> ![Botón directo Exporta directament a PDF](./guia_exportar_pdf.png)
> {: .img}
{: .alert-info}

---

## Rúbrica de Evaluación (máx. 10 puntos)

| Criterio | Nivel 1 | Nivel 2 | Nivel 3 | Nivel 4 | Nivel 5 |
|----------|---------|---------|---------|---------|---------|
| **1. Estructura del Origen de Datos en Calc** (máx. 2 pts) | No crea la hoja de cálculo o la estructura no es válida para combinación (0 pts). | Crea la tabla pero contiene menos de 10 registros, faltan campos clave o incluye celdas combinadas (0,5 pts). | Tabla con 10 asistentes y cabecera completa, pero con fallos menores en tipos de formato o nombres de columna (1 pt). | Hoja `Asistentes` impecable: 10 registros completos, 10 campos bien tipados (Moneda €, Texto, ID en serie) y sin fallos estructurales (2 pts). | – |
| **2. Conexión y Registro de la Fuente de Datos** (máx. 1 pt) | No registra la base de datos en LibreOffice (0 pts). | Vincula la base de datos pero la conexión genera errores de lectura o rutas rotas (0,35 pts). | Registra la fuente de datos en LibreOffice, pero presenta algún fallo menor al definir la tabla `Asistentes` o al visualizarla en el panel de orígenes de datos (`Ctrl+Mayús+F4`) (0,7 pts). | Fuente de datos perfectamente registrada en LibreOffice y vinculada al documento Writer con la tabla `Asistentes` operativa y visible en el panel de orígenes de datos (`Ctrl+Mayús+F4`) (1 pt). | – |
| **3. Maquetación y Diseño Gráfico de la Entrada en Writer** (máx. 2 pts) | Plantilla sin diseño ni formato de entrada o ticket (0 pts). | Maqueta la entrada pero carece de banner corporativo, estilos de carácter/párrafo, fecha dinámica o código de barras dinámico (0,5 pts). | Buen diseño general pero con márgenes o tablas descuidadas, o ausencia de cláusulas de seguridad al pie (1 pt). | Pase digital impecable: banner del festival, estilos tipográficos limpios, fecha dinámica, código de barras dinámico y pie de aforo/seguridad bien alineado (2 pts). | – |
| **4. Inserción de Campos de Combinación** (máx. 2 pts) | No inserta campos dinámicos (escribe los datos a mano) (0 pts). | Inserta algunos campos pero faltan datos del titular o no utiliza la tabla de accesos e importes (0,5 pts). | Campos de combinación insertados pero con errores de espaciado o etiquetas repetidas (1 pt). | Todos los campos (`<ID_Entrada>`, código de barras dinámico `*<ID_Entrada>*`, `<Tratamiento>`, `<Nombre>`, `<Apellidos>`, `<DNI>`, `<Ciudad_Origen>`, `<Tipo_Entrada>`, `<Zona_Acceso>`, `<Precio_Pagado>`) perfectamente dispuestos y sincronizados (2 pts). | – |
| **5. Lógica Condicional Avanzada (Menores y VIP)** (máx. 2 pts) | No implementa campos condicionales (0 pts). | Intenta insertar texto condicional pero la sintaxis de las condiciones es errónea o los mensajes no varían (0,5 pts). | Implementa solo 1 condición funcional o comete errores leves de redacción en los avisos (1 pt). | Dos reglas de texto condicional (`Menor_Edad == "Sí"` y `Tipo_Entrada == "VIP Backstage"`) perfectamente configuradas y operativas con estilos diferenciados (2 pts). | – |
| **6. Fusión Masiva y Generación del Lote Multipágina PDF** (máx. 1 pt) | No genera el documento combinado (0 pts). | Genera solo 1 entrada en lugar del lote completo de 10 páginas, o la exportación a PDF está incompleta (0,35 pts). | Lote de 10 entradas generado con éxito pero con fallos leves de formato en la exportación (0,7 pts). | Lote de 10 entradas generado con éxito en un único archivo combinado `.odt` y exportado a PDF sin errores de paginación (1 pt). | – |
| **7. Entrega en plazo y formato** *(actividad finalizada o última entrega, no parciales)* (máx. 0 pts) | **-2 pts:** No entrega la actividad finalizada (o su última entrega), no entrega los archivos editables (`.odt` / `.ods`), o la entrega con un retraso de más de una semana. | **-1,5 pts:** Realiza la entrega de la actividad finalizada (o su última entrega) con un retraso importante de hasta una semana. | **-1 pt:** Realiza la entrega de la actividad finalizada (o su última entrega) con un pequeño retraso de máximo 2 días. | **-0,5 pts:** Entrega la actividad finalizada dentro del plazo con los archivos editables (`.odt` y `.ods`), pero no entrega el documento combinado en formato `.pdf`. | **0 pts:** Realiza la entrega de la actividad finalizada (o su última entrega) a tiempo dentro del plazo establecido, incluyendo tanto los archivos editables (`.ods` y `.odt`) como el `.pdf` combinado (no se penalizan entregas parciales anteriores). |

> ⚠️ **Nota sobre la entrega en plazo y formato:** La entrega dentro del plazo establecido con todos los archivos requeridos (`.ods`, `.odt` y `.pdf`) no resta puntuación (0 pts). No entregar el documento combinado en `.pdf` supondrá una penalización de `-0,5 pts`, y no entregar los archivos editables (`.odt` / `.ods`) o entregar con retraso de más de una semana supondrá una penalización de `-2 pts` sobre la calificación de la actividad. **El cálculo del retraso y del formato se aplicará siempre sobre la entrega de la actividad finalizada (o, en su defecto, sobre la última entrega realizada por el alumno/a), y nunca sobre las entregas parciales anteriores (`ej1`–`ej5`).**
{: .alert-error}

**Criterios de evaluación de la programación:**
* **CE2 – 2.2.** Organizar la información y los archivos en el entorno personal de aprendizaje.
* **CE2 – 2.3.** Crear y editar contenidos digitales con sentido estético, respetando los derechos de autor.
