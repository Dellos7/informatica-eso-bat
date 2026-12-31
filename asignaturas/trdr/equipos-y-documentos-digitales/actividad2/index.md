---
layout: default
title: Actividad 2. Radiografía completa del PC (Manual guiado en LibreOffice Writer)
description: Equipos informáticos, sostenibilidad y documentos digitales (1º ESO)
---

# ➡️ Actividad 2: Radiografía completa del PC · Manual técnico guiado paso a paso (LibreOffice Writer)

> ⚠️ **RECORDATORIO DOCENTE (PENDIENTE DE REVISAR):** Sustituir la imagen de interfaz de LibreOffice Writer (`images/interfaz_writer_anotada.png`) y revisar las capturas de Writer (`resultado_paso*.png`) para reemplazarlas por **capturas reales del programa** antes de usar esta actividad con el alumnado.
{: .alert-error}

## 🎯 Objetivo de la actividad

Has completado los **Apartados 2 y 3** (Placa Base, componentes internos, Panel Trasero 2026, periféricos y redes) junto con sus **4 ejercicios interactivos de clase**. Ahora vas a crear de forma **individual** y **paso a paso** un **Manual Técnico Completo en LibreOffice Writer**:

* ✅ **Portada limpia sin numerar** (estilo *Primera página*, borde decorativo, fondo pastel y subtítulo en **Versalitas**).
* ✅ **Encabezados y pies de página con Campos Dinámicos** (*Fecha automática* y *`Página X de Y`*).
* ✅ **Formato de carácter y párrafo** (justificado, sangría de primera línea, interlineado `1,5`, resaltado de siglas y títulos con borde/sombreado).
* ✅ **Láminas técnicas con Leyenda Automática** (`Ilustración 1` y `Ilustración 2`) y **Listas Multinivel con viñetas personalizadas**.
* ✅ **Tabla avanzada de resumen técnico** (celdas combinadas, colores de cabecera y centrado vertical).
* ✅ **Sección a 2 columnas** para insertar tus **4 capturas de los ejercicios interactivos** resueltos en clase.

> 💡 **¿Te atascaste en algún paso de Writer?** Abre en otra pestaña el **[Bloque B de la Guía Práctica de Herramientas](../guia_practica_writer)** donde tienes todos los menús y atajos resumidos.
{: .alert-info}

---

## 📥 Materiales previos necesarios antes de empezar

Asegúrate de tener ya guardados en tu carpeta `Documentos/1ESO/TRDR/Tema_3/`:

1. 🖼️ **[Descargar Lámina Muda 1: Interior de la Placa Base (del 1 al 8)](../images/placa_base_lamina_muda.png)**
2. 🖼️ **[Descargar Lámina Muda 2: Panel Trasero de Puertos (del 1 al 8)](../images/panel_trasero_lamina_muda.png)**
3. 📸 Tus **4 capturas de pantalla** de los ejercicios interactivos resueltos al 100 % en verde:
   * `ej2_1_placa_base.png` y `ej2_2_memorias.png` (del [Apartado 2](../componentes_y_placa_base)).
   * `ej3_1_puertos.png` y `ej3_2_redes.png` (del [Apartado 3](../puertos_perifericos_y_redes)).

---

## 🛠️ Guía visual paso a paso en LibreOffice Writer

> ℹ️ **Cómo leer esta guía:** Cada paso empieza con una **ficha corta** (*Qué haces · Dónde haces clic · Comprueba*) y la **imagen de resultado esperado**. Cuando necesites las medidas exactas o los menús en **catalán (LliureX)**, abre el desplegable **«📋 Ver paso a paso detallado»**. Las etiquetas indican qué pasos son **`⭐ Imprescindible`** y cuáles completan el **`🚀 Nivel completo`**.
{: .alert-info}

<div id="chk-act2" style="background:#f8fafc;border:2px solid #157878;border-radius:12px;padding:14px 16px;margin:16px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0e5a5a;font-size:1rem;">✅ Mi progreso en la Actividad 2</strong>
    <div style="display:flex;align-items:center;gap:8px;">
      <span class="chk-count" style="background:#e6f4f3;color:#0e5a5a;padding:3px 10px;border-radius:999px;font-weight:700;font-size:0.85rem;">0 / 8 hechos</span>
      <button type="button" class="chk-reset" style="background:#e2e8f0;color:#334155;border:1px solid #cbd5e1;border-radius:6px;padding:3px 9px;font-size:0.8rem;font-weight:600;cursor:pointer;">Reiniciar</button>
    </div>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:6px 14px;font-size:0.9rem;color:#1e293b;">
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p1"> <span><strong>Paso 1:</strong> Portada ⭐</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p2"> <span><strong>Paso 2:</strong> Encabezado y pie ⭐</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p3"> <span><strong>Paso 3:</strong> Texto y siglas 🚀</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p4"> <span><strong>Paso 4:</strong> Placa Base 1–8 ⭐</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p5"> <span><strong>Paso 5:</strong> Panel trasero 🚀</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p6"> <span><strong>Paso 6:</strong> Tabla 4×7 ⭐</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p7"> <span><strong>Paso 7:</strong> 2 columnas + capturas 🚀</span></label>
    <label style="display:flex;align-items:center;gap:7px;cursor:pointer;"><input type="checkbox" data-key="p8"> <span><strong>Entrega:</strong> .odt + .pdf en Aules ⭐</span></label>
  </div>
</div>

![](../images/interfaz_writer_anotada.png)
{: .img .img-650}

**Interfaz anotada de LibreOffice Writer: dónde encontrar guardar/PDF, menús, clonar formato, resaltado, listas y estilos de página**
{: .centrado}

---

### Paso 1. Portada limpia con Estilo *Primera página* (Hoja 1)

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #157878;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Hoja 1 · Crea tu archivo y diseña la portada</strong>
    <span style="background:#fef3c7;color:#92400e;border:1px solid #fcd34d;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">⭐ Imprescindible</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Creas el archivo <code>.odt</code>, pones marco y fondo suave a la portada y saltas a la Hoja 2.</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> Panel <strong>Estilos (F11)</strong> → 4º icono → doble clic en <em>Primera página</em> · Luego <em>Insertar → Más saltos → Salto manual</em>.</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> Hoja 1 con marco azul y fondo claro; cursor en Hoja 2 blanca.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 1</div>
      <a href="./resultado_paso1_portada.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso1_portada.png" alt="Meta visual Paso 1: Portada" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso1_portada.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li>Abre <strong>LibreOffice Writer</strong> y guarda ya el documento en <code>Documentos/1ESO/TRDR/Tema_3/</code> con el nombre exacto: <strong><code>actividad2_radiografia_pc_tuapellido_tunombre.odt</code></strong></li>
      <li><strong>Aplica el estilo de página <code>Primera página</code> (<em>Primera pàgina</em>):</strong>
        <ul>
          <li>En el panel lateral derecho, haz clic en <strong>Estilos</strong> (<em>Estils</em>, una <code>A</code> con pincel, o pulsa <kbd>F11</kbd>).</li>
          <li>Arriba, haz clic en el <strong>4º icono: Estilos de página</strong> (<em>Estils de pàgina</em>).</li>
          <li>Haz <strong>doble clic sobre <code>Primera página</code></strong> (<em>Primera pàgina</em>). Comprueba abajo que pone «Primera página» / «Primera pàgina».</li>
        </ul>
      </li>
      <li><strong>Configura márgenes, borde y fondo de la portada:</strong>
        <ul>
          <li>Menú superior: <strong>Formato → Estilo de página...</strong> (<em>Format → Estil de pàgina...</em>)</li>
          <li>Pestaña <strong>Página</strong> (<em>Pàgina</em>): cuatro márgenes en <strong><code>2,00 cm</code></strong>.</li>
          <li>Pestaña <strong>Bordes</strong> (<em>Vores</em>): icono de <strong>4 bordes exteriores</strong>, grosor <strong><code>1,50 pt</code></strong>, color <strong>Azul oscuro</strong>, <em>Separación</em> (<em>Separació</em>): <strong><code>1,00 cm</code></strong> en los 4 lados.</li>
          <li>Pestaña <strong>Área → Color</strong> (<em>Àrea → Color</em>): tono <strong>azul o gris pastel muy claro</strong>. Pulsa <em>Aceptar</em> (<em>D'acord</em>).</li>
        </ul>
      </li>
      <li><strong>Escribe el texto de tu portada:</strong>
        <ul>
          <li>Pulsa <kbd>Enter</kbd> 4 veces. Centrado (<em>Centrat</em>), fuente <strong>Liberation Sans</strong>, <strong><code>26 pt</code></strong>, <strong>Negrita</strong> (<em>Negreta</em>), <strong>Azul oscuro</strong>: <strong><code>RADIOGRAFÍA COMPLETA DEL PC</code></strong></li>
          <li>Debajo, escribe: <strong><code>Manual Técnico de Placa Base, Puertos Traseros y Conectividad (2026)</code></strong></li>
          <li>Selecciónalo → <strong>Formato → Carácter... → Efectos tipográficos</strong> (<em>Format → Caràcter... → Efectes de font</em>) → elige <strong>Versalitas</strong> (<em>Versaletes</em>), <strong><code>14 pt</code></strong>, centrado, gris oscuro.</li>
          <li>Abajo, <strong>alineado a la derecha</strong> (<em>Alinea a la dreta</em>, <code>12 pt</code>): tu <strong>Nombre y Apellidos</strong>, <strong><code>1º ESO</code></strong>, <strong><code>TRDR</code></strong> y <strong><code>Curso 2026-2027</code></strong>.</li>
        </ul>
      </li>
      <li><strong>Salto de Página Manual hacia la Hoja 2:</strong> <strong>Insertar → Más saltos → Salto manual...</strong> (<em>Insereix → Més salts → Salt manual...</em>) → <strong>Salto de página</strong> (<em>Salt de pàgina</em>) → en <strong>Estilo</strong> elige <strong><code>Estilo de página predeterminado</code></strong> (<em>Estil de pàgina per defecte</em>) → <em>Aceptar</em> (<em>D'acord</em>).</li>
    </ol>
    <p style="margin:6px 0 2px;font-size:0.87rem;color:#065f46;"><strong>✅ Punto de control 1:</strong> Hoja 1 con marco azul y cursor en Hoja 2 blanca. Pulsa <kbd>Ctrl</kbd> + <kbd>S</kbd> para guardar.</p>
  </details>
</div>

---

### Paso 2. Encabezado y Pie de página con Campos Dinámicos (Hoja 2 en adelante)

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #157878;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Hoja 2+ · Fecha automática y numeración dinámica</strong>
    <span style="background:#fef3c7;color:#92400e;border:1px solid #fcd34d;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">⭐ Imprescindible</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Añades un encabezado con <em>Fecha automática</em> y un pie con <code>Página X de Y</code> solo desde la Hoja 2.</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> Clic arriba/abajo de la Hoja 2 → <strong>Insertar → Campo</strong> (<em>Fecha</em>, <em>Número de página</em>, <em>Total de páginas</em>).</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> La Portada (Hoja 1) <strong>NO</strong> tiene cabecera ni número; la Hoja 2 muestra <code>Página 2 de 2</code>.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 2</div>
      <a href="./resultado_paso2_encabezado_pie.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso2_encabezado_pie.png" alt="Meta visual Paso 2: Encabezado y pie" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso2_encabezado_pie.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li><strong>Encabezado con Fecha automática:</strong>
        <ul>
          <li>Haz clic en el margen superior de la Hoja 2 y pulsa <strong>Cabecera (Estilo de página predeterminado) +</strong> (<em>Capçalera (Estil de pàgina per defecte) +</em>).</li>
          <li>A la izquierda (<code>10 pt</code>): <strong><code>Tema 3 · Radiografía Completa del PC</code></strong></li>
          <li>Pulsa <kbd>Tab</kbd> dos veces e inserta <strong>Insertar → Campo → Fecha</strong> (<em>Insereix → Camp → Data</em>).</li>
          <li>Con el cursor en el encabezado: <strong>Formato → Párrafo... → Bordes</strong> (<em>Format → Paràgraf... → Vores</em>) → añade solo un <strong>borde inferior</strong> de <strong><code>0,50 pt</code></strong> azul.</li>
        </ul>
      </li>
      <li><strong>Pie de página con <code>Página X de Y</code>:</strong>
        <ul>
          <li>Haz clic en el margen inferior de la Hoja 2 y pulsa <strong>Pie de página (Estilo de página predeterminado) +</strong> (<em>Peu de pàgina (Estil de pàgina per defecte) +</em>).</li>
          <li>A la izquierda (<code>10 pt</code>): tu <strong>Nombre y Apellidos</strong>.</li>
          <li>Pulsa <kbd>Tab</kbd> dos veces y escribe <code>Página </code> + <strong>Insertar → Campo → Número de página</strong> (<em>Número de pàgina</em>) + <code> de </code> + <strong>Insertar → Campo → Total de páginas</strong> (<em>Recompte de pàgines</em>).</li>
        </ul>
      </li>
      <li><strong>Verificación:</strong> Sube a la Hoja 1 (Portada) y confirma que sigue limpia sin cabecera ni pie.</li>
    </ol>
  </details>
</div>

---

### Paso 3. Apartado 1 · Introducción al Hardware (Títulos y Párrafos)

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #2563eb;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Hoja 2 · Título azul con fondo y 2 párrafos con siglas resaltadas</strong>
    <span style="background:#e0e7ff;color:#3730a3;border:1px solid #a5b4fc;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">🚀 Nivel completo</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Escribes el título 1 (borde y fondo azul suave) y 2 párrafos cortos explicando Placa Base/CPU y RAM/SSD/HDD.</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> <strong>Formato → Párrafo...</strong> (justificado, sangría 1 cm, interlineado 1,5) · Icono <strong>🖍️ Resaltado amarillo</strong> para las siglas.</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> Título sombreado, párrafos alineados por ambos lados y siglas <code>CPU</code>, <code>RAM</code>, <code>SSD NVMe</code> y <code>HDD</code> en amarillo.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 3</div>
      <a href="./resultado_paso3_formato_parrafo.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso3_formato_parrafo.png" alt="Meta visual Paso 3: Formato de párrafo" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso3_formato_parrafo.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li>En el cuerpo de la Hoja 2, escribe: <strong><code>1. El corazón del ordenador: Placa Base, CPU, RAM y SSD</code></strong> (<strong>Liberation Sans</strong>, <code>14 pt</code>, <strong>Negrita</strong>, azul oscuro).</li>
      <li>Ve a <strong>Formato → Párrafo...</strong> (<em>Format → Paràgraf...</em>):
        <ul>
          <li><strong>Bordes</strong> (<em>Vores</em>): borde inferior (<code>1,50 pt</code>, azul oscuro).</li>
          <li><strong>Área → Color</strong> (<em>Àrea → Color</em>): azul pastel muy claro.</li>
          <li><strong>Sangrías y espaciado</strong> (<em>Sagnats i espaiat</em>): <code>0,35 cm</code> encima (<em>Sobre el paràgraf</em>) y <code>0,25 cm</code> debajo (<em>Sota el paràgraf</em>).</li>
        </ul>
      </li>
      <li><strong>Redacta 2 párrafos con tus palabras</strong> (4–5 líneas cada uno):
        <ul>
          <li><strong>Párrafo 1:</strong> qué hace la <strong>Placa Base</strong> y por qué la <strong>CPU</strong> necesita pasta térmica y disipador con ventilador.</li>
          <li><strong>Párrafo 2:</strong> diferencia entre <strong>Memoria RAM</strong> (temporal y volátil) y <strong>SSD NVMe M.2</strong> (permanente y ultrarrápido frente a <strong>HDD</strong>).</li>
        </ul>
      </li>
      <li>Selecciona ambos párrafos → <strong>Formato → Párrafo...</strong>: <strong>Justificado</strong> (<em>Justificat</em>), <strong>Primera línea: <code>1,00 cm</code></strong> (<em>Primera línia</em>), <strong>Interlineado: <code>1,5 líneas</code></strong> (<em>Interlineat: 1,5 línies</em>) y <strong>Bajo el párrafo: <code>0,25 cm</code></strong> (<em>Sota el paràgraf</em>).</li>
      <li>Pon en <strong>negrita y color azul</strong> al menos 4 palabras clave y aplica <strong>resaltado amarillo</strong> (<em>Color de realçament dels caràcters</em>) a <strong><code>CPU</code></strong>, <strong><code>RAM</code></strong>, <strong><code>SSD NVMe</code></strong> y <strong><code>HDD</code></strong>.</li>
    </ol>
  </details>
</div>

---

### Paso 4. Apartado 2 · Lámina Muda 1 (Placa Base) y Lista Numerada 1–8

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #157878;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Placa Base · Imagen con leyenda + lista de 8 componentes</strong>
    <span style="background:#fef3c7;color:#92400e;border:1px solid #fcd34d;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">⭐ Imprescindible</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Insertas la Lámina Muda 1 con leyenda automática y nombras los puntos del <strong>1 al 8</strong> en lista numerada.</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> <strong>Insertar → Imagen...</strong> → clic derecho → <strong>Insertar leyenda...</strong> · Botón <strong>Lista numerada (F12)</strong>.</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> Aparece <code>Ilustración 1</code> debajo de la imagen y los 8 componentes explicados debajo.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 4</div>
      <a href="./resultado_paso4_placa_base_lista.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso4_placa_base_lista.png" alt="Meta visual Paso 4: Placa Base y lista 1-8" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso4_placa_base_lista.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li>Escribe el título <strong><code>2. Radiografía interna: Los 8 puntos clave de la Placa Base</code></strong> usando la brocha <strong>Clonar formato</strong> (<em>Clona el format</em>) para copiar el estilo azul del Paso 3.</li>
      <li><strong>Insertar → Imagen...</strong> (<em>Insereix → Imatge...</em>) → elige <code>placa_base_lamina_muda.png</code>, ajústala a <strong><code>13,5 cm</code></strong> de ancho y céntrala.</li>
      <li><strong>Leyenda automática:</strong> clic derecho en la imagen → <strong>Insertar leyenda...</strong> (<em>Insereix una llegenda...</em>) → Categoría <strong><code>Ilustración</code></strong> (<em>Il·lustració</em>), Texto: <code>Interior de una placa base moderna numerada del 1 al 8</code>.</li>
      <li>Debajo, activa <strong>Lista Numerada</strong> (<em>Llista numerada</em>, <kbd>F12</kbd>) y completa los 8 puntos con el nombre en negrita y una frase clara:
        <ol style="margin:6px 0 0 18px;">
          <li><strong>Zócalo de la CPU (<em>Socket</em>):</strong> ...</li>
          <li><strong>Ranuras de Memoria RAM (DDR4 / DDR5):</strong> ...</li>
          <li><strong>Ranura M.2 para SSD NVMe:</strong> ...</li>
          <li><strong>Ranura PCI Express x16 (GPU):</strong> ...</li>
          <li><strong>Conectores SATA:</strong> ...</li>
          <li><strong>Conector ATX de alimentación (24 pines):</strong> ...</li>
          <li><strong>Chipset y Pila CMOS (<code>CR2032</code>):</strong> ...</li>
          <li><strong>Panel trasero de puertos integrados:</strong> ...</li>
        </ol>
      </li>
    </ol>
  </details>
</div>

---

### Paso 5. Apartado 3 · Panel Trasero 2026 y Lista Multinivel

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #2563eb;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Hoja nueva · Lámina Muda 2 y sublistas [E] / [S] / [E/S]</strong>
    <span style="background:#e0e7ff;color:#3730a3;border:1px solid #a5b4fc;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">🚀 Nivel completo</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Insertas la Lámina Muda 2 y explicas los 8 puertos indicando si sus periféricos son <code>[ENTRADA]</code>, <code>[SALIDA]</code> o <code>[ENTRADA/SALIDA]</code>.</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> <kbd>Ctrl+Enter</kbd> (nueva hoja) · <strong>Lista numerada</strong> + <kbd>Enter</kbd> y <kbd>Tab</kbd> para crear sublista con viñetas.</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> Se ve <code>Ilustración 2</code>, los números <code>1–8</code> y sublistas con viñeta (➤ o ✔) nombrando <strong>PS/2</strong> y <strong>VGA</strong>.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 5</div>
      <a href="./resultado_paso5_panel_trasero_multinivel.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso5_panel_trasero_multinivel.png" alt="Meta visual Paso 5: Panel trasero y lista multinivel" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso5_panel_trasero_multinivel.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li>Pulsa <kbd>Ctrl</kbd> + <kbd>Enter</kbd> y escribe el título (clonando estilo azul): <strong><code>3. El panel trasero en 2026: Puertos y periféricos de Entrada, Salida y Mixtos</code></strong></li>
      <li>Inserta <code>panel_trasero_lamina_muda.png</code> a <strong><code>15 cm</code></strong> centrada y añade su <strong>Leyenda Automática</strong> (<em>Insereix una llegenda...</em>, categoría <em>Il·lustració</em>: <code>Ilustración 2: Panel trasero de puertos numerado del 1 al 8</code>).</li>
      <li>Crea una <strong>Lista Numerada del 1 al 8</strong> (<em>Llista numerada</em>). Dentro de cada número pulsa <kbd>Enter</kbd> + <kbd>Tab</kbd> para abrir una <strong>sublista con viñetas personalizadas</strong> (<strong>Formato → Numeración y viñetas → Viñetas</strong> / <em>Format → Pics i numeració... → Pics</em>, p. ej. <code>➤</code> o <code>✔</code>):
        <ul>
          <li>Qué transmite cada puerto (mencionando en el <strong>1</strong> y el <strong>3</strong> cómo sustituyeron a los antiguos <strong>PS/2</strong> y <strong>VGA</strong>).</li>
          <li>Qué periféricos se conectan indicando <strong><code>[ENTRADA]</code></strong>, <strong><code>[SALIDA]</code></strong> o <strong><code>[ENTRADA/SALIDA]</code></strong>.</li>
        </ul>
      </li>
    </ol>
  </details>
</div>

---

### Paso 6. Apartado 4 · Tabla Resumen Avanzada (4 columnas × 7 filas)

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #157878;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Tabla técnica · Fila 1 combinada y texto centrado verticalmente</strong>
    <span style="background:#fef3c7;color:#92400e;border:1px solid #fcd34d;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">⭐ Imprescindible</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Creas una tabla <code>4×7</code> con los 5 elementos clave (CPU, RAM, SSD NVMe, USB-C y Fibra+Ethernet).</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> <strong>Tabla → Insertar tabla...</strong> (<kbd>Ctrl+F12</kbd>) · Clic derecho en Fila 1 → <strong>Combinar celdas</strong>.</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> Fila 1 unida en azul oscuro con letra blanca, Fila 2 azul claro y las 5 filas rellenas.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 6</div>
      <a href="./resultado_paso6_tabla_avanzada.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso6_tabla_avanzada.png" alt="Meta visual Paso 6: Tabla avanzada" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso6_tabla_avanzada.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li>Escribe el título (estilo azul): <strong><code>4. Tabla resumen técnico de componentes y conectividad</code></strong></li>
      <li><strong>Tabla → Insertar tabla...</strong> (<em>Taula → Insereix una taula...</em>, <kbd>Ctrl</kbd> + <kbd>F12</kbd>): <strong><code>4 columnas</code> y <code>7 filas</code></strong>.</li>
      <li><strong>Combina la Fila 1:</strong> selecciona las 4 celdas → clic derecho → <strong>Combinar celdas</strong> (<em>Fusiona les cel·les</em>). Escribe centrado, negrita y letra blanca: <strong><code>CUADRO RESUMEN DE HARDWARE Y RED DEL PC (2026)</code></strong> con fondo de celda azul oscuro.</li>
      <li><strong>Fila 2 (cabeceras, azul claro, negrita centrada):</strong> <code>Elemento / Tecnología</code> | <code>Categoría</code> | <code>Función principal</code> | <code>Ejemplo o dato clave en 2026</code></li>
      <li><strong>Filas 3 a 7:</strong> completa estos 5 elementos: <code>Procesador (CPU)</code> · <code>Memoria RAM</code> · <code>Unidad SSD NVMe M.2</code> · <code>Puerto USB-C</code> · <code>Fibra óptica + Ethernet (RJ-45)</code>.</li>
      <li><strong>Formato obligatorio:</strong> selecciona toda la tabla → clic derecho → <strong>Propiedades de la tabla...</strong> (<em>Propietats de la taula...</em>):
        <ul>
          <li><strong>Flujo del texto</strong> (<em>Flux del text</em>): <strong>Alineación vertical: Centrado</strong> (<em>Alineació vertical: Centrat</em>).</li>
          <li><strong>Bordes</strong> (<em>Vores</em>): exterior <strong><code>1,50 pt</code></strong> (azul oscuro) e interiores <strong><code>0,50 pt</code></strong> (gris claro).</li>
        </ul>
      </li>
    </ol>
  </details>
</div>

---

### Paso 7. Apartado 5 · Sección a 2 Columnas con las 4 Capturas

<div style="background:#ffffff;border:1px solid #cbd5e1;border-left:5px solid #2563eb;border-radius:12px;padding:14px 16px;margin:12px 0;">
  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px;">
    <strong style="color:#0f172a;font-size:1rem;">Última hoja · Tus 4 ejercicios interactivos en 2 columnas</strong>
    <span style="background:#e0e7ff;color:#3730a3;border:1px solid #a5b4fc;padding:2px 9px;border-radius:999px;font-size:0.78rem;font-weight:700;">🚀 Nivel completo</span>
  </div>
  <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:16px;align-items:center;">
    <div style="display:flex;flex-direction:column;gap:8px;font-size:0.92rem;color:#1e293b;">
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🎯 Qué haces:</strong> Creas un bloque a 2 columnas con línea divisoria y pegas tus 4 capturas resueltas al 100 % en verde.</div>
      <div style="background:#f8fafc;border-radius:8px;padding:8px 10px;"><strong>🧭 Dónde haces clic:</strong> <kbd>Ctrl+Enter</kbd> · <strong>Insertar → Sección...</strong> → <em>2 columnas</em> + línea vertical + fondo suave.</div>
      <div style="background:#ecfdf5;border:1px solid #a7f3d0;border-radius:8px;padding:8px 10px;"><strong>✅ Comprueba:</strong> 2 capturas a la izquierda (<code>2.1</code> y <code>2.2</code>) y 2 a la derecha (<code>3.1</code> y <code>3.2</code>) bien visibles.</div>
    </div>
    <div style="text-align:center;">
      <div style="font-size:0.78rem;font-weight:700;color:#475569;text-transform:uppercase;margin-bottom:5px;">👀 Meta visual del Paso 7</div>
      <a href="./resultado_paso7_seccion_2_columnas.png" target="_blank" rel="noopener" title="Haz clic para ampliar"><img src="./resultado_paso7_seccion_2_columnas.png" alt="Meta visual Paso 7: Sección a 2 columnas" style="width:100%;max-width:340px;height:auto;border:1px solid #cbd5e1;border-radius:8px;box-shadow:0 3px 10px rgba(15,23,42,0.08);"></a>
      <div style="font-size:0.8rem;margin-top:4px;"><a href="./resultado_paso7_seccion_2_columnas.png" target="_blank" rel="noopener">🔍 Ampliar imagen en nueva pestaña</a></div>
    </div>
  </div>
  <details style="margin-top:12px;background:#f8fafc;border:1px solid #dbe3ec;border-radius:8px;padding:8px 12px;">
    <summary style="cursor:pointer;font-weight:700;color:#1e3a8a;font-size:0.9rem;">📋 Ver paso a paso detallado y nombres en catalán (LliureX)</summary>
    <ol style="margin:10px 0 6px 20px;font-size:0.9rem;line-height:1.5;color:#1e293b;">
      <li>Pulsa <kbd>Ctrl</kbd> + <kbd>Enter</kbd> y escribe el título (estilo azul): <strong><code>5. Evidencias de práctica en clase: Ejercicios interactivos resueltos</code></strong></li>
      <li><strong>Insertar → Sección...</strong> (<em>Insereix → Secció...</em>):
        <ul>
          <li>Pestaña <strong>Columnas</strong> (<em>Columnes</em>): <strong><code>2 columnas</code></strong>, <strong>Espaciado</strong> (<em>Espaiat</em>): <strong><code>0,60 cm</code></strong>, activa <strong>Línea de separación</strong> (<em>Línia de separació</em>, <strong>Sólido</strong> / <em>Sòlid</em>, <code>0,50 pt</code>).</li>
          <li>Pestaña <strong>Área → Color</strong> (<em>Àrea → Color</em>): gris o verde muy suave → <em>Insertar</em> (<em>Insereix</em>).</li>
        </ul>
      </li>
      <li>Inserta tus 4 capturas al 100 % en verde con un pequeño título encima de cada una:
        <ul>
          <li><strong>Columna izquierda:</strong> <code>ej2_1_placa_base.png</code> y <code>ej2_2_memorias.png</code>.</li>
          <li><strong>Columna derecha:</strong> <code>ej3_1_puertos.png</code> y <code>ej3_2_redes.png</code>.</li>
        </ul>
      </li>
    </ol>
  </details>
</div>

<script>
(function() {
  var box = document.getElementById('chk-act2');
  if (!box) return;
  var storeKey = 'trdr_t3_act2_v1';
  var checks = box.querySelectorAll('input[type="checkbox"]');
  var counter = box.querySelector('.chk-count');
  var saved = {};
  try { saved = JSON.parse(localStorage.getItem(storeKey) || '{}'); } catch (e) {}
  function update() {
    var done = 0;
    checks.forEach(function(c) { if (c.checked) done++; });
    counter.textContent = done + ' / ' + checks.length + ' hechos';
  }
  checks.forEach(function(c) {
    if (saved[c.dataset.key]) c.checked = true;
    c.addEventListener('change', function() {
      saved[c.dataset.key] = c.checked;
      try { localStorage.setItem(storeKey, JSON.stringify(saved)); } catch (e) {}
      update();
    });
  });
  box.querySelector('.chk-reset').addEventListener('click', function() {
    checks.forEach(function(c) { c.checked = false; });
    saved = {};
    try { localStorage.removeItem(storeKey); } catch (e) {}
    update();
  });
  update();
})();
</script>

---

## 🚦 Semáforo antes de entregar en Aules

<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(190px,1fr));gap:10px;margin:12px 0;">
  <div style="background:#ecfdf5;border:1px solid #6ee7b7;border-radius:10px;padding:10px 12px;font-size:0.88rem;color:#065f46;"><strong>🟢 Portada limpia</strong><br>Sin cabecera ni número en la Hoja 1.</div>
  <div style="background:#ecfdf5;border:1px solid #6ee7b7;border-radius:10px;padding:10px 12px;font-size:0.88rem;color:#065f46;"><strong>🟢 2 Láminas mudas</strong><br>Con <code>Ilustración 1</code> y <code>2</code> y listas 1–8.</div>
  <div style="background:#ecfdf5;border:1px solid #6ee7b7;border-radius:10px;padding:10px 12px;font-size:0.88rem;color:#065f46;"><strong>🟢 Tabla 4×7</strong><br>Fila 1 combinada y 5 elementos completos.</div>
  <div style="background:#ecfdf5;border:1px solid #6ee7b7;border-radius:10px;padding:10px 12px;font-size:0.88rem;color:#065f46;"><strong>🟢 4 capturas verdes</strong><br>En 2 columnas y archivos bien nombrados.</div>
  <div style="background:#fffbeb;border:1px solid #fcd34d;border-radius:10px;padding:10px 12px;font-size:0.88rem;color:#92400e;"><strong>🟡 Doble entrega</strong><br>Subes <code>.odt</code> y <code>.pdf</code> (y copia en OneDrive).</div>
</div>

## 📤 Guardado en OneDrive y Entregas en Aules

1. Revisa con la vista previa que todas las páginas están ordenadas y sin huecos vacíos raros.
2. Guarda tu documento editable (**`actividad2_radiografia_pc_tuapellido_tunombre.odt`**) y expórtalo a PDF (**`Archivo` -> `Exportar a` -> `Exportar directamente a PDF`** / *Fitxer -> Exporta com a -> Exporta directament a PDF* -> **`actividad2_radiografia_pc_tuapellido_tunombre.pdf`**).
3. Sube ambos archivos a tu carpeta **`1ESO/TRDR/Tema_3`** de **OneDrive (`@edu.gva.es`)** como copia de seguridad.

> Deberás entregar en la tarea de **Aules** los siguientes **dos archivos**:
- **`actividad2_radiografia_pc_tuapellido_tunombre.odt`** *(archivo editable de LibreOffice Writer)*
- **`actividad2_radiografia_pc_tuapellido_tunombre.pdf`** *(documento final exportado en PDF)*

---

## 📊 Rúbrica de Evaluación (máx. 10 puntos)

| Criterio | Nivel 1<br>(Insuficiente) | Nivel 2<br>(Básico) | Nivel 3<br>(Adecuado) | Nivel 4<br>(Excelente) |
| :--- | :--- | :--- | :--- | :--- |
| **1. Portada (Estilo Primera página + Versalitas) y Encabezado/Pie con Campos Dinámicos**<br>*(máx. 2 puntos)* | **0 puntos:** No crea portada diferenciada ni añade encabezados o pies de página. | **0,5 puntos:** Crea una portada pero sin usar el estilo *Primera página* (aparece numerada), omite las versalitas o escribe el número de página a mano sin campos dinámicos. | **1 punto:** Aplica *Primera página* y añade campos dinámicos (`Fecha` y `Página X de Y`), pero falla en el borde/fondo de la portada, en las versalitas del subtítulo o en la línea del encabezado. | **2 puntos:** Portada impecable con estilo *Primera página* (márgenes 2 cm, borde 1,5 pt, fondo suave, versalitas y salto manual sin numerar) y páginas de contenido con encabezado (`Fecha`) y pie dinámico (`Página X de Y`). |
| **2. Formato de carácter/párrafo y Radiografía de la Placa Base (Lámina 1 + Leyenda + Lista 1..8)**<br>*(máx. 2 puntos)* | **0 puntos:** No redacta los párrafos iniciales, no inserta la lámina de la placa base ni identifica los 8 componentes. | **0,5 puntos:** Texto sin justificar ni sangría/interlineado 1,5, o identifica menos de 5 componentes de la placa base y olvida la leyenda automática. | **1 punto:** Párrafos bien formateados y los 8 componentes identificados en lista numerada, pero omite la leyenda automática (`Ilustración 1`), el resaltado de siglas o algún formato de título. | **2 puntos:** Títulos con borde inferior y sombreado, párrafos justificados (sangría 1 cm, interlineado 1,5, siglas resaltadas), Lámina Muda 1 con leyenda automática (`Ilustración 1`) y los 8 puntos explicados con rigor. |
| **3. Panel Trasero 2026 (Lámina 2 + Leyenda) y Lista Multinivel con Viñetas Personalizadas de Periféricos**<br>*(máx. 2 puntos)* | **0 puntos:** No inserta la lámina del panel trasero ni completa los puertos ni la clasificación de periféricos. | **0,5 puntos:** Enumera algunos puertos pero no utiliza sublistas con viñetas personalizadas ni clasifica los periféricos en Entrada, Salida y E/S. | **1 punto:** Inserta la lámina con los 8 bloques de puertos y periféricos, pero omite la leyenda automática (`Ilustración 2`), las viñetas personalizadas o la mención a PS/2 y VGA. | **2 puntos:** Lámina Muda 2 con leyenda automática (`Ilustración 2`) y lista multinivel impecable (números 1-8 + sublista con viñetas personalizadas) explicando puertos, evolución frente a PS/2-VGA y periféricos `[E]`, `[S]` y `[E/S]`. |
| **4. Tabla Avanzada Resumen (Celdas combinadas, fondos, centrado vertical y bordes)**<br>*(máx. 2 puntos)* | **0 puntos:** No incluye la tabla resumen de hardware y conectividad del Paso 6. | **0,5 puntos:** Inserta una tabla básica sin combinar la fila de supertítulo, sin colores de cabecera ni centrado vertical, o con datos incompletos. | **1 punto:** Completa los 5 elementos en la tabla con colores de fondo, pero olvida combinar las celdas de la Fila 1, el centrado vertical de celdas o los bordes diferenciados. | **2 puntos:** Tabla 4x7 impecable con Fila 1 combinada (fondo azul oscuro y texto blanco), cabeceras sombreadas, texto centrado verticalmente, bordes 1,5/0,5 pt y rigor técnico en los 5 elementos. |
| **5. Sección a 2 Columnas con las 4 Capturas de Ejercicios Interactivos y Entrega Dual (.odt/.pdf)**<br>*(máx. 2 puntos)* | **0 puntos:** No incluye las capturas de los ejercicios interactivos de clase ni entrega los archivos requeridos. | **0,5 puntos:** Pega menos de 3 capturas, no están resueltas al 100 % en verde, no crea la sección a 2 columnas o entrega solo uno de los formatos (`.odt` o `.pdf`). | **1 punto:** Incluye las 4 capturas resueltas al 100 % y entrega `.odt` y `.pdf`, pero no las organiza dentro de una Sección a 2 columnas con línea separadora. | **2 puntos:** Crea una Sección a 2 columnas con línea separadora y fondo pastel integrando las 4 capturas de los ejercicios `2.1`, `2.2`, `3.1` y `3.2` al 100 % en verde, con copia en OneDrive y entrega dual (`.odt` y `.pdf`). |
| **6. Entrega en plazo**<br>*(máx. 0 puntos)* | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso muy grave sin justificación. | **-1,5 puntos:** Entrega con un retraso importante respecto al plazo establecido en Aules. | **-1 punto:** Entrega con un pequeño retraso respecto a la fecha y hora límite de entrega. | **0 puntos:** Entrega puntual de los archivos en Aules dentro del plazo establecido. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

---

[👈 Volver al Apartado 3 (Puertos y redes)](../puertos_perifericos_y_redes) | [🏠 Índice del Tema 3](../index) | [👉 Ir al Apartado 4 (Sostenibilidad y Word Online)](../sostenibilidad_y_obsolescencia)
