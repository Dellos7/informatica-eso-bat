---
layout: default
title: Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D
description: Selección de modelos abiertos de IA local, diseño en simulador 3D de dos alternativas de servidor (Docker + IA) y puestos de trabajo con sistema operativo y prueba de encendido, licencias, presupuestos, contraste con mercado real, sostenibilidad e informe técnico (.odt y .pdf) en LibreOffice Writer.
---

# Actividad 1. Diseño hardware de la oficina y servidores de IA local en simulador 3D

> [📊 **Presentación de hardware**](../../../../presentaciones/hardware/) · [🤖 **Presentación de IA local**](../../../../presentaciones/ia-local/) · [🧮 **Estimador de VRAM**](../../../../presentaciones/ia-local/#slide-11) · [🛠️ **Guía IA local en Docker**](../guia-ia-local-docker) · [🖥️ **Simulador 3D**](https://dlopezcastellote.dev/pcbuildsimulator3d/){: target="_blank" rel="noopener"} · [🏠 **Tema 3**](../)
{: .alert-info}

Una pequeña empresa abre una oficina con **6 puestos de trabajo** (**4 de administración/ofimática** y **2 técnicos**) y **1 servidor local 24/7** (Docker + asistentes de IA local). Tiene **prohibido enviar datos confidenciales** (clientes, contabilidad o código fuente) a la nube, así que diseñarás su infraestructura completa en **4 fases** usando las pestañas de abajo.

![Resumen visual de los 6 puestos de trabajo y el servidor local de la oficina](./resumen-oficina.png)

> **Trabajo individual y uso de la IA:** actividad individual. La inteligencia artificial externa está **prohibida** para redactar el informe o hacer tus cálculos salvo autorización expresa del profesor.
{: .alert-info}

---

## 🧭 Desarrollo paso a paso

<style>
.act-tabs-wrap {
  margin: 1.2rem 0 1.8rem;
  border: 1.5px solid #cbd5e1;
  border-radius: 14px;
  background: #ffffff;
  box-shadow: 0 8px 24px rgba(15, 23, 42, 0.06);
  overflow: hidden;
}
.act-tab-bar {
  display: flex;
  flex-wrap: nowrap;
  overflow-x: auto;
  background: #0f2d38;
  border-bottom: 3px solid #157878;
  scrollbar-width: thin;
}
.act-tab-btn {
  flex: 1 0 auto;
  appearance: none;
  border: none;
  background: transparent;
  color: rgba(255, 255, 255, 0.82);
  font-family: inherit;
  font-size: 0.9rem;
  font-weight: 700;
  padding: 0.85rem 1rem;
  cursor: pointer;
  white-space: nowrap;
  border-right: 1px solid rgba(255, 255, 255, 0.1);
  transition: background 0.15s, color 0.15s;
}
.act-tab-btn:last-child { border-right: none; }
.act-tab-btn:hover { background: rgba(255, 255, 255, 0.12); color: #ffffff; }
.act-tab-btn.active {
  background: #157878;
  color: #ffffff;
  box-shadow: inset 0 -3px 0 #2dd4bf;
}
.act-tab-btn:focus-visible { outline: 2px solid #2dd4bf; outline-offset: -2px; }
.act-tab-panel {
  display: none;
  padding: 1.4rem 1.6rem 1.5rem;
  animation: actFade 0.2s ease-out;
}
.act-tab-panel.active { display: block; }
@keyframes actFade {
  from { opacity: 0; transform: translateY(4px); }
  to   { opacity: 1; transform: translateY(0); }
}
.act-tab-panel h4 {
  margin: 0 0 0.7rem;
  font-size: 1.25rem;
  color: #0f2d38;
  border-bottom: 2px solid #e6f4f3;
  padding-bottom: 0.4rem;
}
.act-tab-panel h5 {
  margin: 1.15rem 0 0.45rem;
  font-size: 1.02rem;
  color: #0e5a5a;
}
.act-tab-panel p { margin: 0.5rem 0; line-height: 1.55; color: #1e293b; }
.act-tab-panel ul, .act-tab-panel ol { margin: 0.45rem 0 0.85rem; padding-left: 1.35rem; color: #1e293b; }
.act-tab-panel li { margin-bottom: 0.35rem; line-height: 1.5; }
.act-tab-panel table {
  width: 100%;
  border-collapse: collapse;
  margin: 0.65rem 0 1rem;
  font-size: 0.9rem;
  display: table;
}
.act-tab-panel th, .act-tab-panel td {
  padding: 0.55rem 0.7rem;
  border: 1px solid #dbe3ec;
  text-align: left;
  vertical-align: top;
}
.act-tab-panel th { background: #e6f4f3; color: #0e5a5a; font-weight: 700; }
.act-tab-panel tr:nth-child(even) td { background: #f8fafc; }
.act-table-scroll { overflow-x: auto; }
.act-alert {
  border-left: 5px solid #0ea5e9;
  background: #e0f2fe;
  color: #0f172a;
  border-radius: 8px;
  padding: 0.8rem 1rem;
  margin: 0.9rem 0;
  font-size: 0.92rem;
  line-height: 1.48;
}
.act-alert.warn { border-left-color: #eab308; background: #fef9c3; }
.act-alert.done { border-left-color: #16a34a; background: #dcfce7; color: #14532d; }
.act-alert.done strong { color: #14532d; }
.act-alert.tool {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 0.8rem;
  border-left-color: #157878;
  background: #e6f4f3;
}
.act-alert.tool > div { flex: 1 1 280px; min-width: 0; }
.act-cta {
  display: inline-block;
  background: #157878;
  color: #ffffff !important;
  text-decoration: none !important;
  font-weight: 700;
  font-size: 0.9rem;
  padding: 0.55rem 1rem;
  border-radius: 8px;
  white-space: nowrap;
}
.act-cta:hover { background: #0e5a5a; }
.act-figure {
  margin: 1rem 0 0.6rem;
  text-align: center;
}
.act-figure img {
  max-width: min(100%, 720px);
  width: 100%;
  height: auto;
  border: 1.5px solid #cbd5e1;
  border-radius: 10px;
  box-shadow: 0 4px 14px rgba(15, 23, 42, 0.08);
}
.act-figure figcaption {
  font-size: 0.84rem;
  color: #475569;
  margin-top: 0.35rem;
}
.act-nav {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 0.8rem;
  margin-top: 1.2rem;
  padding-top: 0.9rem;
  border-top: 1px solid #e2e8f0;
  flex-wrap: wrap;
}
.act-nav-btn {
  appearance: none;
  border: 1.5px solid #157878;
  background: #ffffff;
  color: #0e5a5a;
  font-family: inherit;
  font-size: 0.88rem;
  font-weight: 700;
  padding: 0.5rem 0.95rem;
  border-radius: 8px;
  cursor: pointer;
  text-decoration: none !important;
}
.act-nav-btn:hover { background: #e6f4f3; }
.act-nav-btn.primary { background: #157878; color: #ffffff !important; }
.act-nav-btn.primary:hover { background: #0e5a5a; border-color: #0e5a5a; }
.act-grid-2 {
  display: grid;
  grid-template-columns: minmax(0, 1fr) minmax(0, 1fr);
  gap: 1rem;
  margin: 0.7rem 0;
}
.act-grid-2 > * { min-width: 0; }
.act-mini-card {
  background: #f8fafc;
  border: 1.5px solid #cbd5e1;
  border-radius: 10px;
  padding: 0.9rem 1.05rem;
  min-width: 0;
}
.act-mini-card td:first-child a { white-space: nowrap; }
.act-mini-card h5 { margin: 0 0 0.45rem; }
@media (max-width: 760px) {
  .act-grid-2 { grid-template-columns: minmax(0, 1fr); }
  .act-tab-panel { padding: 1rem 1rem 1.2rem; }
  .act-tab-btn { font-size: 0.84rem; padding: 0.7rem 0.8rem; }
}
@media print {
  .act-tab-bar, .act-nav { display: none !important; }
  .act-tab-panel { display: block !important; page-break-inside: avoid; border-bottom: 2px solid #cbd5e1; }
}
</style>

<div class="act-tabs-wrap" id="act-tabs">
<div class="act-tab-bar" role="tablist" aria-label="Fases de la actividad">
<button type="button" class="act-tab-btn active" role="tab" aria-selected="true" aria-controls="panel-inicio" id="tab-inicio" data-tab="inicio">📋 Inicio y requisitos</button>
<button type="button" class="act-tab-btn" role="tab" aria-selected="false" aria-controls="panel-fase-1" id="tab-fase-1" data-tab="fase-1">1 · Modelos IA y VRAM</button>
<button type="button" class="act-tab-btn" role="tab" aria-selected="false" aria-controls="panel-fase-2" id="tab-fase-2" data-tab="fase-2">2 · Servidores A1 y A2</button>
<button type="button" class="act-tab-btn" role="tab" aria-selected="false" aria-controls="panel-fase-3" id="tab-fase-3" data-tab="fase-3">3 · Puestos B y C</button>
<button type="button" class="act-tab-btn" role="tab" aria-selected="false" aria-controls="panel-fase-4" id="tab-fase-4" data-tab="fase-4">4 · Informe (.odt / .pdf)</button>
</div>

<!-- ==================== PESTAÑA 0: INICIO Y REQUISITOS ==================== -->
<div class="act-tab-panel active" role="tabpanel" id="panel-inicio" aria-labelledby="tab-inicio">
<h4>🎯 Objetivos y mapa de la actividad</h4>
<ol>
<li>Elegir <strong>2 modelos abiertos de IA local</strong> a partir de un catálogo guiado y calcular su <strong>VRAM</strong> con el estimador de la presentación.</li>
<li>Diseñar en el Simulador 3D <strong>2 servidores locales (A1 y A2)</strong> con Docker, RAID 1 e IA, y <strong>2 perfiles de puestos (B y C)</strong> con su sistema operativo.</li>
<li>Justificar compatibilidad, conectividad de vídeo/red, <strong>licencias de SO</strong> (Linux vs. Windows <em>Retail</em>/<em>OEM</em>) y presupuestos totales.</li>
<li>Contrastar en tienda real el servidor recomendado, proponer medidas de eficiencia y sostenibilidad (<strong>RAEE</strong>) y entregar un informe en <code>.odt</code> y <code>.pdf</code>.</li>
</ol>

<h5>📋 Qué equipo debes diseñar (requisitos y presupuestos máximos)</h5>
<div class="act-table-scroll">
<table>
<thead>
<tr>
<th>Equipo</th>
<th>Carga de trabajo</th>
<th>Requisitos clave</th>
<th>SO y presupuesto máximo</th>
<th>Archivo JSON</th>
</tr>
</thead>
<tbody>
<tr>
<td><strong>Servidor A1</strong><br>(×1 · 24/7)</td>
<td>Docker + <strong>IA Escenario 1</strong> (ofimática) íntegra en VRAM</td>
<td>Eficiente 24/7, <strong>RAID 1</strong> en datos, NVMe rápido, buena ventilación, Ethernet cableada y monitor de mantenimiento</td>
<td>Linux servidor (0 €)<br><strong>Máx. 2.600 €</strong></td>
<td><code>servidor-a1-ia-ofimatica.json</code></td>
</tr>
<tr>
<td><strong>Servidor A2</strong><br>(×1 · 24/7)</td>
<td>Docker + <strong>IA Escenario 2</strong> (código, contexto largo y <strong>RAG</strong>)</td>
<td>Más VRAM, RAM y NVMe rápido, <strong>RAID 1</strong>, refrigeración robusta, <strong>red de alta velocidad</strong> y monitor de mantenimiento</td>
<td>Linux servidor (0 €)<br><strong>Máx. 5.500 €</strong></td>
<td><code>servidor-a2-ia-tecnica.json</code></td>
</tr>
<tr>
<td><strong>Perfil B</strong><br>(×4 puestos)</td>
<td>Ofimática, facturación, correo, Nextcloud y acceso web a la IA</td>
<td>Equilibrado y <strong>sin hardware innecesario</strong>, pantalla digital de oficina y red cableada</td>
<td>Linux o Windows<br><strong>Máx. 950 €</strong> (+lic.; máx. 1.100 €)</td>
<td><code>perfil-b-ofimatica.json</code></td>
</tr>
<tr>
<td><strong>Perfil C</strong><br>(×2 puestos)</td>
<td>Desarrollo, Packet Tracer, Docker local, VMs y acceso a IA técnica</td>
<td>Buen rendimiento multitarea, RAM y NVMe holgados, pantalla cómoda digital y red cableada</td>
<td>Linux o Windows<br><strong>Máx. 1.500 €</strong> (+lic.; máx. 1.750 €)</td>
<td><code>perfil-c-tecnico.json</code></td>
</tr>
</tbody>
</table>
</div>
<p style="font-size:0.84rem;color:#475569;margin-top:-0.5rem;"><em><strong>Debes ajustarte a estos presupuestos máximos</strong> (precios del simulador, diciembre de 2026; <code>≈</code> indica estimado). El tope de cada servidor limita qué tarjeta gráfica puedes montar y, por tanto, es un requisito clave al elegir tus modelos de IA en la Fase 1.</em></p>

<h5>🛠️ Claves rápidas del Simulador 3D</h5>
<ul>
<li><strong>Modos:</strong> si es tu primera vez, puedes empezar el <strong>Perfil B</strong> con la guía <strong>🎓 Modo Aprendizaje</strong> y usar <strong>🔧 Modo Libre</strong> en los demás.</li>
<li><strong>Atajos del catálogo:</strong> usa el buscador (<code>AM5</code>, <code>DDR4</code>, <code>2,5 Gbps</code>, <code>NAS</code>, <code>DisplayPort</code>…), el filtro <strong>«VRAM mínima»</strong> en <em>Tarjeta gráfica</em> y los <strong>Kits de RAM</strong> (doble canal de un clic).</li>
<li><strong>No avisa mientras montas:</strong> revisa el 3D (<strong>👁</strong>, <strong>Vista despiezada</strong>) y abre varias fichas a la vez. Al pulsar <strong>✔️ Comprobar compatibilidad</strong> predices el resultado; pedir pistas <strong>NO resta nota</strong> y el historial viaja en el JSON.</li>
<li><strong>Prueba de encendido y exportación:</strong> instala SO en los 4 equipos, pulsa <strong>⏻ Encender</strong> (debe llegar a <strong><code>¡Arranca!</code></strong>) y descarga también <strong>📄 Informe y presupuesto</strong> (<code>.odt</code>) para no copiar tablas a mano en LibreOffice Writer.</li>
</ul>

<div class="act-alert warn">
<strong>⚠️ Exporta cada montaje antes de reiniciar o cerrar:</strong> <strong>💾 Guardar</strong> solo persiste en este navegador y <strong>🗑️ Reiniciar</strong> borra piezas, <strong>✍ Mis decisiones</strong> y comprobaciones. Al acabar cada equipo, guarda su <code>.json</code> renombrado, su <code>.odt</code> y sus capturas.
</div>

<div class="act-nav">
<span></span>
<button type="button" class="act-nav-btn primary" data-goto="fase-1">Empezar Fase 1: Modelos IA y VRAM ▶</button>
</div>
</div>

<!-- ==================== PESTAÑA 1: FASE 1 ==================== -->
<div class="act-tab-panel" role="tabpanel" id="panel-fase-1" aria-labelledby="tab-fase-1">
<h4>1 · Selección de 2 modelos abiertos de IA local y cálculo de VRAM</h4>
<p>Los dos grandes catálogos públicos de modelos abiertos son <a href="https://ollama.com/library" target="_blank" rel="noopener"><strong>Ollama Library</strong> ↗</a> y <a href="https://huggingface.co/models" target="_blank" rel="noopener"><strong>Hugging Face — Models</strong> ↗</a>. Para que no te pierdas filtrando entre miles de entradas, en esta actividad trabajarás directamente con los <strong>4 modelos preseleccionados de cada escenario</strong>: entra en <strong>todos ellos</strong>, contrasta sus datos técnicos y elige <strong>1 modelo por escenario</strong>.</p>

<div class="act-mini-card" style="margin:0.75rem 0;">
<h5>🟢 Escenario 1 · Ofimática y atención (4 puestos · Servidor A1 máx. 2.600 €)</h5>
<p style="font-size:0.86rem;color:#475569;margin-top:0;">Consultas rápidas, correos, resúmenes y atención diaria en español.</p>
<div class="act-table-scroll">
<table style="margin:0.4rem 0 0;font-size:0.86rem;">
<thead><tr><th>Modelo (Ollama Tags)</th><th>Parám. y arq.</th><th>Peso aprox. (Q4)</th><th>Contexto máx.</th><th>Capacidades</th><th>Licencia</th></tr></thead>
<tbody>
<tr><td><a href="https://ollama.com/library/qwen3/tags" target="_blank" rel="noopener"><code>qwen3:8b</code> ↗</a></td><td>Denso <code>8B</code></td><td>~5,2 GB</td><td><code>40K</code></td><td><code>tools</code>, <code>thinking</code></td><td><strong>Apache 2.0</strong></td></tr>
<tr><td><a href="https://ollama.com/library/llama3.1/tags" target="_blank" rel="noopener"><code>llama3.1:8b</code> ↗</a></td><td>Denso <code>8B</code></td><td>~4,9 GB</td><td><code>128K</code></td><td><code>tools</code></td><td>Llama 3.1</td></tr>
<tr><td><a href="https://ollama.com/library/gemma3/tags" target="_blank" rel="noopener"><code>gemma3:12b</code> ↗</a></td><td>Denso <code>12B</code></td><td>~8,1 GB</td><td><code>128K</code></td><td><strong><code>vision</code></strong> <em>(sin <code>tools</code>)</em></td><td>Gemma Terms</td></tr>
<tr><td><a href="https://ollama.com/library/qwen3/tags" target="_blank" rel="noopener"><code>qwen3:14b</code> ↗</a></td><td>Denso <code>14B</code></td><td>~9,3 GB</td><td><code>40K</code></td><td><code>tools</code>, <code>thinking</code></td><td><strong>Apache 2.0</strong></td></tr>
</tbody>
</table>
</div>
</div>

<div class="act-mini-card" style="margin:0.75rem 0;">
<h5>🔵 Escenario 2 · Técnico, documentos largos y código (2 puestos · Servidor A2 máx. 5.500 €)</h5>
<p style="font-size:0.86rem;color:#475569;margin-top:0;">Programación, análisis de PDFs/CSV extensos y trabajo con repositorio o RAG.</p>
<div class="act-table-scroll">
<table style="margin:0.4rem 0 0;font-size:0.86rem;">
<thead><tr><th>Modelo (Ollama Tags)</th><th>Parám. y arq.</th><th>Peso aprox. (Q4)</th><th>Contexto máx.</th><th>Capacidades</th><th>Licencia</th></tr></thead>
<tbody>
<tr><td><a href="https://ollama.com/library/mistral-small/tags" target="_blank" rel="noopener"><code>mistral-small:24b</code> ↗</a></td><td>Denso <code>24B</code></td><td>~14 GB</td><td><code>32K</code></td><td><code>tools</code></td><td><strong>Apache 2.0</strong></td></tr>
<tr><td><a href="https://ollama.com/library/gemma3/tags" target="_blank" rel="noopener"><code>gemma3:27b</code> ↗</a></td><td>Denso <code>27B</code></td><td>~17 GB</td><td><code>128K</code></td><td><strong><code>vision</code></strong> <em>(sin <code>tools</code>)</em></td><td>Gemma Terms</td></tr>
<tr><td><a href="https://ollama.com/library/qwen3-coder/tags" target="_blank" rel="noopener"><code>qwen3-coder:30b</code> ↗</a></td><td><strong>MoE <code>30B</code> (<code>3B</code> act.)</strong></td><td>~19 GB</td><td><code>256K</code></td><td><strong><code>coder</code></strong>, <code>tools</code></td><td><strong>Apache 2.0</strong></td></tr>
<tr><td><a href="https://ollama.com/library/qwen2.5-coder/tags" target="_blank" rel="noopener"><code>qwen2.5-coder:32b</code> ↗</a></td><td>Denso <code>32B</code></td><td>~20 GB</td><td><code>32K</code></td><td><strong><code>coder</code></strong>, <code>tools</code></td><td><strong>Apache 2.0</strong></td></tr>
</tbody>
</table>
</div>
</div>

<h5>🎯 Cómo decidir objetivamente entre los 4 modelos</h5>
<ul>
<li><strong>VRAM y presupuesto del servidor:</strong> comprueba en el simulador qué gráfica requiere cada modelo y valora si su precio permite respetar el presupuesto máximo del servidor junto al resto de componentes.</li>
<li><strong>Ventana de contexto y documentos:</strong> un contexto mayor (<code>32K–256K</code>) permite pegar PDFs, CSV o código largos directamente sin que el modelo pierda el principio del documento, <strong>pero</strong> dispara la <em>KV Cache</em> en VRAM. Por eso en empresa suele compensar fijar un contexto moderado (<code>32K</code>) y apoyarse en <strong>RAG</strong> para carpetas con muchos archivos.</li>
<li><strong>Velocidad en concurrencia (Denso vs. MoE):</strong> un modelo <strong>MoE</strong> como <code>qwen3-coder:30b</code> (<code>3B</code> activos) responde mucho más rápido con varios usuarios a la vez que un denso <code>32B</code>, aunque ambos necesiten VRAM para ~30B parámetros.</li>
<li><strong>Capacidades reales (<code>tools</code>, <code>vision</code>, <code>coder</code>, <code>thinking</code>):</strong> <code>tools</code> evita errores al adjuntar archivos o usar agentes en Open WebUI; <code>vision</code> es imprescindible para interpretar capturas, facturas escaneadas o diagramas; <code>coder</code> especializa el modelo en programación.</li>
<li><strong>Licencia comercial:</strong> <code>Apache 2.0</code> permite uso empresarial libre frente a licencias con condiciones como <em>Gemma Terms</em> o <em>Llama 3.1</em>.</li>
</ul>

<div class="act-alert tool">
<div>
<strong>🧮 Calcula la VRAM sin fórmulas complicadas:</strong> usa el <strong>Estimador rápido de VRAM</strong> de la presentación (admite <code>8B, 12B, 14B, 24B, 27B, 30B, 32B y 70B</code>) y contrasta el peso real en la pestaña <em>Tags</em> de Ollama.
</div>
<a class="act-cta" href="../../../../presentaciones/ia-local/#slide-11" target="_blank" rel="noopener">Abrir Estimador de VRAM ↗</a>
</div>

<h5>Qué hacer en 4 pasos</h5>
<ol>
<li>Entra en los enlaces de <strong>Tags</strong> de <strong>los 4 modelos de cada escenario</strong> y apunta su tamaño real de descarga (busca variantes <code>Q4_K_M</code> o <code>Q5_K_M</code>), contexto y capacidades.</li>
<li>Prueba <strong>todos los modelos</strong> en el <strong>Estimador rápido de VRAM</strong> (selecciona sus parámetros, cuantización y contexto, p. ej. <code>32K</code>) para ver qué GPU real necesita cada uno y si entra dentro del <strong>presupuesto máximo del servidor</strong> (<code>2.600 €</code> en A1 y <code>5.500 €</code> en A2).</li>
<li>Quédate con <strong>1 modelo viable por escenario</strong> y justifica por qué descartas el resto apoyándote en criterios objetivos: <strong>ajuste al presupuesto máximo / coste de GPU, VRAM, contexto vs. KV Cache, MoE vs. denso, capacidades y licencia</strong>.</li>
<li>Haz <strong>captura del Estimador de VRAM</strong> (o de Ollama <em>Tags</em>) y rellena la siguiente ficha técnica para el informe:</li>
</ol>

<div class="act-table-scroll">
<table>
<thead><tr><th>Campo</th><th>Escenario 1 (Ofimática)</th><th>Escenario 2 (Técnico)</th></tr></thead>
<tbody>
<tr><td><strong>Nombre y <code>tag</code> exacto</strong></td><td></td><td></td></tr>
<tr><td><strong>Creador y licencia comercial</strong></td><td></td><td></td></tr>
<tr><td><strong>Parámetros y arquitectura</strong> (denso o MoE: act./tot.)</td><td></td><td></td></tr>
<tr><td><strong>Cuantización <code>GGUF</code> y contexto</strong> (tokens)</td><td></td><td></td></tr>
<tr><td><strong>Motor de inferencia propuesto</strong></td><td></td><td></td></tr>
<tr><td><strong>VRAM total</strong> (pesos + <em>KV Cache</em> + margen)</td><td></td><td></td></tr>
<tr><td><strong>Alternativa descartada y motivo</strong></td><td></td><td></td></tr>
</tbody>
</table>
</div>

<div class="act-alert done">
<strong>✅ Al terminar la Fase 1 debes tener:</strong>
<ul style="margin-bottom:0;">
<li>2 modelos abiertos elegidos (uno por escenario) y 2 alternativas descartadas razonadas.</li>
<li>2 fichas técnicas completas con su VRAM calculada (pesos + <em>KV Cache</em> + margen).</li>
<li>Capturas del <strong>Estimador de VRAM</strong> (y/o Ollama <em>Tags</em>) guardadas para el informe.</li>
</ul>
</div>

<div class="act-nav">
<button type="button" class="act-nav-btn" data-goto="inicio">◀ Inicio y requisitos</button>
<button type="button" class="act-nav-btn primary" data-goto="fase-2">Fase 2: Servidores A1 y A2 ▶</button>
</div>
</div>

<!-- ==================== PESTAÑA 2: FASE 2 ==================== -->
<div class="act-tab-panel" role="tabpanel" id="panel-fase-2" aria-labelledby="tab-fase-2">
<h4>2 · Diseño de los 2 servidores locales (<code>Servidor A1</code> y <code>Servidor A2</code>)</h4>
<p>Ambos equipos ejecutan <strong>Linux + Docker Compose</strong> (Nextcloud, correo, automatizaciones y el stack de IA: <code>Ollama</code> + <code>Open WebUI</code>) las 24 horas. <strong>Debes ajustarte a los presupuestos máximos</strong> (<strong><code>≤ 2.600 €</code></strong> en A1 y <strong><code>≤ 5.500 €</code></strong> en A2) y verificar en las fichas del simulador cada medida y conector.</p>

<div class="act-grid-2">
<div class="act-mini-card">
<h5>🟢 1. Servidor A1 — Docker + IA Ofimática (máx. 2.600 €)</h5>
<ol>
<li>Elige una <strong>GPU</strong> donde quepa íntegro tu modelo del Escenario 1 (filtro <em>VRAM mínima</em>, sin <em>offloading</em>).</li>
<li>Dimensiona <strong>CPU, placa, RAM en doble canal, disipador, caja y NVMe rápido</strong> para Docker 24/7 + margen de ampliación.</li>
<li>Añade <strong>2 unidades idénticas</strong> para datos críticos (debe aparecer <code>ℹ️ Unidades iguales aptas para RAID 1</code>).</li>
<li>Monta <strong>fuente 80 Plus</strong> (+40 % margen), <strong>flujo de aire</strong>, red Ethernet cableada, <strong>monitor de mantenimiento</strong> conectado a la GPU dedicada y <strong>Linux</strong> (0 €).</li>
<li>Pulsa <strong>✔️ Comprobar compatibilidad</strong> (<code>0 errores, 0 avisos</code>) y <strong>⏻ Encender</strong> (<code>¡Arranca!</code>).</li>
<li>Rellena <strong>✍ Mis decisiones</strong> (uso/presupuesto, compatibilidad física/lógica verificada y correcciones).</li>
</ol>
</div>

<div class="act-mini-card">
<h5>🔵 2. Servidor A2 — Docker + IA Técnica (máx. 5.500 €)</h5>
<ol>
<li>Pulsa <strong>🗑️ Reiniciar</strong> (tras exportar A1) y escala la <strong>GPU</strong> para alojar tu modelo del Escenario 2 con contexto amplio sin <em>offloading</em>.</li>
<li>Escala <strong>RAM, CPU, refrigeración y NVMe rápido</strong> para índices <strong>RAG</strong> y varios modelos, manteniendo las <strong>2 unidades idénticas en RAID 1</strong>.</li>
<li>Prioriza <strong>eficiencia energética</strong> (80 Plus Gold), buen <strong>flujo de aire</strong> y <strong>Ethernet de alta velocidad</strong>.</li>
<li>Revisa longitudes, grosor en ranuras de la GPU, bahías y <strong>salidas de vídeo reales</strong> (ojo: algunas GPUs de estación de trabajo solo tienen <em>DisplayPort</em>). Instala <strong>Linux</strong> (0 €).</li>
<li>Comprueba (<code>0 errores, 0 avisos</code> + aviso RAID 1), enciende (<strong><code>¡Arranca!</code></strong>) y haz tus capturas.</li>
<li>Rellena <strong>✍ Mis decisiones</strong> justificando el escalado respecto a A1 y la compatibilidad exacta.</li>
</ol>
</div>
</div>

<div class="act-alert warn">
<strong>⚠️ Antes de pulsar <code>🗑️ Reiniciar</code> en cada servidor:</strong> completa <strong>✍ Mis decisiones</strong>, exporta el <code>.json</code> con su nombre exacto, descarga su <strong>📄 Informe y presupuesto</strong> (<code>.odt</code>) y guarda las <strong>3 capturas</strong> (interior 3D/vista despiezada, comprobación y encendido con Linux).
</div>

<div class="act-alert done">
<strong>✅ Al terminar la Fase 2 debes tener:</strong>
<ul style="margin-bottom:0;">
<li><code>servidor-a1-ia-ofimatica.json</code> y <code>servidor-a2-ia-tecnica.json</code> (0 errores, 0 avisos, RAID 1, <code>¡Arranca!</code> con Linux y <strong>✍ Mis decisiones</strong> completo).</li>
<li>Los 2 archivos <code>.odt</code> descargados desde el simulador (para reutilizar sus tablas en la Fase 4).</li>
<li><strong>6 capturas</strong>: interior 3D, modal de comprobación y pantalla de encendido de A1 y de A2.</li>
</ul>
</div>

<div class="act-nav">
<button type="button" class="act-nav-btn" data-goto="fase-1">◀ Fase 1: Modelos IA</button>
<button type="button" class="act-nav-btn primary" data-goto="fase-3">Fase 3: Puestos B y C ▶</button>
</div>
</div>

<!-- ==================== PESTAÑA 3: FASE 3 ==================== -->
<div class="act-tab-panel" role="tabpanel" id="panel-fase-3" aria-labelledby="tab-fase-3">
<h4>3 · Diseño de los 2 perfiles de puestos de trabajo (<code>Perfil B</code> y <code>Perfil C</code>)</h4>
<p>Ambos puestos acceden a Nextcloud y a la IA local del servidor <strong>desde el navegador</strong>. Al acabar cada uno, debe quedar con <strong>0 errores, 0 avisos</strong> y llegar a <strong><code>¡Arranca!</code></strong> con el logotipo del sistema operativo elegido.</p>

<div class="act-grid-2">
<div class="act-mini-card">
<h5>💼 1. Perfil B — Ofimática (×4 · máx. 950 € + lic.)</h5>
<ol>
<li>Pulsa <strong>🗑️ Reiniciar</strong>. <em>(Si te estrenas en el simulador, puedes empezar este equipo con <strong>🎓 Modo Aprendizaje</strong>).</em></li>
<li>Piensa que cada gasto innecesario aquí se <strong>multiplica por 4</strong>: evita GPU dedicada (usa iGPU) y dimensiona CPU, RAM en doble canal, SSD NVMe, caja compacta con ventilación, fuente 80 Plus y LAN cableada.</li>
<li>Añade <strong>monitor de oficina 24"</strong> con cable digital compatible y elige y justifica tu <strong>SO</strong> (Linux o Windows).</li>
<li>Comprueba (<code>0 errores, 0 avisos</code>), enciende (<strong><code>¡Arranca!</code></strong>) y guarda las <strong>3 capturas</strong>.</li>
<li>Rellena <strong>✍ Mis decisiones</strong>, exporta <code>perfil-b-ofimatica.json</code> y descarga su <code>.odt</code>.</li>
</ol>
</div>

<div class="act-mini-card">
<h5>🛠️ 2. Perfil C — Técnico (×2 · máx. 1.500 € + lic.)</h5>
<ol>
<li>Pulsa <strong>🗑️ Reiniciar</strong> (tras exportar el Perfil B).</li>
<li>Diseña un equipo pensado para <strong>desarrollo, Packet Tracer, Docker local y máquinas virtuales puntuales</strong> (la IA principal sigue corriendo en el servidor).</li>
<li>Dimensiona más CPU y RAM en doble canal, SSD NVMe amplio, buena ventilación, fuente 80 Plus, LAN 1/2,5 Gbps y <strong>monitor 24" o 27"</strong> digital (<em>comprueba sus entradas: el de 27" solo admite DisplayPort</em>).</li>
<li>Elige y justifica tu <strong>SO</strong>, comprueba (<code>0 errores, 0 avisos</code>), enciende (<strong><code>¡Arranca!</code></strong>) y guarda las <strong>3 capturas</strong>.</li>
<li>Rellena <strong>✍ Mis decisiones</strong>, exporta <code>perfil-c-tecnico.json</code> y descarga su <code>.odt</code>.</li>
</ol>
</div>
</div>

<div class="act-alert warn">
<strong>⚠️ Exporta antes de reiniciar:</strong> recuerda guardar <code>perfil-b-ofimatica.json</code> + su <code>.odt</code> + sus capturas antes de pasar al Perfil C, y repite el proceso al terminar el Perfil C.
</div>

<div class="act-alert done">
<strong>✅ Al terminar la Fase 3 debes tener:</strong>
<ul style="margin-bottom:0;">
<li><code>perfil-b-ofimatica.json</code> y <code>perfil-c-tecnico.json</code> (0 errores, 0 avisos, <code>¡Arranca!</code> con su SO y <strong>✍ Mis decisiones</strong> completo).</li>
<li>Los 2 archivos <code>.odt</code> base descargados desde el simulador.</li>
<li><strong>6 capturas</strong>: interior 3D, modal de comprobación y pantalla de encendido de B y de C.</li>
</ul>
</div>

<div class="act-nav">
<button type="button" class="act-nav-btn" data-goto="fase-2">◀ Fase 2: Servidores</button>
<button type="button" class="act-nav-btn primary" data-goto="fase-4">Fase 4: Informe (.odt / .pdf) ▶</button>
</div>
</div>

<!-- ==================== PESTAÑA 4: FASE 4 ==================== -->
<div class="act-tab-panel" role="tabpanel" id="panel-fase-4" aria-labelledby="tab-fase-4">
<h4>4 · Informe técnico en LibreOffice Writer (<code>.odt</code> y <code>.pdf</code>)</h4>
<ol>
<li>Abre en <strong>LibreOffice Writer</strong> el <code>.odt</code> descargado del <strong>Servidor A1</strong> y guárdalo como <code>informe_hardware_ia.odt</code>.</li>
<li>Pega dentro las tablas de componentes, precios y consumos de los otros tres <code>.odt</code> (A2, B y C) — <strong>no las copies a mano</strong>.</li>
<li>Completa los <strong>6 apartados</strong> de abajo y exporta al final como <code>informe_hardware_ia.pdf</code>.</li>
</ol>

<div class="act-alert">
<strong>Reparto sin duplicar trabajo:</strong> la justificación pieza a pieza y los fallos corregidos de cada equipo ya van en <strong>✍ Mis decisiones</strong> de su JSON. En este informe céntrate en la <strong>IA local, las evidencias visuales, las comparativas, los presupuestos y el análisis global</strong>.
</div>

<h5>Los 6 apartados del informe</h5>
<ol>
<li><strong>Portada e IA local aplicada:</strong> nombre, grupo y breve justificación de por qué conviene IA local centralizada (motor como <code>Ollama</code>/<code>vLLM</code> + interfaz <code>Open WebUI</code> en Docker; ver <a href="../guia-ia-local-docker">Guía práctica de IA local en Docker</a>) frente a la nube para proteger los datos de la empresa.</li>
<li><strong>Modelos elegidos y VRAM (Fase 1):</strong> tus 2 fichas técnicas completas, alternativa descartada razonada y capturas del Estimador de VRAM / Ollama <em>Tags</em>.</li>
<li><strong>Documentación de los 4 equipos (Fases 2 y 3):</strong> para A1, A2, B y C, incluye su <strong>tabla del <code>.odt</code></strong> (con monitor y SO; <code>≈</code> si es estimado) y las <strong>3 capturas</strong> (3D/despiezada, comprobación <code>0 errores / 0 avisos</code> + RAID 1 en servidores, y <code>¡Arranca!</code>).</li>
<li><strong>Comparativa A1 vs. A2 y presupuestos totales:</strong> rellena la tabla comparativa, añade tu <strong>recomendación razonada</strong> y calcula la <strong>Opción 1</strong> (<code>1×A1 + 4×B + 2×C</code>) y la <strong>Opción 2</strong> (<code>1×A2 + 4×B + 2×C</code>).</li>
<li><strong>Análisis global de ingeniería y sostenibilidad:</strong>
  <ul>
    <li><em>Vídeo y red:</em> origen de vídeo, cable digital sin adaptadores y Ethernet por equipo.</li>
    <li><em>Sistema operativo y licencias (×6 puestos):</em> coste y condiciones entre <strong>Linux (0 €)</strong>, <strong>Windows 11 <em>OEM</em></strong> (ligado a placa) y <strong>Windows 11 <em>Retail</em></strong> (transferible) (ver <a href="../../../../presentaciones/hardware/" target="_blank" rel="noopener">Presentación de hardware</a>).</li>
    <li><em>IA centralizada, Docker y escalado:</em> ahorro frente a 6 GPUs y servidores físicos separados, y cuándo elegir A1, A2 o <strong>multi-GPU / memoria unificada</strong>.</li>
    <li><em>Eficiencia, ampliabilidad y RAEE:</em> 3 medidas prácticas aplicadas a tus equipos — <strong>eficiencia</strong> (80 Plus, descarga automática <code>keep_alive</code> en Ollama y suspensión/apagado en puestos, no en el servidor 24/7), <strong>ampliabilidad</strong> (ranuras DIMM, M.2, PCIe, bahías y margen de fuente/caja libres) y <strong>reutilización/RAEE</strong> (periféricos funcionales y punto limpio <strong>RAEE</strong> tras <strong>borrado seguro</strong> de discos).</li>
  </ul>
</li>
<li><strong>Contraste con mercado real (servidor recomendado: A1 o A2):</strong> replica <strong>únicamente el servidor que recomiendas a la empresa</strong> en el <strong>Configurador de PC de PcComponentes</strong> o en una cesta equivalente de <strong>Coolmod</strong>, <strong>LDLC</strong>, <strong>Neobyte</strong> o <strong>PCPartPicker España</strong> <em>(se permiten varias tiendas por posibles bloqueos o falta de stock)</em>. Incluye:
  <ul>
    <li><strong>Tabla de contraste (fecha de consulta y precios con IVA):</strong> componente, modelo del simulador, modelo real, tienda con enlace, desviación total (<code>±€</code> y <code>±%</code>) y si respeta el tope (<code>2.600 €</code> en A1 / <code>5.500 €</code> en A2).</li>
    <li><strong>Captura de pantalla:</strong> imagen del configurador o carrito completo con la fecha y el total con IVA visibles.</li>
    <li><strong>Breve reflexión (4–5 líneas):</strong> piezas descatalogadas o sin stock, compatibilidad real verificada en cada sustituto (<em>socket</em>, tipo de RAM, longitud de GPU en mm, potencia/conectores de fuente) y diferencia real frente al simulador.</li>
  </ul>
</li>
</ol>

<div class="act-grid-2">
<div class="act-table-scroll">
<table style="font-size:0.82rem;margin-top:0.3rem;">
<thead><tr><th>Comparativa</th><th>Servidor A1</th><th>Servidor A2</th></tr></thead>
<tbody>
<tr><td><strong>Modelo IA</strong></td><td></td><td></td></tr>
<tr><td><strong>GPU y VRAM</strong></td><td></td><td></td></tr>
<tr><td><strong>CPU y disipador</strong></td><td></td><td></td></tr>
<tr><td><strong>RAM / NVMe + RAID 1</strong></td><td></td><td></td></tr>
<tr><td><strong>Red Ethernet</strong></td><td></td><td></td></tr>
<tr><td><strong>Consumo pico (simulador)</strong></td><td></td><td></td></tr>
<tr><td><strong>Precio total</strong></td><td></td><td></td></tr>
</tbody>
</table>
</div>
<div class="act-table-scroll">
<table style="font-size:0.82rem;margin-top:0.3rem;">
<thead><tr><th>Componente</th><th>Simulador</th><th>Real (IVA)</th><th>Enlace / Sustituto</th></tr></thead>
<tbody>
<tr><td><strong>GPU</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>CPU + Placa</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>RAM + NVMe + RAID 1</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>PSU + Caja + Disipador</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>Monitor</strong></td><td></td><td></td><td></td></tr>
<tr><td><strong>TOTAL / Desviación</strong></td><td><strong>X €</strong></td><td><strong>Y €</strong></td><td><strong>±Z € (±%)</strong></td></tr>
</tbody>
</table>
</div>
</div>

<div class="act-alert done">
<strong>✅ Al terminar la Fase 4 debes tener:</strong>
<ul style="margin-bottom:0;">
<li><code>informe_hardware_ia.odt</code> (editable, con las 4 tablas importadas y los 6 apartados completos).</li>
<li><code>informe_hardware_ia.pdf</code> (exportado desde LibreOffice Writer).</li>
<li>Los <strong>4 JSON</strong> de las fases anteriores = <strong>6 archivos listos para subir a Aules</strong>.</li>
</ul>
</div>

<figure class="act-figure">
<img src="./ejemplos/fase4-ejemplo.png" alt="Ejemplo visual de la Fase 4: estructura del informe y 6 archivos finales para Aules">
<figcaption>Flujo completo de la Fase 4: desde los 4 <code>.odt</code> del simulador hasta los 6 archivos finales en Aules.</figcaption>
</figure>

<div class="act-nav">
<button type="button" class="act-nav-btn" data-goto="fase-3">◀ Fase 3: Puestos B y C</button>
<a class="act-nav-btn primary" href="#entrega-en-aules">Ir a Entrega en Aules ↓</a>
</div>
</div>
</div>

<script>
(function () {
  const wrap = document.getElementById('act-tabs');
  if (!wrap) return;
  const buttons = Array.from(wrap.querySelectorAll('.act-tab-btn'));
  const panels = Array.from(wrap.querySelectorAll('.act-tab-panel'));

  function activate(tabId, scrollToTop) {
    if (!buttons.some(b => b.dataset.tab === tabId)) return;
    buttons.forEach(btn => {
      const active = btn.dataset.tab === tabId;
      btn.classList.toggle('active', active);
      btn.setAttribute('aria-selected', active ? 'true' : 'false');
    });
    panels.forEach(panel => {
      panel.classList.toggle('active', panel.id === 'panel-' + tabId);
    });
    if (history.replaceState) history.replaceState(null, '', '#' + tabId);
    if (scrollToTop) {
      const y = wrap.getBoundingClientRect().top + window.scrollY - 64;
      window.scrollTo({ top: Math.max(0, y), behavior: 'smooth' });
    }
  }

  buttons.forEach((btn, i) => {
    btn.addEventListener('click', () => activate(btn.dataset.tab, false));
    btn.addEventListener('keydown', e => {
      if (e.key === 'ArrowRight') {
        e.preventDefault();
        const next = buttons[(i + 1) % buttons.length];
        activate(next.dataset.tab, false);
        next.focus();
      } else if (e.key === 'ArrowLeft') {
        e.preventDefault();
        const prev = buttons[(i - 1 + buttons.length) % buttons.length];
        activate(prev.dataset.tab, false);
        prev.focus();
      }
    });
  });

  wrap.querySelectorAll('[data-goto]').forEach(el => {
    el.addEventListener('click', () => activate(el.dataset.goto, true));
  });

  const initialHash = location.hash.replace('#', '');
  if (buttons.some(b => b.dataset.tab === initialHash)) {
    activate(initialHash, false);
  }
})();
</script>

---

## 📤 Entrega en Aules

Sube a la tarea de **Aules** estos **6 archivos obligatorios** (sueltos o comprimidos en `hardware_ia_tuapellido_tunombre.zip`):

1. **`servidor-a1-ia-ofimatica.json`** — Servidor A1 (0 errores, 0 avisos, RAID 1, `¡Arranca!` con Linux, `✍ Mis decisiones` completo e historial).
2. **`servidor-a2-ia-tecnica.json`** — Servidor A2 (0 errores, 0 avisos, RAID 1, `¡Arranca!` con Linux, `✍ Mis decisiones` completo e historial).
3. **`perfil-b-ofimatica.json`** — Perfil B (0 errores, 0 avisos, equilibrado para ofimática, `¡Arranca!` con su SO, `✍ Mis decisiones` completo e historial).
4. **`perfil-c-tecnico.json`** — Perfil C (0 errores, 0 avisos, `¡Arranca!` con su SO, `✍ Mis decisiones` completo e historial).
5. **`informe_hardware_ia.odt`** — informe editable en LibreOffice Writer elaborado a partir de los `.odt` del simulador.
6. **`informe_hardware_ia.pdf`** — exportación en PDF del mismo informe.

> ⚠️ **Revisa antes de entregar:** asegúrate de que los nombres coinciden exactamente, de que los 4 `.json` se vuelven a importar bien en el simulador y de que pulsaste **✔️ Comprobar compatibilidad** antes de exportar cada uno.
{: .alert-warning}

> **Comprobación en aula:** los archivos JSON y el informe pueden ser contrastados por el profesor mediante una breve explicación o modificación en directo sobre cualquiera de los 4 montajes.
{: .alert-info}

---

## 📊 Rúbrica de evaluación (máx. 10 puntos)

| Criterio | Insuficiente | Básico | Adecuado | Excelente |
| :--- | :--- | :--- | :--- | :--- |
| **Selección de modelos de IA local y cálculo de VRAM** (máx. 2 puntos) | **0 puntos:** No justifica la IA local aplicada ni selecciona modelos adecuados o falta el cálculo de VRAM. | **0,5 puntos:** Justificación superficial o selección sin detallar parámetros, cuantización o contexto, o con errores graves de VRAM. | **1 punto:** Justificación correcta y dos modelos adecuados, aunque con carencias en fuentes, licencias, descarte o *KV Cache*. | **2 puntos:** Justificación aplicada clara de la IA local, fichas completas verificadas en Ollama (Tags) y el Estimador de VRAM con captura, cálculo de VRAM preciso (pesos + *KV Cache* + margen), modelos viables dentro del presupuesto máximo de cada servidor y alternativa descartada razonada. |
| **Diseño de los dos servidores de IA local y Docker (A1 y A2)** (máx. 3 puntos) | **0 puntos:** No entrega ambos JSON o presentan incompatibilidades graves, no arrancan o tienen VRAM insuficiente. | **1 punto:** Solo diseña un servidor o mantiene desequilibrios importantes (sin RAID 1, poca RAM, fuente sin certificar, sin Linux o GPU mal dimensionada). | **2 puntos:** Ambos servidores son compatibles, arrancan y alojan los modelos elegidos, aunque con avisos, superan el presupuesto máximo o tienen margen de mejora en refrigeración, ampliabilidad, eficiencia económica o comparativa A1 vs. A2. | **3 puntos:** Servidores A1 y A2 bien diferenciados, ajustados al presupuesto máximo (A1 ≤ 2.600 €, A2 ≤ 5.500 €), 0 errores y 0 avisos en los JSON, aviso de RAID 1, Linux arrancando en `Encender`, VRAM/RAM/red/80 Plus adecuados, «Mis decisiones» completo y comparativa A1 vs. A2 razonada. |
| **Diseño de los puestos de trabajo (Perfiles B y C) y presupuestos totales** (máx. 2 puntos) | **0 puntos:** No diseña ambos perfiles, no entrega los JSON o presentan incompatibilidades graves. | **0,5 puntos:** Solo diseña un perfil o no diferencia ofimática de técnico, omite el SO o faltan los presupuestos totales. | **1 punto:** Ambos perfiles compatibles, con SO y presupuestos calculados, aunque con algún ajuste mejorable en equilibrio, monitor, presupuesto máximo o tablas de piezas. | **2 puntos:** Perfiles B y C bien diferenciados, ajustados al presupuesto máximo, 0 errores y 0 avisos en los JSON, arrancando con su SO, ofimática bien dimensionada sin sobrecostes innecesarios, «Mis decisiones» completo, tablas de los 4 equipos y presupuestos exactos de Opción 1 y Opción 2. |
| **Licencias de SO, eficiencia energética y sostenibilidad** (máx. 1,5 puntos) | **0 puntos:** No analiza las licencias de SO ni propone medidas de eficiencia, ampliabilidad o sostenibilidad. | **0,5 puntos:** Omite el análisis de licencias (×6 puestos) o propone medidas genéricas sin aplicarlas a sus diseños. | **1 punto:** Analiza correctamente las licencias (`Linux` vs. `Windows OEM/Retail`) y propone medidas, aunque algún punto (`keep_alive`, ampliabilidad o borrado seguro/RAEE) queda superficial. | **1,5 puntos:** Análisis preciso de licencias (`Linux` vs. `Windows OEM/Retail` ×6 puestos) y 3 medidas concretas aplicadas a sus propios diseños (eficiencia con 80 Plus/`keep_alive`/suspensión, ampliabilidad real de placa/caja/fuente y reutilización/borrado seguro/RAEE). |
| **Contraste con mercado real, informe técnico (.odt y .pdf) y visión de conjunto** (máx. 1,5 puntos) | **0 puntos:** Faltan el `.odt` y el `.pdf`, no realiza el contraste con mercado real o faltan la mayoría de capturas y apartados esenciales. | **0,5 puntos:** Entrega incompleta (falta `.odt` o `.pdf` o capturas de varios equipos) o contraste de mercado muy incompleto (sin enlaces, sin captura del carrito/configurador o sin comprobar compatibilidad de sustitutos). | **1 punto:** Entrega `.odt` y `.pdf` con capturas y contraste de mercado real del servidor recomendado, aunque falta algún enlace/captura/análisis de desviación o detalle en conectividad, IA centralizada, Docker o multi-GPU/memoria unificada. | **1,5 puntos:** Entrega completa y bien maquetada (`informe_hardware_ia.odt` y `.pdf` desde el simulador + 4 JSON con historial), capturas claras de los 4 equipos, contraste completo en tienda real del servidor recomendado (Apartado 6: tabla con IVA y fecha, enlaces, captura del carrito/configurador, desviación y sustitución compatible de descatalogados) y análisis sólido de conectividad, IA centralizada, Docker y escalado multi-GPU/memoria unificada. |
| **Entrega en plazo** (máx. 0 puntos) | **-2 puntos:** No entrega la actividad o realiza una entrega vacía o con retraso grave injustificado. | **-1,5 puntos:** Entrega con retraso importante. | **-1 punto:** Entrega con un pequeño retraso. | **0 puntos:** Entrega dentro del plazo establecido. |

> ⚠️ **Nota sobre la entrega en plazo:** La entrega dentro del plazo establecido no resta puntuación (0 pts). Las entregas con retraso supondrán una penalización de hasta 2 puntos sobre la calificación de la actividad.
{: .alert-error}

## Criterios de evaluación relacionados

- **2.1:** Razonar el diseño de un sistema informático en el entorno personal y de pequeños grupos de trabajo y seleccionar los componentes, valorando su eficiencia, aplicando medidas de sostenibilidad.
- **5.2:** Crear documentación técnica asociada al desarrollo del software o al uso seguro y sostenible de los sistemas informáticos, redes y servicios y difundirla eficientemente.
