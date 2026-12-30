---
layout: default
title: Actividad 1. Monta y repara un ordenador en simulador 3D
description: Modo Aprendizaje, reto personalizado de montaje con presupuesto y sistema operativo, diagnóstico y reparación de avería e informe técnico en LibreOffice Writer.
---

# 🖥️ Actividad 1 – Monta y repara un ordenador en simulador 3D

> [📊 **Presentación visual de hardware**](../../../../presentaciones/hardware/) · [🖥️ **Simulador 3D de montaje**](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} · [🏠 **Volver al Tema 3**](../)
{: .alert-info}

En esta actividad trabajarás como técnico informático en tres fases:

1. **Fase 1 · Toma de contacto guiada (`🎓 Modo Aprendizaje`)** para dominar las piezas y sus fichas.
2. **Fase 2 · Tu reto personalizado de montaje (`🏆 Modo Retos`)**, diseñando un ordenador completo para un cliente real con presupuesto, compatibilidad, sistema operativo y sostenibilidad.
3. **Fase 3 · Taller de diagnóstico (`🏆 Modo Retos`)**, reparando un equipo averiado a partir de sus síntomas de encendido.

> **Trabajo individual y uso de la IA:** actividad individual. La inteligencia artificial externa está **prohibida** para redactar tus explicaciones o decidir los componentes salvo autorización expresa del profesor. Si recibes ayuda de compañeros, webs o IA, deberás declararla en el informe y ser capaz de explicar cualquier decisión de tu montaje en clase.
{: .alert-warning}

---

## 🎯 Objetivos

1. Identificar la función y las características clave de los componentes internos de un ordenador y consultar sus fichas técnicas.
2. Diseñar un ordenador **compatible, equilibrado, sostenible y ajustado a presupuesto**, incluyendo sistema operativo y conexión de pantalla.
3. Diagnosticar y reparar una avería de hardware a partir de sus síntomas al encender el equipo, aplicando la **corrección mínima**.
4. Documentar las decisiones técnicas, las licencias de software y las alternativas descartadas en un informe `.odt` y `.pdf`.

---

## Paso a paso de la actividad

### Fase 1. Toma de contacto guiada (`🎓 Modo Aprendizaje`)

1. Repasa junto con el profesor la [**Presentación visual de hardware**](../../../../presentaciones/hardware/).
2. Abre el [**Simulador 3D de montaje**](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} y pulsa arriba en **🎓 Aprendizaje**.
   - Si estás en un ordenador compartido y había una partida anterior, pulsa **Reiniciar** en el Modo Aprendizaje antes de empezar.
3. Completa los **13 pasos guiados** eligiendo uno de los tres usos (*Oficina y estudios*, *Juegos* o *Crear*):
   - En cada paso lee *Aprende*, acierta la pregunta de *Responde* y fíjate en la tabla de *Compara* antes de montar la pieza.
   - Recuerda que la guía **no avisa de incompatibilidades** mientras montas: las descubrirás al final en *Comprueba y enciende*.
4. Cuando tu equipo llegue a **`¡Arranca!`** (con 0 errores y el logotipo del sistema operativo en pantalla), **haz una captura** del montaje encendido y del resultado de la comprobación. La incluirás en tu informe.
5. Anota en una frase qué dato de la ficha te decidió al elegir la **placa base**, la **RAM** y la **fuente de alimentación**.

---

### Fase 2. Tu reto personalizado de montaje (`🏆 Modo Retos`)

Cada estudiante recibe un **reto único de montaje** y un **reto de avería** para la Fase 3. Descarga tus dos archivos `.json` con tu NIA:

> ⚠️ **¡Muy importante!** Asegúrate de introducir correctamente **tu propio NIA** y de realizar **exactamente el reto de montaje y la avería que te corresponden**. Si entregas un reto o una avería distintos a los asignados (o modificados), **la puntuación será de 0** aunque hayas completado correctamente otro reto u otra avería.
{: .alert-error}

<div id="selector-retos-box" style="background:#f8fafc;border:1px solid #cbd5e1;border-radius:12px;padding:18px;margin:16px 0;">
  <label for="nia-input" style="display:block;font-weight:700;margin-bottom:8px;color:#0f172a;">🔑 Introduce tu NIA para descargar tus retos asignados:</label>
  <div style="display:flex;flex-wrap:wrap;gap:10px;align-items:center;">
    <input id="nia-input" type="text" inputmode="numeric" placeholder="Ej.: 12345678" autocomplete="off" style="padding:9px 12px;border:1px solid #94a3b8;border-radius:8px;font-size:1rem;min-width:190px;">
    <button id="btn-buscar-reto" type="button" style="padding:9px 18px;background:#157878;color:#fff;border:none;border-radius:8px;font-size:1rem;font-weight:600;cursor:pointer;">Buscar mis retos</button>
  </div>
  <div id="resultado-retos" style="margin-top:12px;font-size:0.95rem;color:#334155;"></div>
  <details style="margin-top:12px;font-size:0.9rem;color:#475569;">
    <summary style="cursor:pointer;font-weight:600;">¿Te ha dado el profesor un código directamente?</summary>
    <div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin-top:8px;">
      <input id="codigo-directo" type="text" placeholder="RETO-04 o AVERIA-03" style="padding:6px 10px;border:1px solid #94a3b8;border-radius:6px;width:180px;">
      <button id="btn-descargar-codigo" type="button" style="padding:6px 12px;background:#334155;color:#fff;border:none;border-radius:6px;cursor:pointer;">Descargar JSON</button>
    </div>
  </details>
</div>
<script>
(function(){
  // SHA-256 en JavaScript puro (funciona tanto en HTTPS como en HTTP local)
  function sha256Hex(ascii) {
    function rightRotate(value, amount) { return (value >>> amount) | (value << (32 - amount)); }
    var mathPow = Math.pow, maxWord = mathPow(2, 32), lengthProperty = 'length', i, j, result = '';
    var words = [], asciiBitLength = ascii[lengthProperty] * 8;
    var hash = [], k = [], primeCounter = 0, isComposite = {};
    for (var candidate = 2; primeCounter < 64; candidate++) {
      if (!isComposite[candidate]) {
        for (i = 0; i < 313; i += candidate) isComposite[i] = candidate;
        hash[primeCounter] = (mathPow(candidate, 0.5) * maxWord) | 0;
        k[primeCounter++] = (mathPow(candidate, 1 / 3) * maxWord) | 0;
      }
    }
    ascii += '\x80';
    while (ascii[lengthProperty] % 64 - 56) ascii += '\x00';
    for (i = 0; i < ascii[lengthProperty]; i++) {
      j = ascii.charCodeAt(i);
      if (j >> 8) return '';
      words[i >> 2] |= j << ((3 - i) % 4) * 8;
    }
    words[words[lengthProperty]] = ((asciiBitLength / maxWord) | 0);
    words[words[lengthProperty]] = (asciiBitLength);
    for (j = 0; j < words[lengthProperty];) {
      var w = words.slice(j, j += 16), oldHash = hash;
      hash = hash.slice(0, 8);
      for (i = 0; i < 64; i++) {
        var w15 = w[i - 15], w2 = w[i - 2], a = hash[0], e = hash[4];
        var temp1 = hash[7] + (rightRotate(e, 6) ^ rightRotate(e, 11) ^ rightRotate(e, 25)) + ((e & hash[5]) ^ ((~e) & hash[6])) + k[i] + (w[i] = (i < 16) ? w[i] : (w[i - 16] + (rightRotate(w15, 7) ^ rightRotate(w15, 18) ^ (w15 >>> 3)) + w[i - 7] + (rightRotate(w2, 17) ^ rightRotate(w2, 19) ^ (w2 >>> 10))) | 0);
        var temp2 = (rightRotate(a, 2) ^ rightRotate(a, 13) ^ rightRotate(a, 22)) + ((a & hash[1]) ^ (a & hash[2]) ^ (hash[1] & hash[2]));
        hash = [(temp1 + temp2) | 0].concat(hash);
        hash[4] = (hash[4] + temp1) | 0;
      }
      for (i = 0; i < 8; i++) hash[i] = (hash[i] + oldHash[i]) | 0;
    }
    for (i = 0; i < 8; i++) {
      for (j = 3; j + 1; j--) {
        var b = (hash[i] >> (j * 8)) & 255;
        result += ((b < 16) ? 0 : '') + b.toString(16);
      }
    }
    return result;
  }
  function utf8Bytes(str) {
    return unescape(encodeURIComponent(str));
  }
  var mapaPromise = null;
  function getMapa() {
    if (!mapaPromise) {
      mapaPromise = fetch('./mapa_retos.json?v=' + Date.now()).then(function(r){
        if (!r.ok) throw new Error('No se pudo cargar mapa_retos.json');
        return r.json();
      });
    }
    return mapaPromise;
  }
  function renderLinks(res, montaje, averia) {
    var html = '<div style="background:#ecfdf5;border:1px solid #059669;border-radius:10px;padding:12px;">';
    html += '<p style="margin:0 0 8px 0;font-weight:700;color:#065f46;">Tus archivos asignados:</p>';
    html += '<div style="display:flex;flex-wrap:wrap;gap:10px;">';
    html += '<a download="' + montaje + '.json" href="./retos/' + montaje + '.json" style="display:inline-block;padding:8px 14px;background:#0e5a5a;color:#fff;text-decoration:none;border-radius:8px;font-weight:600;">⬇️ Descargar Montaje (' + montaje + '.json)</a>';
    html += '<a download="' + averia + '.json" href="./retos/' + averia + '.json" style="display:inline-block;padding:8px 14px;background:#b45309;color:#fff;text-decoration:none;border-radius:8px;font-weight:600;">⬇️ Descargar Avería (' + averia + '.json)</a>';
    html += '</div></div>';
    res.innerHTML = html;
  }
  function buscar() {
    var input = document.getElementById('nia-input');
    var res = document.getElementById('resultado-retos');
    var nia = (input.value || '').trim();
    if (!nia) { res.innerHTML = '<span style="color:#b45309;">Escribe tu NIA para buscar tus retos.</span>'; return; }
    res.textContent = 'Buscando asignación...';
    getMapa().then(function(mapa){
      var h = sha256Hex(utf8Bytes(nia + ':' + mapa.salt)).slice(0, 12);
      var entry = mapa.hashes && mapa.hashes[h];
      if (!entry) {
        res.innerHTML = '<span style="color:#dc2626;">No se encontró ningún reto para ese NIA. Revisa los dígitos o pregunta al profesor.</span>';
        return;
      }
      renderLinks(res, entry.montaje, entry.averia);
    }).catch(function(err){
      res.innerHTML = '<span style="color:#dc2626;">Error al cargar la asignación: ' + err.message + '</span>';
    });
  }
  document.getElementById('btn-buscar-reto').addEventListener('click', buscar);
  document.getElementById('nia-input').addEventListener('keydown', function(e){ if (e.key === 'Enter') buscar(); });
  document.getElementById('btn-descargar-codigo').addEventListener('click', function(){
    var code = (document.getElementById('codigo-directo').value || '').trim().toUpperCase();
    var res = document.getElementById('resultado-retos');
    if (!/^(RETO-(0[1-9]|[12][0-9]|30)|AVERIA-(0[1-9]|10))$/.test(code)) {
      res.innerHTML = '<span style="color:#dc2626;">Código no válido. Usa el formato RETO-01..RETO-30 o AVERIA-01..AVERIA-10.</span>';
      return;
    }
    var a = document.createElement('a');
    a.href = './retos/' + code + '.json';
    a.download = code + '.json';
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    res.innerHTML = '<span style="color:#065f46;">Descargando <strong>' + code + '.json</strong>…</span>';
  });
})();
</script>

> ⚠️ **Importante:** no modifiques el contenido de los archivos `RETO-XX.json` ni `AVERIA-YY.json`. El validador del profesor comprueba que el reto incluido en tu entrega coincide exactamente con el archivo oficial asignado.
{: .alert-warning}

#### Cómo completar la Fase 2

1. En el simulador, cambia arriba a **🏆 Retos** y abre tu archivo **`RETO-XX.json`** con la opción de abrir reto desde archivo.
2. Lee con atención el **encargo del cliente** y todos sus **requisitos**. Antes de pulsar **Comprobar**, planifica tus piezas mirando sus fichas (socket, DDR4/DDR5, formatos de caja/fuente, gráfica integrada o dedicada, salida y cable de vídeo, consumo y sistema operativo).
3. Monta el equipo pieza a pieza, selecciona el **sistema operativo** y configura la **conexión de pantalla** (salida + cable).
   - Recuerda: **el simulador no avisa mientras montas**. Si una pieza no encaja, se queda levantada o sobre la mesa.
4. Pulsa **✔️ Comprobar compatibilidad**: predice primero el resultado y luego lee si cumples todos los requisitos del reto y tienes **0 errores** (y **0 avisos** si tu reto lo pide).
5. Pulsa **⏻ Encender** y verifica que el equipo llega a **`¡Arranca!`** mostrando el logotipo del sistema operativo en la pantalla.
6. Abre **✍ Mis decisiones** y redacta de forma clara:
   - **Uso y objetivo:** para quién es el equipo y qué presupuesto tenía.
   - **Justificación técnica:** por qué elegiste ese procesador, placa, RAM, almacenamiento, fuente y sistema operativo (respondiendo también a la pregunta concreta que plantea tu reto).
   - **Correcciones:** qué falló en tus primeras pruebas (si ocurrió) y cómo lo solucionaste.
7. Pulsa **⬇ Exportar** y renombra el archivo descargado a **`montaje_final.json`**. *(Compruébalo antes de reiniciar o cerrar el navegador: **Guardar** solo persiste en este ordenador).*
8. Pulsa **📄 Informe y presupuesto** y descárgalo en formato **`.odt`** (te servirá de base para completar tu informe en LibreOffice Writer).

---

### Fase 3. Taller de diagnóstico: repara tu avería asignada (`🏆 Modo Retos`)

1. Con tu montaje de Fase 2 ya exportado, abre en **🏆 Retos** tu archivo **`AVERIA-YY.json`**.
2. **No cambies ninguna pieza todavía.** Pulsa primero **⏻ Encender** y observa el **síntoma** en la torre y en la pantalla.
3. Antes de abrir las ayudas de comprobación, anota en tu informe:
   - **¿Qué síntoma observas al encender?**
   - **Escribe al menos dos causas posibles** que podrían producir ese síntoma (o revisa el montaje en 3D con la *Vista despiezada* y el botón *👁*).
4. Pulsa **✔️ Comprobar compatibilidad** (si hace falta, pide las ayudas paso a paso: *zona → pista → explicación*).
5. Aplica la **corrección mínima** para reparar el equipo respetando el límite de **cambios** y de **gasto** de tu reto.
6. Vuelve a comprobar y pulsa **⏻ Encender** hasta confirmar que llega a **`¡Arranca!`** y cumple todos los requisitos de la avería.
7. Completa **✍ Mis decisiones** explicando qué estaba fallando, qué cambiaste y **por qué puedes conservar el resto de las piezas**.
8. Pulsa **⬇ Exportar** y renombra el archivo a **`averia_reparada.json`**.

> Un fallo durante las pruebas o usar pistas para diagnosticar **no baja la nota**: lo importante es comprender la causa y saber explicarla.
{: .alert-info}

---

### Fase 4. Completar el informe en LibreOffice Writer

1. Abre en **LibreOffice Writer** el `.odt` descargado del simulador en la Fase 2 y guárdalo como `informe_hardware.odt`.
2. Aplicando los estilos aprendidos en el Tema 2 (títulos, índice o secciones limpias, encabezados/pies), añade estos apartados breves:
   - **Portada / cabecera:** tu nombre, grupo, código de reto de montaje (`RETO-XX`) y código de avería (`AVERIA-YY`).
   - **Fase 1 (Modo Aprendizaje):** captura del equipo encendido y 3 frases sobre qué dato miraste para elegir placa base, RAM y fuente.
   - **Fase 2 (Montaje personalizado):** captura del montaje 3D y de la comprobación con todos los requisitos cumplidos + respuesta a tres cuestiones:
     1. **Alternativa descartada:** qué pieza o configuración consideraste y descartaste (y por qué).
     2. **Licencia de sistema operativo:** por qué elegiste Linux o Windows (y qué diferencia hay entre *OEM* y *Retail* / completa).
     3. **Sostenibilidad y eficiencia:** responde brevemente con datos de tu propio montaje:
        - **Consumo responsable:** ¿qué certificación **80 PLUS** tiene tu fuente y cuál es el consumo estimado (`W`)? ¿Por qué no elegiste una fuente o gráfica sobredimensionada?
        - **Ampliabilidad y vida útil:** ¿qué ranuras de **RAM**, **M.2** o **bahías** quedan libres para ampliar el equipo sin sustituirlo entero?
        - **Reutilización y RAEE** *(Residuos de Aparatos Eléctricos y Electrónicos)*: si aprovechaste un monitor antiguo o diste segunda vida a un equipo con Linux, ¿qué residuo se evita? Y cuando un equipo deje de servir, ¿dónde debe entregarse *(punto limpio/ecoparque o tienda al comprar uno nuevo, tras borrado seguro del disco)*?
   - **Fase 3 (Avería reparada):** síntoma observado al encender, 2 hipótesis iniciales, causa real, corrección aplicada, por qué se conservan las demás piezas y captura del antes/después.
   - **Declaración de ayudas:** indica si usaste ayudas de compañeros, webs o IA, para qué y qué comprobaste personalmente.
3. Exporta también el documento a **`informe_hardware.pdf`**.

#### Ejemplo visual del informe final

Así podría verse tu informe una vez completado en **LibreOffice Writer** a partir del `.odt` descargado del simulador *(ejemplo ficticio orientativo; recuerda usar tus propias capturas, precios y explicaciones)*:

![Ejemplo visual de informe final completado en LibreOffice Writer](./ejemplo_informe_final.png)

---

## 📤 Entrega en Aules

Sube a la tarea de **Aules** estos **4 archivos obligatorios** (sueltos o comprimidos dentro de `hardware_tuapellido_tunombre.zip`):

1. **`montaje_final.json`** — exportación de tu reto de montaje (`RETO-XX` asignado a tu NIA), con 0 errores, `¡Arranca!`, **✍ Mis decisiones** completo e historial de comprobación (pulsa **Comprobar** antes de exportar).
2. **`averia_reparada.json`** — exportación de tu reto de avería (`AVERIA-YY` asignado a tu NIA), reparado con 0 errores, `¡Arranca!`, **✍ Mis decisiones** completo e historial de comprobación.
3. **`informe_hardware.odt`** — informe editable en LibreOffice Writer con portada/cabecera, Fase 1, Fase 2, Fase 3, capturas propias y declaración de ayudas.
4. **`informe_hardware.pdf`** — exportación en PDF del mismo informe.

> ⚠️ **Revisa antes de entregar:** asegúrate de que los nombres de archivo coinciden exactamente, de que ambos `.json` se pueden volver a importar en el simulador y de que corresponden al **reto y la avería asignados a tu NIA** (si entregas otro distinto o modificado, la puntuación de ese criterio será **0**).
{: .alert-warning}

> **Comprobación en aula:** los archivos JSON y el informe pueden ser contrastados por el profesor mediante una breve pregunta o modificación en directo sobre tu montaje o avería.
{: .alert-info}

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Reto de montaje personalizado** (máx. 4 puntos) | **0 puntos:** No entrega `montaje_final.json` válido, realiza un reto distinto al asignado o modifica el reto asignado. | **1 punto:** Entrega un montaje del reto asignado, pero presenta incompatibilidades, no arranca o incumple varios requisitos. | **3 puntos:** El montaje es compatible y arranca con su SO, aunque incumple 1 requisito menor del reto o mantiene algún aviso pendiente. | **4 puntos:** Reto íntegro asignado, 0 errores, arranca correctamente con su SO y cumple el 100 % de los requisitos del cliente (incluido presupuesto). |
| **Diagnóstico y reparación de avería** (máx. 2 puntos) | **0 puntos:** No entrega `averia_reparada.json` válido, realiza una avería distinta a la asignada o modifica la avería asignada. | **0,5 puntos:** Entrega el archivo de la avería asignada, pero sigue con incompatibilidades o no arranca. | **1 punto:** Consigue que el equipo arranque sin errores, pero supera el límite de cambios o gasto o deja avisos pendientes. | **2 puntos:** Reto de avería íntegro, diagnostica y aplica la corrección mínima cumpliendo el 100 % de requisitos (cambios, gasto, 0 errores y arranque). |
| **Justificación técnica, sostenibilidad y licencias** (máx. 2 puntos) | **0 puntos:** No redacta explicaciones en «Mis decisiones» ni en el informe. | **0,5 puntos:** Explicaciones muy breves o copiadas literalmente de los avisos sin relacionar características ni citar licencias o sostenibilidad. | **1 punto:** Justifica la mayoría de decisiones y la reparación, aunque falta profundidad en la alternativa descartada, las licencias o la sostenibilidad. | **2 puntos:** Explica con sus palabras las relaciones clave, la causa de la avería, la alternativa descartada, la licencia del SO y criterios de eficiencia y sostenibilidad. |
| **Documentación, informe y proceso de trabajo** (máx. 2 puntos) | **0 puntos:** Falta la mayoría de archivos o no son utilizables. | **0,5 puntos:** Entrega incompleta (faltan varios archivos o capturas esenciales). | **1 punto:** Entrega los 2 JSON e informe, pero falta el PDF, alguna captura o el historial de comprobaciones del simulador. | **2 puntos:** Entrega completa y ordenada (`montaje_final.json`, `averia_reparada.json`, `.odt` y `.pdf`), capturas claras, historial de comprobaciones y declaración de ayudas. |
| **Entrega en plazo** (máx. 0 puntos) | **-2 puntos:** No entrega o entrega con retraso grave injustificado. | **-1,5 puntos:** Entrega con retraso importante. | **-1 punto:** Entrega con pequeño retraso. | **0 puntos:** Entrega dentro del plazo establecido. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **1.1:** Diseñar ordenadores personales tomando decisiones razonadas sobre la base de sus requisitos, así como la sostenibilidad y el consumo responsable.
- **1.3:** Conectar componentes de sistemas informáticos y redes domésticas, utilizando dispositivos físicos o simuladores.
- **5.1:** Gestionar situaciones de incertidumbre en entornos digitales con una actitud positiva, y afrontarlas utilizando el conocimiento adquirido y sintiéndose competente.
- **5.4:** Resolver problemas técnicos sencillos analizando componentes y funciones de los dispositivos digitales, evaluando las soluciones de manera crítica y reformulando el procedimiento utilizado en caso necesario.
