// ==UserScript==
// @name         Descargar CSV alumnado ITACA (retos)
// @namespace    https://dlopezcastellote.dev/informatica-eso-bat
// @version      1.0.0
// @description  Descarga desde un grupo de ITACA un archivo CSV (nia;nombre;grupo;nivel) listo para asignar_retos.mjs
// @author       David López Castellote
// @match        https://docent.edu.gva.es/md-front/www/*
// @icon         https://www.google.com/s2/favicons?sz=64&domain=tampermonkey.net
// @grant        none
// @license      MIT
// ==/UserScript==

(function () {
    'use strict';

    const BOTON_ID = 'boton-descarga-csv-retos';
    const TEXTO_BOTON = 'Descargar CSV retos';
    const NIVEL_POR_DEFECTO = 2; // 1 = refuerzo, 2 = estándar (normal), 3 = ampliación

    const MIN_ESPERA_MS = 450;
    const MAX_ESPERA_MS = 2500;
    const PASO_SONDEO_MS = 100;

    let enProceso = false;

    function limpiarTexto(texto) {
        return String(texto || '').replace(/\s+/g, ' ').replace(/;/g, ',').trim();
    }

    function limpiarNia(texto) {
        return String(texto || '').replace(/^nia\s*[:#-]?\s*/i, '').replace(/\s+/g, '').trim();
    }

    function sanitizarNombreArchivo(texto) {
        return String(texto || 'GRUPO')
            .normalize('NFD')
            .replace(/[\u0300-\u036f]/g, '')
            .replace(/[^a-zA-Z0-9_-]+/g, '_')
            .replace(/^_+|_+$/g, '') || 'GRUPO';
    }

    function leerAlumnoActual() {
        const nombreEl = document.querySelector('#imc-seccio-alumne-labelledby');
        const niaEl = document.querySelector('.imc-nia-etiqueta');
        const nombre = nombreEl ? limpiarTexto(nombreEl.innerText) : '';
        const nia = niaEl ? limpiarNia(niaEl.innerText) : '';
        return { nia, nombre };
    }

    function esperarCargaAlumno(niaAnterior) {
        return new Promise((resolve) => {
            const inicio = Date.now();
            setTimeout(function comprobar() {
                const datos = leerAlumnoActual();
                const transcurrido = Date.now() - inicio;
                const cargado = datos.nia && datos.nombre && datos.nia !== niaAnterior;
                if (cargado || transcurrido >= MAX_ESPERA_MS) {
                    resolve(datos);
                    return;
                }
                setTimeout(comprobar, PASO_SONDEO_MS);
            }, MIN_ESPERA_MS);
        });
    }

    function actualizarTextoBoton(texto) {
        const enlace = document.querySelector(`#${BOTON_ID} a`);
        if (enlace) enlace.textContent = texto;
    }

    function descargarCsv(alumnos, grupo) {
        const lineas = [
            'nia;nombre;grupo;nivel',
            ...alumnos.map((a) => `${a.nia};${a.nombre};${a.grupo};${a.nivel}`),
        ];
        // BOM UTF-8 para que LibreOffice Calc y Excel respeten tildes, ñ y ç
        const contenido = '\uFEFF' + lineas.join('\n') + '\n';
        const blob = new Blob([contenido], { type: 'text/csv;charset=utf-8;' });
        const url = URL.createObjectURL(blob);

        const enlace = document.createElement('a');
        enlace.href = url;
        enlace.download = `alumnos_reales_${sanitizarNombreArchivo(grupo)}.csv`;
        document.body.appendChild(enlace);
        enlace.click();
        document.body.removeChild(enlace);
        setTimeout(() => URL.revokeObjectURL(url), 1000);
    }

    async function ejecutarDescarga(event) {
        if (event) event.preventDefault();
        if (enProceso) return;

        const entradaGrupo = window.prompt('Nombre del grupo (ej: DIG1):', 'DIG1');
        if (entradaGrupo === null) return;

        const grupo = limpiarTexto(entradaGrupo);
        if (!grupo) {
            window.alert('Debes indicar un nombre de grupo válido.');
            return;
        }

        const elementos = Array.from(document.querySelectorAll('.imc-alumnes .imc-alumne'));
        const cola = [];
        for (const el of elementos) {
            const idGrupo = el.getAttribute('data-grup');
            const idAlumno = el.getAttribute('data-id');
            const link = el.querySelector('a');
            if (idGrupo && idAlumno && link && link.href) {
                cola.push(link.href);
            }
        }

        if (!cola.length) {
            window.alert('No se ha encontrado alumnado en esta vista de ITACA. Abre primero el listado del grupo.');
            return;
        }

        enProceso = true;
        const alumnos = [];
        const niasVistos = new Set();
        let niaAnterior = leerAlumnoActual().nia;

        try {
            for (let i = 0; i < cola.length; i++) {
                actualizarTextoBoton(`Descargando (${i + 1}/${cola.length})...`);
                window.location.href = cola[i];
                const { nia, nombre } = await esperarCargaAlumno(niaAnterior);
                if (nia && nombre && !niasVistos.has(nia)) {
                    niasVistos.add(nia);
                    alumnos.push({ nia, nombre, grupo, nivel: NIVEL_POR_DEFECTO });
                    niaAnterior = nia;
                } else {
                    console.warn(`[CSV Retos ITACA] Registro omitido o duplicado en i=${i}:`, { nia, nombre });
                }
            }

            if (!alumnos.length) {
                window.alert('No se pudieron extraer datos del alumnado. Comprueba que la sesión de ITACA esté activa.');
                return;
            }

            descargarCsv(alumnos, grupo);
            console.log(`[CSV Retos ITACA] Descargados ${alumnos.length} alumnos del grupo ${grupo}.`, alumnos);
        } finally {
            enProceso = false;
            actualizarTextoBoton(TEXTO_BOTON);
        }
    }

    function insertarBotonSiProcede() {
        if (!window.location.hash.includes('tasques/diaries/perSessio')) return;
        if (document.getElementById(BOTON_ID)) return;

        const navUl = document.querySelector('.imc-sessio-nav ul');
        if (!navUl) return;

        const li = document.createElement('li');
        li.id = BOTON_ID;

        const a = document.createElement('a');
        a.href = '#';
        a.className = 'imc-bt-text';
        a.textContent = TEXTO_BOTON;
        a.title = 'Descarga un CSV con formato nia;nombre;grupo;nivel (nivel 2 por defecto)';
        a.addEventListener('click', ejecutarDescarga);

        li.appendChild(a);
        navUl.appendChild(li);
    }

    setInterval(insertarBotonSiProcede, 500);
})();
